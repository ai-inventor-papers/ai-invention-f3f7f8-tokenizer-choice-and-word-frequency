"""Independent re-derivation of headline numbers from the raw files in results/raw and results/cells.

Different code path from method.py: scipy.stats.spearmanr on raw arrays read from disk,
targets rebuilt from the per-type count table, and the 8-cell statistic computed by
enumerating orderings with scipy instead of the vectorised permutation in method.py.
"""
import itertools, json, sys
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "results" / "raw"
CELLS = [(mt, v) for mt in ("bpe", "unigram") for v in (4000, 8000, 16000, 32000)]

# test rows of the type table, in file order (same order as the test arrays)
rows = [l.rstrip("\n").split("\t") for l in (RAW / "types_with_split.tsv").read_text(encoding="utf-8").splitlines()[1:]]
test = [r for r in rows if r[4] == "test"]
y = np.log10(np.array([float(r[1]) for r in test]))
isT = np.array([r[3] == "T" for r in test])
pa = np.load(RAW / "baseline_a_test_predictions.npy")
assert len(pa) == len(y) == isT.sum() + (~isT).sum()

out = {}
rho_a_T = spearmanr(pa[isT], y[isT]).correlation
out["baseline_rho_T"] = rho_a_T
out["baseline_rho_overall"] = spearmanr(pa, y).correlation

G, C, R2 = [], [], []
for mt, v in CELLS:
    d = np.load(RAW / f"{mt}_{v}.npz")
    rT_b = spearmanr(d["b"][isT], y[isT]).correlation
    rT_c = np.mean([spearmanr(d[f"c{s}"][isT], y[isT]).correlation for s in range(5)])
    G.append(rT_b - rho_a_T)
    C.append(rT_c - rho_a_T)
    cell = json.loads((ROOT / "results" / "cells" / f"{mt}_{v}.json").read_text())
    R2.append(cell["alignment"]["main"]["R2"])
    out[f"{mt}_{v}"] = {"G": G[-1], "C": C[-1], "R2_from_cell_json": R2[-1]}

G, R2 = np.array(G), np.array(R2)
out["primary_rho"] = spearmanr(R2, G).correlation
perms = list(itertools.permutations(G))
assert len(perms) == 40320
null = np.array([spearmanr(R2, np.array(p)).correlation for p in perms])
out["primary_p_one_sided_rederived"] = float(np.mean(null >= out["primary_rho"] - 1e-12))
out["primary_p_two_sided_rederived"] = float(np.mean(np.abs(null) >= abs(out["primary_rho"]) - 1e-12))

# placebo checks: shuffled labels must not look like signal
rng = np.random.default_rng(123)
perm_y = [spearmanr(pa[isT], rng.permutation(y[isT])).correlation for _ in range(200)]
out["placebo_baseline_rho_T_shuffled_mean"] = float(np.mean(perm_y))
out["placebo_baseline_rho_T_shuffled_max_abs"] = float(np.max(np.abs(perm_y)))
out["placebo_check_pass"] = bool(abs(np.mean(perm_y)) < 0.02 and np.max(np.abs(perm_y)) < 0.05)
# placebo for the 8-cell test: random R2 ordering against the real G must give a null-like rho
rng2 = np.random.default_rng(7)
placebo8 = [spearmanr(rng2.permutation(R2), G).correlation for _ in range(2000)]
out["placebo_8cell_mean"] = float(np.mean(placebo8))
print(json.dumps(out, indent=1))
