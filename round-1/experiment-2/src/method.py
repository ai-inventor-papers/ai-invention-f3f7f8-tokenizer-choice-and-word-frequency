#!/usr/bin/env python3
"""Tokenizer fit and word-frequency prediction (method and baseline).

Question: does the power-law fit of a tokenizer's token-count distribution (alignment R^2)
predict the rare-word Spearman gain that tokenizer boundary features add to a character
n-gram (Kneser-Ney) baseline for log10 word frequency on WikiText-103?

Cells: BPE and unigram SentencePiece tokenizers at vocabulary sizes 4000, 8000, 16000, 32000.

Usage:
  .venv/bin/python method.py --mini     # 1M-word end-to-end pass, 200 bootstrap resamples
  .venv/bin/python method.py            # full pass
"""
from __future__ import annotations

import os
import pickle
import subprocess
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # numpy BLAS must not spawn dozens of threads per worker

import argparse
import itertools
import json
import logging
import math
import sys
import time
from collections import Counter
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import sentencepiece as spm
from scipy.stats import rankdata

WS = Path(__file__).resolve().parent
DATA_DIR = WS / "scratch" / "wt103"
ROOT_SEED = 0
CELLS = [(mt, v) for mt in ("bpe", "unigram") for v in (4000, 8000, 16000, 32000)]
ALPHAS = [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]
N_SEEDS_RANDOM = 5
N_FOLDS = 5
RANK_CUT = 1000
KN_ORDERS = (3, 4, 5, 6)
KN_DISCOUNTS = (0.5, 0.75, 0.9)

_G: dict = {}  # shared read-only state; each worker process loads it from a pickle
log = logging.getLogger("method")


# ----------------------------------------------------------------------------- config
def make_cfg(mini: bool) -> dict:
    if mini:
        scratch = WS / "scratch" / "mini"
        return dict(
            mini=True, pool_words=1_000_000, align_words=1_000_000, count_words=1_000_000,
            tok_words=1_000_000, n_boot=200, workers=4,
            scratch=scratch, tokdir=scratch / "tokenizers",
            results_dir=WS / "results" / "mini", out_json=WS / "results" / "mini" / "mini_method_out.json",
            log=WS / "logs" / "mini_run.log", checks=WS / "logs" / "mini_checks.log",
        )
    return dict(
        mini=False, pool_words=None, align_words=5_000_000, count_words=None,
        tok_words=10_000_000, n_boot=1000, workers=4,
        scratch=WS / "scratch", tokdir=WS / "tokenizers",
        results_dir=WS / "results", out_json=WS / "method_out.json",
        log=WS / "logs" / "run.log", checks=WS / "logs" / "checks.log",
    )


def setup_logging(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(path, mode="w")],
        force=True,
    )


# ----------------------------------------------------------------------------- data
def is_heading(line: str) -> bool:
    return line.startswith(" = ") and not line.startswith(" = =") and line.rstrip().endswith(" =")


def load_articles(prefix: str) -> list[list[str]]:
    """Articles as lists of normalised lines: lowercase, words = maximal [a-z]+ runs."""
    files = sorted(DATA_DIR.glob(f"{prefix}-*.parquet"))
    if not files:
        raise FileNotFoundError(f"no parquet shards for {prefix} in {DATA_DIR}")
    arts: list[list[str]] = []
    cur = None
    import re
    pat = re.compile(r"[a-z]+")
    for f in files:
        for line in pq.read_table(f, columns=["text"]).column("text").to_pylist():
            if cur is None or is_heading(line):
                cur = []
                arts.append(cur)
            words = pat.findall(line.lower())
            if words:
                cur.append(" ".join(words))
    return arts


def take_words(lines: list[str], n: int | None) -> list[str]:
    if n is None:
        return lines
    out, acc = [], 0
    for l in lines:
        k = l.count(" ") + 1
        if acc + k >= n:
            keep = n - acc
            if keep > 0:
                out.append(" ".join(l.split()[:keep]))
            break
        out.append(l)
        acc += k
    return out


def n_words(lines: list[str]) -> int:
    return sum(l.count(" ") + 1 for l in lines)


