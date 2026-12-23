#!/usr/bin/env python3
"""Gutenberg replication of the tokenizer frequency test (BPE vs unigram).

Stages: reserve -> Gutenberg counts -> WikiText counts -> tokenizer text
(WikiText half A, Gutenberg rare-band words removed) -> sentencepiece BPE and
unigram -> segmentation -> interpolated character Kneser-Ney 5-gram -> ridge
predictors (C0..C4) -> Spearman + paired bootstrap over rare types -> decision.

Usage:
  .venv/bin/python method.py --mode full                # the pre-registered run
  .venv/bin/python method.py --mode small --out DIR     # 5-book pipeline check
"""
from __future__ import annotations

import argparse
import csv
import gc
import gzip
import io
import json
import math
import pickle
import random
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import sentencepiece as spm
from loguru import logger
from scipy.stats import rankdata

WS = Path(__file__).resolve().parent
GUT_CATALOGUE_URL = "https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz"
GUT_URLS = [
    "https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt",
    "https://www.gutenberg.org/files/{i}/{i}-0.txt",
]
HF_WIKI = "https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1/{f}"
WIKI_FILES = ["train-00000-of-00002.parquet", "train-00001-of-00002.parquet"]

TOKEN_RE = re.compile(r"[a-z]{2,}")          # token rule, applied to lowercased text
LETTER_RUN_RE = re.compile(r"[A-Za-z]+")     # same token rule, for word-level removal
HEADER_RE = re.compile(r"^= [^=].* =$")      # WikiText article title line
START_RE = re.compile(r"^\*\*\*\s*START OF (THE |THIS )?PROJECT GUTENBERG.*$", re.M)
END_RE = re.compile(r"^\*\*\*\s*END OF (THE |THIS )?PROJECT GUTENBERG.*$", re.M)

RARE_RANK = 1000          # rare band = Gutenberg types with rank beyond 1000
MIN_COUNT = 3             # types kept need count >= 3
GAP_POS = 19              # boundary gap positions 1..19
KN_ORDER = 5
ALPHA_GRID = [0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
N_FOLDS = 5
DECISION_BAR = 0.02

PREREGISTERED_RULE = (
    "Cell passes if Spearman(C3 unigram) - Spearman(C3 BPE) >= +0.02 at that vocabulary size "
    "AND the 95% paired-bootstrap percentile interval lower bound of that difference is > 0. "
    "Overall confirmed only if both cells (8000, 16000) pass, the sign is the same, and "
    "gain over random cuts (C3 minus mean-over-seeds C4) is positive for both tokenizers in both cells "
    "(point estimate). Otherwise report exactly what was found, including a null or negative sign. "
    "The sanity check on common words is a diagnostic, not a gate."
)


def setup_logging(out_dir: Path) -> None:
    logger.remove()
    logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss} | {level} | {message}")
    logger.add(out_dir / "logs" / "run.log", level="DEBUG", rotation="50 MB")


def http_get(url: str, retries: int = 4, timeout: int = 180) -> bytes | None:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-pipeline/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as exc:  # network errors are retried, then reported by the caller
            logger.warning(f"GET failed ({attempt + 1}/{retries}) {url}: {exc}")
            time.sleep(2 * (attempt + 1))
    return None


# ----------------------------------------------------------------- stage 1: reserve
def strip_gutenberg(text: str) -> tuple[str, bool]:
    """Keep only the text between the START and END marker lines. Returns (text, markers_found)."""
    found = False
    m = START_RE.search(text)
    if m:
        text, found = text[m.end():], True
    m = END_RE.search(text)
    if m:
        text = text[: m.start()]
    return text, found


