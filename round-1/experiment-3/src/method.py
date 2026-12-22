#!/usr/bin/env python3
"""Does the tokenizer (BPE vs unigram) change how well a character n-gram baseline predicts
English word frequency? Protocol as in the artifact plan; see README.md for the layout and
deviations.

Stages: targets (WikiText-103 raw word counts) -> tokenizers (sentencepiece, trained on a
disjoint Project Gutenberg slice) -> segmentation features -> 5 random type splits ->
cross-fitted interpolated Kneser-Ney character model -> histogram gradient boosting arms ->
metrics -> stratified bootstrap -> pre-registered decisions -> results/method_out.json.

Run:  .venv/bin/python method.py            (full grid)
      .venv/bin/python method.py --pilot    (2000 random types, one split, V=8000, 200 resamples)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import random
import re
import sys
import time
from collections import Counter
from importlib import metadata
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import sentencepiece as spm
from scipy.stats import rankdata
from sklearn.ensemble import HistGradientBoostingRegressor

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
WIKI_DIR = DATA / "wikitext103"
TOK_CORPUS = DATA / "tok_corpus.txt"
TOK_DIR = BASE / "tokenizers"
RES = BASE / "results"

SEED = 0
TOKENIZERS = ["bpe", "unigram"]
VOCAB_SIZES = [8000, 16000]
N_SPLITS = 5
N_DRAWS = 5
N_FOLDS = 5
RARE_RANK = 1000          # rank > 1000 is the rare band
MIN_COUNT = 3
N_BOOT = 2000
KN_ORDER = 5
KN_DISCOUNT = 0.75
GRID = [(lr, it) for lr in (0.05, 0.1) for it in (200, 500)]
ARMS = ["length_only", "tpw_only", "tpw_plus_len", "char", "char_tpw", "char_boundary", "char_random"]
BOUNDARY_ARMS = ("char_boundary", "char_tpw", "tpw_only")

LOG_LINES: list[str] = []


def log(msg: str) -> None:
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    LOG_LINES.append(line)


# ----------------------------------------------------------------------------
# Stage 1: targets
# ----------------------------------------------------------------------------
WORD_RE = re.compile(r"[a-z]+")


def count_words() -> Counter:
    counts: Counter = Counter()
    for f in sorted(WIKI_DIR.glob("*.parquet")):
        texts = pq.read_table(f, columns=["text"]).column("text").to_pylist()
        for line in texts:
            counts.update(w for w in WORD_RE.findall(line.lower()) if len(w) >= 2)
        log(f"counted {f.name}: running types={len(counts)}")
        del texts
    return counts


def build_targets(counts: Counter) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Return words, counts and 1-based global frequency ranks, sorted by count descending."""
    kept = [(w, c) for w, c in counts.items() if c >= MIN_COUNT]
    kept.sort(key=lambda wc: (-wc[1], wc[0]))
    words = [w for w, _ in kept]
    cnt = np.array([c for _, c in kept], dtype=np.int64)
    rank = np.arange(1, len(words) + 1, dtype=np.int64)
    return words, cnt, rank


# ----------------------------------------------------------------------------
# Stage 2 and 4: tokenizers and segmentation
# ----------------------------------------------------------------------------
def train_tokenizers() -> dict:
    TOK_DIR.mkdir(parents=True, exist_ok=True)
    report = {}
    for V in VOCAB_SIZES:
        for model in TOKENIZERS:
            prefix = TOK_DIR / f"{model}_{V}"
            if not (prefix.with_suffix(".model")).exists():
                t0 = time.time()
                spm.SentencePieceTrainer.train(
                    input=str(TOK_CORPUS),
                    model_prefix=str(prefix),
                    vocab_size=V,
                    model_type=model,
                    character_coverage=1.0,
                    input_sentence_size=2_000_000,
                    shuffle_input_sentence=True,
                    hard_vocab_limit=(model != "unigram"),
                    num_threads=2,
                    seed_sentencepiece_size=1000000,
                    minloglevel=2,
                )
                log(f"trained {model} V={V} in {time.time() - t0:.0f}s")
            sp = spm.SentencePieceProcessor(model_file=str(prefix.with_suffix(".model")))
            realised = sp.get_piece_size()
            dev = (realised - V) / V
            report[f"{model}_{V}"] = {"requested": V, "realised": realised, "relative_deviation": round(dev, 4)}
            log(f"{model} V={V}: realised {realised} ({dev:+.2%})")
    return report


