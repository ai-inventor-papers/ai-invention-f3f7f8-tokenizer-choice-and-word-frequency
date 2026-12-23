#!/usr/bin/env python3
"""Tokenizer type (BPE vs unigram) and corpus word frequency: a cross-fitted, leakage-reduced test.

Construct: corpus frequency (log count in WikiText-103 raw train), NOT a human frequency norm.
Pipeline (see README.md):
  1. word types = maximal lowercase [a-z]+ runs, length >= 2, corpus count >= 3; rank by count;
     common band = rank <= 1000, rare band = rank > 1000.
  2. stratified random split of types into halves A/B (RandomState(0)), per band.
  3. for each held-out half H: tokenizer text = corpus lines with every occurrence of H's types removed.
  4. sentencepiece BPE and unigram trained on first 10 MB and first 50 MB of that text, vocab 4k/8k/16k/32k.
  5. character 5-gram interpolated Kneser-Ney (absolute discounting), out-of-fold for training-half rows.
  6. feature sets per tokenizer: a = length + piece count; b = a + letter score (boundary-free baseline);
     c = b + boundary indicators from the tokenizer; d_s = b + random cuts matched on piece count (seed s).
  7. learners: ridge and histogram gradient boosting; target = log count; evaluation = Spearman on held-out
     rare types of H; paired bootstrap over held-out rare types (rank-based, see README).
  8. decision rule fixed before scoring (written to results/config_and_decision_rule.json).
"""
import argparse
import collections
import gc
import itertools
import json
import math
import pathlib
import re
import sys
import time

import numpy as np
import pyarrow.parquet as pq
import sentencepiece as spm
from loguru import logger
from scipy import stats
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge

WS = pathlib.Path(__file__).resolve().parent
SCR = WS / "scratch"
DATA = SCR / "data"
TEXT = SCR / "text"
MODELS = SCR / "models"
CACHE = SCR / "cache"
RES = WS / "results"
LOGS = WS / "logs"

WORD_RE = re.compile(r"[a-z]+")
MIN_LEN = 2
MIN_COUNT = 3
COMMON_RANK = 1000
ORDER = 5
DISC = 0.75
ALPHABET_SIZE = 30.0
KINDS = ["ridge", "hgb"]
RIDGE_GRID = [0.1, 1.0, 10.0, 100.0]
HGB_GRID = [(100, 0.1, 31), (300, 0.05, 31), (200, 0.1, 15), (300, 0.05, 63)]
TOKS = ["bpe", "unigram"]
BOUND_K = (2, 3, 4, 5)
MB = 2 ** 20
DECISION_MARGIN = 0.02
CI_LEVEL = (2.5, 97.5)


# ----------------------------------------------------------------------------- corpus
def iter_lines():
    """Yield stripped non-empty lines of WikiText-103 raw train (both parquet shards, in order)."""
    for f in sorted(DATA.glob("train-*.parquet")):
        pf = pq.ParquetFile(f)
        for batch in pf.iter_batches(batch_size=4000, columns=["text"]):
            for t in batch.column(0).to_pylist():
                for line in t.split("\n"):
                    s = line.strip()
                    if s:
                        yield s


def count_types() -> collections.Counter:
    cache = CACHE / "type_counts.json"
    if cache.exists():
        return collections.Counter(json.loads(cache.read_text()))
    cnt: collections.Counter = collections.Counter()
    n_lines = 0
    for line in iter_lines():
        cnt.update(w for w in WORD_RE.findall(line.lower()) if len(w) >= MIN_LEN)
        n_lines += 1
    logger.info(f"counted {n_lines} lines, {len(cnt)} raw types, {sum(cnt.values())} tokens")
    cache.write_text(json.dumps(cnt))
    return cnt


def build_types(cnt: collections.Counter):
    items = [(w, c) for w, c in cnt.items() if c >= MIN_COUNT]
    items.sort(key=lambda x: (-x[1], x[0]))
    words = [w for w, _ in items]
    counts = np.array([c for _, c in items], dtype=np.float64)
    rank = np.arange(1, len(words) + 1)
    rare = rank > COMMON_RANK
    return words, counts, rare


def split_halves(rare: np.ndarray) -> np.ndarray:
    """Stratified by band: within each band, shuffled types alternate between half 0 and half 1."""
    rng = np.random.RandomState(0)
    half = np.zeros(len(rare), dtype=np.int64)
    for mask in (~rare, rare):
        idx = np.where(mask)[0]
        perm = idx[rng.permutation(len(idx))]
        half[perm] = np.arange(len(perm)) % 2
    return half