def build_reserve(n_books: int, scratch: Path, out_dir: Path) -> dict[int, str]:
    cat_path = scratch / "pg_catalog.csv.gz"
    if not cat_path.exists() or cat_path.stat().st_size == 0:
        data = http_get(GUT_CATALOGUE_URL)
        if data is None:
            raise RuntimeError("Gutenberg catalogue unavailable; see fallback plan")
        cat_path.write_bytes(data)
    rows = csv.DictReader(io.StringIO(gzip.decompress(cat_path.read_bytes()).decode("utf-8", "replace")))
    pool = sorted({int(r["Text#"]) for r in rows if r["Language"] == "en" and r["Type"] == "Text"})
    logger.info(f"Gutenberg English Text pool: {len(pool)} ids")

    rng = random.Random(0)
    draw = rng.sample(pool, n_books)
    draw_set = set(draw)
    rest = [x for x in rng.sample(pool, len(pool)) if x not in draw_set]  # spare ids, in order
    candidates = draw + rest

    books: dict[int, str] = {}
    failed, markerless = [], []
    clean_dir = scratch / "gutenberg_clean"
    clean_dir.mkdir(parents=True, exist_ok=True)
    for bid in candidates:
        if len(books) >= n_books:
            break
        path = clean_dir / f"{bid}.txt"
        if path.exists() and path.stat().st_size > 0:
            books[bid] = path.read_text(encoding="utf-8")
            continue
        raw = None
        for tmpl in GUT_URLS:
            raw = http_get(tmpl.format(i=bid), retries=2)
            if raw:
                break
        if not raw:
            failed.append(bid)
            continue
        text = raw.decode("utf-8", "replace").lstrip("\ufeff")
        text, found = strip_gutenberg(text)
        if not found:
            markerless.append(bid)
        path.write_text(text, encoding="utf-8")
        books[bid] = text
        time.sleep(0.5)
    if len(books) < n_books:
        raise RuntimeError(f"only {len(books)} of {n_books} books downloaded")
    reserve = {
        "description": (
            "NEW public-domain reserve drawn for this artifact (not the reserve of the earlier round). "
            "Pool: Project Gutenberg catalogue rows with Language == 'en' and Type == 'Text', sorted by id; "
            f"draw = random.Random(0).sample(pool, {n_books}); spare ids in seeded order replace failed downloads."
        ),
        "pool_size": len(pool),
        "planned_draw": draw,
        "failed_downloads": failed,
        "ids": list(books.keys()),
        "books_without_start_marker": markerless,
    }
    (out_dir / "reserve_ids.json").write_text(json.dumps(reserve, indent=1))
    logger.info(f"reserve: {len(books)} books, failed {len(failed)}, no-marker {len(markerless)}")
    return books


# ----------------------------------------------------------------- stage 2/3: counts
def count_text(text: str) -> Counter:
    return Counter(TOKEN_RE.findall(text.lower()))


def load_wikitext_articles(scratch: Path) -> list[str]:
    wdir = scratch / "wikitext"
    wdir.mkdir(parents=True, exist_ok=True)
    paths = []
    for f in WIKI_FILES:
        p = wdir / f
        if not p.exists() or p.stat().st_size == 0:
            data = http_get(HF_WIKI.format(f=f), retries=3, timeout=600)
            if data is None:
                raise RuntimeError(f"WikiText shard unavailable: {f}")
            p.write_bytes(data)
        paths.append(p)
    articles: list[str] = []
    cur: list[str] = []
    for p in paths:
        pf = pq.ParquetFile(p)
        for batch in pf.iter_batches(batch_size=5000, columns=["text"]):
            for line in batch.column(0).to_pylist():
                line = (line or "").rstrip("\n")
                if cur and HEADER_RE.match(line.strip()):
                    articles.append("\n".join(cur))
                    cur = []
                cur.append(line)
    if cur:
        articles.append("\n".join(cur))
    logger.info(f"WikiText train: {len(articles)} articles")
    return articles


def wikitext_counter(articles: list[str], scratch: Path) -> Counter:
    cache = scratch / "wiki_counter.pkl"
    if cache.exists():
        with cache.open("rb") as fh:
            return pickle.load(fh)
    c: Counter = Counter()
    for a in articles:
        c.update(TOKEN_RE.findall(a.lower()))
    with cache.open("wb") as fh:
        pickle.dump(c, fh)
    return c


# ----------------------------------------------------------------- stage 4: tokenizer text
def write_tokenizer_text(articles, order_idx, n_half, rare: set, path: Path, max_bytes: int) -> dict:
    total = 0
    lines = 0
    removed = 0
    with path.open("w", encoding="utf-8") as fh:
        for i in order_idx[:n_half]:
            for raw in articles[i].split("\n"):
                def scrub(m: re.Match) -> str:
                    return "" if m.group(0).lower() in rare else m.group(0)

                s = LETTER_RUN_RE.sub(lambda m: scrub(m), raw)
                removed += sum(1 for m in LETTER_RUN_RE.finditer(raw) if m.group(0).lower() in rare)
                s = re.sub(r"\s{2,}", " ", s).strip()
                if not s:
                    continue
                for sent in re.split(r"(?<=\.) (?=[A-Z])", s):
                    b = (sent + "\n").encode("utf-8")
                    if total + len(b) > max_bytes:
                        return {"bytes": total, "lines": lines, "rare_occurrences_removed_so_far": removed}
                    fh.write(sent + "\n")
                    total += len(b)
                    lines += 1
    return {"bytes": total, "lines": lines, "rare_occurrences_removed_so_far": removed}


def leakage_scan(path: Path, rare: set) -> dict:
    occ = 0
    types_seen: set = set()
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            for tok in TOKEN_RE.findall(line.lower()):
                if tok in rare:
                    occ += 1
                    types_seen.add(tok)
    return {"rare_type_occurrences_in_tokenizer_text": occ, "distinct_rare_types_in_tokenizer_text": len(types_seen)}