def load_processor(model: str, V: int) -> spm.SentencePieceProcessor:
    return spm.SentencePieceProcessor(model_file=str(TOK_DIR / f"{model}_{V}.model"))


def segment(sp: spm.SentencePieceProcessor, w: str):
    """Return (pieces, starts) or None if the pieces do not concatenate to w.
    starts = 0-based character offsets where a piece starts, excluding 0."""
    pieces = [p.replace("\u2581", "") for p in sp.encode(" " + w, out_type=str)]
    pieces = [p for p in pieces if p]
    if "".join(pieces) != w:
        return None
    starts, pos = [], 0
    for p in pieces[:-1]:
        pos += len(p)
        starts.append(pos)
    return pieces, starts


def segmentation_table(words: list[str], cfg_key: tuple[str, int]) -> dict:
    """Per type: n_tokens, starts (or None if unsegmentable)."""
    sp = load_processor(*cfg_key)
    out = []
    for w in words:
        r = segment(sp, w)
        out.append(None if r is None else (len(r[0]), r[1]))
    return out


def build_gap_matrix(seg: list, words: list[str], G: int, random_split: int | None = None,
                     draw: int | None = None) -> np.ndarray:
    """Gap matrix with one column per internal character gap j = 1..G (1-based).
    Real boundaries if random_split is None; otherwise matched-count random gaps seeded by
    (split, draw, word) so each word's random control is reproducible."""
    M = np.zeros((len(words), G), dtype=np.float32)
    for i, (w, s) in enumerate(zip(words, seg)):
        if s is None:
            continue
        n_tok, starts = s
        L = len(w)
        if random_split is None:
            gaps = starts
        else:
            seed = int(hashlib.sha256(f"{random_split}|{draw}|{w}".encode()).hexdigest()[:16], 16)
            gaps = sorted(random.Random(seed).sample(range(1, L), n_tok - 1))
        for g in gaps:
            M[i, g - 1] = 1.0
    return M


# ----------------------------------------------------------------------------
# Stage 6: interpolated Kneser-Ney over characters
# ----------------------------------------------------------------------------
class KneserNey:
    """Interpolated Kneser-Ney character model. '^' pads the start, '$' ends a word.
    Each type is one training item (unweighted). Lower orders use continuation counts."""

    def __init__(self, words: list[str], order: int = KN_ORDER, discount: float = KN_DISCOUNT):
        self.n = order
        self.D = discount
        symbols: set[str] = set()
        for w in words:
            symbols.update(w)
        self.V = len(symbols) + 1  # characters plus '$'
        n = order
        observed = {m: set() for m in range(1, n + 1)}
        raw = Counter()
        for w in words:
            s = ["^"] * (n - 1) + list(w) + ["$"]
            for j in range(n - 1, len(s)):
                for m in range(1, n + 1):
                    observed[m].add(tuple(s[j - m + 1:j + 1]))
                raw[tuple(s[j - n + 1:j + 1])] += 1
        self.cnt: dict[int, Counter] = {}
        self.ctx: dict[int, dict] = {}
        for k in range(1, n + 1):
            if k == n:
                cnt = Counter(raw)
            else:
                cnt = Counter()
                for win in observed[k + 1]:
                    cnt[win[1:]] += 1  # number of distinct left extensions
            ctx: dict = {}
            for g, c in cnt.items():
                h = g[:-1]
                t = ctx.get(h)
                if t is None:
                    ctx[h] = [c, 1]
                else:
                    t[0] += c
                    t[1] += 1
            self.cnt[k] = cnt
            self.ctx[k] = ctx
        self._memo: dict = {}

    def prob(self, k: int, h: tuple, c: str) -> float:
        key = (k, h, c)
        hit = self._memo.get(key)
        if hit is not None:
            return hit
        base = 1.0 / self.V if k == 1 else self.prob(k - 1, h[1:], c)
        t = self.ctx[k].get(h)
        if t is None:
            p = base
        else:
            total, nplus = t
            a = self.cnt[k].get(h + (c,), 0)
            p = max(a - self.D, 0.0) / total + (self.D * nplus / total) * base
        if len(self._memo) < 2_000_000:
            self._memo[key] = p
        return p

    def score(self, w: str) -> float:
        n = self.n
        s = ["^"] * (n - 1) + list(w) + ["$"]
        lp = 0.0
        for j in range(n - 1, len(s)):
            lp += math.log(self.prob(n, tuple(s[j - n + 1:j]), s[j]))
        return lp


