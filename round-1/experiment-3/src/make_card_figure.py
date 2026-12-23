#!/usr/bin/env python3
"""Slide figure: rare-band rank correlation per predictor, from results/method_out.json."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent
d = json.loads((BASE / "results" / "method_out.json").read_text())
S = d["metadata"]["summary_across_splits"]
labels = [
    ("Number of\npieces only", "tpw_only", "bpe"),
    ("Letter model\nonly", "char", "bpe"),
    ("Letter model +\nnumber of pieces", "char_tpw", "bpe"),
    ("Letter model +\npiece boundaries,\nbyte-pair splitter", "char_boundary", "bpe"),
    ("Letter model +\npiece boundaries,\nunigram splitter", "char_boundary", "unigram"),
]
fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
x = np.arange(len(labels))
w = 0.38
for i, V in enumerate([8000, 16000]):
    means = [S[f"{tok}_{V}_{arm}"]["spearman_rare"]["mean"] for _, arm, tok in labels]
    sds = [S[f"{tok}_{V}_{arm}"]["spearman_rare"]["sd"] for _, arm, tok in labels]
    bars = ax.bar(x + (i - 0.5) * w, means, w, yerr=sds, capsize=3,
                  label=f"Splitter vocabulary of {V:,} pieces", color=["#4C72B0", "#DD8452"][i])
    for b, m in zip(bars, means):
        ax.text(b.get_x() + b.get_width() / 2, m + 0.012, f"{m:.3f}", ha="center", fontsize=13)
ax.set_xticks(x)
ax.set_xticklabels([l for l, _, _ in labels], fontsize=12, linespacing=1.3)
ax.set_ylabel("Agreement with real word counts\n(0 = none, 1 = perfect)", fontsize=13)
ax.set_title("How well each guess ranks rare English words by how often they appear", fontsize=14)
ax.set_ylim(0, 0.5)
ax.tick_params(axis="y", labelsize=13)
ax.legend(fontsize=13, frameon=False, loc="upper right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = BASE / "card" / "figure.png"
fig.savefig(out)
print("wrote", out)
