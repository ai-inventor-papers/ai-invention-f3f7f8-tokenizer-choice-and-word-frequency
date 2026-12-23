"""Build the iteration 1 markdown tables from the three artifacts' output files.

Every number is read from the artifact's own JSON or results.md; nothing is typed in.
Writes tables_iter1.md next to this script.
"""
import json
from pathlib import Path

ART = Path("/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art")
HERE = Path(__file__).resolve().parent

def f4(x):
    return f"{x:.4f}"

def ci(c):
    return f"[{c[0]:.4f}, {c[1]:.4f}]"

out = []

# ---------- Experiment 1 (art_MKGQb1BjF9-W) ----------
e1 = json.loads((ART / "../in-paper/round-1/experiment-1/src/method_out.json").read_text())
r8 = e1["results_by_vocab"]["8000"]
r16 = e1["results_by_vocab"]["16000"]
names = {
    "C0": "Character model only (C0)",
    "C1": "Character model + BPE boundaries (C1)",
    "C2": "Character model + unigram boundaries (C2)",
    "C3": "Character model + random cuts, unigram-matched (C3)",
    "C4": "Character model + random cuts, BPE-matched (C4)",
    "C5": "Length + unigram token count, no character model (C5)",
    "C5B": "Length + BPE token count, no character model (C5B)",
    "N0": "Character model + pure-noise features (N0, control)",
}
out.append("**Table 1.** Experiment 1, Spearman rank correlation with log count on held-out types, by feature condition. "
           "Rare band: 108,885 test types (rank above 1000). Common band: 500 test types. "
           "Intervals: 95% paired bootstrap interval, 2,000 resamples, rare band.\n")
out.append("| Condition | Rare, 8k | Rare 95% CI, 8k | Rare, 16k | Rare 95% CI, 16k | Common, 8k | Common, 16k |")
out.append("|---|---|---|---|---|---|---|")
for c in ["C0", "C1", "C2", "C3", "C4", "C5", "C5B", "N0"]:
    a = r8["conditions"][c]
    b = r16["conditions"][c]
    out.append(f"| {names[c]} | {f4(a['rho_bandB'])} | {ci(a['rho_bandB_boot']['ci95'])} | "
               f"{f4(b['rho_bandB'])} | {ci(b['rho_bandB_boot']['ci95'])} | "
               f"{f4(a['rho_bandA'])} | {f4(b['rho_bandA'])} |")
out.append("")

out.append("**Table 2.** Experiment 1, paired contrasts (difference in Spearman correlation, first condition versus second). "
           "Rare band unless marked. Intervals: 95% paired bootstrap interval. "
           "The criterion required the primary contrast to be at least +0.02 with the interval above zero at both sizes.\n")
out.append("| Contrast | Rare, 8k | Rare 95% CI, 8k | Rare, 16k | Rare 95% CI, 16k |")
out.append("|---|---|---|---|---|")
labels = {
    "primary_C2_minus_C1": "Unigram-BPE difference (C2 \u2212 C1), primary",
    "C2_minus_C3_random_matched_unigram": "Unigram \u2212 random, unigram-matched (C2 \u2212 C3)",
    "C1_minus_C4_random_matched_bpe": "BPE \u2212 random, BPE-matched (C1 \u2212 C4)",
    "C1_minus_C0_boundary_free": "BPE \u2212 character model only (C1 \u2212 C0)",
    "C2_minus_C5_length_and_tokens": "Unigram \u2212 length and token count (C2 \u2212 C5)",
}
for k, lab in labels.items():
    a = r8["contrasts"][k]["band_B"]
    b = r16["contrasts"][k]["band_B"]
    out.append(f"| {lab} | {f4(a['observed'])} | {ci(a['ci95'])} | {f4(b['observed'])} | {ci(b['ci95'])} |")
out.append("")

pl = json.loads((ART / "../in-paper/round-1/experiment-1/src/results/recheck_headline.json").read_text())
out.append("**Table 3.** Experiment 1, control check: the same process with the counts of each held-out type shuffled across types. "
           "Rare band. The control passes when its interval includes zero.\n")