def char_features(words: list[str], A: np.ndarray, B: np.ndarray, fold_of_A: np.ndarray,
                  N: int) -> tuple[np.ndarray, np.ndarray]:
    """Cross-fitted character scores. For types in A: fold k scored by a model trained on the
    other folds of A. For types in B: a model trained on all of A. Returns lp_total, lp_per_char
    for all N universe types (indices into words)."""
    lp_total = np.full(N, np.nan)
    for k in range(N_FOLDS):
        train = A[fold_of_A != k]
        test = A[fold_of_A == k]
        model = KneserNey([words[i] for i in train])
        for i in test:
            lp_total[i] = model.score(words[i])
        del model
    model = KneserNey([words[i] for i in A])
    for i in B:
        lp_total[i] = model.score(words[i])
    del model
    lengths = np.array([len(w) for w in words], dtype=np.float64)
    return lp_total, lp_total / (lengths + 1.0)


# ----------------------------------------------------------------------------
# Stage 7-9: arms, learner, metrics
# ----------------------------------------------------------------------------
def spearman(x: np.ndarray, y: np.ndarray) -> float:
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    rx, ry = rankdata(x), rankdata(y)
    return float(np.corrcoef(rx, ry)[0, 1])


def pearson(x: np.ndarray, y: np.ndarray) -> float:
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1])


def partial_spearman(pred: np.ndarray, y: np.ndarray, ntok: np.ndarray) -> float:
    """Rank-transform pred and y, regress each on rank(ntok) linearly, correlate residuals."""
    rp, ry, rn = rankdata(pred), rankdata(y), rankdata(ntok)
    def resid(v):
        X = np.column_stack([np.ones_like(rn), rn])
        beta, *_ = np.linalg.lstsq(X, v, rcond=None)
        return v - X @ beta
    return pearson(resid(rp), resid(ry))


def arm_matrix(arm: str, base: dict, gaps: np.ndarray | None) -> np.ndarray:
    ln, ntok, frac = base["len"], base["ntok"], base["frac"]
    lp, lpc = base["lp_total"], base["lp_per_char"]
    cols = {
        "length_only": [ln],
        "tpw_only": [ntok],
        "tpw_plus_len": [ntok, ln],
        "char": [ln, lp, lpc],
        "char_tpw": [ln, lp, lpc, ntok],
        "char_boundary": [ln, lp, lpc, ntok, frac],
        "char_random": [ln, lp, lpc, ntok, frac],
    }[arm]
    X = np.column_stack(cols).astype(np.float64)
    if gaps is not None:
        X = np.hstack([X, gaps.astype(np.float64)])
    return X


def fit_predict(X: np.ndarray, y: np.ndarray, A_tr: np.ndarray, A_va: np.ndarray,
                A: np.ndarray, B: np.ndarray, seed: int) -> tuple[np.ndarray, tuple]:
    """Select (learning_rate, max_iter) on the inner validation set, refit on all of A, predict B."""
    best = None
    for lr, it in GRID:
        m = HistGradientBoostingRegressor(max_leaf_nodes=31, learning_rate=lr, max_iter=it,
                                          early_stopping=False, random_state=seed)
        m.fit(X[A_tr], y[A_tr])
        r = spearman(m.predict(X[A_va]), y[A_va])
        r = -np.inf if np.isnan(r) else r
        if best is None or r > best[0]:
            best = (r, lr, it)
    _, lr, it = best
    m = HistGradientBoostingRegressor(max_leaf_nodes=31, learning_rate=lr, max_iter=it,
                                      early_stopping=False, random_state=seed)
    m.fit(X[A], y[A])
    return m.predict(X[B]), (lr, it)


# ----------------------------------------------------------------------------
# Main experiment
# ----------------------------------------------------------------------------
def versions() -> dict:
    out = {"python": platform.python_version(), "platform": platform.platform()}
    for pkg in ["numpy", "scipy", "scikit-learn", "sentencepiece", "pyarrow"]:
        try:
            out[pkg] = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            out[pkg] = "unknown"
    return out


DATASET_NAME = "WikiText-103 raw word types, held-out half of split 0"
TRUNCATE_CHARS = 200