def write_tokenizer_text(h: int, words, half, rare, size_limit=50 * MB):
    """Write lowercased corpus text with every occurrence of half-h RARE types removed (exact a-z run match).
    Deviation from the plan (see README): only the rare held-out types, i.e. the scored items, are removed;
    removing all held-out types also removed about 45% of the text (common function words).
    Stops once the 50 MB file is full; the 10 MB file is the byte prefix cut at a newline."""
    out50 = TEXT / f"h{h}_50MB.txt"
    out10 = TEXT / f"h{h}_10MB.txt"
    if out50.exists() and out10.exists():
        logger.info(f"half {h}: tokenizer text exists, skipping write")
        return
    hset = {words[i] for i in np.where((half == h) & rare)[0]}
    total_tok = 0
    removed_tok = 0
    written = 0
    with open(out50, "w", encoding="utf-8") as f:
        for line in iter_lines():
            low = line.lower()

            def repl(m):
                nonlocal total_tok, removed_tok
                t = m.group(0)
                total_tok += 1
                if t in hset:
                    removed_tok += 1
                    return " "
                return t

            cleaned = WORD_RE.sub(repl, low) + "\n"
            b = len(cleaned.encode("utf-8"))
            if written + b > size_limit:
                break
            f.write(cleaned)
            written += b
    # 10 MB prefix, cut at a newline
    with open(out50, "rb") as f:
        data = f.read(10 * MB)
    cut = data.rfind(b"\n")
    with open(out10, "wb") as f:
        f.write(data[: cut + 1])
    # verification: no held-out type survives in the 50 MB text
    leaked = 0
    with open(out50, "r", encoding="utf-8") as f:
        for line in f:
            for t in WORD_RE.findall(line):
                if t in hset:
                    leaked += 1
    assert leaked == 0, f"half {h}: {leaked} held-out tokens remain in tokenizer text"
    share = removed_tok / max(total_tok, 1)
    logger.info(f"half {h}: text written {written/MB:.1f} MB; removed share of scanned tokens {share:.4f}; "
                f"held-out types {len(hset)}; leaked after removal {leaked}")
    (CACHE / f"removal_h{h}.json").write_text(json.dumps({
        "held_out_types": len(hset), "scanned_tokens": total_tok, "removed_tokens": removed_tok,
        "removed_share": share, "bytes_50MB_file": written, "leaked_after_removal": leaked}))


# ----------------------------------------------------------------------------- char Kneser-Ney
class CharKN:
    """Interpolated character n-gram LM, order ORDER, absolute discounting DISC with continuation
    counts for lower orders (Kneser-Ney style). Words are weighted by their corpus counts."""

    def __init__(self, words, weights):
        raw = [None] + [collections.defaultdict(float) for _ in range(ORDER)]
        for w, c in zip(words, weights):
            s = "^" * (ORDER - 1) + w + "$"
            for i in range(ORDER - 1, len(s)):
                for n in range(1, ORDER + 1):
                    raw[n][s[i - n + 1:i + 1]] += c
        self.cnt = [None] * (ORDER + 1)
        self.tot = [None] * (ORDER + 1)
        self.typ = [None] * (ORDER + 1)
        for n in range(1, ORDER + 1):
            if n == ORDER:
                cnt = raw[n]
            else:
                cnt = collections.defaultdict(float)
                for g in raw[n + 1]:
                    cnt[g[1:]] += 1.0
            tot = collections.defaultdict(float)
            typ = collections.defaultdict(int)
            for g, v in cnt.items():
                h = g[:-1]
                tot[h] += v
                typ[h] += 1
            self.cnt[n], self.tot[n], self.typ[n] = cnt, tot, typ
        del raw
        gc.collect()

    def logprob(self, w: str) -> float:
        s = "^" * (ORDER - 1) + w + "$"
        lp = 0.0
        for i in range(ORDER - 1, len(s)):
            x = s[i]
            p = 1.0 / ALPHABET_SIZE
            for n in range(1, ORDER + 1):
                h = s[i - n + 1:i]
                t = self.tot[n].get(h)
                if t:
                    c = self.cnt[n].get(h + x, 0.0)
                    p = max(c - DISC, 0.0) / t + DISC * self.typ[n][h] / t * p
            lp += math.log(p)
        return lp