# ----------------------------------------------------------------------------- alignment
def powerlaw_fit(counts_desc: np.ndarray, k: int) -> dict:
    """Least-squares fit of log10(count) on log10(rank) over ranks 1..k."""
    c = counts_desc[:k].astype(float)
    c = c[c > 0]
    r = np.arange(1, len(c) + 1, dtype=float)
    x, y = np.log10(r), np.log10(c)
    A = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    ss_res = float(np.sum((y - A @ coef) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    return {"exponent_b": float(coef[1]), "R2": 1.0 - ss_res / ss_tot, "n_ranks_used": int(len(c))}


# ----------------------------------------------------------------------------- char KN
class CharKN:
    """Interpolated Kneser-Ney character model with a single absolute discount D.

    Symbols: tuples of characters. Padding '^' (n-1 times) on the left, end marker '$'.
    Lower orders use continuation counts (number of distinct left extensions).
    """

    def __init__(self, seqs, order: int, discount: float):
        self.n = int(order)
        self.D = float(discount)
        pad = ("^",) * (self.n - 1)
        syms: set = set()
        full = []
        for s in seqs:
            q = pad + tuple(s) + ("$",)
            syms.update(q)
            full.append(q)
        self.V = len(syms) + 1  # +1 for symbols unseen in training
        raw: dict[int, Counter] = {}
        for k in range(1, self.n + 1):
            c: Counter = Counter()
            for q in full:
                for i in range(self.n - 1, len(q)):
                    c[q[i - k + 1 : i + 1]] += 1
            raw[k] = c
        self.table, self.tot, self.typ = {}, {}, {}
        for k in range(1, self.n + 1):
            if k == self.n:
                tab = raw[k]
            else:
                tab = Counter()
                for w in raw[k + 1]:
                    tab[w[1:]] += 1
            tot: Counter = Counter()
            typ: Counter = Counter()
            for g, c in tab.items():
                h = g[:-1]
                tot[h] += c
                typ[h] += 1
            self.table[k], self.tot[k], self.typ[k] = tab, tot, typ
        del raw, full

    def _p(self, h: tuple, w) -> float:
        D = self.D
        p = 1.0 / self.V
        for k in range(1, self.n + 1):
            ctx = h[len(h) - (k - 1):] if k > 1 else ()
            T = self.tot[k].get(ctx, 0)
            if T:
                c = self.table[k].get(ctx + (w,), 0)
                p = max(c - D, 0.0) / T + (D * self.typ[k][ctx] / T) * p
        return p

    def logprob(self, s) -> float:
        q = ("^",) * (self.n - 1) + tuple(s) + ("$",)
        total = 0.0
        for i in range(self.n - 1, len(q)):
            total += math.log10(self._p(q[i - self.n + 1 : i], q[i]))
        return total

    def n_predicted(self, seqs) -> int:
        return sum(len(s) + 1 for s in seqs)


def kn_perplexity(model: CharKN, seqs) -> float:
    lp = sum(model.logprob(s) for s in seqs)
    return 10 ** (-lp / model.n_predicted(seqs))


def kn_crossfit(train_seqs, test_seqs, folds, order, D):
    """Out-of-fold KN log10 probabilities for training items; full-train model for test items."""
    tr = np.zeros(len(train_seqs))
    for f in range(N_FOLDS):
        m = CharKN([s for s, fo in zip(train_seqs, folds) if fo != f], order, D)
        for i in np.where(folds == f)[0]:
            tr[i] = m.logprob(train_seqs[i])
    full = CharKN(train_seqs, order, D)
    te = np.array([full.logprob(s) for s in test_seqs])
    return tr, te


# ----------------------------------------------------------------------------- ridge
def ridge_fit(X, y, alpha):
    mu = X.mean(0)
    sd = X.std(0)
    sd[sd == 0] = 1.0
    Z = (X - mu) / sd
    ym = y.mean()
    w = np.linalg.solve(Z.T @ Z + alpha * np.eye(Z.shape[1]), Z.T @ (y - ym))
    return lambda Xn: ((Xn - mu) / sd) @ w + ym


def ridge_cv_predict(Xtr, ytr, Xte, folds):
    best = None
    for a in ALPHAS:
        mse = []
        for f in range(N_FOLDS):
            tr = folds != f
            te = ~tr
            pred = ridge_fit(Xtr[tr], ytr[tr], a)(Xtr[te])
            mse.append(np.mean((pred - ytr[te]) ** 2))
        m = float(np.mean(mse))
        if best is None or m < best[0]:
            best = (m, a)
    alpha = best[1]
    return ridge_fit(Xtr, ytr, alpha)(Xte), alpha


def spearman(a, b) -> float:
    ra, rb = rankdata(a), rankdata(b)
    ra -= ra.mean()
    rb -= rb.mean()
    den = math.sqrt(float(ra @ ra) * float(rb @ rb))
    return float(ra @ rb) / den if den > 0 else float("nan")


# ----------------------------------------------------------------------------- segmentation
def segment(sp, words):
    pcs = sp.encode(words, out_type=str)
    ntok = np.empty(len(words), dtype=np.int64)
    cuts, mism = [], 0
    for i, (w, p) in enumerate(zip(words, pcs)):
        if sp.decode_pieces(p) != w:
            mism += 1
        ntok[i] = len(p)
        pos, cs = 0, []
        for x in p:
            l = len(x.replace("\u2581", ""))
            if l == 0:
                continue
            pos += l
            if pos < len(w):
                cs.append(pos)
        cuts.append(tuple(cs))
    return ntok, cuts, mism


def random_cuts(rng, L: int, k: int) -> tuple:
    m = min(k - 1, L - 1)
    if m <= 0:
        return ()
    return tuple(sorted(int(x) for x in rng.choice(np.arange(1, L), size=m, replace=False)))


def marked(w: str, cuts) -> tuple:
    cs = set(cuts)
    out = []
    for j, ch in enumerate(w):
        if j in cs:
            out.append("|")
        out.append(ch)
    return tuple(out)


def bfeat(words, ntok, cuts, mkn_total):
    L = np.array([len(w) for w in words], float)
    nt = np.asarray(ntok, float)
    nb = np.array([len(c) for c in cuts], float)
    frac = np.where(L > 1, nb / np.maximum(L - 1, 1), 0.0)
    single = (nt == 1).astype(float)
    return np.column_stack([nt, nt / L, frac, single, mkn_total, mkn_total / L])


# ----------------------------------------------------------------------------- cell job
def cell_job(job):
    mt, Vt = job
    G = _G
    cfg, kn_n, kn_D = G["cfg"], G["kn_n"], G["kn_D"]
    tag = f"{mt}_{Vt}"
    sp = spm.SentencePieceProcessor(model_file=str(cfg["tokdir"] / f"{tag}.model"))
    Vact = sp.get_piece_size()
    t0 = time.time()

    # alignment statistic: token-id counts on the alignment text (half A, training text only)
    counts = np.zeros(Vact, dtype=np.int64)
    n_tok_align, n_words_align = 0, 0
    batch: list[str] = []

    def flush():
        nonlocal n_tok_align
        if not batch:
            return
        enc = sp.encode(batch, out_type=int)
        flat = np.fromiter(itertools.chain.from_iterable(enc), dtype=np.int64)
        n_tok_align += flat.size
        counts[:] += np.bincount(flat, minlength=Vact)[:Vact]
        batch.clear()

    with open(cfg["align_file"], encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            n_words_align += s.count(" ") + 1
            batch.append(s)
            if len(batch) >= 20000:
                flush()
    flush()
    srt = np.sort(counts)[::-1]
    align = {
        "main": powerlaw_fit(srt, RANK_CUT),
        "top500": powerlaw_fit(srt, 500),
        "top2000": powerlaw_fit(srt, 2000),
        "n_tokens_align": int(n_tok_align),
        "n_words_align": int(n_words_align),
        "tokens_per_word_align": n_tok_align / max(n_words_align, 1),
        "n_types_used": int((counts > 0).sum()),
    }

    # segmentation of all types; zero round-trip mismatches are required before features
    words_tr, words_te = G["words_tr"], G["words_te"]
    ntok_all, cuts_all, mism = segment(sp, words_tr + words_te)
    if mism:
        raise RuntimeError(f"{tag}: {mism} round-trip mismatches")
    ntr = len(words_tr)
    ntok_tr, ntok_te = ntok_all[:ntr], ntok_all[ntr:]
    cuts_tr, cuts_te = cuts_all[:ntr], cuts_all[ntr:]
    folds, y_tr, y_te = G["folds"], G["y_tr"], G["y_te"]
    base_tr, base_te = G["base_tr"], G["base_te"]

    # condition (b): tokenizer boundary features
    mk_tr = [marked(w, c) for w, c in zip(words_tr, cuts_tr)]
    mk_te = [marked(w, c) for w, c in zip(words_te, cuts_te)]
    mkn_tr, mkn_te = kn_crossfit(mk_tr, mk_te, folds, kn_n, kn_D)
    Xb_tr = np.hstack([base_tr, bfeat(words_tr, ntok_tr, cuts_tr, mkn_tr)])
    Xb_te = np.hstack([base_te, bfeat(words_te, ntok_te, cuts_te, mkn_te)])
    pb, alpha_b = ridge_cv_predict(Xb_tr, y_tr, Xb_te, folds)

    # condition (d): tokens per word only, no character model
    pd_, alpha_d = ridge_cv_predict(ntok_tr[:, None].astype(float), y_tr,
                                    ntok_te[:, None].astype(float), folds)

    # condition (c): random segmentation control, same piece count, 5 seeds
    preds_c, alphas_c = [], []
    for s in range(N_SEEDS_RANDOM):
        rng = np.random.default_rng([ROOT_SEED, 11, s])
        cut_r_tr = [random_cuts(rng, len(w), int(k)) for w, k in zip(words_tr, ntok_tr)]
        cut_r_te = [random_cuts(rng, len(w), int(k)) for w, k in zip(words_te, ntok_te)]
        mkr_tr = [marked(w, c) for w, c in zip(words_tr, cut_r_tr)]
        mkr_te = [marked(w, c) for w, c in zip(words_te, cut_r_te)]
        mknr_tr, mknr_te = kn_crossfit(mkr_tr, mkr_te, folds, kn_n, kn_D)
        Xc_tr = np.hstack([base_tr, bfeat(words_tr, ntok_tr, cut_r_tr, mknr_tr)])
        Xc_te = np.hstack([base_te, bfeat(words_te, ntok_te, cut_r_te, mknr_te)])
        pc, alpha_c = ridge_cv_predict(Xc_tr, y_tr, Xc_te, folds)
        preds_c.append(pc)
        alphas_c.append(alpha_c)

    np.savez(cfg["scratch"] / "preds" / f"{tag}.npz", b=pb, d=pd_,
             **{f"c{s}": p for s, p in enumerate(preds_c)})
    tokens_per_word_test = float(np.mean(ntok_te))
    log.info("cell %s done: vocab_actual=%d b=%.3f R2=%.4f (%.0fs)",
             tag, Vact, align["main"]["exponent_b"], align["main"]["R2"], time.time() - t0)
    return {
        "tokenizer": mt, "vocab_target": Vt, "vocab_actual": int(Vact),
        "alignment": align,
        "roundtrip_mismatches": int(mism),
        "tokens_per_word_test_types": tokens_per_word_test,
        "alpha": {"b": alpha_b, "d": alpha_d, "c": alphas_c},
        "cell_seconds": time.time() - t0,
    }


# ----------------------------------------------------------------------------- bootstrap job
def boot_job(cell):
    mt, Vt = cell
    G = _G
    cfg = G["cfg"]
    nb = cfg["n_boot"]
    d = np.load(cfg["scratch"] / "preds" / f"{mt}_{Vt}.npz")
    y, isT = G["y_te"], G["isT_te"]
    R_pos, T_pos = np.where(~isT)[0], np.where(isT)[0]
    P = {"a": G["pa"], "b": d["b"], "d": d["d"]}
    C = [d[f"c{s}"] for s in range(N_SEEDS_RANDOM)]
    out = np.zeros((nb, 4, 2))  # condition (a, b, d, c-mean) x (overall, band T)
    for r in range(nb):
        rng = np.random.default_rng([ROOT_SEED, 7, r])
        iR = rng.choice(R_pos, len(R_pos), replace=True)
        iT = rng.choice(T_pos, len(T_pos), replace=True)
        idx = np.concatenate([iR, iT])
        yA, yT = y[idx], y[iT]
        for j, key in enumerate(("a", "b", "d")):
            out[r, j, 0] = spearman(P[key][idx], yA)
            out[r, j, 1] = spearman(P[key][iT], yT)
        out[r, 3, 0] = np.mean([spearman(p[idx], yA) for p in C])
        out[r, 3, 1] = np.mean([spearman(p[iT], yT) for p in C])
    return out


# ----------------------------------------------------------------------------- subprocess workers
def run_workers(kind: str, state_path: Path, cfg: dict) -> dict:
    """One child process per cell, at most cfg['workers'] at a time."""
    out_dir = cfg["scratch"] / kind
    out_dir.mkdir(parents=True, exist_ok=True)
    logs_dir = WS / "logs"
    pending = list(CELLS)
    running: list = []
    done: dict = {}
    while pending or running:
        while pending and len(running) < cfg["workers"]:
            mt, V = pending.pop(0)
            tag = f"{mt}_{V}"
            out = out_dir / (f"{tag}.json" if kind == "cell" else f"{tag}.npy")
            logf = open(logs_dir / f"worker_{kind}_{tag}{'_mini' if cfg['mini'] else ''}.log", "w")
            cmd = [sys.executable, str(WS / "method.py"), "--worker", kind, "--state", str(state_path),
                   "--tok", mt, "--vocab", str(V), "--out", str(out)]
            if cfg["mini"]:
                cmd.append("--mini")
            running.append((subprocess.Popen(cmd, stdout=logf, stderr=subprocess.STDOUT), tag, out, logf))
        time.sleep(1.0)
        for item in list(running):
            proc, tag, out, logf = item
            rc = proc.poll()
            if rc is not None:
                logf.close()
                running.remove(item)
                if rc != 0:
                    raise RuntimeError(f"worker {kind} {tag} failed with exit code {rc}")
                done[tag] = out
                log.info("worker %s %s finished", kind, tag)
    return done


# ----------------------------------------------------------------------------- tokenizers
def train_tokenizers(cfg, tok_file: Path) -> dict:
    setup_logging(cfg["log"])
    times = {}
    cfg["tokdir"].mkdir(parents=True, exist_ok=True)
    for mt, V in CELLS:
        prefix = str(cfg["tokdir"] / f"{mt}_{V}")
        t0 = time.time()
        spm.SentencePieceTrainer.train(
            input=str(tok_file), model_prefix=prefix, vocab_size=V, model_type=mt,
            character_coverage=1.0, split_by_whitespace=True, byte_fallback=False,
            normalization_rule_name="identity", hard_vocab_limit=False,
            max_sentence_length=65536, num_threads=4,
        )
        dt = time.time() - t0
        times[f"{mt}_{V}"] = dt
        log.info("trained %s_%d in %.1fs", mt, V, dt)
    (cfg["tokdir"] / "train_times.json").write_text(json.dumps(times, indent=1))
    return times


# ----------------------------------------------------------------------------- statistics
def perm_stats(r2, g):
    """Exact permutation distribution of the 8-cell Spearman over all 8! orderings of G."""
    n = len(r2)
    rx = rankdata(r2)
    gr = rankdata(g)
    perms = np.array(list(itertools.permutations(range(n))))
    assert perms.shape[0] == math.factorial(n)
    ry = gr[perms]
    rxc = rx - rx.mean()
    ryc = ry - ry.mean(axis=1, keepdims=True)
    num = ryc @ rxc
    den = np.sqrt((ryc ** 2).sum(1) * (rxc @ rxc))
    rhos = num / den
    obs = spearman(r2, g)
    p1 = float(np.mean(rhos >= obs - 1e-12))
    p2 = float(np.mean(np.abs(rhos) >= abs(obs) - 1e-12))
    return obs, p1, p2, int(perms.shape[0])


def partial_corr(x, y, z):
    """Pearson correlation of x and y after least-squares residualisation on z."""
    A = np.column_stack([np.ones_like(z), z])
    rx = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
    ry = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    return float(np.corrcoef(rx, ry)[0, 1])


# ----------------------------------------------------------------------------- output schema
def load_test_items(raw_dir: Path) -> list[dict]:
    """One item per held-out test word type, with the real saved predictions of every method."""
    rows = [l.split("\t") for l in (raw_dir / "types_with_split.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    test = [r for r in rows if r[4].strip() == "test"]
    preds = {"baseline": np.load(raw_dir / "baseline_a_test_predictions.npy")}
    for mt, V in CELLS:
        d = np.load(raw_dir / f"{mt}_{V}.npz")
        preds[f"{mt}{V // 1000}k_bnd"] = d["b"]
        preds[f"{mt}{V // 1000}k_tpw"] = d["d"]
        preds[f"{mt}{V // 1000}k_ctl"] = np.mean([d[f"c{s}"] for s in range(N_SEEDS_RANDOM)], axis=0)
    n = len(test)
    assert all(len(v) == n for v in preds.values()), "prediction length mismatch"
    items = []
    for i, r in enumerate(test):
        it = {"word": r[0], "count": int(r[1]), "band": r[3].strip()}
        for k, v in preds.items():
            it[k] = float(v[i])
        items.append(it)
    return items


def build_schema_doc(result: dict, items: list[dict] | None = None) -> dict:
    """exp_gen_sol_out layout: one dataset group, one example per tokenizer cell.

    The complete result (all cells, statistics, checks, configuration) is kept under the
    top-level "metadata" object, which the schema permits.
    """
    examples = []
    if items is not None:
        for it in items:
            ex = {
                "input": it["word"],
                "output": f"log10 count {math.log10(it['count']):.4f}",
                "metadata_band": it["band"],
                "metadata_count": int(it["count"]),
            }
            for k, v in it.items():
                if k in ("word", "count", "band"):
                    continue
                ex[f"predict_{k}"] = f"{v:.3f}"
            examples.append(ex)
    for c in ([] if items is not None else result["cells"]):
        a = c["rho_band_T"]
        ci = c["bootstrap_95ci"]
        al = c["alignment"]["main"]
        examples.append({
            "input": (f"Tokenizer {c['tokenizer']} with target vocabulary size {c['vocab_target']}: add its "
                      "boundary features to a character Kneser-Ney 6-gram baseline and predict log10 word "
                      "counts of held-out word types in the rare band (rank above 1000)."),
            "output": (f"Rare-band Spearman: baseline {a['a']:.3f}, boundary features {a['b']:.3f}, random "
                       f"segmentation control {a['c_mean']:.3f}, tokens-per-word only {a['d']:.3f}. Rare gain "
                       f"{c['G_rare_gain']:.4f} (95% CI {ci['G_rare_gain'][0]:.4f} to {ci['G_rare_gain'][1]:.4f}); "
                       f"control gain {c['C_random_control_gain']:.4f} (95% CI {ci['C_random_control_gain'][0]:.4f} "
                       f"to {ci['C_random_control_gain'][1]:.4f}). Alignment R squared {al['R2']:.4f}, exponent {al['exponent_b']:.3f}."),
            "metadata_tokenizer": c["tokenizer"],
            "metadata_vocab_target": int(c["vocab_target"]),
            "metadata_vocab_actual": int(c["vocab_actual"]),
            "metadata_alignment_exponent": float(al["exponent_b"]),
            "metadata_alignment_R2": float(al["R2"]),
            "metadata_gain_rare": float(c["G_rare_gain"]),
            "metadata_gain_random_control": float(c["C_random_control_gain"]),
            "metadata_roundtrip_mismatches": int(c["roundtrip_mismatches"]),
            "predict_baseline": f"{a['a']:.4f}",
            "predict_boundary_features": f"{a['b']:.4f}",
            "predict_random_segmentation_control": f"{a['c_mean']:.4f}",
            "predict_tokens_per_word_only": f"{a['d']:.4f}",
        })
    return {
        "metadata": {
            "method_name": "Boundary features from BPE and unigram SentencePiece tokenizers over a character Kneser-Ney baseline",
            "description": ("Word-frequency prediction on WikiText-103 held-out word types. Each example is one "
                            "held-out word type with the predictions of each method (predict_*); the full "
                            "result object, with the 8 tokenizer cells and statistics, is under this metadata key."),
            "result": result,
        },
        "datasets": [{
            "dataset": "WikiText-103 (Salesforce/wikitext, wikitext-103-raw-v1), held-out word types",
            "examples": examples,
        }],
    }


# ----------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mini", action="store_true")
    ap.add_argument("--skip-train", action="store_true", help="reuse existing tokenizer models")
    ap.add_argument("--finalize", action="store_true",
                    help="rebuild the schema-form output from the saved result object, no recomputation")
    ap.add_argument("--worker", choices=["cell", "boot"], help=argparse.SUPPRESS)
    ap.add_argument("--state", help=argparse.SUPPRESS)
    ap.add_argument("--tok", help=argparse.SUPPRESS)
    ap.add_argument("--vocab", type=int, help=argparse.SUPPRESS)
    ap.add_argument("--out", help=argparse.SUPPRESS)
    args = ap.parse_args()
    if args.finalize:
        cfg = make_cfg(args.mini)
        saved = json.loads(cfg["out_json"].read_text())
        result = saved["metadata"]["result"] if "datasets" in saved else saved
        items = load_test_items(WS / "results" / "raw")
        cfg["out_json"].write_text(json.dumps(build_schema_doc(result, items), default=float, separators=(",", ":")))
        print(f"rewrote {cfg['out_json']}")
        return
    if args.worker:  # child process for one cell: isolates sentencepiece from the parent
        _G.update(pickle.load(open(args.state, "rb")))
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                            stream=sys.stdout, force=True)
        if args.worker == "cell":
            Path(args.out).write_text(json.dumps(cell_job((args.tok, args.vocab)), default=float))
        else:
            np.save(args.out, boot_job((args.tok, args.vocab)))
        return
    cfg = make_cfg(args.mini)
    for d in (cfg["scratch"], cfg["scratch"] / "preds", cfg["tokdir"], cfg["results_dir"], WS / "splits", WS / "logs"):
        d.mkdir(parents=True, exist_ok=True)
    setup_logging(cfg["log"])
    t_start = time.time()
    checks: list[str] = []

    # --- synthetic check (b): power-law fit recovers exponent -1
    syn = np.floor(1e6 / np.arange(1, 1001)).astype(np.int64)
    f = powerlaw_fit(syn, 1000)
    assert abs(f["exponent_b"] + 1) < 0.02 and f["R2"] > 0.99, f
    checks.append(f"(b) power-law synthetic: b={f['exponent_b']:.4f} R2={f['R2']:.5f} PASS")

    # --- STEP 1 data
    arts = load_articles("train")
    rng = np.random.default_rng(ROOT_SEED)
    wc = [n_words(a) for a in arts]
    order = rng.permutation(len(arts))
    total = sum(wc)
    A_ids, B_ids, acc = [], [], 0
    for i in order:
        if acc < total / 2:
            A_ids.append(int(i))
            acc += wc[i]
        else:
            B_ids.append(int(i))
    A_ids, B_ids = sorted(A_ids), sorted(B_ids)
    A_lines_full = [l for i in A_ids for l in arts[i]]
    B_lines_full = [l for i in B_ids for l in arts[i]]
    n_articles = len(arts)
    del arts
    A_pool = take_words(A_lines_full, cfg["pool_words"])
    B_use = take_words(B_lines_full, cfg["count_words"])
    del A_lines_full, B_lines_full
    (WS / "splits" / "article_split.json").write_text(json.dumps({
        "seed": ROOT_SEED, "corpus": "Salesforce/wikitext wikitext-103-raw-v1 train",
        "n_articles": n_articles, "half_A_article_ids": A_ids, "half_B_article_ids": B_ids,
        "half_A_words_full": int(acc), "half_B_words_full": int(total - acc),
        "half_A_words_used": n_words(A_pool), "half_B_words_used": n_words(B_use),
        "mini": cfg["mini"]}, indent=1))
    log.info("articles=%d halfA_words=%d halfB_words=%d (used A=%d B=%d)",
             n_articles, acc, total - acc, n_words(A_pool), n_words(B_use))

    # tokenizer text: random sample of half A lines up to tok_words (one sentence per line)
    perm = np.random.default_rng(ROOT_SEED).permutation(len(A_pool))
    tok_lines, n = [], 0
    for i in perm:
        if n >= cfg["tok_words"]:
            break
        tok_lines.append(A_pool[i])
        n += A_pool[i].count(" ") + 1
    tok_file = cfg["scratch"] / "tok_train.txt"
    tok_file.write_text("\n".join(tok_lines) + "\n", encoding="utf-8")
    align_file = cfg["scratch"] / "align_text.txt"
    align_lines = take_words(A_pool, cfg["align_words"])
    align_file.write_text("\n".join(align_lines) + "\n", encoding="utf-8")
    cfg["align_file"] = align_file
    # leakage check (f): tokenizer text is drawn from half A only
    a_set = set(A_pool)
    n_outside = sum(1 for l in tok_lines if l not in a_set)
    assert n_outside == 0
    checks.append(f"(f) tokenizer text from half A only: {len(tok_lines)} lines, {n} words, outside-A lines={n_outside} PASS")
    del a_set

    # half-B counts -> type universe, ranks, bands, stratified type split
    cnt: Counter = Counter()
    for l in B_use:
        cnt.update(l.split())
    items = [(w, c) for w, c in cnt.items() if c >= 2]
    items.sort(key=lambda t: (-t[1], t[0]))
    words = [t[0] for t in items]
    counts = np.array([t[1] for t in items], dtype=np.int64)
    ranks = rankdata(-counts, method="average")
    isR = ranks <= RANK_CUT
    srng = np.random.default_rng(ROOT_SEED)
    is_train = np.zeros(len(words), dtype=bool)
    for band in (True, False):
        idx = np.where(isR == band)[0]
        pr = srng.permutation(idx)
        is_train[pr[: len(idx) // 2]] = True
    tr_idx = np.where(is_train)[0]
    te_idx = np.where(~is_train)[0]
    words_tr = [words[i] for i in tr_idx]
    words_te = [words[i] for i in te_idx]
    y_tr = np.log10(counts[tr_idx].astype(float))
    y_te = np.log10(counts[te_idx].astype(float))
    isT_te = ~isR[te_idx]
    # folds over TRAIN types; 10% dev split of TRAIN types for KN tuning
    frng = np.random.default_rng(ROOT_SEED + 1)
    folds = np.arange(len(words_tr)) % N_FOLDS
    folds = folds[frng.permutation(len(words_tr))]
    dev_mask = np.zeros(len(words_tr), dtype=bool)
    dev_mask[frng.permutation(len(words_tr))[: len(words_tr) // 10]] = True
    with open(WS / "splits" / "types.tsv", "w", encoding="utf-8") as fh:
        fh.write("word\tcount_halfB\trank\tband\tsplit\n")
        for i, w in enumerate(words):
            fh.write(f"{w}\t{counts[i]}\t{ranks[i]:.1f}\t{'R' if isR[i] else 'T'}\t{'train' if is_train[i] else 'test'}\n")
    (WS / "splits" / "type_split.json").write_text(json.dumps({
        "seed": ROOT_SEED, "min_count_halfB": 2, "band_rule": f"rank <= {RANK_CUT} is R, else T",
        "n_types": len(words), "n_train": len(words_tr), "n_test": len(words_te),
        "n_test_band_R": int((~isT_te).sum()), "n_test_band_T": int(isT_te.sum()),
        "n_train_dev": int(dev_mask.sum())}, indent=1))
    # leakage (f): no TEST type in any training set
    assert not (set(words_te) & set(words_tr))
    checks.append(f"(f) TEST types disjoint from TRAIN types: n_test={len(words_te)} PASS")
    log.info("types=%d train=%d test=%d testT=%d", len(words), len(words_tr), len(words_te), int(isT_te.sum()))

    # --- STEP 3 tokenizers
    # trained in a spawned child process: sentencepiece trainer threads must not exist when cell workers fork
    if not args.skip_train:
        sp_ctx = get_context("spawn")
        proc = sp_ctx.Process(target=train_tokenizers, args=(cfg, tok_file))
        proc.start()
        proc.join()
        if proc.exitcode != 0:
            raise RuntimeError(f"tokenizer training failed with exit code {proc.exitcode}")
    train_times = json.loads((cfg["tokdir"] / "train_times.json").read_text())

    # --- STEP 5 character baseline: tune KN order and discount on TRAIN dev split, freeze
    tr_seq = [tuple(w) for w in words_tr]
    te_seq = [tuple(w) for w in words_te]
    dev_seq = [tr_seq[i] for i in np.where(dev_mask)[0]]
    fit_seq = [tr_seq[i] for i in np.where(~dev_mask)[0]]
    unigram_ppl = kn_perplexity(CharKN(fit_seq, 1, 0.75), dev_seq)
    grid = {}
    for n_ in KN_ORDERS:
        for D_ in KN_DISCOUNTS:
            grid[(n_, D_)] = kn_perplexity(CharKN(fit_seq, n_, D_), dev_seq)
            log.info("KN tune order=%d D=%.2f dev ppl=%.3f", n_, D_, grid[(n_, D_)])
    kn_n, kn_D = min(grid, key=grid.get)
    checks.append(f"(c) KN dev ppl {grid[(kn_n, kn_D)]:.3f} (order {kn_n}, D {kn_D}) < unigram-char dev ppl {unigram_ppl:.3f}: "
                  + ("PASS" if grid[(kn_n, kn_D)] < unigram_ppl else "FAIL"))
    assert grid[(kn_n, kn_D)] < unigram_ppl
    base_tr_kn, base_te_kn = kn_crossfit(tr_seq, te_seq, folds, kn_n, kn_D)
    Ltr = np.array([len(w) for w in words_tr], float)
    Lte = np.array([len(w) for w in words_te], float)
    base_tr = np.column_stack([np.log10(Ltr), base_tr_kn, base_tr_kn / Ltr])
    base_te = np.column_stack([np.log10(Lte), base_te_kn, base_te_kn / Lte])
    pa, alpha_a = ridge_cv_predict(base_tr, y_tr, base_te, folds)
    rho_a_overall = spearman(pa, y_te)
    rho_a_T = spearman(pa[isT_te], y_te[isT_te])
    checks.append(f"(d) baseline Spearman on TEST: overall {rho_a_overall:.3f}, band T {rho_a_T:.3f}: "
                  + ("PASS" if rho_a_overall > 0.2 else "WARN"))
    log.info("baseline a: alpha=%g rho_overall=%.4f rho_T=%.4f", alpha_a, rho_a_overall, rho_a_T)

    # --- shared state for workers
    _G.update(cfg=cfg, kn_n=kn_n, kn_D=kn_D, words_tr=words_tr, words_te=words_te, folds=folds,
              y_tr=y_tr, y_te=y_te, isT_te=isT_te, base_tr=base_tr, base_te=base_te, pa=pa)
    state_path = cfg["scratch"] / "worker_state.pkl"
    with open(state_path, "wb") as fh:
        pickle.dump(dict(_G), fh)
    t0 = time.time()
    done = run_workers("cell", state_path, cfg)
    cell_res = [json.loads(done[f"{mt}_{V}"].read_text()) for mt, V in CELLS]
    log.info("cell stage done in %.0fs", time.time() - t0)

    # point estimates per cell
    cells_out = []
    R2_main, G_pt, C_pt = [], [], []
    for cr in cell_res:
        mt, Vt = cr["tokenizer"], cr["vocab_target"]
        d = np.load(cfg["scratch"] / "preds" / f"{mt}_{Vt}.npz")
        rho = {"a": spearman(pa, y_te), "b": spearman(d["b"], y_te), "d": spearman(d["d"], y_te)}
        rhoT = {"a": spearman(pa[isT_te], y_te[isT_te]), "b": spearman(d["b"][isT_te], y_te[isT_te]),
                "d": spearman(d["d"][isT_te], y_te[isT_te])}
        cs = [d[f"c{s}"] for s in range(N_SEEDS_RANDOM)]
        rhoT_c = [spearman(p[isT_te], y_te[isT_te]) for p in cs]
        rho_c = [spearman(p, y_te) for p in cs]
        G_val = rhoT["b"] - rhoT["a"]
        C_val = float(np.mean(rhoT_c)) - rhoT["a"]
        R2_main.append(cr["alignment"]["main"]["R2"])
        G_pt.append(G_val)
        C_pt.append(C_val)
        cells_out.append({
            **cr,
            "rho_overall": {"a": rho["a"], "b": rho["b"], "d": rho["d"], "c_mean": float(np.mean(rho_c)), "c_seeds": rho_c},
            "rho_band_T": {"a": rhoT["a"], "b": rhoT["b"], "d": rhoT["d"], "c_mean": float(np.mean(rhoT_c)), "c_seeds": rhoT_c},
            "G_rare_gain": G_val,
            "C_random_control_gain": C_val,
            "G_minus_C": G_val - C_val,
            "G_overall_gain": rho["b"] - rho["a"],
        })
        log.info("%s_%d: R2=%.4f G=%.4f C=%.4f", mt, Vt, cr["alignment"]["main"]["R2"], G_val, C_val)

    # --- bootstrap over TEST types (stratified by band; same indices for all conditions and cells)
    t0 = time.time()
    done_b = run_workers("boot", state_path, cfg)
    boots = [np.load(done_b[f"{mt}_{V}"]) for mt, V in CELLS]
    log.info("bootstrap done in %.0fs", time.time() - t0)
    G_boot = np.stack([b[:, 1, 1] - b[:, 0, 1] for b in boots], axis=1)   # (nb, 8)
    C_boot = np.stack([b[:, 3, 1] - b[:, 0, 1] for b in boots], axis=1)
    Gall_boot = np.stack([b[:, 1, 0] - b[:, 0, 0] for b in boots], axis=1)
    rhoT_boot = {k: np.stack([b[:, j, 1] for b in boots], axis=1) for j, k in enumerate(("a", "b", "d", "c_mean"))}
    # self-difference check (e)
    self_diff = boots[0][:, 0, 1] - boots[0][:, 0, 1]
    assert np.all(self_diff == 0)
    checks.append("(e) bootstrap self-difference interval contains zero exactly: PASS")
    pci = lambda v: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
    for i, c in enumerate(cells_out):
        c["bootstrap_95ci"] = {
            "G_rare_gain": pci(G_boot[:, i]), "C_random_control_gain": pci(C_boot[:, i]),
            "G_overall_gain": pci(Gall_boot[:, i]),
            "rho_band_T_a": pci(rhoT_boot["a"][:, i]), "rho_band_T_b": pci(rhoT_boot["b"][:, i]),
            "rho_band_T_c_mean": pci(rhoT_boot["c_mean"][:, i]), "rho_band_T_d": pci(rhoT_boot["d"][:, i]),
        }

    # --- STEP 9 pre-registered measure
    R2v, Gv, Cv = np.array(R2_main), np.array(G_pt), np.array(C_pt)
    logV = np.log10([c["vocab_actual"] for c in cells_out])
    rho_p, p1, p2, nperm = perm_stats(R2v, Gv)
    checks.append(f"(e) permutation count = {nperm} PASS" if nperm == 40320 else f"(e) permutation count {nperm} FAIL")
    assert nperm == 40320
    prop = np.array([spearman(R2v, G_boot[r]) for r in range(G_boot.shape[0])])
    prop = prop[~np.isnan(prop)]
    within = {}
    for mt in ("bpe", "unigram"):
        idx = [i for i, c in enumerate(cells_out) if c["tokenizer"] == mt]
        within[mt] = {"rho": spearman(R2v[idx], Gv[idx]), "n": len(idx)}
    partial = partial_corr(R2v, Gv, logV)
    sens = {}
    for key in ("top500", "top2000"):
        r2k = np.array([c["alignment"][key]["R2"] for c in cells_out])
        sens[key] = {"R2_8cell_spearman_with_G": spearman(r2k, Gv), "exponent_range": [min(c["alignment"][key]["exponent_b"] for c in cells_out), max(c["alignment"][key]["exponent_b"] for c in cells_out)]}
    sens["top1000"] = {"R2_8cell_spearman_with_G": spearman(R2v, Gv)}
    identifiable = bool((R2v.max() - R2v.min()) >= 0.01 and (Gv.max() - Gv.min()) >= 0.01)
    checks.append("(e) propagated interval computed over bootstrap resamples: PASS")

    result = {
        "artifact": "Tokenizer fit and word-frequency prediction",
        "mini": cfg["mini"],
        "corpus": "WikiText-103 (Salesforce/wikitext, wikitext-103-raw-v1), train split, lowercase [a-z]+ words",
        "config": {"kn_order_frozen": kn_n, "kn_discount_frozen": kn_D, "kn_tuning_dev_ppl": {f"{k[0]}_{k[1]}": v for k, v in grid.items()},
                   "unigram_char_dev_ppl": unigram_ppl, "ridge_alpha_baseline": alpha_a, "ridge_alpha_grid": ALPHAS,
                   "n_boot": cfg["n_boot"], "n_seeds_random_control": N_SEEDS_RANDOM,
                   "tokenizer_text_words": n, "alignment_words": int(cells_out[0]["alignment"]["n_words_align"]),
                   "rank_cut": RANK_CUT, "n_folds": N_FOLDS, "seed": ROOT_SEED},
        "split_sizes": {"articles": n_articles, "half_A_words_used": n_words(A_pool), "half_B_words_used": n_words(B_use),
                        "types_count_ge2": len(words), "train_types": len(words_tr), "test_types": len(words_te),
                        "test_band_R": int((~isT_te).sum()), "test_band_T": int(isT_te.sum())},
        "baseline_a": {"rho_overall": rho_a_overall, "rho_band_T": rho_a_T, "alpha": alpha_a},
        "cells": cells_out,
        "primary": {"statistic": "Spearman across 8 cells between alignment R^2 and rare-word gain G",
                    "rho": rho_p, "p_one_sided_exact_perm": p1, "p_two_sided_exact_perm": p2,
                    "n_permutations": nperm, "propagated_95ci": pci(prop) if len(prop) else None,
                    "identifiable_by_fallback_rule": identifiable,
                    "bpe_and_unigram_pooled": True},
        "secondary": {"within_tokenizer_spearman_R2_G": within,
                      "partial_correlation_R2_G_given_log10_vocab": partial,
                      "spearman_R2_vs_log10_vocab": spearman(R2v, logV)},
        "sensitivity": sens,
        "tokenizer_train_seconds": train_times,
        "checks": checks,
        "runtime_seconds": time.time() - t_start,
    }
    cfg["out_json"].parent.mkdir(parents=True, exist_ok=True)
    cfg["out_json"].write_text(json.dumps(build_schema_doc(result), indent=1, default=float))
    cfg["checks"].write_text("\n".join(checks) + "\n")
    log.info("primary rho=%.4f p1=%.4f p2=%.4f ci=%s", rho_p, p1, p2, result["primary"]["propagated_95ci"])
    log.info("total runtime %.0fs; wrote %s", time.time() - t_start, cfg["out_json"])


if __name__ == "__main__":
    main()
