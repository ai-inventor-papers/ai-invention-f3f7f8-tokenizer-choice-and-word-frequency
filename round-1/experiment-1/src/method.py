#!/usr/bin/env python3
"""Does tokenizer choice (BPE vs unigram) change word-frequency prediction?

Pipeline (see README.md):
  corpus counts -> rank-band split -> tokenizer corpus with test-half types removed
  -> sentencepiece BPE and unigram at 8k/16k -> matched random segmentations
  -> character 5-gram interpolated Kneser-Ney feature (cross-fitted on TRAIN)
  -> ridge regression on log count -> Spearman on TEST + paired stratified bootstrap
  -> pre-registered decision rule -> method_out.json

Usage:
  uv run method.py                 # full run
  uv run method.py --smoke         # 2000 types, 8k only, 5 MB tokenizer corpus
"""
from __future__ import annotations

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
from loguru import logger
from scipy.stats import rankdata
from sklearn.linear_model import RidgeCV

WS = Path(__file__).resolve().parent
SEED = 0
MIN_COUNT = 3
BAND_CUT = 1000
VOCABS = (8000, 16000)
MODELS = ("bpe", "unigram")
RAND_SEEDS = (0, 1, 2, 3, 4)
TOK_CORPUS_BYTES = 50 * 1024 * 1024
TOK_CORPUS_BYTES_SMOKE = 5 * 1024 * 1024
TOK_LINE_TOKENS = 200
KN_D = 0.75
SENS_D = (0.5, 0.9)
KN_ORDER = 5
SYMS = "abcdefghijklmnopqrstuvwxyz>"  # predicted symbols; '<' is padding only
N_CHARS = len(SYMS)
NB = 21  # boundary features: 15 from the left + 6 from the right
N_BOOT = 2000
PRIMARY_MARGIN = 0.02
WORD_RE = re.compile(r"[a-z]+")
SP_MARK = "\u2581"
GROUPS = ["C0", "C1", "C2", "C3", "C4", "C5", "C5B", "N0"]
GROUP_LABEL = {
    "C0": "boundary-free character model (char + length)",
    "C1": "BPE boundaries",
    "C2": "unigram boundaries",
    "C3": "random matched to unigram (mean over 5 seeds)",
    "C4": "random matched to BPE (mean over 5 seeds)",
    "C5": "tokens-per-word (unigram count) + length, no char model",
    "C5B": "tokens-per-word (BPE count) + length, no char model",
    "N0": "pure-noise boundary features + char + length (sanity)",
}
CONTRASTS = [
    ("primary_C2_minus_C1", "C2", "C1"),
    ("C2_minus_C3_random_matched_unigram", "C2", "C3"),
    ("C1_minus_C4_random_matched_bpe", "C1", "C4"),
    ("C1_minus_C0_boundary_free", "C1", "C0"),
    ("C2_minus_C5_length_and_tokens", "C2", "C5"),
]


def setup_logging(log_path: Path) -> None:
    logger.remove()
    logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger.add(log_path, rotation="30 MB", level="DEBUG")


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- Stage 1: corpus
def load_or_build_types(scr: Path) -> list[tuple[str, int]]:
    """Word types = maximal [a-z]+ runs of the lowercased text; count over all splits."""
    types_path = WS / "results" / "types.tsv"
    if types_path.exists():
        rows = []
        for line in types_path.read_text(encoding="utf-8").splitlines()[1:]:
            w, c, _r = line.split("\t")
            rows.append((w, int(c)))
        logger.info(f"Loaded {len(rows)} types from {types_path}")
        return rows

    from datasets import load_dataset

    logger.info("Loading Salesforce/wikitext wikitext-103-raw-v1")
    ds = load_dataset("Salesforce/wikitext", "wikitext-103-raw-v1")
    raw_train = scr / "wikitext103_raw_train.txt"
    raw_train.parent.mkdir(parents=True, exist_ok=True)
    counts: Counter = Counter()
    for split in ("train", "validation", "test"):
        lines = ds[split]["text"]
        logger.info(f"Counting split={split} lines={len(lines)}")
        if split == "train" and not raw_train.exists():
            with raw_train.open("w", encoding="utf-8") as f:
                for line in lines:
                    f.write(line if line.endswith("\n") else line + "\n")
            logger.info(f"Saved raw train text to {raw_train} ({raw_train.stat().st_size / 1e6:.1f} MB)")
        for line in lines:
            counts.update(WORD_RE.findall(line.lower()))
        del lines
        gc.collect()
    del ds
    gc.collect()
    total = sum(counts.values())
    types = sorted(((w, c) for w, c in counts.items() if c >= MIN_COUNT), key=lambda x: (-x[1], x[0]))
    logger.info(f"Tokens={total} distinct={len(counts)} types(count>={MIN_COUNT})={len(types)}")
    types_path.parent.mkdir(parents=True, exist_ok=True)
    with types_path.open("w", encoding="utf-8") as f:
        f.write("type\tcount\trank\n")
        for r, (w, c) in enumerate(types, start=1):
            f.write(f"{w}\t{c}\t{r}\n")
    del counts
    gc.collect()
    return types