def letter_scores(words, counts, half, h: int) -> np.ndarray:
    """Mean character log-probability per letter. Rows of the training side (1-h): out-of-fold
    (2 folds inside the training side). Rows of the held-out side h: model on all training-side types."""
    cache = CACHE / f"letter_h{h}.npy"
    if cache.exists():
        return np.load(cache)
    out = np.zeros(len(words))
    tr = np.where(half == 1 - h)[0]
    te = np.where(half == h)[0]
    rng = np.random.RandomState(1)
    fold = np.zeros(len(tr), dtype=np.int64)
    fold[rng.permutation(len(tr))] = np.arange(len(tr)) % 2
    for f in (0, 1):
        model = CharKN([words[i] for i in tr[fold != f]], counts[tr[fold != f]])
        for i in tr[fold == f]:
            out[i] = model.logprob(words[i]) / len(words[i])
        del model
        gc.collect()
    model = CharKN([words[i] for i in tr], counts[tr])
    for i in te:
        out[i] = model.logprob(words[i]) / len(words[i])
    del model
    gc.collect()
    np.save(cache, out)
    return out


# ----------------------------------------------------------------------------- segmentation
def bfeat(L: int, cuts) -> list:
    cs = set(cuts)
    pre = [1.0 if k in cs else 0.0 for k in BOUND_K]
    suf = [1.0 if (L - k) in cs else 0.0 for k in BOUND_K]
    bounds = [0] + sorted(cuts) + [L]
    lens = np.diff(bounds)
    return pre + suf + [float(lens.max()), float(lens.min())]


def segment(sp, words):
    pieces = sp.encode(words, out_type=str)
    cuts_all, npieces = [], np.zeros(len(words), dtype=np.int64)
    for j, (w, pcs) in enumerate(zip(words, pieces)):
        ps = [p.replace("\u2581", "") for p in pcs]
        ps = [p for p in ps if p]
        assert "".join(ps) == w, f"segmentation does not reproduce word {w!r}"
        npieces[j] = len(ps)
        cuts_all.append(list(itertools.accumulate(len(p) for p in ps))[:-1])
    return cuts_all, npieces


def random_cuts(lengths, npieces, seed: int):
    rng = np.random.RandomState(1000 + seed)
    out = []
    for L, p in zip(lengths, npieces):
        if p - 1 > 0:
            out.append(np.sort(rng.choice(np.arange(1, L), size=int(p) - 1, replace=False)).tolist())
        else:
            out.append([])
    return out


# ----------------------------------------------------------------------------- learners
def make_model(kind, cfg):
    if kind == "ridge":
        return Ridge(alpha=cfg)
    it, lr, ml = cfg
    return HistGradientBoostingRegressor(max_iter=it, learning_rate=lr, max_leaf_nodes=ml, random_state=0)


def fit_predict(kind, cfg, Xtr, ytr, Xte):
    mu = Xtr.mean(0)
    sd = Xtr.std(0) + 1e-9
    m = make_model(kind, cfg)
    m.fit((Xtr - mu) / sd, ytr)
    return m.predict((Xte - mu) / sd)


def spear(p, y) -> float:
    return float(stats.spearmanr(p, y)[0])


def select_cfg(kind, X, y, tr_rows):
    """Pick the learner setting on an inner 80/20 split of the training-side rows (no held-out rows used)."""
    rng = np.random.RandomState(2)
    perm = rng.permutation(len(tr_rows))
    ntr = int(0.8 * len(tr_rows))
    a, b = tr_rows[perm[:ntr]], tr_rows[perm[ntr:]]
    grid = RIDGE_GRID if kind == "ridge" else HGB_GRID
    best, best_s = None, -np.inf
    scores = {}
    for cfg in grid:
        p = fit_predict(kind, cfg, X[a], y[a], X[b])
        s = spear(p, y[b])
        scores[str(cfg)] = s
        if s > best_s:
            best, best_s = cfg, s
    return best, scores