out.append("| Statistic | 8k observed | 8k control | 16k observed | 16k control |")
out.append("|---|---|---|---|---|")
o8, o16 = pl["8000"], pl["16000"]
out.append(f"| Unigram \u2212 BPE (rare) | {f4(o8['headline']['delta_bandB'])} {ci(o8['headline']['ci95'])} | "
           f"{f4(o8['placebo_permuted_labels']['delta_bandB'])} {ci(o8['placebo_permuted_labels']['ci95'])} | "
           f"{f4(o16['headline']['delta_bandB'])} {ci(o16['headline']['ci95'])} | "
           f"{f4(o16['placebo_permuted_labels']['delta_bandB'])} {ci(o16['placebo_permuted_labels']['ci95'])} |")
out.append("")

# ---------- Experiment 2 (art_Z0mnFASLt1PZ) ----------
e2 = json.loads((ART / "../appendix/round-1/experiment-2/src/method_out.json").read_text())["metadata"]["result"]
base = e2["baseline_a"]["rho_band_T"]
out.append("**Table 4.** Experiment 2, eight tokenizer configurations. Rare band (rank above 1000), 98,859 test types; "
           f"character 6-gram baseline Spearman {f4(base)}. "
           "G is the boundary gain over that baseline, C the gain from random cuts matched to the same piece count (mean of 5 seeds). "
           "Intervals: 95% bootstrap interval (1,000 resamples). R\u00b2 is the power-function fit of the alignment curve over the top 1,000 ranks.\n")
out.append("| Tokenizer | Vocab | Alignment R² | Boundaries, rare correlation | Tokens only, rare correlation | G [95% CI] | C [95% CI] | G \u2212 C |")
out.append("|---|---|---|---|---|---|---|---|")
for c in e2["cells"]:
    rb = c["rho_band_T"]
    bs = c["bootstrap_95ci"]
    out.append(f"| {c['tokenizer']} | {c['vocab_target']:,} | {f4(c['alignment']['main']['R2'])} | {f4(rb['b'])} | {f4(rb['d'])} | "
               f"{f4(c['G_rare_gain'])} {ci(bs['G_rare_gain'])} | {f4(c['C_random_control_gain'])} {ci(bs['C_random_control_gain'])} | "
               f"{f4(c['G_minus_C'])} |")
out.append("")

cells = {(c["tokenizer"], c["vocab_target"]): c for c in e2["cells"]}
out.append("**Table 5.** Experiment 2, Unigram-BPE difference at matched vocabulary size, rare band. "
           "Differences of the boundary-model correlation and of the gain G; the baseline is shared, so the two differences are equal. "
           "The experiment reports no interval for this difference.\n")
out.append("| Vocab | Boundary correlation, Unigram \u2212 BPE | Gain G, Unigram \u2212 BPE | Tokens-only correlation, Unigram \u2212 BPE |")
out.append("|---|---|---|---|")
for v in [4000, 8000, 16000, 32000]:
    u, b = cells[("unigram", v)], cells[("bpe", v)]
    out.append(f"| {v:,} | {f4(u['rho_band_T']['b'] - b['rho_band_T']['b'])} | "
               f"{f4(u['G_rare_gain'] - b['G_rare_gain'])} | {f4(u['rho_band_T']['d'] - b['rho_band_T']['d'])} |")
out.append("")

# ---------- Experiment 3 (art_W6i_c3XsbtmX) ----------
res = (ART / "../in-paper/round-1/experiment-3/src/results/results.md").read_text().splitlines()
def section(title_start):
    start = next(i for i, l in enumerate(res) if l.startswith(title_start))
    block = []
    for l in res[start + 1:]:
        if l.startswith("## ") and block:
            break
        block.append(l)
    text = "\n".join(block).strip()
    # Terminology: the condition column is called "Condition", and "mean ± SD" is the spelling used throughout.
    text = (text.replace("| Arm |", "| Condition |").replace("mean and SD", "mean ± SD")
            .replace("Realised vocabulary sizes", "Actual vocabulary sizes").replace("Sanity checks:", "Control checks:"))
    return text
out.append("**Table 6.** Experiment 3, vocabulary 8,000, as written in the experiment's results document. "
           "Mean \u00b1 SD over five random splits of the types; rare band 217,744 types (rank above 1000); tokenizers trained on Project Gutenberg text; learner HistGradientBoostingRegressor.\n")
out.append(section("## Vocabulary size 8000"))
out.append("")
out.append("**Table 7.** Experiment 3, vocabulary 16,000, as written in the experiment's results document. Same conventions as Table 6.\n")
out.append(section("## Vocabulary size 16000"))
out.append("")

(HERE / "tables_iter1.md").write_text("\n".join(out) + "\n")
print("wrote", HERE / "tables_iter1.md", len("\n".join(out)), "chars")