# ----------------------------------------------------------------- stage 5: tokenizers
def train_sentencepiece(input_path: Path, learner: str, vocab: int, prefix: Path, seed: int = 0):
    base = dict(
        input=str(input_path), model_prefix=str(prefix), model_type=learner, vocab_size=vocab,
        character_coverage=1.0, input_sentence_size=400000, shuffle_input_sentence=True,
        seed_sentencepiece_size=1000000, num_threads=2, unk_id=0, bos_id=-1, eos_id=-1, pad_id=-1,
    )  # this sentencepiece build has no random_seed field; its sampling is deterministic per input
    hard = True
    try:
        spm.SentencePieceTrainer.train(**base, hard_vocab_limit=True)
    except (RuntimeError, ValueError) as exc:
        logger.warning(f"{learner}{vocab}: hard vocab limit failed ({exc}); retrying with hard_vocab_limit=False")
        hard = False
        spm.SentencePieceTrainer.train(**base, hard_vocab_limit=False)
    sp = spm.SentencePieceProcessor(model_file=f"{prefix}.model")
    return sp, sp.get_piece_size(), hard


def segment(sp, words: list[str]):
    """Return piece counts, internal cut sets (positions 1..L-1), and mismatch count."""
    n_pieces = np.zeros(len(words), dtype=np.int32)
    cuts: list[list[int]] = []
    mismatch = 0
    for j, w in enumerate(words):
        pieces = sp.encode(w, out_type=str)
        n_pieces[j] = len(pieces)
        stripped = [p.replace("\u2581", "") for p in pieces]
        if "".join(stripped) != w:
            mismatch += 1
        pos, cs = 0, set()
        for p in stripped[:-1]:
            pos += len(p)
            if 0 < pos < len(w):
                cs.add(pos)
        cuts.append(sorted(cs))
    return n_pieces, cuts, mismatch


def gap_matrix(cuts: list[list[int]]) -> np.ndarray:
    M = np.zeros((len(cuts), GAP_POS), dtype=np.float64)
    for j, cs in enumerate(cuts):
        for c in cs:
            if c <= GAP_POS:
                M[j, c - 1] = 1.0
    return M


def random_gap_matrix(words: list[str], cuts: list[list[int]], seed_key: str) -> np.ndarray:
    """Random cut positions, same count per word as the tokenizer's internal cuts."""
    rng = random.Random(seed_key)
    rcuts = []
    for w, cs in zip(words, cuts):
        k = len(cs)
        rcuts.append(sorted(rng.sample(range(1, len(w)), k)) if k else [])
    return gap_matrix(rcuts)


# ----------------------------------------------------------------- stage 7: character KN
class CharKN:
    """Interpolated Kneser-Ney character 5-gram. Words are weighted by their WikiText count."""

    V = 27  # 26 letters + end symbol '$'

    def __init__(self, words: list[str], weights: list[int]):
        N = KN_ORDER
        cnt: list[Counter] = [Counter() for _ in range(N + 1)]
        top = cnt[N]
        for w, c in zip(words, weights):
            s = "^" * (N - 1) + w + "$"
            for i in range(N - 1, len(s)):
                top[s[i - N + 1 : i + 1]] += c
        for k in range(N - 1, 0, -1):  # continuation counts for lower orders
            low = cnt[k]
            for h in cnt[k + 1]:
                low[h[1:]] += 1
        self.cnt = cnt
        self.D = [0.0] * (N + 1)
        for k in range(1, N + 1):
            vals = Counter(cnt[k].values())
            n1, n2 = vals.get(1, 0), vals.get(2, 0)
            self.D[k] = n1 / (n1 + 2 * n2) if (n1 + 2 * n2) > 0 else 0.75
        self.tot: list[Counter] = [Counter() for _ in range(N + 1)]
        self.n1p: list[Counter] = [Counter() for _ in range(N + 1)]
        for k in range(1, N + 1):
            for g, c in cnt[k].items():
                ctx = g[:-1]
                self.tot[k][ctx] += c
                self.n1p[k][ctx] += 1

    def logprob(self, w: str) -> float:
        N = KN_ORDER
        s = "^" * (N - 1) + w + "$"
        total = 0.0
        for i in range(N - 1, len(s)):
            ch = s[i]
            hist = s[i - N + 1 : i]  # length N-1
            p = 1.0 / self.V
            for k in range(1, N + 1):
                ctx = hist[N - k :] if k > 1 else ""
                tot = self.tot[k].get(ctx)
                if not tot:
                    continue
                c = self.cnt[k].get(ctx + ch, 0)
                p = max(c - self.D[k], 0.0) / tot + self.D[k] * self.n1p[k][ctx] / tot * p
            total += math.log(p)
        return total

    def score(self, w: str) -> float:
        """Mean per-letter log-probability of the word, end symbol included in the sum."""
        return self.logprob(w) / len(w)