# ----------------------------------------------------------------------------- bootstrap
def boot_derived(vecs: dict, yr: np.ndarray, B: int, seed: int) -> dict:
    """Paired bootstrap over held-out rare types. Spearman of each resample is the Pearson correlation of
    ranks: ranks are computed once on the full held-out set and then gathered at each resample's indices
    (rank-once approximation; point estimates use exact Spearman)."""
    n = len(yr)
    rng = np.random.RandomState(seed)
    ry = stats.rankdata(yr)
    out = {k: np.empty(B) for k in vecs}
    chunk = 100
    for s0 in range(0, B, chunk):
        m = min(chunk, B - s0)
        idx = rng.randint(0, n, size=(m, n))
        yb = ry[idx]
        yb = yb - yb.mean(1, keepdims=True)
        yn = np.sqrt((yb * yb).sum(1))
        for name, r in vecs.items():
            xb = r[idx]
            xb = xb - xb.mean(1, keepdims=True)
            out[name][s0:s0 + m] = (xb * yb).sum(1) / (np.sqrt((xb * xb).sum(1)) * yn + 1e-12)
        del idx, yb
    return out


# ----------------------------------------------------------------------------- one half
def run_half(h, size_name, vocab, words, counts, half, rare, n_seeds, B, cell_seed):
    C = 1 - h
    tr = np.where(half == C)[0]
    te_rare = np.where((half == h) & rare)[0]
    te_common = np.where((half == h) & ~rare)[0]
    te = np.concatenate([te_rare, te_common])
    n_rare = len(te_rare)
    y = np.log(counts)
    letter = letter_scores(words, counts, half, h)
    lengths = np.array([len(w) for w in words])
    res = {"half": h, "tokenizers": {}}
    text = TEXT / f"h{h}_{size_name}.txt"
    for tok in TOKS:
        prefix = MODELS / f"h{h}_{size_name}_{vocab}_{tok}"
        hard = True
        if not (prefix.with_suffix(".model")).exists():
            t0 = time.time()
            train_kw = dict(input=str(text), model_prefix=str(prefix), vocab_size=vocab, model_type=tok,
                            character_coverage=1.0, num_threads=2, minloglevel=2,
                            unk_id=0, bos_id=-1, eos_id=-1, pad_id=-1)
            try:
                spm.SentencePieceTrainer.train(hard_vocab_limit=True, **train_kw)
            except RuntimeError as e:
                # requested size not reachable on this text: train without the hard limit and record
                # the realised vocabulary size (plan: record the realised size where not achievable)
                logger.warning(f"{tok} h{h} {size_name} v{vocab}: hard limit failed ({str(e)[:120]}); "
                               "retrying with hard_vocab_limit=False")
                hard = False
                spm.SentencePieceTrainer.train(hard_vocab_limit=False, **train_kw)
            logger.info(f"trained {tok} h{h} {size_name} v{vocab} in {time.time()-t0:.0f}s")
        sp = spm.SentencePieceProcessor(model_file=str(prefix.with_suffix(".model")))
        realised = sp.vocab_size()
        cuts, npc = segment(sp, words)
        del sp
        bf_c = np.array([bfeat(int(L), c) for L, c in zip(lengths, cuts)])
        base_a = np.column_stack([lengths, npc]).astype(float)
        Xb = np.column_stack([base_a, letter])
        Xa = base_a
        Xc = np.hstack([Xb, bf_c])
        Xd = []
        for s in range(n_seeds):
            rc = random_cuts(lengths, npc, s)
            assert all(len(c) == p - 1 for c, p in zip(rc, npc)), "random cuts do not match piece counts"
            Xd.append(np.hstack([Xb, np.array([bfeat(int(L), c) for L, c in zip(lengths, rc)])]))
        sets = {"a": Xa, "b": Xb, "c": Xc}
        for s in range(n_seeds):
            sets[f"d{s}"] = Xd[s]
        tok_res = {"realised_vocab": realised, "requested_vocab": vocab,
                   "mean_pieces_rare_heldout": float(npc[te_rare].mean()),
                   "mean_pieces_all": float(npc.mean()), "learners": {}}
        for kind in KINDS:
            cfg, sel_scores = select_cfg(kind, Xc, y, tr)
            preds = {}
            for name, X in sets.items():
                p = fit_predict(kind, cfg, X[tr], y[tr], X[te])
                preds[name] = p
            rho = {}
            for name, p in preds.items():
                rho[name] = spear(p[:n_rare], y[te_rare])
            rho["common_c"] = spear(preds["c"][n_rare:], y[te_common]) if len(te_common) > 2 else float("nan")
            rho["d_mean"] = float(np.mean([rho[f"d{s}"] for s in range(n_seeds)]))
            rho["d_sd"] = float(np.std([rho[f"d{s}"] for s in range(n_seeds)]))
            tok_res["learners"][kind] = {
                "cfg": list(cfg) if isinstance(cfg, tuple) else cfg,
                "inner_split_scores": sel_scores,
                "rho": rho,
            }
            tok_res.setdefault("_preds", {})[kind] = {k: v[:n_rare] for k, v in preds.items()}
        res["tokenizers"][tok] = tok_res
    # boot over the two tokenizers' predictions
    res["boot"] = {}
    for kind in KINDS:
        vecs = {}
        for tok in TOKS:
            P = res["tokenizers"][tok]["_preds"][kind]
            vecs[f"c_{tok}"] = stats.rankdata(P["c"])
            vecs[f"b_{tok}"] = stats.rankdata(P["b"])
            for s in range(n_seeds):
                vecs[f"d{s}_{tok}"] = stats.rankdata(P[f"d{s}"])
        bs = boot_derived(vecs, y[te_rare], B, seed=cell_seed * 100 + (0 if kind == "ridge" else 1) + 10 * h)
        derived = {"diff": bs["c_unigram"] - bs["c_bpe"]}
        for tok in TOKS:
            dmean = np.mean([bs[f"d{s}_{tok}"] for s in range(n_seeds)], axis=0)
            derived[f"gain_cd_{tok}"] = bs[f"c_{tok}"] - dmean
            derived[f"gain_cb_{tok}"] = bs[f"c_{tok}"] - bs[f"b_{tok}"]
        res["boot"][kind] = {k: v.tolist() for k, v in derived.items()}
        # point estimates for the paired contrast (exact Spearman)
        Pb = res["tokenizers"]["bpe"]["_preds"][kind]
        Pu = res["tokenizers"]["unigram"]["_preds"][kind]
        res.setdefault("point", {})[kind] = {
            "diff": spear(Pu["c"], y[te_rare]) - spear(Pb["c"], y[te_rare])}
    # drop bulky predictions from the stored record (kept in npz below)
    preds_store = {}
    for tok in TOKS:
        for kind in KINDS:
            for name, p in res["tokenizers"][tok]["_preds"][kind].items():
                preds_store[f"{tok}_{kind}_{name}"] = p.astype(np.float32)
    for tok in TOKS:
        del res["tokenizers"][tok]["_preds"]
    preds_store["y_rare"] = y[te_rare].astype(np.float32)
    preds_store["words_rare"] = np.array([words[i] for i in te_rare])
    RES.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(RES / f"predictions_{size_name}_{vocab}_h{h}.npz", **preds_store)
    res["n_rare_heldout"] = int(n_rare)
    res["n_common_heldout"] = int(len(te_common))
    res["n_train_rows"] = int(len(tr))
    return res


