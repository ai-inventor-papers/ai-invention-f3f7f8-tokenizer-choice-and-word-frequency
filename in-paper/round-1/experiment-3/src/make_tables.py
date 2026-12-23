#!/usr/bin/env python3
"""Render results/results.md tables from results/method_out.json (numbers only; prose is separate)."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
d = json.loads((BASE / "results" / "method_out.json").read_text())
arms = [("length_only", "length only"), ("tpw_only", "token count only (tpw)"), ("tpw_plus_len", "token count + length"),
        ("char", "character 5-gram features"), ("char_tpw", "character + token count"),
        ("char_boundary", "character + token count + boundary gaps"), ("char_random_1", "character + token count + random gaps (draw 1, mean of 5 in D_random)")]
summ = d["summary_across_splits"]
stats = d["statistics_per_split"]
lines = ["# Results", ""]
intro = BASE / "results" / "intro.md"
if intro.exists():
    lines += [intro.read_text().strip(), ""]
for V in d["config"]["vocab_sizes"]:
    lines += [f"## Vocabulary size {V}", "",
              "Spearman rank correlation with ln(count), mean and SD over 5 random type splits (held-out half B). "
              "Rare band = global frequency rank above 1000; common band = rank 1000 or less (about 500 held-out types per split). "
              "Partial Spearman = boundary-model prediction correlated with ln(count) after removing rank(token count).", "",
              "| Tokenizer | Arm | Rare band rho | All types rho | Common band rho | Partial rho given token count (rare) | MAE on ln count |",
              "|---|---|---|---|---|---|---|"]
    for tok in ["bpe", "unigram"]:
        for arm, label in arms:
            key = f"{tok}_{V}_{arm}"
            if key not in summ:
                continue
            s = summ[key]
            f = lambda m: f"{s[m]['mean']:.4f} ± {s[m]['sd']:.4f}"
            lines.append(f"| {tok} | {label} | {f('spearman_rare')} | {f('spearman_all')} | {f('spearman_common')} | {f('partial_spearman_given_ntok_rare')} | {f('mae_log_count')} |")
    lines += ["", "Paired differences on the rare band (point estimate per split, then mean ± SD over splits, and the bootstrap 95% interval of the first split):", "",
              "| Statistic | Tokenizer | Split points | Mean ± SD | Bootstrap 95% CI (split 0) | Equivalence view: CI inside ±0.01 (splits) |",
              "|---|---|---|---|---|---|"]
    for st, tok in [("D_unigram_bpe", "unigram minus bpe"), ("D_random", "bpe"), ("D_random", "unigram"),
                    ("D_main", "bpe"), ("D_main", "unigram"), ("D_count", "bpe"), ("D_count", "unigram")]:
        rows = [r for r in stats if r["statistic"] == st and r["vocab_size"] == V and
                (r["tokenizer"] == tok or (tok == "unigram minus bpe" and r["tokenizer"] == "unigram_minus_bpe"))]
        rows.sort(key=lambda r: r["split"])
        if not rows:
            continue
        pts = [r["point"] for r in rows]
        mean = sum(pts) / len(pts)
        sd = (sum((p - mean) ** 2 for p in pts) / (len(pts) - 1)) ** 0.5
        ci = rows[0]["bootstrap_ci95"]
        inside = sum(r["ci_inside_pm_0.01"] for r in rows)
        lines.append(f"| {st} | {tok} | {', '.join(f'{p:+.4f}' for p in pts)} | {mean:+.4f} ± {sd:.4f} | [{ci[0]:+.4f}, {ci[1]:+.4f}] | {inside}/{len(rows)} |")
    lines.append("")
lines += ["Realised vocabulary sizes: " + ", ".join(f"{k} = {v['realised']}" for k, v in d["realised_vocab"].items()), ""]
lines += ["Sanity checks: " + json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in d["sanity_checks"].items()}), ""]
(BASE / "results" / "results.md").write_text("\n".join(lines))
print("wrote results/results.md")
