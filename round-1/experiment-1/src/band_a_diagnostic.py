#!/usr/bin/env python3
"""Diagnostic: raw char 5-gram KN feature vs log count, per rank band, without ridge.

Explains the band-A sanity failure in method_out.json: the within-band signal of the raw feature.
Writes results/band_a_diagnostic.txt. Reuses the CharKN code from method.py.
"""
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import method as m

WS = Path(__file__).resolve().parent


def main() -> None:
    m.setup_logging(WS / "logs" / "diagnostic.log")
    lines = (WS / "results" / "split.tsv").read_text(encoding="utf-8").splitlines()[1:]
    recs = [line.split("\t") for line in lines]
    words = [{"word": r[0], "count": int(r[1]), "rank": int(r[2]), "band": r[3], "split": r[4]} for r in recs]
    char_all = m.char_feature(words, m.KN_D)
    y = np.log(np.array([w["count"] for w in words], dtype=float))
    band = np.array([w["band"] for w in words])
    test = np.array([w["split"] == "test" for w in words])
    lens = np.array([len(w["word"]) for w in words])
    out = []
    for name, mask in [("band A test", test & (band == "A")),
                       ("band B test", test & (band == "B")),
                       ("band A all", band == "A")]:
        r_char = spearmanr(char_all[mask], y[mask]).correlation
        r_len = spearmanr(-lens[mask], y[mask]).correlation
        out.append(f"{name}: rho(char_lp_per_char, log count) = {r_char:.4f}; "
                   f"rho(-word length, log count) = {r_len:.4f}")
    text = "\n".join(out) + "\n"
    (WS / "results" / "band_a_diagnostic.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