# ----------------------------------------------------------------------------- cells
def cell_summary(size_name, vocab, kind, halves):
    diffs = [hr["point"][kind]["diff"] for hr in halves]
    boot_pool = np.mean([np.array(hr["boot"][kind]["diff"]) for hr in halves], axis=0)
    mean_diff = float(np.mean(diffs))
    lo, hi = np.percentile(boot_pool, CI_LEVEL)
    gains = {}
    for key in ["gain_cd_bpe", "gain_cd_unigram", "gain_cb_bpe", "gain_cb_unigram"]:
        pts = []
        for hr in halves:
            tok = "bpe" if key.endswith("bpe") else "unigram"
            rho_c = hr["tokenizers"][tok]["learners"][kind]["rho"]
            if key.startswith("gain_cd"):
                pts.append(rho_c["c"] - rho_c["d_mean"])
            else:
                pts.append(rho_c["c"] - rho_c["b"])
        gb = np.mean([np.array(hr["boot"][kind][key]) for hr in halves], axis=0)
        glo, ghi = np.percentile(gb, CI_LEVEL)
        gains[key] = {"mean": float(np.mean(pts)), "ci95": [float(glo), float(ghi)],
                      "per_half": [float(x) for x in pts]}
    per_half = []
    for hr in halves:
        r = {}
        for tok in TOKS:
            L = hr["tokenizers"][tok]["learners"][kind]
            r[tok] = {"realised_vocab": hr["tokenizers"][tok]["realised_vocab"],
                      "cfg": L["cfg"], "rho": L["rho"]}
        per_half.append({"half": hr["half"], "unigram_minus_bpe": hr["point"][kind]["diff"], **r})
    common_diff = [hr["tokenizers"]["unigram"]["learners"][kind]["rho"]["common_c"] -
                   hr["tokenizers"]["bpe"]["learners"][kind]["rho"]["common_c"] for hr in halves]
    return {
        "cell": f"size={size_name}|vocab={vocab}|learner={kind}",
        "size": size_name, "vocab": vocab, "learner": kind,
        "n_halves": len(halves),
        "unigram_minus_bpe_mean": mean_diff,
        "unigram_minus_bpe_ci95": [float(lo), float(hi)],
        "passes_margin_and_ci": bool(mean_diff >= DECISION_MARGIN and lo > 0),
        "sign": "+" if mean_diff > 0 else ("-" if mean_diff < 0 else "0"),
        "boundary_gains": gains,
        "per_half": per_half,
        "aside_common_band_unigram_minus_bpe": {
            "per_half": [float(x) for x in common_diff], "mean": float(np.mean(common_diff))},
    }