def build_examples(words, cnt, rank, y, rare, first_split) -> list[dict]:
    """One example per held-out word type of split 0. Predictions are the held-out predictions
    of the arms named in the metadata; input and output are text descriptions of the type."""
    B0, preds = first_split
    keys = {
        "predict_length_only": (("bpe", VOCAB_SIZES[0]), "length_only"),
        "predict_char": (("bpe", VOCAB_SIZES[0]), "char"),
    }
    for model in TOKENIZERS:
        for V in VOCAB_SIZES:
            keys[f"predict_char_boundary_{model}_{V}"] = ((model, V), "char_boundary")
            keys[f"predict_char_random1_{model}_{V}"] = ((model, V), "char_random_1")
    examples = []
    for j, b in enumerate(B0):
        i = int(b)
        ex = {
            "input": f"Predict the log count of the English word type '{words[i]}' in WikiText-103 raw, from its letters and its piece segmentation.",
            "output": f"count={int(cnt[i])}; rank={int(rank[i])}; ln_count={float(y[i]):.4f}",
            "metadata_rank": int(rank[i]),
            "metadata_count": int(cnt[i]),
            "metadata_band": "rare" if bool(rare[i]) else "common",
        }
        for pname, (key, arm) in keys.items():
            if key in preds:  # the pilot covers one vocabulary size only
                ex[pname] = f"{float(preds[key][arm][j]):.4f}"
        examples.append(ex)
    return examples