# ----------------------------------------------------------------- stage 8: ridge
def fit_ridge(X: np.ndarray, y: np.ndarray, alpha: float):
    mu = X.mean(0)
    sd = X.std(0)
    sd[sd < 1e-12] = 1.0
    Z = (X - mu) / sd
    ym = y.mean()
    A = Z.T @ Z
    A[np.diag_indices_from(A)] += alpha
    w = np.linalg.solve(A, Z.T @ (y - ym))
    return mu, sd, ym, w


def pred_ridge(model, X: np.ndarray) -> np.ndarray:
    mu, sd, ym, w = model
    return ((X - mu) / sd) @ w + ym


def select_alpha(X: np.ndarray, y: np.ndarray, folds: np.ndarray) -> float:
    best_a, best_err = ALPHA_GRID[0], np.inf
    for a in ALPHA_GRID:
        err = 0.0
        for f in range(N_FOLDS):
            tr, te = folds != f, folds == f
            m = fit_ridge(X[tr], y[tr], a)
            err += float(((pred_ridge(m, X[te]) - y[te]) ** 2).sum())
        if err < best_err:
            best_a, best_err = a, err
    return best_a


def oof_ridge(X: np.ndarray, y: np.ndarray, folds: np.ndarray, alpha: float) -> np.ndarray:
    out = np.zeros(len(y))
    for f in range(N_FOLDS):
        tr, te = folds != f, folds == f
        out[te] = pred_ridge(fit_ridge(X[tr], y[tr], alpha), X[te])
    return out


# ----------------------------------------------------------------- stage 9: metrics
def spearman(p: np.ndarray, o: np.ndarray) -> float:
    rp, ro = rankdata(p), rankdata(o)
    return float(np.corrcoef(rp, ro)[0, 1])


def pearson_fast(x: np.ndarray, y: np.ndarray) -> float:
    xc, yc = x - x.mean(), y - y.mean()
    den = math.sqrt(float((xc * xc).sum()) * float((yc * yc).sum()))
    return float((xc * yc).sum() / den) if den > 0 else 0.0


def paired_bootstrap(arms: dict[str, np.ndarray], obs: np.ndarray, contrasts: dict, B: int, seed: int):
    """Resample rare types; the same resample indices feed every arm and every contrast."""
    rng = np.random.default_rng(seed)
    n = len(obs)
    point = {a: spearman(p, obs) for a, p in arms.items()}
    boot = {a: np.empty(B) for a in arms}
    for b in range(B):
        idx = rng.integers(0, n, n)
        ro = rankdata(obs[idx])
        for a, p in arms.items():
            boot[a][b] = pearson_fast(rankdata(p[idx]), ro)
    res = {"arms": {}, "contrasts": {}}
    for a in arms:
        lo, hi = np.percentile(boot[a], [2.5, 97.5])
        res["arms"][a] = {"spearman": point[a], "ci95": [float(lo), float(hi)]}
    for name, fn in contrasts.items():
        pt = float(fn(point))
        bd = np.asarray(fn(boot), dtype=float)
        lo, hi = np.percentile(bd, [2.5, 97.5])
        res["contrasts"][name] = {"point": pt, "ci95": [float(lo), float(hi)]}
    return res


def quantiles(vals) -> dict:
    v = np.asarray(vals, dtype=float)
    qs = [0.1, 0.25, 0.5, 0.75, 0.9, 0.99]
    return {str(q): float(np.quantile(v, q)) for q in qs} | {"n": int(v.size)}