# ---------------------------------------------------------------- Stage 2: split
def make_split(types: list[tuple[str, int]], out_dir: Path) -> list[dict]:
    """Within each rank band, shuffle with RandomState(SEED); first half TRAIN, rest TEST."""
    rs = np.random.RandomState(SEED)
    n = len(types)
    bands = {"A": np.arange(0, min(BAND_CUT, n)), "B": np.arange(min(BAND_CUT, n), n)}
    rows: dict[int, dict] = {}
    for band in ("A", "B"):
        idx = bands[band]
        perm = rs.permutation(len(idx))
        half = len(idx) // 2
        train_pos = set(idx[perm[:half]].tolist())
        for i in idx.tolist():
            rows[i] = {
                "word": types[i][0],
                "count": types[i][1],
                "rank": i + 1,
                "band": band,
                "split": "train" if i in train_pos else "test",
            }
    ordered = [rows[i] for i in range(n)]
    tr = [r for r in ordered if r["split"] == "train"]
    te = [r for r in ordered if r["split"] == "test"]
    assert not ({r["word"] for r in tr} & {r["word"] for r in te}), "type in both halves"
    summary = {
        "seed": SEED,
        "band_cut_rank": BAND_CUT,
        "n_types": n,
        "counts": {
            b: {
                "train": sum(1 for r in ordered if r["band"] == b and r["split"] == "train"),
                "test": sum(1 for r in ordered if r["band"] == b and r["split"] == "test"),
            }
            for b in ("A", "B")
        },
        "method": "within each band, RandomState(seed).permutation; first half TRAIN, rest TEST",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "split.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with (out_dir / "split.tsv").open("w", encoding="utf-8") as f:
        f.write("word\tcount\trank\tband\tsplit\n")
        for r in ordered:
            f.write(f"{r['word']}\t{r['count']}\t{r['rank']}\t{r['band']}\t{r['split']}\n")
    logger.info(f"Split: {summary['counts']}")
    return ordered


# ---------------------------------------------------------------- Stage 3: tokenizer corpus
def build_tok_corpus(raw_train: Path, test_words: set[str], out: Path, cap: int) -> dict:
    """Remove every whitespace token containing a TEST type (any [a-z]+ run); keep first `cap` bytes."""
    written = 0
    n_tokens = 0
    n_removed = 0
    n_seen = 0
    with raw_train.open("r", encoding="utf-8") as fi, out.open("wb") as fo:
        done = False
        for line in fi:
            n_seen += 1
            keep = []
            for t in line.split():
                if any(run in test_words for run in WORD_RE.findall(t.lower())):
                    n_removed += 1
                    continue
                keep.append(t)
            for i in range(0, len(keep), TOK_LINE_TOKENS):
                chunk = (" ".join(keep[i:i + TOK_LINE_TOKENS]) + "\n").encode("utf-8")
                remaining = cap - written
                if len(chunk) >= remaining:
                    chunk = chunk[:remaining]
                    fo.write(chunk)
                    written += len(chunk)
                    n_tokens += len(chunk.decode("utf-8", errors="ignore").split())
                    done = True
                    break
                fo.write(chunk)
                written += len(chunk)
                n_tokens += min(TOK_LINE_TOKENS, len(keep) - i)
            if done:
                break
    stats = {
        "bytes": written,
        "approx_tokens": n_tokens,
        "tokens_removed_in_scanned_text": n_removed,
        "input_lines_scanned": n_seen,
        "cap_bytes": cap,
    }
    logger.info(f"Tokenizer corpus: {stats}")
    return stats


def check_no_test_type(corpus: Path, test_words: set[str]) -> int:
    """Unit check: no [a-z]+ run of the corpus equals a TEST type."""
    hits = 0
    with corpus.open("r", encoding="utf-8") as f:
        for line in f:
            for run in WORD_RE.findall(line.lower()):
                if run in test_words:
                    hits += 1
    return hits


# ---------------------------------------------------------------- Stage 4: tokenizers
def train_tokenizers(corpora: dict[str, Path], scr: Path, vocabs: tuple[int, ...]) -> dict:
    """One tokenizer per (model, vocab, corpus tag). Tag rmTEST: TEST types removed (segments TEST words)."""
    import sentencepiece as spm

    info = {}
    for V in vocabs:
        for M in MODELS:
            for tag, corpus in corpora.items():
                prefix = scr / f"sp_{M}_{V}_{tag}"
                model_file = prefix.with_suffix(".model")
                if not model_file.exists():
                    t0 = time.time()
                    logger.info(f"Training sentencepiece model={M} vocab={V} corpus={tag}")
                    spm.SentencePieceTrainer.train(
                        input=str(corpus),
                        model_prefix=str(prefix),
                        vocab_size=V,
                        model_type=M,
                        character_coverage=1.0,
                        normalization_rule_name="identity",
                        num_threads=2,
                        max_sentence_length=16384,
                        hard_vocab_limit="false",
                        minloglevel="2",
                    )
                    logger.info(f"Trained {M}_{V}_{tag} in {time.time() - t0:.0f}s")
                sp = spm.SentencePieceProcessor(model_file=str(model_file))
                info[f"{M}_{V}_{tag}"] = {"requested_vocab": V, "actual_vocab": sp.get_piece_size()}
                logger.info(f"{M}_{V}_{tag}: actual vocab size {sp.get_piece_size()}")
    return info


def segment_word(sp, word: str) -> tuple[list[str], list[int], int]:
    pieces = sp.encode(word, out_type=str)
    if any(p == "<unk>" for p in pieces):
        raise ValueError(f"unk piece for word {word!r}")
    cum = 0
    bounds: list[int] = []
    ntok = 0
    for p in pieces:
        s = p.replace(SP_MARK, "")
        if not s:
            continue
        ntok += 1
        cum += len(s)
        if cum < len(word):
            bounds.append(cum)
    rebuilt = "".join(p.replace(SP_MARK, "") for p in pieces)
    if rebuilt != word or cum != len(word):
        raise ValueError(f"segmentation does not reconstruct {word!r}: {pieces}")
    return pieces, bounds, ntok


def tag_for_split(split: str) -> str:
    """A word is segmented by the tokenizer whose corpus had its own split's types removed."""
    return "rmTEST" if split == "test" else "rmTRAIN"


def segment_all(scr: Path, res: Path, words: list[dict], vocabs: tuple[int, ...]) -> dict:
    import sentencepiece as spm

    seg = {}
    for V in vocabs:
        for M in MODELS:
            sps = {tag: spm.SentencePieceProcessor(model_file=str(scr / f"sp_{M}_{V}_{tag}.model"))
                   for tag in ("rmTEST", "rmTRAIN")}
            bounds_all, ntok_all, rows = [], [], []
            for r in words:
                tag = tag_for_split(r["split"])
                pieces, bounds, ntok = segment_word(sps[tag], r["word"])
                bounds_all.append(bounds)
                ntok_all.append(ntok)
                rows.append({
                    "word": r["word"], "split": r["split"], "count": r["count"],
                    "tokenizer_corpus": tag, "n_tokens": ntok,
                    "pieces": pieces, "boundaries": bounds,
                })
            write_jsonl(res / f"segmentations_{M}_{V}.jsonl", rows)
            seg[(M, V)] = {"bounds": bounds_all, "ntok": np.array(ntok_all)}
            logger.info(f"Segmented {len(rows)} words with {M}_{V}; mean tokens/word={np.mean(ntok_all):.3f}")
    # the unit check on the sentencepiece reconstruction is inside segment_word
    return seg


# ---------------------------------------------------------------- Stage 5: random controls
def random_bounds(lens: np.ndarray, ntok_ref: np.ndarray, seed: int) -> list[list[int]]:
    rs = np.random.RandomState(seed)
    out = []
    for L, k in zip(lens.tolist(), ntok_ref.tolist()):
        if k <= 1:
            out.append([])
            continue
        cuts = np.sort(rs.choice(np.arange(1, L), size=k - 1, replace=False))
        out.append(cuts.tolist())
    return out


# ---------------------------------------------------------------- Stage 6: char KN model
class CharKN:
    """Interpolated Kneser-Ney character n-gram, absolute discount D, weights = type counts."""

    def __init__(self, items: list[tuple[str, int]], D: float) -> None:
        self.D = D
        raw = [None] + [Counter() for _ in range(KN_ORDER)]
        for w, c in items:
            seq = ["<"] * (KN_ORDER - 1) + list(w) + [">"]
            for i in range(KN_ORDER - 1, len(seq)):
                for n in range(1, KN_ORDER + 1):
                    raw[n][tuple(seq[i - n + 1:i + 1])] += c
        self.cnt = [None] * (KN_ORDER + 1)
        self.cnt[KN_ORDER] = raw[KN_ORDER]
        for n in range(1, KN_ORDER):
            cont: Counter = Counter()
            for g in raw[n + 1]:  # continuation count: distinct left extensions
                cont[g[1:]] += 1
            self.cnt[n] = cont
        del raw
        self.tot = [None] * (KN_ORDER + 1)
        self.nf = [None] * (KN_ORDER + 1)
        for n in range(1, KN_ORDER + 1):
            t: Counter = Counter()
            f: Counter = Counter()
            for g, c in self.cnt[n].items():
                t[g[:-1]] += c
                f[g[:-1]] += 1
            self.tot[n] = t
            self.nf[n] = f

    def prob(self, ctx: tuple, w: str) -> float:
        p = 1.0 / N_CHARS
        for n in range(1, KN_ORDER + 1):
            h = ctx[len(ctx) - (n - 1):] if n > 1 else ()
            T = self.tot[n].get(h, 0)
            if T == 0:
                continue
            c = self.cnt[n].get(h + (w,), 0)
            p = max(c - self.D, 0.0) / T + self.D * self.nf[n][h] / T * p
        return p

    def logprob(self, w: str) -> float:
        seq = ["<"] * (KN_ORDER - 1) + list(w) + [">"]
        lp = 0.0
        for i in range(KN_ORDER - 1, len(seq)):
            ctx = tuple(seq[i - (KN_ORDER - 1):i])
            lp += math.log(self.prob(ctx, seq[i]))
        return lp


def char_unit_checks(items: list[tuple[str, int]], D: float) -> dict:
    """20 hand-checked words plus normalisation over the alphabet on held-out contexts."""
    model = CharKN(items, D)
    common = ["the", "and", "of", "to", "in", "is", "that", "with", "for", "was",
              "on", "as", "by", "at", "from", "which", "were", "this", "have", "he"]
    nonword = "qzxjkvwq"
    lp_common = {w: model.logprob(w) / len(w) for w in common}
    lp_non = model.logprob(nonword) / len(nonword)
    beats = sum(1 for w in common if lp_common[w] > lp_non)
    assert all(math.isfinite(v) for v in lp_common.values()), "non-finite log prob"
    sums = []
    for ctx in [("<", "<", "<", "<"), ("t", "h", "e", "<"), ("q", "z", "x", "j"), ("a", "n", "d", "s")]:
        sums.append(sum(model.prob(ctx, s) for s in SYMS))
    max_dev = max(abs(s - 1.0) for s in sums)
    assert max_dev < 1e-9, f"KN distribution does not sum to 1: {sums}"
    logger.info(f"char KN unit checks: {beats}/20 common words beat nonword per char; "
                f"max |sum-1| = {max_dev:.2e}")
    mean_common = float(np.mean(list(lp_common.values())))
    logger.info(f"char KN unit checks: mean per-char lp common={mean_common:.3f} nonword={lp_non:.3f}")
    if mean_common <= lp_non:
        raise RuntimeError("char KN sanity failed: common words do not score above the nonword on average")
    return {"common_words_beating_nonword": beats, "n_common": len(common),
            "max_abs_sum_minus_1": max_dev, "discount": D}


def char_feature(words: list[dict], D: float) -> np.ndarray:
    """Per-character log prob. TRAIN words are scored out-of-fold (5 folds), TEST by a model on all TRAIN."""
    n = len(words)
    is_train = np.array([r["split"] == "train" for r in words])
    counts = np.array([r["count"] for r in words], dtype=float)
    out = np.zeros(n)
    tr_idx = np.where(is_train)[0]
    rs = np.random.RandomState(SEED)
    folds = np.array_split(rs.permutation(tr_idx), 5)
    for k, fold in enumerate(folds):
        fold_mask = np.zeros(n, bool)
        fold_mask[fold] = True
        items = [(words[i]["word"], int(counts[i])) for i in np.where(is_train & ~fold_mask)[0]]
        model = CharKN(items, D)
        for i in fold:
            out[i] = model.logprob(words[i]["word"]) / len(words[i]["word"])
        logger.info(f"char KN fold {k}: trained on {len(items)} types, scored {len(fold)}")
        del model
        gc.collect()
    items = [(words[i]["word"], int(counts[i])) for i in tr_idx]
    model = CharKN(items, D)
    for i in np.where(~is_train)[0]:
        out[i] = model.logprob(words[i]["word"]) / len(words[i]["word"])
    del model
    gc.collect()
    return out


# ---------------------------------------------------------------- Stage 7-8: features and ridge
def bound_matrix(lens: np.ndarray, bounds_list: list[list[int]]) -> np.ndarray:
    M = np.zeros((len(lens), NB))
    for i, (L, bs) in enumerate(zip(lens.tolist(), bounds_list)):
        for b in bs:
            if 1 <= b <= 15:
                M[i, b - 1] = 1.0
            d = L - b
            if 1 <= d <= 6:
                M[i, 15 + d - 1] = 1.0
    return M


def standardise(X: np.ndarray, train: np.ndarray) -> np.ndarray:
    mu = X[train].mean(axis=0)
    sd = X[train].std(axis=0)
    sd[sd == 0] = 1.0
    return (X - mu) / sd


def fit_predict(X: np.ndarray, y: np.ndarray, train: np.ndarray) -> tuple[np.ndarray, float]:
    Xs = standardise(X, train)
    model = RidgeCV(alphas=np.logspace(-3, 3, 13), cv=5)
    model.fit(Xs[train], y[train])
    return model.predict(Xs), float(model.alpha_)


# ---------------------------------------------------------------- Stage 9: evaluation
def rho_rows(P: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Spearman rho between each row of P and y (average ties, as scipy)."""
    rp = rankdata(P, axis=1)
    ry = rankdata(y)
    rp = rp - rp.mean(axis=1, keepdims=True)
    ry = ry - ry.mean()
    num = rp @ ry
    den = np.sqrt((rp ** 2).sum(axis=1) * (ry ** 2).sum())
    with np.errstate(invalid="ignore", divide="ignore"):
        return num / den


def group_matrix(row_names: list[str]) -> tuple[np.ndarray, dict]:
    """Map row-level rho to group-level rho (C3 and C4 average over seeds)."""
    M = np.zeros((len(GROUPS), len(row_names)))
    rows_of = {}
    for gi, g in enumerate(GROUPS):
        rows = [ri for ri, rn in enumerate(row_names) if rn == g or rn.startswith(g + "_s")]
        rows_of[g] = rows
        M[gi, rows] = 1.0 / len(rows)
    return M, rows_of


def bootstrap(P: np.ndarray, y: np.ndarray, nA: int, M: np.ndarray, n_boot: int, seed: int):
    """Paired, band-stratified bootstrap: resample A and B test items with replacement."""
    rs = np.random.RandomState(seed)
    nB = len(y) - nA
    BB = np.zeros((n_boot, M.shape[0]))
    BO = np.zeros((n_boot, M.shape[0]))
    for b in range(n_boot):
        ia = rs.randint(0, nA, nA)
        ib = rs.randint(0, nB, nB) + nA
        BB[b] = M @ rho_rows(P[:, ib], y[ib])
        idx = np.concatenate([ia, ib])
        BO[b] = M @ rho_rows(P[:, idx], y[idx])
        if (b + 1) % 500 == 0:
            logger.info(f"bootstrap {b + 1}/{n_boot}")
    return BB, BO


def ci_and_frac(vals: np.ndarray) -> dict:
    return {
        "ci95": [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))],
        "frac_le_0": float(np.mean(vals <= 0)),
        "boot_mean": float(np.mean(vals)),
    }


def evaluate_size(V: int, seg: dict, base: dict, words: list[dict], y_all: np.ndarray,
                  char_all: np.ndarray, n_boot: int) -> dict:
    """Build all conditions at one vocabulary size, fit ridge, evaluate, bootstrap."""
    is_test = np.array([r["split"] == "test" for r in words])
    is_train = ~is_test
    isB = np.array([r["band"] == "B" for r in words])
    lens = base["lens"]
    ordA = np.where(is_test & ~isB)[0]
    ordB = np.where(is_test & isB)[0]
    order = np.concatenate([ordA, ordB])
    nA = len(ordA)
    y_ord = y_all[order]

    ntokU = seg[("unigram", V)]["ntok"].astype(float)
    ntokB = seg[("bpe", V)]["ntok"].astype(float)
    bU = bound_matrix(lens, seg[("unigram", V)]["bounds"])
    bB = bound_matrix(lens, seg[("bpe", V)]["bounds"])
    noise_rs = np.random.RandomState(123)
    noise = noise_rs.standard_normal((len(words), NB))

    def base_cols(extra_cols: list[np.ndarray]) -> np.ndarray:
        return np.column_stack([char_all, lens.astype(float)] + extra_cols)

    specs: dict[str, np.ndarray] = {}
    specs["C0"] = base_cols([])
    specs["C1"] = base_cols([ntokB, bB])
    specs["C2"] = base_cols([ntokU, bU])
    for s in RAND_SEEDS:
        bRU = bound_matrix(lens, random_bounds(lens, seg[("unigram", V)]["ntok"], s))
        bRB = bound_matrix(lens, random_bounds(lens, seg[("bpe", V)]["ntok"], s))
        specs[f"C3_s{s}"] = base_cols([ntokU, bRU])
        specs[f"C4_s{s}"] = base_cols([ntokB, bRB])
    specs["C5"] = np.column_stack([lens.astype(float), ntokU])
    specs["C5B"] = np.column_stack([lens.astype(float), ntokB])
    specs["N0"] = noise  # sanity: pure noise, no char or length features

    row_names = list(specs.keys())
    preds = np.zeros((len(row_names), len(words)))
    alphas = {}
    for ri, name in enumerate(row_names):
        pr, alpha = fit_predict(specs[name], y_all, is_train)
        preds[ri] = pr
        alphas[name] = alpha
    P = preds[:, order]  # test items, band A first then band B
    M, rows_of = group_matrix(row_names)

    rho_obs_O = M @ rho_rows(P, y_ord)
    rho_obs_A = M @ rho_rows(P[:, :nA], y_ord[:nA])
    rho_obs_B = M @ rho_rows(P[:, nA:], y_ord[nA:])
    row_rhoB = rho_rows(P[:, nA:], y_ord[nA:])
    sd_B = {g: float(np.std(row_rhoB[rows_of[g]], ddof=1)) for g in ("C3", "C4") if len(rows_of[g]) > 1}

    logger.info(f"[V={V}] rho band B: " + ", ".join(
        f"{g}={rho_obs_B[i]:.4f}" for i, g in enumerate(GROUPS)))
    logger.info(f"[V={V}] rho band A: " + ", ".join(
        f"{g}={rho_obs_A[i]:.4f}" for i, g in enumerate(GROUPS)))

    n_boot_run = n_boot
    BB, BO = bootstrap(P, y_ord, nA, M, n_boot_run, seed=SEED)

    results = {"n_test_band_A": nA, "n_test_band_B": len(ordB),
               "ridge_alpha_example": alphas["C2"], "conditions": {}}
    for gi, g in enumerate(GROUPS):
        results["conditions"][g] = {
            "label": GROUP_LABEL[g],
            "rho_overall": float(rho_obs_O[gi]),
            "rho_bandA": float(rho_obs_A[gi]),
            "rho_bandB": float(rho_obs_B[gi]),
            "rho_bandB_boot": ci_and_frac(BB[:, gi]),
            "rho_overall_boot": ci_and_frac(BO[:, gi]),
            "rho_bandB_sd_across_seeds": sd_B.get(g),
            "rho_bandB_per_seed": ([float(row_rhoB[ri]) for ri in rows_of[g]]
                                    if len(rows_of[g]) > 1 else None),
        }
    contrasts = {}
    gidx = {g: i for i, g in enumerate(GROUPS)}
    for cname, a, b in CONTRASTS:
        ia, ib = gidx[a], gidx[b]
        contrasts[cname] = {
            "a": a, "b": b,
            "band_B": {"observed": float(rho_obs_B[ia] - rho_obs_B[ib]),
                       **ci_and_frac(BB[:, ia] - BB[:, ib])},
            "overall": {"observed": float(rho_obs_O[ia] - rho_obs_O[ib]),
                        **ci_and_frac(BO[:, ia] - BO[:, ib])},
            "band_A": {"observed": float(rho_obs_A[ia] - rho_obs_A[ib])},
        }
    # the C2 to C5 gap is reported; C5 point CI is in conditions
    results["contrasts"] = contrasts
    results["n_boot"] = n_boot_run
    # kept only for the example-level output files; removed before method_out.json is written
    results["_P_all"] = preds
    results["_row_names"] = row_names
    return results


def write_example_outputs(words: list[dict], all_results: dict, vocabs: tuple[int, ...], out_dir: Path) -> None:
    """full = every TEST type with its predictions (exp_gen_sol_out layout); mini = first 3 per dataset;
    preview = mini with every string cut to 200 characters."""
    test_idx = [i for i, r in enumerate(words) if r["split"] == "test"]
    datasets = []
    for V in vocabs:
        res = all_results[str(V)]
        P_all = res.pop("_P_all")
        names_all = res.pop("_row_names")
        # keep seed 0 of each random control only (file size; all seeds are summarised in method_out.json)
        keep = [ri for ri, nm in enumerate(names_all)
                if not (nm.startswith(("C3_s", "C4_s")) and not nm.endswith("_s0"))]
        P = P_all[keep]
        names = [names_all[ri] for ri in keep]
        examples = []
        for i in test_idx:
            ex = {
                "input": words[i]["word"],
                "output": str(words[i]["count"]),
                "metadata_band": words[i]["band"],
                "metadata_rank": str(words[i]["rank"]),
            }
            for ri, nm in enumerate(names):
                ex[f"predict_{nm}_{V}"] = f"{P[ri, i]:.4f}"
            examples.append(ex)
        datasets.append({"dataset": f"WikiText-103 raw word types, TEST half, vocab {V}", "examples": examples})
    meta = {
        "method_name": "char 5-gram KN + tokenizer-boundary ridge (tokenizer study)",
        "description": ("Per TEST type: observed count and ridge predictions of log count per condition "
                        f"(vocabularies {list(vocabs)}). Condition names: C0, C1 (BPE), C2 (unigram), "
                        "C3_s0 and C4_s0 (seed-0 random matched controls), C5 and C5B (length and "
                        "token count), N0 (pure noise)."),
    }
    full = {"datasets": datasets, "metadata": meta}
    mini = {"datasets": [{"dataset": d["dataset"], "examples": d["examples"][:3]} for d in datasets],
            "metadata": meta}

    def trunc(x):
        if isinstance(x, str):
            return x[:200]
        if isinstance(x, list):
            return [trunc(i) for i in x]
        if isinstance(x, dict):
            return {k: trunc(v) for k, v in x.items()}
        return x

    preview = trunc(mini)
    for name, obj in (("full_method_out.json", full), ("mini_method_out.json", mini),
                      ("preview_method_out.json", preview)):
        (out_dir / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
        logger.info(f"Wrote {out_dir / name}: examples={sum(len(d['examples']) for d in obj['datasets'])}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="2000 types, 8k only, small corpus")
    ap.add_argument("--n-boot", type=int, default=N_BOOT)
    ap.add_argument("--skip-sensitivity", action="store_true")
    args = ap.parse_args()

    logs_dir = WS / "logs"
    setup_logging(logs_dir / ("smoke.log" if args.smoke else "run.log"))
    t_start = time.time()
    if args.smoke:
        run_dir = WS / "scratch" / "smoke"
        res = run_dir / "results"
        scr = run_dir / "scratch"
        vocabs = (8000,)
        cap = TOK_CORPUS_BYTES_SMOKE
        n_boot = min(args.n_boot, 50)
    else:
        res = WS / "results"
        scr = WS / "scratch"
        vocabs = VOCABS
        cap = TOK_CORPUS_BYTES
        n_boot = args.n_boot
    out_dir = res if args.smoke else WS
    for d in (res, scr):
        d.mkdir(parents=True, exist_ok=True)
    logger.info(f"Run: smoke={args.smoke} results={res} scratch={scr} n_boot={n_boot} vocabs={vocabs}")

    types = load_or_build_types(WS / "scratch")
    if args.smoke:
        types = types[:2000]
        logger.info("SMOKE: restricted to top 2000 types")

    words = make_split(types, res)
    test_words = {r["word"] for r in words if r["split"] == "test"}
    n_train = sum(1 for r in words if r["split"] == "train")
    logger.info(f"Words: total={len(words)} train={n_train} test={len(test_words)}")

    # Stage 3: two cross-fitted tokenizer corpora. rmTEST removes TEST-type occurrences (the plan's
    # corpus; segments TEST words). rmTRAIN removes TRAIN-type occurrences (segments TRAIN words).
    # Each word is therefore segmented by a tokenizer that never saw its own occurrences.
    raw_train = WS / "scratch" / "wikitext103_raw_train.txt"
    if not raw_train.exists():  # restore after scratch/ was removed
        from datasets import load_dataset

        raw_train.parent.mkdir(parents=True, exist_ok=True)
        ds = load_dataset("Salesforce/wikitext", "wikitext-103-raw-v1")
        with raw_train.open("w", encoding="utf-8") as f:
            for line in ds["train"]["text"]:
                f.write(line if line.endswith("\n") else line + "\n")
        del ds
        gc.collect()
        logger.info(f"Restored raw train text at {raw_train}")
    train_words = {r["word"] for r in words if r["split"] == "train"}
    removed_sets = {"rmTEST": test_words, "rmTRAIN": train_words}
    corpora: dict[str, Path] = {}
    corpus_stats: dict[str, dict] = {}
    for tag, removed in removed_sets.items():
        corpus = scr / f"tok_corpus_{tag}.txt"
        stats_path = res / f"tok_corpus_{tag}_stats.json"
        if not corpus.exists():
            stats = build_tok_corpus(raw_train, removed, corpus, cap)
            stats_path.write_text(json.dumps(stats, indent=2), encoding="utf-8")
        stats = json.loads(stats_path.read_text(encoding="utf-8"))
        hits = check_no_test_type(corpus, removed)
        logger.info(f"Unit check [{tag}]: removed-split type runs in corpus = {hits}")
        if hits != 0:
            raise RuntimeError(f"tokenizer corpus {tag} contains removed-split types")
        stats["removed_type_hits_after_filter"] = hits
        corpus_stats[tag] = stats
        corpora[tag] = corpus

    # Stage 4
    tok_info = train_tokenizers(corpora, scr, vocabs)
    seg = segment_all(scr, res, words, vocabs)
    tok_stats = {}
    test_mask = np.array([r["split"] == "test" for r in words])
    for V in vocabs:
        for M_ in MODELS:
            ntok = seg[(M_, V)]["ntok"]
            tok_stats[f"{M_}_{V}"] = {
                "actual_vocab_by_corpus": {t: tok_info[f"{M_}_{V}_{t}"]["actual_vocab"] for t in corpora},
                "mean_tokens_per_word_all": float(ntok.mean()),
                "mean_tokens_per_word_test": float(ntok[test_mask].mean()),
                "mean_tokens_per_word_train": float(ntok[~test_mask].mean()),
            }
    gc.collect()

    # Stage 6: char model unit checks and feature
    items_train = [(r["word"], r["count"]) for r in words if r["split"] == "train"]
    char_checks = char_unit_checks(items_train, KN_D)
    lens = np.array([len(r["word"]) for r in words])
    y_all = np.log(np.array([r["count"] for r in words], dtype=float))
    char_all = char_feature(words, KN_D)
    base = {"lens": lens}
    logger.info("Char feature computed (D=0.75)")

    # Stage 7-9
    all_results = {}
    for V in vocabs:
        t0 = time.time()
        logger.info(f"=== Vocabulary size {V} ===")
        all_results[str(V)] = evaluate_size(V, seg, base, words, y_all, char_all, n_boot)
        logger.info(f"Vocabulary {V} done in {time.time() - t0:.0f}s")
        gc.collect()

    # Sanity: C0 must beat 0 on band A (char model not broken)
    c0A = all_results[str(vocabs[0])]["conditions"]["C0"]["rho_bandA"]
    noiseO = all_results[str(vocabs[0])]["conditions"]["N0"]["rho_overall"]
    sanity = {
        "C0_rho_bandA_positive": bool(c0A > 0),
        "C0_rho_bandA": c0A,
        "N0_rho_overall_near_zero": bool(abs(noiseO) < 0.05),
        "N0_rho_overall": noiseO,
    }
    logger.info(f"Sanity: {sanity}")
    if not sanity["C0_rho_bandA_positive"]:
        logger.error("C0 rho on band A is not positive: the char model may be broken; stop and fix")

    # Stage 9 sensitivity to KN discount (point estimates only, 8k only)
    sensitivity = {}
    if not args.skip_sensitivity:
        V0 = vocabs[0]
        for D in SENS_D:
            char_D = char_feature(words, D)
            # one bootstrap draw is run only to satisfy the shared code path; its CIs are not reported
            tmp = evaluate_size(V0, seg, base, words, y_all, char_D, n_boot=1)
            c = tmp["conditions"]
            sensitivity[f"D_{D}"] = {
                "rho_bandB_C0": c["C0"]["rho_bandB"],
                "rho_bandB_C1": c["C1"]["rho_bandB"],
                "rho_bandB_C2": c["C2"]["rho_bandB"],
                "primary_delta_bandB_point": tmp["contrasts"]["primary_C2_minus_C1"]["band_B"]["observed"],
            }
            logger.info(f"Sensitivity D={D}: {sensitivity[f'D_{D}']}")
            gc.collect()

    # Stage 10 decision: primary contrast on band B at each size
    per_size = {}
    for V in vocabs:
        pc = all_results[str(V)]["contrasts"]["primary_C2_minus_C1"]["band_B"]
        confirmed = bool(pc["observed"] >= PRIMARY_MARGIN and pc["ci95"][0] > 0)
        per_size[str(V)] = {"delta_bandB": pc["observed"], "ci95": pc["ci95"],
                            "frac_le_0": pc["frac_le_0"], "meets_rule": confirmed}
    signs = {v: d["delta_bandB"] > 0 for v, d in per_size.items()}
    all_meet = all(d["meets_rule"] for d in per_size.values())
    if all_meet and len(set(signs.values())) == 1:
        verdict = "confirmed"
        decision_line = (f"CONFIRMED: unigram-minus-BPE band-B rho gain >= {PRIMARY_MARGIN} with CI above zero "
                         f"at both sizes {list(per_size)}; signs agree.")
    else:
        verdict = "null"
        disagree = [v for v, d in per_size.items() if not d["meets_rule"]]
        decision_line = ("NULL: the rule was not met at all sizes. Sizes not meeting the rule: "
                         f"{disagree}. Effects: " + "; ".join(
                             f"{v}: delta_B={d['delta_bandB']:+.4f} CI[{d['ci95'][0]:+.4f},{d['ci95'][1]:+.4f}]"
                             for v, d in per_size.items()))
    logger.info(decision_line)

    out = {
        "title": "Does tokenizer choice change word-frequency prediction?",
        "smoke": args.smoke,
        "seed": SEED,
        "split": json.loads((res / "split.json").read_text(encoding="utf-8")),
        "n_types": len(words),
        "tokenizer_design": ("cross-fitted: TEST words segmented by a tokenizer trained with TEST-type "
                             "occurrences removed (rmTEST); TRAIN words by one trained with TRAIN-type "
                             "occurrences removed (rmTRAIN). Deviation from the plan's single corpus, "
                             "which left TRAIN occurrences in and produced a train/test segmentation shift."),
        "tokenizer_corpus": corpus_stats,
        "tokenizers": tok_stats,
        "char_kn": {"order": KN_ORDER, "discount": KN_D,
                    "train_feature": "5-fold out-of-fold; TEST scored by model on all TRAIN",
                    "unit_checks": char_checks},
        "results_by_vocab": all_results,
        "sanity": sanity,
        "sensitivity_kn_discount_8k_point_only": sensitivity,
        "decision": {
            "rule": (f"Confirmed iff delta = rho(C2) - rho(C1) on band B >= {PRIMARY_MARGIN}, "
                     "95% paired-bootstrap CI lower bound > 0, at BOTH vocabulary sizes, same sign."),
            "per_size": per_size,
            "verdict": verdict,
            "line": decision_line,
        },
        "runtime_seconds": time.time() - t_start,
    }
    write_example_outputs(words, all_results, vocabs, out_dir)
    for v in all_results.values():  # defensive: internal arrays never reach method_out.json
        v.pop("_P_all", None)
        v.pop("_row_names", None)
    (out_dir / "method_out.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    logger.info(f"Wrote {out_dir / 'method_out.json'} in {time.time() - t_start:.0f}s")


if __name__ == "__main__":
    try:
        main()
    except (FileNotFoundError, ValueError, RuntimeError, AssertionError) as e:
        logger.error(f"Run failed: {type(e).__name__}: {e}")
        raise
