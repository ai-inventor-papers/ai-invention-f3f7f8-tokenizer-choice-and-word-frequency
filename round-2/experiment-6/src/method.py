#!/usr/bin/env python3
"""Cross-fitted test: does BPE versus unigram tokenizer boundary structure change how well a
character 5-gram Kneser-Ney model plus boundary features predicts log word frequency?

Population: all lowercase ASCII letter runs of length >= 2 with count >= 3 in the WikiText-103
(raw) train split. Two-fold cross-fitting over word types; tokenizers are trained on text from
which the held-out fold's word types were removed.

Run (full):   uv run method.py            (uses the defaults below)
Run (stage 1): uv run method.py --out-dir scratch/stage1 --sizes 1 --vocabs 8000 \
                  --learners ridge --boot 100 --type-subset 50000
"""
from __future__ import annotations

import os

# Pin BLAS/OpenMP threads to the 2 vCPUs of the pod before numpy loads (oversubscription made
# dot products roughly 50x slower on the large host).
for _var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "2")

import argparse
import gc
import json
import math
import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import sentencepiece as spm
from loguru import logger
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge

WS = Path(__file__).resolve().parent
SCRATCH = WS / "scratch"
DATA_DIR = SCRATCH / "wikitext" / "wikitext-103-raw-v1"

ALGS = ("bpe", "unigram")
N_BOUNDARY = 16          # gap positions 1..15 plus an overflow column
MAX_POS = 15
RC_SEEDS = (0, 1, 2, 3, 4)
PLACEBO_SEEDS = (0, 1, 2)
KN_ORDER = 5
KN_DISCOUNT = 0.75
COMMON_RANK = 1000
MIN_COUNT = 3
RUN_RE = re.compile(r"[a-z]{2,}")
HGB_FIXED = dict(learning_rate=0.1, max_iter=200, max_leaf_nodes=31)
RIDGE_GRID = (0.1, 1.0, 10.0, 100.0)
CONTRAST_CI = (2.5, 97.5)


# ---------------------------------------------------------------- character Kneser-Ney
class CharKN:
    """Interpolated Kneser-Ney n-gram over letters, trained type-level.

    Each training word contributes once (type-level). Words are padded with '^' at the start and
    end with '$'. The score of a word is the mean log probability per predicted symbol (letters
    plus the end symbol). Lower-order counts are continuation counts (distinct left extensions).
    """

    VOCAB = 27  # a-z and '$'

    def __init__(self, words, n: int = KN_ORDER, d: float = KN_DISCOUNT):
        self.n, self.d = n, d
        obs = {k: set() for k in range(2, n)}  # distinct k-windows, k < n
        raw = Counter()                        # occurrence counts of n-windows
        for w in words:
            seq = ["^"] * (n - 1) + list(w) + ["$"]
            for i in range(n - 1, len(seq)):
                raw[tuple(seq[i - n + 1:i + 1])] += 1
                for k in range(2, n):
                    obs[k].add(tuple(seq[i - k + 1:i + 1]))
        distinct = dict(obs)
        distinct[n] = set(raw.keys())
        self.cnt = {n: raw}
        for k in range(1, n):  # continuation counts for orders 1..n-1
            c = Counter()
            for g in distinct[k + 1]:
                c[g[1:]] += 1
            self.cnt[k] = c
        self.tot1 = sum(self.cnt[1].values())
        self.v1 = len(self.cnt[1])
        self.ctx_tot = {}
        self.ctx_typ = {}
        for k in range(2, n + 1):
            tot, typ = Counter(), Counter()
            for g, v in self.cnt[k].items():
                tot[g[:-1]] += v
                typ[g[:-1]] += 1
            self.ctx_tot[k], self.ctx_typ[k] = tot, typ
        del obs, distinct, raw

    def _prob(self, c: str, h: tuple) -> float:
        d = self.d
        p = max(self.cnt[1].get((c,), 0) - d, 0.0) / self.tot1 + d * self.v1 / self.tot1 / self.VOCAB
        for k in range(2, self.n + 1):
            hk = h[len(h) - (k - 1):]
            tot = self.ctx_tot[k].get(hk, 0)
            if tot == 0:
                continue
            cnt = self.cnt[k].get(hk + (c,), 0)
            lam = d * self.ctx_typ[k][hk] / tot
            p = max(cnt - d, 0.0) / tot + lam * p
        return p

    def score(self, w: str) -> float:
        seq = ["^"] * (self.n - 1) + list(w) + ["$"]
        total, m = 0.0, 0
        for i in range(self.n - 1, len(seq)):
            h = tuple(seq[i - self.n + 1:i])
            total += math.log(self._prob(seq[i], h))
            m += 1
        return total / m