def decide(cells):
    expected = [f"size={s}|vocab={v}|learner={k}" for s in ["10MB", "50MB"]
                for v in [4000, 8000, 16000, 32000] for k in KINDS]
    present = {c["cell"]: c for c in cells}
    missing = [e for e in expected if e not in present]
    if missing:
        return {"verdict": "INCOMPLETE (not all 16 cells present; no confirmation possible)",
                "missing_cells": missing, "confirmed": False}
    signs = {c["sign"] for c in cells}
    all_pass = all(c["passes_margin_and_ci"] for c in cells)
    confirmed = bool(all_pass and len(signs) == 1 and "+" in signs)
    return {"verdict": "CONFIRMED" if confirmed else "NULL (rule not met)",
            "confirmed": confirmed, "cells_passing": sum(c["passes_margin_and_ci"] for c in cells),
            "sign_pattern": sorted(signs), "missing_cells": []}


def write_method_out(cells, meta, halves_done):
    decision = decide(cells)
    examples = []
    for c in cells:
        examples.append({
            "input": f"{c['cell']} | held-out halves: {c['n_halves']}",
            "output": (f"unigram minus BPE (c feature set, Spearman with log count, rare held-out types) = "
                       f"{c['unigram_minus_bpe_mean']:+.4f}, 95% paired bootstrap CI "
                       f"[{c['unigram_minus_bpe_ci95'][0]:+.4f}, {c['unigram_minus_bpe_ci95'][1]:+.4f}]; "
                       f"passes rule: {c['passes_margin_and_ci']}"),
            "predict_bpe_c_spearman": ";".join(f"{ph['half']}:{ph['bpe']['rho']['c']:.4f}" for ph in c["per_half"]),
            "predict_unigram_c_spearman": ";".join(f"{ph['half']}:{ph['unigram']['rho']['c']:.4f}" for ph in c["per_half"]),
            "predict_boundary_gain_over_random_cut_bpe": f"{c['boundary_gains']['gain_cd_bpe']['mean']:+.4f}",
            "predict_boundary_gain_over_random_cut_unigram": f"{c['boundary_gains']['gain_cd_unigram']['mean']:+.4f}",
        })
    out = {
        "metadata": {
            "method_name": "Cross-fitted test of tokenizer type (BPE vs unigram) against corpus word frequency",
            "construct": "corpus frequency (log count in WikiText-103 raw train), not a human frequency norm",
            "description": meta,
            "decision": decision,
            "cells": cells,
            "halves_completed": halves_done,
        },
        "datasets": [{"dataset": "WikiText-103-raw train, rare English word types (cross-fitted halves)",
                      "examples": examples}],
    }
    tmp = RES / "method_out.json.tmp"
    tmp.write_text(json.dumps(out, indent=1))
    tmp.replace(RES / "method_out.json")
    return decision


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mini", action="store_true")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--sizes", default="10MB,50MB")
    ap.add_argument("--vocabs", default="4000,8000,16000,32000")
    ap.add_argument("--halves", default="0,1")
    args = ap.parse_args()
    if args.mini:
        args.sizes, args.vocabs, args.halves, args.boot = "10MB", "8000", "0", 200
    sizes = [s for s in args.sizes.split(",")]
    vocabs = [int(v) for v in args.vocabs.split(",")]
    halves = [int(h) for h in args.halves.split(",")]
    for d in (TEXT, MODELS, CACHE, RES, LOGS):
        d.mkdir(parents=True, exist_ok=True)
    logger.remove()
    logger.add(sys.stdout, level="INFO")
    logger.add(LOGS / ("run_mini.log" if args.mini else "run.log"), level="INFO", rotation="50 MB")

    config = {
        "corpus": "WikiText-103-raw v1, train split (Salesforce/wikitext on HF, CC BY-SA 4.0)",
        "min_len": MIN_LEN, "min_count": MIN_COUNT, "common_rank_max": COMMON_RANK,
        "split": "stratified by band, RandomState(0), alternate assignment",
        "sizes": sizes, "vocabs": vocabs, "tokenizers": TOKS, "learners": KINDS,
        "ridge_grid": RIDGE_GRID, "hgb_grid": [list(x) for x in HGB_GRID],
        "bootstrap_resamples": args.boot, "random_cut_seeds": args.seeds, "halves": halves,
        "kn": {"order": ORDER, "discount": DISC, "alphabet_size_for_base": ALPHABET_SIZE},
        "mini_run": args.mini,
    }
    rule = {
        "decision_rule": ("CONFIRMED only if every one of the 16 cells (sizes x vocabs x learners) has "
                          f"mean unigram minus BPE >= {DECISION_MARGIN} over the two halves, its paired "
                          "bootstrap 95% lower bound > 0, and the same sign in all cells. Otherwise NULL."),
        "margin": DECISION_MARGIN,
        "note": "Written before scoring; not changed after seeing results.",
    }
    if not args.mini:
        (RES / "config_and_decision_rule.json").write_text(json.dumps({"config": config, **rule}, indent=1))

    t_all = time.time()
    cnt = count_types()
    words, counts, rare = build_types(cnt)
    half = split_halves(rare)
    logger.info(f"types {len(words)}; rare {rare.sum()}; halves sizes {np.bincount(half)}")
    for h in halves:
        write_tokenizer_text(h, words, half, rare)

    cells = []
    if (RES / "method_out.json").exists() and not args.mini:
        prev = json.loads((RES / "method_out.json").read_text())
        cells = prev["metadata"].get("cells", [])
        done = {c["cell"] for c in cells}
    else:
        done = set()
    for size in sizes:
        for vocab in vocabs:
            todo = [k for k in KINDS if f"size={size}|vocab={vocab}|learner={k}" not in done]
            if not todo:
                continue
            t0 = time.time()
            half_res = []
            for h in halves:
                try:
                    half_res.append(run_half(h, size, vocab, words, counts, half, rare,
                                             args.seeds, args.boot, cell_seed=len(cells) + 1 + 7 * vocab
                                             + (0 if size == "10MB" else 1)))
                except Exception as e:  # keep the other cells; the failed cell is reported missing
                    logger.exception(f"half {h} {size} v{vocab} failed: {e}")
                    half_res = []
                    break
                gc.collect()
            if not half_res:
                continue
            for kind in KINDS:
                cells = [c for c in cells if c["cell"] != f"size={size}|vocab={vocab}|learner={kind}"]
                cells.append(cell_summary(size, vocab, kind, half_res))
            # sanity on mini run
            if args.mini:
                hr = half_res[0]
                for tok in TOKS:
                    for kind in KINDS:
                        r = hr["tokenizers"][tok]["learners"][kind]["rho"]
                        logger.info(f"MINI {tok} {kind}: a={r['a']:.4f} b={r['b']:.4f} c={r['c']:.4f} "
                                    f"d_mean={r['d_mean']:.4f} common_c={r['common_c']:.4f}")
            logger.info(f"cell size={size} vocab={vocab} done in {time.time()-t0:.0f}s")
            decision = write_method_out(cells, {"config": config, **rule}, sorted({hr["half"] for hr in half_res}))
            logger.info(f"partial decision: {decision['verdict']}")
            gc.collect()
    if args.mini:
        (RES / "mini_check.json").write_text(json.dumps(cells, indent=1))
    else:
        decision = write_method_out(cells, {"config": config, **rule}, halves)
        logger.info(f"FINAL: {decision}")
    logger.info(f"total time {time.time()-t_all:.0f}s")


if __name__ == "__main__":
    main()