# ----------------------------------------------------------------- main pipeline
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["full", "small"], default="full")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--scratch", type=Path, default=WS / "scratch")
    ap.add_argument("--n-books", type=int, default=None)
    ap.add_argument("--tok-mb", type=float, default=None)
    ap.add_argument("--vocabs", type=str, default=None)
    ap.add_argument("--resamples", type=int, default=None)
    ap.add_argument("--seeds", type=int, default=5)
    args = ap.parse_args()

    small = args.mode == "small"
    n_books = args.n_books or (5 if small else 50)
    tok_bytes = int((args.tok_mb or (5 if small else 50)) * 1024 * 1024)
    vocabs = [int(v) for v in (args.vocabs or ("1000" if small else "8000,16000")).split(",")]
    B = args.resamples or (200 if small else 2000)
    out = args.out or WS
    out.mkdir(parents=True, exist_ok=True)
    (out / "logs").mkdir(exist_ok=True)
    scratch = args.scratch
    scratch.mkdir(parents=True, exist_ok=True)
    setup_logging(out)
    t0 = time.time()
    random.seed(0)
    np.random.seed(0)
    deviations: list[str] = [
        "Catalogue language code is 'en' (the catalogue uses codes, not the word 'English'); the same rows were selected.",
        "Tokenizer text is written one sentence per line using a regex split on '. ' followed by a capital letter; not a trained sentence splitter.",
        "Reserve is a new draw (not the earlier round's reserve); the population claim rests on this draw.",
        "Random-cut control draws as many cut positions as the tokenizer's internal cuts per word (piece count minus one).",
        "Alpha for each ridge fit is chosen by 5-fold CV on P only, per condition and per random-cut seed.",
        "Out-of-fold ridge predictions are given for P rows; alpha is the value chosen on the full P fit.",
        "This sentencepiece build has no random_seed trainer field, so tokenizer training is not explicitly seeded; reproducibility is checked by a rerun.",
        "Scores file stores the mean prediction over the five random-cut seeds for C4; per-seed Spearman values are in method_out.json.",
    ]
    if small:
        deviations.append("SMALL MODE: 5 books, 5 MB tokenizer text, vocabulary 1000, 200 resamples. Pipeline check only, not a result.")

    # ---- 1 reserve
    books = build_reserve(n_books, scratch, out)
    gut_counts: Counter = Counter()
    for bid, text in books.items():
        gut_counts.update(count_text(text))
    G = {w: c for w, c in gut_counts.items() if c >= MIN_COUNT}
    G_order = sorted(G, key=lambda w: (-G[w], w))
    G_rank = {w: i + 1 for i, w in enumerate(G_order)}
    T = [w for w in G_order if G_rank[w] > RARE_RANK]
    T_set = set(T)
    (out / "gutenberg_counts.json").write_text(
        json.dumps({"rule": "tokens = [a-z]{2,} of lowercased text; types with count>=3; rank by count desc, ties alphabetical; rare band = rank>1000",
                    "n_books": len(books), "rare_band_size": len(T),
                    "types": [[w, G_rank[w], G[w]] for w in G_order]}))
    logger.info(f"Gutenberg: |G|={len(G)} |T|={len(T)} tokens={sum(gut_counts.values())}")
    del books
    gc.collect()

    # ---- 3 WikiText counts and predictor sets
    articles = load_wikitext_articles(scratch)
    wc = wikitext_counter(articles, scratch)
    W = {w: c for w, c in wc.items() if c >= MIN_COUNT}
    W_order = sorted(W, key=lambda w: (-W[w], w))
    W_rank = {w: i + 1 for i, w in enumerate(W_order)}
    P = sorted(w for w in W if w not in T_set)
    overlap = {
        "W_types_count_ge3": len(W),
        "T_rare_band_types": len(T),
        "W_intersect_T": sum(1 for w in T if w in W),
        "fraction_T_with_wikitext_count_0": sum(1 for w in T if wc.get(w, 0) == 0) / max(1, len(T)),
        "fraction_T_in_W": sum(1 for w in T if w in W) / max(1, len(T)),
        "P_predictor_types": len(P),
        "P_intersect_T": len(set(P) & T_set),
    }
    logger.info(f"overlap: {overlap}")
    quant = {
        "gutenberg_all_G": quantiles([G[w] for w in G_order]),
        "gutenberg_rare_T": quantiles([G[w] for w in T]),
        "wikitext_W": quantiles([W[w] for w in W_order]),
        "predictor_P": quantiles([W[w] for w in P]),
    }

    # ---- 4 tokenizer text
    rng = random.Random(0)
    order_idx = list(range(len(articles)))
    rng.shuffle(order_idx)
    n_half = len(articles) // 2
    tok_text = scratch / "tokenizer_text_halfA.txt"
    tt_info = write_tokenizer_text(articles, order_idx, n_half, T_set, tok_text, tok_bytes)
    del articles
    gc.collect()
    leak = leakage_scan(tok_text, T_set)
    assert leak["rare_type_occurrences_in_tokenizer_text"] == 0, "LEAKAGE: rare types in tokenizer text"
    tt_info.update(leak)
    logger.info(f"tokenizer text: {tt_info}")

    # ---- 5 tokenizers and 6 segmentation
    tok_stats = []
    all_words = P + T
    nP = len(P)
    seg: dict[str, dict] = {}
    for vocab in vocabs:
        for learner in ["bpe", "unigram"]:
            key = f"{learner}{vocab}"
            sp, realised, hard = train_sentencepiece(tok_text, learner, vocab, scratch / f"sp_{key}")
            if realised != vocab:
                deviations.append(f"{key}: realised vocabulary {realised} != target {vocab} (hard_vocab_limit used: {hard})")
            npc, cuts, mism = segment(sp, all_words)
            tok_stats.append({"tokenizer": key, "learner": learner, "vocab_target": vocab,
                              "vocab_realised": realised, "hard_vocab_limit": hard,
                              "segmentation_string_mismatches": mism,
                              "mean_pieces_P": float(npc[:nP].mean()), "mean_pieces_T": float(npc[nP:].mean())})
            seg[key] = {
                "pieces": npc.astype(np.float64),
                "B": gap_matrix(cuts),
                "cuts": cuts,
            }
            logger.info(f"{key}: realised={realised} hard={hard} mismatches={mism}")
            del sp
            gc.collect()

    long_share = sum(1 for w in all_words if len(w) > GAP_POS + 1) / len(all_words)

    # ---- 7 character KN: OOF for P, all-P model for T
    word_len = np.array([len(w) for w in all_words], dtype=np.float64)
    wP = np.array([W[w] for w in P], dtype=np.float64)
    folds = np.zeros(nP, dtype=np.int64)
    perm = list(range(nP))
    random.Random(0).shuffle(perm)
    for i, j in enumerate(perm):
        folds[j] = i % N_FOLDS
    kn_all = np.zeros(len(all_words))
    for f in range(N_FOLDS):
        tr_idx = [i for i in range(nP) if folds[i] != f]
        te_idx = [i for i in range(nP) if folds[i] == f]
        model = CharKN([P[i] for i in tr_idx], [int(wP[i]) for i in tr_idx])
        for i in te_idx:
            kn_all[i] = model.score(P[i])
        del model
        gc.collect()
        logger.info(f"KN fold {f} done")
    full_model = CharKN(P, [int(c) for c in wP])
    for j in range(nP, len(all_words)):
        kn_all[j] = full_model.score(all_words[j])

    # sanity diagnostic: boundary-free letter model on WikiText ranks 1..1000
    top_words = W_order[:RARE_RANK]
    p_index = {w: i for i, w in enumerate(P)}
    t_index = {w: nP + j for j, w in enumerate(T)}
    kn_top = np.array([kn_all[p_index[w]] if w in p_index else (full_model.score(w) if w not in t_index else kn_all[t_index[w]])
                       for w in top_words])
    sanity = {
        "description": "Spearman(KN score, log WikiText count) over WikiText ranks 1..1000 (diagnostic, not a gate)",
        "spearman": spearman(kn_top, np.log(np.array([W[w] for w in top_words], dtype=np.float64))),
        "n": len(top_words),
    }
    logger.info(f"sanity top-1000 KN Spearman: {sanity['spearman']:.4f}")
    del full_model
    gc.collect()

    # ---- 8 predictors
    yP = np.log(wP)
    yT = np.log(np.array([G[w] for w in T], dtype=np.float64))
    yAll = np.concatenate([yP, yT])
    kn_col = kn_all.reshape(-1, 1)
    L_col = word_len.reshape(-1, 1)
    feat_cols: dict[str, np.ndarray] = {}
    alphas: dict[str, float] = {}
    scores_cols: dict[str, np.ndarray] = {"kn": kn_all, "length": word_len}
    results: dict[str, dict] = {}

    for vocab in vocabs:
        cell = {}
        obs_T = yT
        arms: dict[str, np.ndarray] = {}
        # C0 KN only
        X0 = kn_col
        a0 = select_alpha(X0[:nP], yP, folds)
        m0 = fit_ridge(X0[:nP], yP, a0)
        arms["C0_kn"] = pred_ridge(m0, X0[nP:]).ravel()
        scores_cols[f"C0_kn_v{vocab}"] = np.concatenate([oof_ridge(X0[:nP], yP, folds, a0), arms["C0_kn"]])
        alphas[f"C0_v{vocab}"] = a0
        for learner in ["bpe", "unigram"]:
            key = f"{learner}{vocab}"
            st = seg[key]
            npieces = st["pieces"].reshape(-1, 1)
            X1 = np.hstack([L_col, npieces])
            X2 = np.hstack([kn_col, L_col, npieces])
            X3 = np.hstack([X2, st["B"]])
            # C1: length + pieces (no KN)
            a1 = select_alpha(X1[:nP], yP, folds)
            arms[f"C1_{key}"] = pred_ridge(fit_ridge(X1[:nP], yP, a1), X1[nP:]).ravel()
            scores_cols[f"C1_{key}"] = np.concatenate([oof_ridge(X1[:nP], yP, folds, a1), arms[f"C1_{key}"]])
            # C2: KN + length + pieces
            a2 = select_alpha(X2[:nP], yP, folds)
            arms[f"C2_{key}"] = pred_ridge(fit_ridge(X2[:nP], yP, a2), X2[nP:]).ravel()
            scores_cols[f"C2_{key}"] = np.concatenate([oof_ridge(X2[:nP], yP, folds, a2), arms[f"C2_{key}"]])
            # C3: C2 + boundary gaps
            a3 = select_alpha(X3[:nP], yP, folds)
            arms[f"C3_{key}"] = pred_ridge(fit_ridge(X3[:nP], yP, a3), X3[nP:]).ravel()
            scores_cols[f"C3_{key}"] = np.concatenate([oof_ridge(X3[:nP], yP, folds, a3), arms[f"C3_{key}"]])
            alphas[f"C1_{key}"], alphas[f"C2_{key}"], alphas[f"C3_{key}"] = a1, a2, a3
            # C4: C2 + random-cut gaps matched on count, one per seed
            cut_counts = [len(c) for c in st["cuts"]]
            c4_oof = []
            for s in range(args.seeds):
                R = random_gap_matrix(all_words, st["cuts"], f"rand|{key}|{s}")
                X4 = np.hstack([X2, R])
                a4 = select_alpha(X4[:nP], yP, folds)
                arms[f"C4_{key}_s{s}"] = pred_ridge(fit_ridge(X4[:nP], yP, a4), X4[nP:]).ravel()
                c4_oof.append(oof_ridge(X4[:nP], yP, folds, a4))
                alphas[f"C4_{key}_s{s}"] = a4
            scores_cols[f"C4mean_{key}"] = np.concatenate([np.mean(c4_oof, axis=0), np.mean([arms[f"C4_{key}_s{s}"] for s in range(args.seeds)], axis=0)])
            scores_cols[f"pieces_{key}"] = st["pieces"]
            logger.info(f"{key} vocab {vocab}: fits done; mean cuts={np.mean(cut_counts):.2f}")
        # ---- 9 bootstrap and contrasts
        S = args.seeds

        def c4m(prefix: str):
            return lambda D: np.mean([D[f"C4_{prefix}_s{s}"] for s in range(S)], axis=0)

        contrasts = {
            "unigram_minus_bpe_C3": lambda D, v=vocab: D[f"C3_unigram{v}"] - D[f"C3_bpe{v}"],
            "unigram_minus_bpe_C4_exploratory": lambda D, v=vocab: c4m(f"unigram{v}")(D) - c4m(f"bpe{v}")(D),
        }
        for learner in ["bpe", "unigram"]:
            key = f"{learner}{vocab}"
            contrasts[f"boundary_gain_{key}"] = lambda D, k=key: D[f"C3_{k}"] - D[f"C2_{k}"]
            contrasts[f"random_gain_{key}"] = lambda D, k=key: c4m(k)(D) - D[f"C2_{k}"]
            contrasts[f"gain_over_random_{key}"] = lambda D, k=key: D[f"C3_{k}"] - c4m(k)(D)
        # bootstrap arms: C4 seeds are separate arms, averaged inside contrasts
        boot_arms = dict(arms)
        boot = paired_bootstrap(boot_arms, yT, contrasts, B, seed=vocab)
        # Spearman of seed-averaged C4 for reporting
        for learner in ["bpe", "unigram"]:
            key = f"{learner}{vocab}"
            vals = [boot["arms"][f"C4_{key}_s{s}"]["spearman"] for s in range(S)]
            boot["arms"][f"C4_{key}_mean_over_seeds"] = {"spearman": float(np.mean(vals)), "per_seed": vals}
        cell["arms"] = boot["arms"]
        cell["contrasts"] = boot["contrasts"]
        cell["alphas"] = {k: v for k, v in alphas.items() if str(vocab) in k or k.startswith("C0")}
        d = boot["contrasts"]["unigram_minus_bpe_C3"]
        passes = d["point"] >= DECISION_BAR and d["ci95"][0] > 0
        cell["decision_pass"] = bool(passes)
        cell["decision_text"] = (f"unigram - BPE = {d['point']:+.4f}, 95% CI [{d['ci95'][0]:+.4f}, {d['ci95'][1]:+.4f}]; "
                                 f"{'PASS' if passes else 'FAIL'} (bar +0.02 and CI lower bound > 0)")
        results[f"vocab_{vocab}"] = cell
        logger.info(f"vocab {vocab}: {cell['decision_text']}")
        arms.clear()
        gc.collect()

    # ---- 10 decision
    cells_pass = all(results[f"vocab_{v}"]["decision_pass"] for v in vocabs)
    same_sign = len({np.sign(results[f"vocab_{v}"]["contrasts"]["unigram_minus_bpe_C3"]["point"]) for v in vocabs}) == 1
    random_ok = all(results[f"vocab_{v}"]["contrasts"][f"gain_over_random_{l}{v}"]["point"] > 0
                    for v in vocabs for l in ["bpe", "unigram"])
    confirmed = bool(cells_pass and same_sign and random_ok)
    decision = {
        "rule": PREREGISTERED_RULE,
        "cells_pass": {f"vocab_{v}": results[f"vocab_{v}"]["decision_pass"] for v in vocabs},
        "same_sign": bool(same_sign),
        "gain_over_random_positive_both_tokenizers_both_cells": bool(random_ok),
        "confirmed": confirmed,
        "summary": ("Confirmed under the pre-registered rule." if confirmed else
                    "Not confirmed under the pre-registered rule; reported as found."),
    }

    # ---- 11 outputs
    method_out = {
        "title": "Gutenberg replication of tokenizer frequency test",
        "mode": args.mode,
        "config": {"n_books": n_books, "tokenizer_text_bytes": tok_bytes, "vocabs": vocabs,
                   "bootstrap_resamples": B, "random_cut_seeds": args.seeds, "kn_order": KN_ORDER,
                   "kn_discounts_per_order": "fitted D = n1/(n1+2 n2) on counts of each order",
                   "gap_positions": GAP_POS, "words_longer_than_20_letters_share": long_share},
        "reserve": json.loads((out / "reserve_ids.json").read_text()),
        "overlap": overlap,
        "rank_count_quantiles": quant,
        "tokenizer_text": tt_info,
        "tokenizers": tok_stats,
        "sanity_top1000_wikitext_kn": sanity,
        "ridge_alphas": alphas,
        "results": results,
        "decision": decision,
        "preregistered_rule": PREREGISTERED_RULE,
        "deviations": deviations,
        "runtime_seconds": time.time() - t0,
    }
    # method_out.json is written below, in the schema form

    # scores file: P (out-of-fold) and T rows
    cols = list(scores_cols.keys())
    with (out / "scores_frozen_predictor.csv").open("w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["type", "population", "observed_log_count"] + cols)
        for j, w in enumerate(all_words):
            pop = "P" if j < nP else "T"
            obs = yAll[j]
            wr.writerow([w, pop, f"{obs:.6f}"] + [f"{float(scores_cols[c][j]):.6f}" for c in cols])
    write_schema_outputs(out, method_out, scores_cols, all_words, nP, G_rank, G, wc)
    logger.info(f"done in {time.time() - t0:.0f}s; decision confirmed={confirmed}")


def _truncate_strings(obj, limit: int = 200):
    if isinstance(obj, str):
        return obj[:limit]
    if isinstance(obj, dict):
        return {k: _truncate_strings(v, limit) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_truncate_strings(v, limit) for v in obj]
    return obj


def write_schema_outputs(out: Path, analysis: dict, scores_cols: dict, words: list[str], n_P: int,
                         gut_rank: dict, gut_count: dict, wiki_counts: Counter) -> None:
    """Write method_out.json (exp_gen_sol_out form), full_, mini_ and preview_method_out.json.

    Examples are the rare-band types. Predictor columns are the scores_cols keys with the
    predict_ prefix. full holds every example; mini the first three; preview the first three
    with every string cut to 200 characters.
    """
    pred_keys = [k for k in scores_cols if k.startswith(("kn", "length", "C0_", "C1_", "C2_", "C3_", "C4mean_"))]
    examples = []
    for j in range(n_P, len(words)):
        w = words[j]
        ex = {
            "input": w,
            "output": str(gut_count[w]),
            "metadata_gutenberg_rank": int(gut_rank[w]),
            "metadata_wikitext_count": int(wiki_counts.get(w, 0)),
            "metadata_observed_log_count": f"{math.log(gut_count[w]):.6f}",
        }
        for k in pred_keys:
            ex["predict_" + k] = f"{float(scores_cols[k][j]):.6f}"
        examples.append(ex)
    metadata = {
        "method_name": "Gutenberg replication of tokenizer frequency test",
        "description": ("Rare-band Gutenberg types (rank beyond 1000) scored by frozen predictors trained on WikiText "
                        "types P. Predictor fields: kn (character Kneser-Ney 5-gram), length, C0_kn_v<vocab> (character "
                        "model only), C1_<tok> (length and piece count), C2_<tok> (kn, length and piece count), "
                        "C3_<tok> (C2 plus boundary gaps), C4mean_<tok> (C2 plus random-cut gaps, mean prediction over "
                        "five seeds)."),
        "analysis": analysis,
    }
    dataset = [{"dataset": "gutenberg_rare_band_types", "examples": examples}]
    full = {"metadata": metadata, "datasets": dataset}
    mini = {"metadata": metadata, "datasets": [{"dataset": "gutenberg_rare_band_types", "examples": examples[:3]}]}
    preview = _truncate_strings(mini)
    for name, obj in [("method_out.json", full), ("full_method_out.json", full),
                      ("mini_method_out.json", mini), ("preview_method_out.json", preview)]:
        (out / name).write_text(json.dumps(obj, ensure_ascii=False))
    logger.info(f"schema outputs written: {len(examples)} examples")


if __name__ == "__main__":
    main()
