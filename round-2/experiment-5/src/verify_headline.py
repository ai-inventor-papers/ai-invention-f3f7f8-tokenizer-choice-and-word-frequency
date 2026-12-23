#!/usr/bin/env python3
"""Independent re-derivation of the headline contrast from the raw scores CSV.

Different code path from method.py: reads scores_frozen_predictor.csv
directly, uses scipy.stats.spearmanr and scipy.stats.bootstrap (paired), and
runs the same test on permuted labels as a placebo, which must fail.
"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import bootstrap, spearmanr

WS = Path(__file__).resolve().parent
CSV = WS / "scores_frozen_predictor.csv"
N_RES = 2000


def load_T():
    with CSV.open() as fh:
        rows = [r for r in csv.DictReader(fh) if r["population"] == "T"]
    obs = np.array([float(r["observed_log_count"]) for r in rows])
    cols = {c: np.array([float(r[c]) for r in rows]) for c in
            ["C3_bpe8000", "C3_unigram8000", "C3_bpe16000", "C3_unigram16000"]}
    return obs, cols


def spear(p, o):
    return float(spearmanr(p, o).statistic)


def contrast_test(pred_u, pred_b, obs, seed):
    point = spear(pred_u, obs) - spear(pred_b, obs)

    rng = np.random.default_rng(seed)
    n = len(obs)
    diffs = np.empty(N_RES)
    for k in range(N_RES):
        idx = rng.integers(0, n, n)
        diffs[k] = spear(pred_u[idx], obs[idx]) - spear(pred_b[idx], obs[idx])
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return point, float(lo), float(hi)


def main():
    obs, cols = load_T()
    out = {"n_rare_types": int(len(obs)), "method": "scipy.stats.spearmanr; paired bootstrap over types, percentile 95%", "cells": {}}
    rng = np.random.default_rng(12345)
    for v in ["8000", "16000"]:
        pu, pb = cols[f"C3_unigram{v}"], cols[f"C3_bpe{v}"]
        point, lo, hi = contrast_test(pu, pb, obs, seed=int(v))
        passes = point >= 0.02 and lo > 0
        # placebo: permute the observed rare-band counts; the same test must fail
        perm = rng.permutation(obs)
        p_point, p_lo, p_hi = contrast_test(pu, pb, perm, seed=int(v) + 1)
        out["cells"][v] = {
            "unigram_minus_bpe_C3": {"point": point, "ci95": [lo, hi], "decision_pass": bool(passes)},
            "placebo_permuted_labels": {"point": p_point, "ci95": [p_lo, p_hi],
                                        "ci_excludes_zero": bool(p_lo > 0 or p_hi < 0)},
        }
        print(v, round(point, 4), round(lo, 4), round(hi, 4), "pass" if passes else "fail",
              "| placebo", round(p_point, 4), round(p_lo, 4), round(p_hi, 4))
    # placebo distribution: 200 permutations of the rare-band counts, point difference only
    prng = np.random.default_rng(7)
    placebo = {}
    for v in ["8000", "16000"]:
        pu, pb = cols[f"C3_unigram{v}"], cols[f"C3_bpe{v}"]
        d = np.array([spear(pu, q) - spear(pb, q) for q in (prng.permutation(obs) for _ in range(200))])
        placebo[v] = {"n_permutations": 200, "mean": float(d.mean()), "sd": float(d.std()),
                      "q025": float(np.quantile(d, 0.025)), "q975": float(np.quantile(d, 0.975)),
                      "share_at_or_above_0.02": float((d >= 0.02).mean())}
    out["placebo_permutations"] = placebo
    (WS / "verification.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
