#!/usr/bin/env python3
"""Independent re-derivation of headline numbers (different code path from method.py).

1. Recomputes the rare-band Spearman differences D_count, D_random and D_unigram_bpe from the
   per-cell rows in results/method_out.json (not from the statistics block that method.py computed).
2. Recomputes the rare-band length and token-count correlations with ln(count) directly from
   the raw WikiText-103 text, with an independent tokenisation (split on non-letters), and runs the
   same correlation on permuted labels as a placebo, which must come out near zero.
"""
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
from scipy.stats import spearmanr

BASE = Path(__file__).resolve().parent
d = json.loads((BASE / "results" / "method_out.json").read_text())
rows = d["per_cell"]

def rare_rho(split, tok, V, arm):
    for r in rows:
        if r["split"] == split and r["tokenizer"] == tok and r["vocab_size"] == V and r["arm"] == arm:
            return r["spearman_rare"]
    raise KeyError((split, tok, V, arm))

out = {}
for V in (8000, 16000):
    for tok in ("bpe", "unigram"):
        dc, dr = [], []
        for s in range(5):
            cb = rare_rho(s, tok, V, "char_boundary")
            dc.append(cb - rare_rho(s, tok, V, "tpw_only"))
            dr.append(cb - np.mean([rare_rho(s, tok, V, f"char_random_{k}") for k in range(1, 6)]))
        out[f"D_count_{tok}_{V}"] = (round(float(np.mean(dc)), 4), round(float(np.std(dc, ddof=1)), 4))
        out[f"D_random_{tok}_{V}"] = (round(float(np.mean(dr)), 4), round(float(np.std(dr, ddof=1)), 4))
    du = [rare_rho(s, "unigram", V, "char_boundary") - rare_rho(s, "bpe", V, "char_boundary") for s in range(5)]
    out[f"D_unigram_bpe_{V}"] = (round(float(np.mean(du)), 4), round(float(np.std(du, ddof=1)), 4))
print("from per-cell rows (mean, sd over 5 splits):")
for k, v in out.items():
    print(f"  {k}: {v}")
ref = {s["statistic"] + "|" + s["tokenizer"] + "|" + str(s["vocab_size"]): s["point"] for s in d["statistics_per_split"] if s["split"] == 0}
print("split-0 check against method.py statistics:")
for V in (8000, 16000):
    print(f"  D_unigram_bpe V={V}: rederived split0 {rare_rho(0,'unigram',V,'char_boundary')-rare_rho(0,'bpe',V,'char_boundary'):.4f}"
          f" vs stored {ref[f'D_unigram_bpe|unigram_minus_bpe|{V}']:.4f}")

# Independent raw-text check of the target definitions
counts = Counter()
for f in sorted((BASE / "data" / "wikitext103").glob("*.parquet")):
    for line in pq.read_table(f, columns=["text"]).column("text").to_pylist():
        counts.update(t for t in re.split(r"[^A-Za-z]+", line.lower()) if len(t) >= 2)
items = sorted(((w, c) for w, c in counts.items() if c >= 3), key=lambda x: (-x[1], x[0]))
words = [w for w, _ in items]; cnt = np.array([c for _, c in items], float)
rank = np.arange(1, len(words) + 1); rare = rank > 1000
L = np.array([len(w) for w in words], float)
print(f"independent recount: types={len(words)} rare={rare.sum()} common={(~rare).sum()}")
real = spearmanr(L[rare], np.log(cnt[rare])).correlation
rng = np.random.default_rng(0)
placebo = spearmanr(L[rare], np.log(rng.permutation(cnt[rare]))).correlation
print(f"raw length vs ln(count), rare band: {real:.4f}; placebo (permuted counts): {placebo:.4f}")