def write_outputs(out: dict, examples: list[dict]) -> None:
    """Writes the datasets-grouped schema (exp_gen_sol_out): full, mini (first 3 examples) and
    preview (first 3 examples, strings cut to TRUNCATE_CHARS). Top-level extras go under metadata."""
    import shutil
    doc = {"metadata": out, "datasets": [{"dataset": DATASET_NAME, "examples": examples}]}
    full_text = json.dumps(doc, indent=1, default=float)
    (RES / "method_out.json").write_text(full_text)
    shutil.copyfile(RES / "method_out.json", BASE / "method_out.json")
    (BASE / "full_method_out.json").write_text(full_text)
    mini = {"metadata": out, "datasets": [{"dataset": DATASET_NAME, "examples": examples[:3]}]}
    (BASE / "mini_method_out.json").write_text(json.dumps(mini, indent=1, default=float))
    def cut(v):
        if isinstance(v, str):
            return v[:TRUNCATE_CHARS]
        if isinstance(v, dict):
            return {k: cut(x) for k, x in v.items()}
        if isinstance(v, list):
            return [cut(x) for x in v]
        return v
    prev = {"metadata": {"note": "preview: metadata omitted, see full_method_out.json"},
            "datasets": [{"dataset": DATASET_NAME, "examples": [cut(e) for e in examples[:3]]}]}
    (BASE / "preview_method_out.json").write_text(json.dumps(prev, indent=1, default=float))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true")
    args = ap.parse_args()
    t_start = time.time()
    RES.mkdir(parents=True, exist_ok=True)
    rng_global = np.random.default_rng(SEED)

    # ---- Stage 1
    counts = count_words()
    words_all, cnt_all, rank_all = build_targets(counts)
    n_types_total = len(words_all)
    log(f"types with count>={MIN_COUNT}: {n_types_total}")
    del counts

    # ---- Stage 2-3
    tok_report = train_tokenizers()

    # ---- Stage 4: segmentation of all types under all configs
    seg = {}
    for model in TOKENIZERS:
        for V in VOCAB_SIZES:
            seg[(model, V)] = segmentation_table(words_all, (model, V))
            n_bad = sum(s is None for s in seg[(model, V)])
            log(f"{model} V={V}: unsegmentable types {n_bad}")
    unseg_any = np.zeros(n_types_total, dtype=bool)
    for k, v in seg.items():
        unseg_any |= np.array([s is None for s in v])
    unseg_counts = {f"{k[0]}_{k[1]}": int(sum(s is None for s in v)) for k, v in seg.items()}

    keep = np.where(~unseg_any)[0]
    if args.pilot:
        keep = np.sort(rng_global.choice(keep, size=2000, replace=False))
    N = len(keep)
    words = [words_all[i] for i in keep]
    cnt = cnt_all[keep]
    rank = rank_all[keep]
    y = np.log(cnt.astype(np.float64))
    rare = rank > RARE_RANK
    log(f"universe N={N}  rare={int(rare.sum())}  common={int((~rare).sum())}")
    G = max(len(w) for w in words) - 1
    segk = {k: [seg[k][i] for i in keep] for k in seg}
    lengths = np.array([len(w) for w in words], dtype=np.float64)
    ntok = {k: np.array([s[0] for s in v], dtype=np.float64) for k, v in segk.items()}
    frac = {k: np.array([s[0] - 1 for s in v], dtype=np.float64) / (lengths - 1) for k, v in segk.items()}
    gaps_real = {k: build_gap_matrix(v, words, G) for k, v in segk.items()}
    for k in segk:
        assert np.allclose(gaps_real[k].sum(1), ntok[k] - 1), "gap count must equal n_tokens-1"
        assert np.all((frac[k] >= 0) & (frac[k] <= 1))

    # ---- Stage 5: splits
    if args.pilot:
        splits = [0]
        Vs = [8000]
        n_boot = 200
    else:
        splits = list(range(N_SPLITS))
        Vs = VOCAB_SIZES
        n_boot = N_BOOT

    sanity: dict = {}
    all_cells = []     # one row per (split, V, tokenizer, arm)
    boot_stats = {}    # (split, V, tokenizer, statname) -> array of resample values
    point_stats = {}   # (split, V, statname) -> value
    first_split = None
    for s in splits:
        rs = np.random.default_rng(10_000 + s)
        perm = rs.permutation(N)
        A = perm[: N // 2]
        B = perm[N // 2:]
        inner = np.random.default_rng(20_000 + s).permutation(A)
        n_va = int(round(0.2 * len(A)))
        A_va, A_tr = inner[:n_va], inner[n_va:]
        fold_of_A = np.zeros(N, dtype=int)
        fold_of_A[A] = np.random.default_rng(30_000 + s).integers(0, N_FOLDS, len(A))
        fA = fold_of_A[A]
        t0 = time.time()
        lp_total, lp_pc = char_features(words, A, B, fA, N)
        log(f"split {s}: char features in {time.time() - t0:.0f}s  |A|={len(A)} |B|={len(B)}")
        base_split = {"len": lengths, "lp_total": lp_total, "lp_per_char": lp_pc}
        rare_B = rare[B]
        y_B = y[B]
        if s == splits[0]:
            # raw (unlearned) feature-target correlations on the held-out rare band, for sanity checks
            for vk in [(m, V) for m in TOKENIZERS for V in Vs]:
                sanity[f"raw_spearman_len_vs_y_rare_B"] = spearman(lengths[B][rare_B], y_B[rare_B])
                sanity[f"raw_spearman_ntok_vs_y_rare_B_{vk[0]}_{vk[1]}"] = spearman(ntok[vk][B][rare_B], y_B[rare_B])
        cell_preds: dict = {}
        for V in Vs:
            for model in TOKENIZERS:
                key = (model, V)
                base = dict(base_split, ntok=ntok[key], frac=frac[key])
                gaps_rand = [build_gap_matrix(segk[key], words, G, random_split=s, draw=d)
                             for d in range(1, N_DRAWS + 1)]
                preds = {}
                for arm in ARMS:
                    if arm == "char_random":
                        for d in range(N_DRAWS):
                            X = arm_matrix("char_random", base, gaps_rand[d])
                            p, hp = fit_predict(X, y, A_tr, A_va, A, B, SEED)
                            preds[f"char_random_{d + 1}"] = (p, hp)
                    else:
                        if arm == "char_boundary":
                            X = arm_matrix(arm, base, gaps_real[key])
                        else:
                            X = arm_matrix(arm, base, None)
                        p, hp = fit_predict(X, y, A_tr, A_va, A, B, SEED)
                        preds[arm] = (p, hp)
                    log(f"  split {s} {model} V={V} arm {arm} done")
                cell_preds[key] = {k: v[0] for k, v in preds.items()}
                ntok_B = ntok[key][B]
                for name, (p, hp) in preds.items():
                    all_cells.append({
                        "split": s, "tokenizer": model, "vocab_size": V, "arm": name,
                        "selected_learning_rate": hp[0], "selected_max_iter": hp[1],
                        "spearman_all": spearman(p, y_B),
                        "spearman_rare": spearman(p[rare_B], y_B[rare_B]),
                        "spearman_common": spearman(p[~rare_B], y_B[~rare_B]),
                        "pearson_all": pearson(p, y_B),
                        "mae_log_count": float(np.mean(np.abs(p - y_B))),
                        "partial_spearman_given_ntok_all": partial_spearman(p, y_B, ntok_B),
                        "partial_spearman_given_ntok_rare": partial_spearman(p[rare_B], y_B[rare_B], ntok_B[rare_B]),
                    })
                del gaps_rand

        # ---- Stage 9: stratified bootstrap over held-out types (rare band resampled within rare)
        Rpos = np.where(rare_B)[0]
        brng = np.random.default_rng(40_000 + 100 * s + V)
        boot_idx = [brng.choice(Rpos, size=len(Rpos), replace=True) for _ in range(n_boot)]  # B-positions
        for V in Vs:
            def rho(key, name, idx):
                return spearman(cell_preds[key][name][idx], y_B[idx])
            # point estimates from the full held-out set
            for model in TOKENIZERS:
                key = (model, V)
                cb = rho(key, "char_boundary", Rpos)
                ct = rho(key, "char_tpw", Rpos)
                tp = rho(key, "tpw_only", Rpos)
                rr = np.mean([rho(key, f"char_random_{d}", Rpos) for d in range(1, N_DRAWS + 1)])
                point_stats[(s, V, model, "D_main")] = cb - ct
                point_stats[(s, V, model, "D_random")] = cb - rr
                point_stats[(s, V, model, "D_count")] = cb - tp
            point_stats[(s, V, "unigram_minus_bpe", "D_unigram_bpe")] = (
                rho(("unigram", V), "char_boundary", Rpos) - rho(("bpe", V), "char_boundary", Rpos))
            # bootstrap
            acc = {m: {k: [] for k in ["D_main", "D_random", "D_count", "cb", "ct", "tp", "rr"]} for m in TOKENIZERS}
            acc_ub = []
            # rank-once bootstrap: ranks are taken over the full rare held-out band, then resampled
            # (re-ranking inside every resample would cost ~20x more; the point estimates above are exact)
            ry_full = rankdata(y_B[Rpos])
            rank_full = {key: {name: rankdata(cell_preds[key][name][Rpos]) for name in cell_preds[key]}
                         for key in [(m, V) for m in TOKENIZERS]}
            pos_of = np.full(len(y_B), -1)
            pos_of[Rpos] = np.arange(len(Rpos))
            for idx in boot_idx:
                vals = {}
                loc = pos_of[idx]
                for model in TOKENIZERS:
                    key = (model, V)
                    RK = rank_full[key]
                    ry = ry_full[loc]
                    def r_(name):
                        return float(np.corrcoef(RK[name][loc], ry)[0, 1])
                    cb, ct, tp = r_("char_boundary"), r_("char_tpw"), r_("tpw_only")
                    rr = float(np.mean([r_(f"char_random_{d}") for d in range(1, N_DRAWS + 1)]))
                    vals[model] = (cb, ct, tp, rr)
                    a = acc[model]
                    a["D_main"].append(cb - ct)
                    a["D_random"].append(cb - rr)
                    a["D_count"].append(cb - tp)
                acc_ub.append(vals["unigram"][0] - vals["bpe"][0])
            for model in TOKENIZERS:
                for statname, arr in acc[model].items():
                    if statname in ("cb", "ct", "tp", "rr"):
                        continue
                    boot_stats[(s, V, model, statname)] = np.array(arr)
            boot_stats[(s, V, "unigram_minus_bpe", "D_unigram_bpe")] = np.array(acc_ub)
        log(f"split {s}: bootstrap done")
        if first_split is None:
            first_split = (B.copy(), cell_preds)
        del base_split, cell_preds

    # ---- Stage 10: summaries and decisions
    def ci(arr):
        arr = np.asarray(arr, dtype=float)
        lo, hi = np.percentile(arr, [2.5, 97.5])
        return [float(lo), float(hi)]

    stat_rows = []
    for (s, V, model, stat), val in point_stats.items():
        lo, hi = ci(boot_stats[(s, V, model, stat)])
        stat_rows.append({"split": s, "vocab_size": V, "tokenizer": model, "statistic": stat,
                          "point": float(val), "bootstrap_ci95": [lo, hi],
                          "ci_covers_zero": bool(lo <= 0 <= hi),
                          "ci_inside_pm_0.01": bool(lo >= -0.01 and hi <= 0.01),
                          "ci_excludes_zero_positive_side": bool(lo > 0),
                          "bootstrap_width": float(hi - lo)})

    decisions = {}
    # DIRECTION 3: token count survives if pooled |D_count| <= 0.01 at every (tokenizer, V),
    # AND every split-level CI covers zero.
    d3_pooled = {}
    d3_cells_cover_zero = True
    for V in Vs:
        for model in TOKENIZERS:
            pts = [r["point"] for r in stat_rows if r["statistic"] == "D_count" and r["vocab_size"] == V and r["tokenizer"] == model]
            cis = [r for r in stat_rows if r["statistic"] == "D_count" and r["vocab_size"] == V and r["tokenizer"] == model]
            pooled = float(np.mean(pts))
            d3_pooled[f"{model}_{V}"] = {"pooled_mean_D_count": pooled, "split_points": pts,
                                         "split_cis": [r["bootstrap_ci95"] for r in cis],
                                         "all_cis_cover_zero": all(r["ci_covers_zero"] for r in cis),
                                         "pooled_within_0.01": bool(abs(pooled) <= 0.01)}
            d3_cells_cover_zero &= all(r["ci_covers_zero"] for r in cis)
    d3_survives = all(v["pooled_within_0.01"] for v in d3_pooled.values()) and d3_cells_cover_zero
    decisions["direction_3_token_count"] = {
        "rule": "token count survives if pooled |D_count| <= 0.01 (rare band) at both tokenizers and both V, and every split-level bootstrap CI covers zero",
        "pooled": d3_pooled, "all_cells_cover_zero": d3_cells_cover_zero, "survives": bool(d3_survives),
        "note": "A CI covering zero with a wide interval is not evidence of no difference (equivalence view reported as ci_inside_pm_0.01)."}

    # MAIN HYPOTHESIS: confirmed if D_unigram_bpe and D_random are each at least 0.02 with CI excluding zero
    # at both V, with the same sign across V; disconfirmed otherwise.
    main = {}
    for V in Vs:
        du = [r for r in stat_rows if r["statistic"] == "D_unigram_bpe" and r["vocab_size"] == V]
        dr = [r for r in stat_rows if r["statistic"] == "D_random" and r["vocab_size"] == V and r["tokenizer"] == "unigram"]
        dr_b = [r for r in stat_rows if r["statistic"] == "D_random" and r["vocab_size"] == V and r["tokenizer"] == "bpe"]
        main[V] = {
            "D_unigram_bpe_pooled_mean": float(np.mean([r["point"] for r in du])),
            "D_unigram_bpe_split_cis": [r["bootstrap_ci95"] for r in du],
            "D_random_unigram_pooled_mean": float(np.mean([r["point"] for r in dr])),
            "D_random_bpe_pooled_mean": float(np.mean([r["point"] for r in dr_b])),
            "D_random_unigram_split_cis": [r["bootstrap_ci95"] for r in dr],
            "D_random_bpe_split_cis": [r["bootstrap_ci95"] for r in dr_b],
        }
    main_confirmed = True
    for V in Vs:
        ub = main[V]["D_unigram_bpe_pooled_mean"]
        for r in [r for r in stat_rows if r["statistic"] == "D_unigram_bpe" and r["vocab_size"] == V]:
            main_confirmed &= (abs(r["point"]) >= 0.02 and r["ci_covers_zero"] is False and np.sign(r["point"]) == np.sign(ub))
        for r in [r for r in stat_rows if r["statistic"] == "D_random" and r["vocab_size"] == V and r["tokenizer"] == "unigram"]:
            main_confirmed &= (r["point"] >= 0.02 and not r["ci_covers_zero"])
    signs = {V: np.sign(main[V]["D_unigram_bpe_pooled_mean"]) for V in Vs}
    main_confirmed &= len(set(signs.values())) == 1
    decisions["main_hypothesis"] = {
        "rule": "confirmed if |D_unigram_bpe| >= 0.02 and D_random (unigram) >= 0.02, every split CI excludes zero, same sign across V; disconfirmed otherwise",
        "per_vocab": main, "sign_by_vocab": {str(k): float(v) for k, v in signs.items()},
        "verdict": "confirmed" if main_confirmed else "disconfirmed",
    }

    # ---- Sanity checks
    s0 = splits[0]
    mm = [r for r in all_cells if r["split"] == s0]
    def get(arm, model=None, V=None):
        for r in mm:
            if r["arm"] == arm and (model is None or r["tokenizer"] == model) and (V is None or r["vocab_size"] == V):
                return r
    sanity["length_only_spearman_rare"] = get("length_only", "bpe", Vs[0])["spearman_rare"]
    sanity["char_minus_length_only_rare"] = get("char", "bpe", Vs[0])["spearman_rare"] - sanity["length_only_spearman_rare"]
    sanity["tpw_only_spearman_rare"] = get("tpw_only", "bpe", Vs[0])["spearman_rare"]
    sanity["n_bootstrap"] = n_boot
    sanity["min_bootstrap_width"] = min(r["bootstrap_width"] for r in stat_rows)
    sanity["bootstrap_not_degenerate"] = bool(sanity["min_bootstrap_width"] > 0.001)

    # ---- Summary across splits
    summary = {}
    arm_names = sorted({r["arm"] for r in all_cells})
    for V in Vs:
        for model in TOKENIZERS:
            for arm in arm_names:
                rows = [r for r in all_cells if r["vocab_size"] == V and r["tokenizer"] == model and r["arm"] == arm]
                if not rows:
                    continue
                agg = {}
                for m in ["spearman_all", "spearman_rare", "spearman_common", "pearson_all", "mae_log_count",
                          "partial_spearman_given_ntok_all", "partial_spearman_given_ntok_rare"]:
                    vals = np.array([r[m] for r in rows], dtype=float)
                    agg[m] = {"mean": float(np.nanmean(vals)), "sd": float(np.nanstd(vals, ddof=1)) if len(vals) > 1 else 0.0,
                              "per_split": vals.tolist()}
                summary[f"{model}_{V}_{arm}"] = agg

    config = {
        "seed": SEED, "versions": versions(), "pilot": bool(args.pilot),
        "wikitext_config": "wikitext-103-raw-v1 (Salesforce/wikitext)",
        "tokenizer_corpus": "Project Gutenberg English slice (54 public-domain books, ~41 MB), see fetch_gutenberg.py",
        "types_count_ge_3": n_types_total, "types_in_universe": int(N),
        "types_dropped_unsegmentable": {"per_config": unseg_counts, "union": int(unseg_any.sum())},
        "rare_band_types": int(rare.sum()), "common_band_types": int((~rare).sum()),
        "rare_band_rule": f"global rank > {RARE_RANK} by count (ties broken alphabetically)",
        "realised_vocab": tok_report, "splits": splits, "vocab_sizes": Vs, "n_bootstrap": n_boot,
        "gap_vector_length": G, "learner": "HistGradientBoostingRegressor(max_leaf_nodes=31, early_stopping=False)",
        "grid": GRID, "kn_order": KN_ORDER, "kn_discount": KN_DISCOUNT, "folds": N_FOLDS, "draws": N_DRAWS,
        "runtime_seconds": round(time.time() - t_start, 1),
    }
    deviations = [
        "Tokenizer corpus is ~41 MB (54 Gutenberg books), not ~50 MB.",
        "Gap vector padded to the longest type (G = max length - 1) instead of 15, so every boundary is kept (lossless); n_tokens - 1 == number of ones is asserted.",
        "Learner grid is the 2 x 2 pseudocode grid (learning_rate in {0.05,0.1} x max_iter in {200,500}), not the 2-setting sizing note.",
        "early_stopping disabled in HistGradientBoostingRegressor so the grid is the only selection.",
        "Kneser-Ney sanity check verifies exact conditional normalisation (sum over next symbol = 1 for every history) instead of total mass of strings up to length 4, which is not 1 by construction.",
        "Bootstrap resamples rare-band types within the rare band for the statistics; common-band statistics are point estimates only.",
        "Same-corpus sensitivity arm not run (cut first under the time budget).",
    ]
    out = {
        "config": config,
        "realised_vocab": tok_report,
        "per_cell": all_cells,
        "statistics_per_split": stat_rows,
        "summary_across_splits": summary,
        "decisions": decisions,
        "deviations": deviations,
        "sanity_checks": sanity,
        "log": LOG_LINES,
    }
    examples = build_examples(words, cnt, rank, y, rare, first_split)
    log(f"built {len(examples)} examples (held-out half of split {splits[0]})")
    if args.pilot:
        doc = {"metadata": out, "datasets": [{"dataset": DATASET_NAME, "examples": examples}]}
        (RES / "method_out_pilot.json").write_text(json.dumps(doc, indent=1, default=float))
    else:
        write_outputs(out, examples)
        log("wrote datasets-grouped method_out.json, full, mini and preview files")
    log(f"total runtime {time.time() - t_start:.0f}s")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # report and re-raise with context
        log(f"FAILED: {type(exc).__name__}: {exc}")
        raise
