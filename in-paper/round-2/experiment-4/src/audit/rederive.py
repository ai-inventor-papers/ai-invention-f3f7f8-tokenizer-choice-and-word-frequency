"""Independent re-derivation of the 16-cell unigram-minus-BPE contrast from the saved per-word predictions.
Different code path from method.py: ranks by argsort (not scipy.stats), Spearman as Pearson of those ranks,
no bootstrap. Placebo: the same contrast with the held-out target randomly permuted (must be near zero)."""
import json
import pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = ROOT / "results"


def ranks(x):
    order = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[order] = np.arange(1, len(x) + 1)
    return r


def rho(x, y):
    rx, ry = ranks(x), ranks(y)
    rx -= rx.mean()
    ry -= ry.mean()
    return float((rx * ry).sum() / np.sqrt((rx * rx).sum() * (ry * ry).sum()))


def contrast(size, vocab, kind, y_override=None):
    vals = []
    for h in (0, 1):
        d = np.load(RES / f"predictions_{size}_{vocab}_h{h}.npz")
        y = d["y_rare"].astype(np.float64) if y_override is None else y_override[h]
        vals.append(rho(d[f"unigram_{kind}_c"].astype(np.float64), y) -
                    rho(d[f"bpe_{kind}_c"].astype(np.float64), y))
    return float(np.mean(vals)), vals


method = json.loads((RES / "method_out.json").read_text())["metadata"]["cells"]
ref = {c["cell"]: c for c in method}
rng = np.random.RandomState(12345)
rows = []
for size in ("10MB", "50MB"):
    for vocab in (4000, 8000, 16000, 32000):
        for kind in ("ridge", "hgb"):
            m, halves = contrast(size, vocab, kind)
            # placebo: permute the held-out target within each half
            ydat = {h: np.load(RES / f"predictions_{size}_{vocab}_h{h}.npz")["y_rare"].astype(np.float64)
                    for h in (0, 1)}
            perm = {h: ydat[h][rng.permutation(len(ydat[h]))] for h in (0, 1)}
            pm, _ = contrast(size, vocab, kind, y_override=perm)
            c = ref[f"size={size}|vocab={vocab}|learner={kind}"]
            rows.append((size, vocab, kind, m, halves, c["unigram_minus_bpe_mean"], pm))
            print(f"{size:5} {vocab:6} {kind:5} rederived={m:+.4f} halves={[round(x,4) for x in halves]} "
                  f"method_out={c['unigram_minus_bpe_mean']:+.4f} placebo_shuffled_target={pm:+.4f}")
maxdiff = max(abs(r[3] - r[5]) for r in rows)
print(f"max |rederived - method_out| over 16 cells: {maxdiff:.6f}")
print(f"placebo max |contrast| with shuffled target: {max(abs(r[6]) for r in rows):.4f}")
print(f"cells with rederived contrast >= +0.02: {sum(r[3] >= 0.02 for r in rows)} of 16; "
      f"positive: {sum(r[3] > 0 for r in rows)}")