# ---------------------------------------------------------------- helpers
def corr(a: np.ndarray, b: np.ndarray) -> float:
    a = a - a.mean()
    b = b - b.mean()
    den = math.sqrt(float(a @ a) * float(b @ b))
    return float(a @ b) / den if den > 0 else float("nan")


def rank_corr(pred: np.ndarray, y_ranks: np.ndarray) -> float:
    from scipy.stats import rankdata
    return corr(rankdata(pred), y_ranks)


def gaps_of(pieces: list[str], length: int) -> list[int]:
    """Internal character gap positions (1..length-1) of a piece segmentation."""
    pos, gaps = 0, set()
    for p in pieces:
        if p == "<unk>":
            ln = 1
        else:
            ln = len(p[1:]) if p.startswith("\u2581") else len(p)
        pos += ln
        if 0 < pos < length:
            gaps.add(pos)
    if pos != length:
        raise ValueError(f"pieces {pieces} do not cover a word of length {length}")
    return sorted(gaps)


def boundary_matrix(gap_lists: list[list[int]]) -> np.ndarray:
    m = np.zeros((len(gap_lists), N_BOUNDARY), dtype=np.float32)
    for i, gs in enumerate(gap_lists):
        for g in gs:
            if g <= MAX_POS:
                m[i, g - 1] = 1.0
            else:
                m[i, N_BOUNDARY - 1] += 1.0
    return m


