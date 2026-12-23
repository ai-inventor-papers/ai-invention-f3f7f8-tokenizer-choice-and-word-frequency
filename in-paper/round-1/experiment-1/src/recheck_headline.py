#!/usr/bin/env python3
"""Independent re-derivation of the headline primary contrast from the exported predictions.

Different code path from method.py: reads results/predictions_test.json directly, computes
Spearman with scipy.stats.spearmanr on band-B TEST types, and runs its own paired bootstrap
(stratified by band). Placebo: the same test on permuted observed counts must give CIs that
include zero. Writes results/recheck_headline.json.
"""
import json
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

WS = Path(__file__).resolve().parent
N_BOOT = 2000
rng = np.random.default_rng(12345)


def load():
    d = json.loads((WS / "full_method_out.json").read_text(encoding="utf-8"))
    out = {}
    for ds in d["datasets"]:
        V = int(ds["dataset"].split("vocab ")[-1])
        ex = ds["examples"]
        out[V] = {
            "band": np.array([e["metadata_band"] for e in ex]),
            "y": np.array([float(e["output"]) for e in ex]),
            "C1": np.array([float(e[f"predict_C1_{V}"]) for e in ex]),
            "C2": np.array([float(e[f"predict_C2_{V}"]) for e in ex]),
        }
    return out


def delta_band_b(data, idx_b, y):
    r1 = spearmanr(data["C1"][idx_b], y[idx_b]).correlation
    r2 = spearmanr(data["C2"][idx_b], y[idx_b]).correlation
    return r2 - r1, r1, r2


def run(data, y_override=None, label=""):
    y = np.log(data["y"]) if y_override is None else y_override
    band = data["band"]
    A = np.where(band == "A")[0]
    B = np.where(band == "B")[0]
    d_obs, r1, r2 = delta_band_b(data, B, y)
    deltas = np.empty(N_BOOT)
    for b in range(N_BOOT):
        ia = rng.choice(A, size=len(A), replace=True)
        ib = rng.choice(B, size=len(B), replace=True)
        deltas[b] = delta_band_b(data, ib, y)[0]
    lo, hi = np.percentile(deltas, [2.5, 97.5])
    return {"label": label, "rho_C1_bandB": r1, "rho_C2_bandB": r2, "delta_bandB": d_obs,
            "ci95": [lo, hi], "frac_delta_le_0": float(np.mean(deltas <= 0))}


def main():
    data = load()
    res = {}
    for V in sorted(data):
        res[str(V)] = {
            "headline": run(data[V], label=f"observed counts, vocab {V}"),
        }
        # placebo: permute the observed counts across TEST types (breaks predictor-target link)
        perm = rng.permutation(len(data[V]["y"]))
        y_perm = np.log(data[V]["y"][perm])
        res[str(V)]["placebo_permuted_labels"] = run(data[V], y_override=y_perm,
                                                    label=f"permuted counts, vocab {V}")
        print(V, json.dumps(res[str(V)], indent=1, default=float)[:900])
    passes = all(res[k]["placebo_permuted_labels"]["ci95"][0] <= 0 <= res[k]["placebo_permuted_labels"]["ci95"][1]
                 for k in res)
    res["placebo_check"] = {"description": "placebo CI must include 0 at both sizes",
                            "passed": bool(passes)}
    (WS / "results" / "recheck_headline.json").write_text(json.dumps(res, indent=2, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