def random_cut_matrix(lengths: np.ndarray, pieces_n: np.ndarray, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    gap_lists = []
    for L, n in zip(lengths.tolist(), pieces_n.tolist()):
        k = n - 1
        if k <= 0:
            gap_lists.append([])
        else:
            gap_lists.append(sorted((rng.choice(L - 1, size=k, replace=False) + 1).tolist()))
    return boundary_matrix(gap_lists)


def fit_predict(learner: str, Xtr: np.ndarray, ytr: np.ndarray, Xte: np.ndarray, seed: int) -> np.ndarray:
    mu = Xtr.mean(axis=0)
    sd = Xtr.std(axis=0)
    sd[sd == 0] = 1.0
    Xtr = (Xtr - mu) / sd
    Xte = (Xte - mu) / sd
    if learner == "ridge":
        rng = np.random.default_rng(seed)
        perm = rng.permutation(len(ytr))
        half = len(ytr) // 2
        halves = [perm[:half], perm[half:]]
        best_alpha, best_err = None, float("inf")
        for a in RIDGE_GRID:  # alpha chosen on an inner 2-fold split of the training types
            err = 0.0
            for i in range(2):
                tr, va = halves[i], halves[1 - i]
                m = Ridge(alpha=a).fit(Xtr[tr], ytr[tr])
                err += float(np.mean((m.predict(Xtr[va]) - ytr[va]) ** 2))
            if err < best_err:
                best_alpha, best_err = a, err
        model = Ridge(alpha=best_alpha).fit(Xtr, ytr)
    elif learner == "hgb":  # fixed default setting; see deviations
        model = HistGradientBoostingRegressor(random_state=seed, **HGB_FIXED).fit(Xtr, ytr)
    else:
        raise ValueError(learner)
    return model.predict(Xte)


def bootstrap_intervals(y, preds, common_idx, rare_idx, contrasts, n_boot, seed):
    """Paired stratified bootstrap over word types. Returns {band: {name: (lo, hi, samples)}}."""
    rng = np.random.default_rng(seed)
    nc, nr = len(common_idx), len(rare_idx)
    out = {b: {name: np.empty(n_boot) for name in contrasts} for b in ("overall", "common", "rare")}
    for b in range(n_boot):
        idx_all = np.concatenate([rng.choice(common_idx, nc), rng.choice(rare_idx, nr)])
        idx_c = rng.choice(common_idx, nc)
        idx_r = rng.choice(rare_idx, nr)
        for band, idx in (("overall", idx_all), ("common", idx_c), ("rare", idx_r)):
            from scipy.stats import rankdata
            ry = rankdata(y[idx])
            rho = {arm: corr(rankdata(p[idx]), ry) for arm, p in preds.items()}
            for name, fn in contrasts.items():
                out[band][name][b] = fn(rho)
    return out


def point_estimates(y, preds, idx_by_band, contrasts):
    res = {}
    for band, idx in idx_by_band.items():
        rho = {arm: rank_corr(p[idx], rankdata_y(y[idx])) for arm, p in preds.items()}
        res[band] = {name: fn(rho) for name, fn in contrasts.items()}
        res.setdefault("_arm_spearman", {})[band] = rho
    return res


def rankdata_y(y):
    from scipy.stats import rankdata
    return rankdata(y)


def make_contrasts():
    """Each contrast is a function of the per-arm Spearman dictionary rho."""
    return {
        "boundary_gain_unigram": lambda r: r["A2"] - r["A1u"],
        "boundary_gain_bpe": lambda r: r["A3"] - r["A1b"],
        "D_gain_unigram_minus_bpe": lambda r: (r["A2"] - r["A1u"]) - (r["A3"] - r["A1b"]),
        "D_boundary_raw_A2_minus_A3": lambda r: r["A2"] - r["A3"],
        "boundary_gain_unigram_vs_length_count": lambda r: r["A2"] - r["A6u"],
        "boundary_gain_bpe_vs_length_count": lambda r: r["A3"] - r["A6b"],
        "randomcut_gain_unigram": lambda r: r["A4"] - r["A1u"],
        "randomcut_gain_bpe": lambda r: r["A5"] - r["A1b"],
        "boundary_minus_randomcut_unigram": lambda r: r["A2"] - r["A4"],
        "boundary_minus_randomcut_bpe": lambda r: r["A3"] - r["A5"],
        "D_randomcut_unigram_minus_bpe": lambda r: (r["A4"] - r["A1u"]) - (r["A5"] - r["A1b"]),
        "placebo_check_A2_minus_placebo": lambda r: r["A2"] - r["P"],
    }


# ---------------------------------------------------------------- stages
def ensure_data() -> None:
    """Download the WikiText-103 raw train shards into scratch/ if they are missing."""
    if list(DATA_DIR.glob("train-*.parquet")):
        return
    from huggingface_hub import snapshot_download
    logger.info("downloading Salesforce/wikitext (wikitext-103-raw-v1, train split) to scratch/wikitext")
    snapshot_download(repo_id="Salesforce/wikitext", repo_type="dataset",
                      allow_patterns=["wikitext-103-raw-v1/train-*"],
                      local_dir=str(SCRATCH / "wikitext"))
    if not list(DATA_DIR.glob("train-*.parquet")):
        raise FileNotFoundError(f"no train shards found under {DATA_DIR}")


def count_types(min_count: int, subset: int, seed: int):
    ensure_data()
    t0 = time.time()
    cnt: Counter = Counter()
    total_tokens = 0
    for f in sorted(DATA_DIR.glob("train-*.parquet")):
        table = pq.read_table(f, columns=["text"])
        for text in table.column("text").to_pylist():
            toks = RUN_RE.findall(text.lower())
            total_tokens += len(toks)
            cnt.update(toks)
        del table
        gc.collect()
    logger.info(f"counted {len(cnt):,} distinct runs, {total_tokens:,} tokens in {time.time()-t0:.0f}s")
    items = [(w, c) for w, c in cnt.items() if c >= min_count]
    items.sort(key=lambda wc: (-wc[1], wc[0]))
    words = [w for w, _ in items]
    counts = np.array([c for _, c in items], dtype=np.int64)
    ranks = np.arange(1, len(words) + 1)
    common = ranks <= COMMON_RANK
    del cnt, items
    if subset and subset < len(words):
        rng = np.random.default_rng(seed)
        common_i = np.where(common)[0]
        rare_i = np.where(~common)[0]
        keep_rare = rng.choice(rare_i, size=subset - len(common_i), replace=False)
        keep = np.sort(np.concatenate([common_i, keep_rare]))
        words = [words[i] for i in keep]
        counts, ranks, common = counts[keep], ranks[keep], common[keep]
        logger.info(f"type subset: {len(words):,} types (all common, {len(keep_rare):,} rare)")
    return words, counts, ranks, common, total_tokens


def assign_folds(common: np.ndarray, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    fold = np.empty(len(common), dtype=np.int64)
    for mask in (common, ~common):
        idx = np.where(mask)[0]
        perm = rng.permutation(idx)
        fold[perm[0::2]] = 0
        fold[perm[1::2]] = 1
    return fold


def build_texts(words_arr, fold, k, sizes_mb, total_tokens, out_dir: Path):
    """Remove every occurrence of fold-k test types from train text, keep first s MB per size."""
    test_set = set(words_arr[fold == k].tolist())
    max_b = max(sizes_mb) * 1_000_000
    paths = {s: out_dir / f"tok_text_fold{k}_{s}mb.txt" for s in sizes_mb}
    handles = {s: open(paths[s], "w", encoding="utf-8") for s in sizes_mb}
    written = {s: 0 for s in sizes_mb}
    done = {s: False for s in sizes_mb}
    seg_tok = {s: 0 for s in sizes_mb}
    seg_rm = {s: 0 for s in sizes_mb}
    seg_lines = {s: 0 for s in sizes_mb}
    all_tok, all_rm = 0, 0
    t0 = time.time()
    for f in sorted(DATA_DIR.glob("train-*.parquet")):
        table = pq.read_table(f, columns=["text"])
        for text in table.column("text").to_pylist():
            low = text.lower()
            toks = RUN_RE.findall(low)
            rm = sum(1 for w in toks if w in test_set)
            all_tok += len(toks)
            all_rm += rm
            if all(done.values()):
                continue
            new = RUN_RE.sub(lambda m: " " if m.group(0) in test_set else m.group(0), low).strip()
            if not new:
                continue
            line = new + "\n"
            nb = len(line.encode("utf-8"))
            for s in sizes_mb:
                if done[s]:
                    continue
                if written[s] + nb > s * 1_000_000:
                    done[s] = True
                    continue
                handles[s].write(line)
                written[s] += nb
                seg_lines[s] += 1
                seg_tok[s] += len(toks)
                seg_rm[s] += rm
        del table
        gc.collect()
    for h in handles.values():
        h.close()
    stats = {"fold": k, "test_types": len(test_set), "corpus_tokens": all_tok,
             "corpus_removed_fraction": all_rm / max(all_tok, 1), "sizes": {}}
    for s in sizes_mb:
        stats["sizes"][str(s)] = {
            "lines": seg_lines[s], "bytes": written[s],
            "reached_target_mb": bool(written[s] >= s * 1_000_000 * 0.999),
            "segment_removed_fraction": seg_rm[s] / max(seg_tok[s], 1),
        }
    logger.info(f"fold {k}: text built in {time.time()-t0:.0f}s; removed {stats['corpus_removed_fraction']:.3f} of tokens")
    return paths, stats, test_set


def check_text_has_no_test_types(path: Path, test_set: set) -> int:
    hits = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            for w in RUN_RE.findall(line):
                if w in test_set:
                    hits += 1
    return hits


def train_tokenizer(text_path: Path, prefix: Path, vocab: int, alg: str, cap: int, log_sink: list):
    kwargs = dict(
        input=str(text_path), model_prefix=str(prefix), vocab_size=vocab, model_type=alg,
        character_coverage=1.0, num_threads=2, input_sentence_size=cap,
        shuffle_input_sentence=True, seed_sentencepiece_size=1_000_000,
        max_sentence_length=16384, bos_id=-1, eos_id=-1, unk_id=0, minloglevel=2,
    )
    hard = True
    try:
        spm.SentencePieceTrainer.train(hard_vocab_limit=True, **kwargs)
    except RuntimeError as e:
        logger.warning(f"hard vocab limit failed for {prefix.name}: {str(e)[:150]}; retrying with hard_vocab_limit=False")
        log_sink.append({"model": prefix.name, "event": "hard_vocab_limit_relaxed", "reason": str(e)[:200]})
        spm.SentencePieceTrainer.train(hard_vocab_limit=False, **kwargs)
        hard = False
    sp = spm.SentencePieceProcessor(model_file=str(prefix) + ".model")
    realised = sp.get_piece_size()
    if realised != vocab:
        log_sink.append({"model": prefix.name, "event": "vocab_mismatch", "target": vocab, "realised": realised})
    return sp, realised, hard


def segment_all(sp, words):
    pieces = sp.encode(words, out_type=str)
    n = np.empty(len(words), dtype=np.int64)
    gap_lists = []
    for i, (w, p) in enumerate(zip(words, pieces)):
        gs = gaps_of(p, len(w))
        gap_lists.append(gs)
        n[i] = len(gs) + 1
    return n, boundary_matrix(gap_lists), gap_lists


def kn_scores(words_arr, fold, k, rng_seed):
    """Fold-k KN length-free score per type. Test rows: model on all training types of the other fold.
    Training rows: out-of-fold, from a model on the other inner half of the training types."""
    train_idx = np.where(fold != k)[0]
    test_idx = np.where(fold == k)[0]
    rng = np.random.default_rng(rng_seed)
    perm = rng.permutation(train_idx)
    half_a, half_b = perm[: len(perm) // 2], perm[len(perm) // 2:]
    assert not set(half_a.tolist()) & set(half_b.tolist())
    kn = np.full(len(words_arr), np.nan)
    m_all = CharKN(words_arr[train_idx].tolist())
    for i in test_idx:
        kn[i] = m_all.score(words_arr[i])
    del m_all
    gc.collect()
    m_a = CharKN(words_arr[half_a].tolist())
    for i in half_b:
        kn[i] = m_a.score(words_arr[i])
    del m_a
    m_b = CharKN(words_arr[half_b].tolist())
    for i in half_a:
        kn[i] = m_b.score(words_arr[i])
    del m_b
    gc.collect()
    assert not np.isnan(kn).any()
    return kn, train_idx, test_idx, (half_a, half_b)


# ---------------------------------------------------------------- export (aii-json layout)
HEADLINE_CELL = "10MB_v8000_ridge"
HEADLINE_ARMS = ("A1u", "A2", "A1b", "A3", "P")


def export_datasets(results_dir: Path, full_path: Path, mini_path: Path | None = None) -> None:
    """Write full_method_out.json in the datasets-grouped exp_gen_sol_out layout.

    One example per word type (all 218,224 types). The analysis summary (results/method_out.json)
    is carried under top-level 'metadata'. Per-example predictions are written for the headline
    cell only, to keep the file under the 100 MB limit; every cell's predictions remain in
    results/oof_predictions_<cell>.npz.
    """
    table = pd.read_csv(results_dir / "type_table.csv", dtype={"type": str, "band": str},
                        keep_default_na=False)
    z = np.load(results_dir / f"oof_predictions_{HEADLINE_CELL}.npz")
    assert len(z["y"]) == len(table), "type table and predictions disagree in length"
    assert np.allclose(z["y"], table["ln_count"].to_numpy(dtype=np.float32), atol=1e-5)
    summary = json.loads((results_dir / "method_out.json").read_text(encoding="utf-8"))
    preds = {arm: z[arm] for arm in HEADLINE_ARMS}
    examples = []
    for i, row in enumerate(table.itertuples(index=False)):
        ex = {
            "input": str(row.type),
            "output": f"ln_count={row.ln_count:.6f}; count={int(row.count)}; rank={int(row.rank)}",
            "metadata_fold": int(row.fold),
            "metadata_band": str(row.band),
        }
        for arm in HEADLINE_ARMS:
            ex[f"predict_{arm}"] = f"{float(preds[arm][i]):.5f}"
        examples.append(ex)
    doc = {
        "metadata": {
            "method_name": "Kneser-Ney character model plus tokenizer boundary features (BPE vs unigram)",
            "headline_cell": HEADLINE_CELL,
            "headline_arms": {"A1u": "length, KN score, unigram piece count",
                              "A2": "A1u plus unigram boundary vector",
                              "A1b": "length, KN score, BPE piece count",
                              "A3": "A1b plus BPE boundary vector",
                              "P": "A2 refit on permuted training targets (placebo)"},
            "analysis_summary": summary,
        },
        "datasets": [{"dataset": "WikiText-103 raw train split, lowercase letter-run word types",
                      "examples": examples}],
    }
    full_path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    logger.info(f"wrote {full_path} with {len(examples):,} examples")
    if mini_path is not None:
        mini = dict(doc)
        mini["datasets"] = [{"dataset": doc["datasets"][0]["dataset"], "examples": examples[:3]}]
        mini_path.write_text(json.dumps(mini, ensure_ascii=False, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(WS / "results"))
    ap.add_argument("--sizes", default="10,50")
    ap.add_argument("--vocabs", default="8000,16000")
    ap.add_argument("--learners", default="ridge,hgb")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--type-subset", type=int, default=0)
    ap.add_argument("--tok-cap", type=int, default=2_000_000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--export-only", action="store_true",
                    help="rebuild full/mini JSON from saved results without re-running the pipeline")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.export_only:
        logger.remove()
        logger.add(sys.stdout, level="INFO")
        export_datasets(out_dir, WS / "full_method_out.json", WS / "scratch" / "mini_export.json")
        return
    tmp = SCRATCH / ("run_" + out_dir.name)
    tmp.mkdir(parents=True, exist_ok=True)
    (WS / "logs").mkdir(exist_ok=True)
    logger.remove()
    logger.add(sys.stdout, level="INFO")
    logger.add(WS / "logs" / f"run_{out_dir.name}.log", rotation="50 MB", level="DEBUG")

    sizes = [int(s) for s in args.sizes.split(",")]
    vocabs = [int(v) for v in args.vocabs.split(",")]
    learners = args.learners.split(",")
    deviations = [
        "HistGradientBoostingRegressor uses one fixed setting (learning_rate 0.1, max_iter 200, max_leaf_nodes 31) and no inner grid search (fallback cut 1 of the plan, for CPU budget).",
        "Random-cut and placebo arms: predictions are averaged across seeds; Spearman is computed on the averaged predictions.",
        "Type-level training: each training-fold word type is counted once in the character model.",
        "Tokenizer text and training are lowercased, so the tokenizers see the same case-folded letter runs as the word types.",
        "Per-algorithm piece-count baseline: A1 and A6 use each tokenizer's own piece count; boundary gains are measured against it.",
        "SentencePiece trainer exposes no random_seed option in this build; the sampling seed is set via seed_sentencepiece_size and shuffle_input_sentence, with SentencePiece's internal seed.",
    ]
    logger.info(f"sizes={sizes} vocabs={vocabs} learners={learners} boot={args.boot} subset={args.type_subset}")

    words, counts, ranks, common, total_tokens = count_types(MIN_COUNT, args.type_subset, args.seed)
    words_arr = np.array(words, dtype=object)
    N = len(words)
    y = np.log(counts.astype(np.float64))
    fold = assign_folds(common, args.seed)
    pd.DataFrame({"type": words, "count": counts, "ln_count": y, "rank": ranks,
                  "band": np.where(common, "common", "rare"), "fold": fold}).to_csv(
        out_dir / "type_table.csv", index=False)
    logger.info(f"types N={N:,} common={common.sum()} rare={(~common).sum()} folds={np.bincount(fold).tolist()}")

    checks = {"folds_disjoint_and_cover": bool(set(np.unique(fold).tolist()) <= {0, 1}
                                               and (fold.size == N)),
              "fold_sizes": {"0": int((fold == 0).sum()), "1": int((fold == 1).sum())},
              "fold_common_sizes": {"0": int(((fold == 0) & common).sum()), "1": int(((fold == 1) & common).sum())},
              "text_test_type_occurrences": {}, "random_cut_boundary_count_ok": {},
              "boundary_vector_matches_piece_count": {}, "kn_oof_halves_disjoint": True}
    text_stats = {"folds": {}, "realised_vocab": {}}
    preds_store = {}  # (size, vocab, learner) -> {arm: np.ndarray(N)}
    rng_cells = {}

    for k in (0, 1):
        t_fold = time.time()
        paths, stats, test_set = build_texts(words_arr, fold, k, sizes, total_tokens, tmp)
        text_stats["folds"][str(k)] = stats
        for s in sizes:
            hits = check_text_has_no_test_types(paths[s], test_set)
            checks["text_test_type_occurrences"][f"fold{k}_{s}mb"] = hits
            if hits:
                logger.error(f"LEAK: {hits} test-type occurrences in fold {k} {s} MB text")
        logger.info(f"fold {k}: text checks done")

        kn, train_idx, test_idx, halves = kn_scores(words_arr, fold, k, rng_seed=args.seed + 100 + k)
        logger.info(f"fold {k}: KN scores done")
        for s in sizes:
            for v in vocabs:
                arms_by_alg = {}
                for alg in ALGS:
                    prefix = tmp / f"sp_f{k}_{s}mb_{v}_{alg}"
                    sp, realised, hard = train_tokenizer(paths[s], prefix, v, alg, args.tok_cap, text_stats.setdefault("events", []))
                    text_stats["realised_vocab"][f"fold{k}_{s}mb_{v}_{alg}"] = realised
                    n_alg, B_alg, gl = segment_all(sp, words)
                    del sp
                    checks["boundary_vector_matches_piece_count"][f"fold{k}_{s}mb_{v}_{alg}"] = bool(
                        np.all(B_alg.sum(axis=1) == n_alg - 1))
                    rc = {sd: random_cut_matrix(np.array([len(w) for w in words]), n_alg, sd) for sd in RC_SEEDS}
                    checks["random_cut_boundary_count_ok"][f"fold{k}_{s}mb_{v}_{alg}"] = all(
                        bool(np.all(rc[sd].sum(axis=1) == n_alg - 1)) for sd in RC_SEEDS)
                    arms_by_alg[alg] = dict(n=n_alg, B=B_alg, RC=rc)
                    del gl
                    gc.collect()
                    for p in prefix.parent.glob(prefix.name + ".*"):
                        if p.suffix in (".vocab",):
                            p.unlink()

                L = np.array([len(w) for w in words], dtype=np.float64)
                u, b = arms_by_alg["unigram"], arms_by_alg["bpe"]
                base_u = np.column_stack([L, kn, u["n"]])
                base_b = np.column_stack([L, kn, b["n"]])
                base0 = np.column_stack([L, kn])
                for learner in learners:
                    cell = (s, v, learner)
                    store = preds_store.setdefault(cell, {})
                    def put(arm, pred):
                        store.setdefault(arm, np.full(N, np.nan))[test_idx] = pred
                    tr, te = train_idx, test_idx
                    put("A0", fit_predict(learner, base0[tr], y[tr], base0[te], args.seed))
                    put("A1u", fit_predict(learner, base_u[tr], y[tr], base_u[te], args.seed))
                    put("A1b", fit_predict(learner, base_b[tr], y[tr], base_b[te], args.seed))
                    X2 = np.hstack([base_u, u["B"]])
                    X3 = np.hstack([base_b, b["B"]])
                    put("A2", fit_predict(learner, X2[tr], y[tr], X2[te], args.seed))
                    put("A3", fit_predict(learner, X3[tr], y[tr], X3[te], args.seed))
                    put("A4", np.mean([fit_predict(learner, np.hstack([base_u, u["RC"][sd]])[tr], y[tr],
                                                  np.hstack([base_u, u["RC"][sd]])[te], sd)
                                       for sd in RC_SEEDS], axis=0))
                    put("A5", np.mean([fit_predict(learner, np.hstack([base_b, b["RC"][sd]])[tr], y[tr],
                                                  np.hstack([base_b, b["RC"][sd]])[te], sd)
                                       for sd in RC_SEEDS], axis=0))
                    put("A6u", fit_predict(learner, np.column_stack([L, u["n"]])[tr], y[tr],
                                           np.column_stack([L, u["n"]])[te], args.seed))
                    put("A6b", fit_predict(learner, np.column_stack([L, b["n"]])[tr], y[tr],
                                           np.column_stack([L, b["n"]])[te], args.seed))
                    perm_preds = []
                    for ps in PLACEBO_SEEDS:
                        yp = np.random.default_rng(1000 + ps).permutation(y[tr])
                        perm_preds.append(fit_predict(learner, X2[tr], yp, X2[te], ps))
                    put("P", np.mean(perm_preds, axis=0))
                    logger.info(f"fold {k} {s}MB v{v} {learner}: arms fitted")
                del arms_by_alg, u, b, base_u, base_b, base0
                gc.collect()
        logger.info(f"fold {k} done in {time.time()-t_fold:.0f}s")

    # Out-of-fold pooling: every type scored once.
    common_idx = np.where(common)[0]
    rare_idx = np.where(~common)[0]
    contrasts = make_contrasts()
    all_out = {}
    for cell, store in preds_store.items():
        s, v, learner = cell
        key = f"{s}MB_v{v}_{learner}"
        for arm, p in store.items():
            assert not np.isnan(p).any(), f"{key} {arm} has unscored types"
        idx_by_band = {"overall": np.arange(N), "common": common_idx, "rare": rare_idx}
        pe = point_estimates(y, store, idx_by_band, contrasts)
        arm_sp = pe.pop("_arm_spearman")
        logger.info(f"{key}: bootstrap {args.boot} resamples")
        bs = bootstrap_intervals(y, store, common_idx, rare_idx, contrasts, args.boot, seed=args.seed + 7)
        contrast_out = {}
        for band in ("overall", "common", "rare"):
            contrast_out[band] = {}
            for name in contrasts:
                samp = bs[band][name]
                lo, hi = np.percentile(samp, CONTRAST_CI)
                contrast_out[band][name] = {"point": float(pe[band][name]),
                                            "ci95_lo": float(lo), "ci95_hi": float(hi)}
        np.savez_compressed(out_dir / f"oof_predictions_{key}.npz", y=y.astype(np.float32),
                            fold=fold.astype(np.int8), common=common,
                            **{arm: p.astype(np.float32) for arm, p in store.items()})
        all_out[key] = {"size_mb": s, "vocab": v, "learner": learner,
                        "arm_spearman": {band: {a: float(x) for a, x in arm_sp[band].items()}
                                         for band in arm_sp},
                        "contrasts": contrast_out}
        logger.info(f"{key}: D overall = {contrast_out['overall']['D_gain_unigram_minus_bpe']}")

    # Decision rules (fixed before running).
    cells = list(all_out.values())
    d_over = [c["contrasts"]["overall"]["D_gain_unigram_minus_bpe"] for c in cells]
    signs = [np.sign(d["point"]) for d in d_over]
    excl = [(d["ci95_lo"] > 0) or (d["ci95_hi"] < 0) for d in d_over]
    finding_pos = all(d["ci95_lo"] > 0 for d in d_over)
    finding_neg = all(d["ci95_hi"] < 0 for d in d_over)
    finding = bool((finding_pos or finding_neg) and all(excl))
    margin = all(d["point"] >= 0.02 and d["ci95_lo"] > 0 for d in d_over)
    decision = {
        "contrast": "D_gain_unigram_minus_bpe on the overall (all-type) band, per (size, vocab, learner) cell",
        "verdict_1_direction": ("finding: same sign and 95% interval excludes zero in every cell "
                               f"({'unigram higher' if finding_pos else 'BPE higher' if finding_neg else 'n/a'})")
        if finding else "null: the same-sign, interval-excludes-zero rule is not met in all cells",
        "verdict_2_margin_0.02": ("met: D >= +0.02 with interval above zero in every cell" if margin
                                 else "not met"),
        "cells_signs": [int(x) for x in signs],
        "all_cells_interval_excludes_zero": bool(all(excl)),
        "rule_fixed_before_results": True,
    }

    out = {
        "title": "All word types: tokenizer boundaries and word frequency",
        "design": {
            "population": "lowercase [a-z]{2,} runs with count >= 3 in WikiText-103 raw train",
            "folds": 2, "sizes_mb": sizes, "vocabs": vocabs, "learners": learners,
            "random_cut_seeds": list(RC_SEEDS), "placebo_permutations": list(PLACEBO_SEEDS),
            "bootstrap_resamples": args.boot, "n_types": N, "n_common": int(common.sum()),
            "n_rare": int((~common).sum()), "total_corpus_tokens": int(total_tokens),
            "kn_order": KN_ORDER, "kn_discount": KN_DISCOUNT, "subset_types": args.type_subset,
        },
        "text_stats": text_stats,
        "checks_summary": checks,
        "cells": all_out,
        "decision": decision,
        "deviations": deviations,
        "seeds": {"split": args.seed, "random_cut": list(RC_SEEDS), "placebo": list(PLACEBO_SEEDS)},
        "realised_vocab": text_stats["realised_vocab"],
    }
    with open(out_dir / "method_out.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    with open(out_dir / "checks.json", "w", encoding="utf-8") as f:
        json.dump(checks, f, indent=1)
    with open(out_dir / "text_stats.json", "w", encoding="utf-8") as f:
        json.dump(text_stats, f, indent=1)
    logger.info(f"wrote {out_dir/'method_out.json'}; verdict 1: {decision['verdict_1_direction']}")


if __name__ == "__main__":
    main()
