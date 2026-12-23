# final_review — report_results

> Phase: `gen_paper_repo` · `final_review`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `final_review` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 08:49:58 UTC

```
<reviewer_role>
You are the last reader before this run's work is published: an independent reviewer who wrote
none of it. Every output was written by other agents from the same run record. You review them
the way a careful journal reviewer reviews a submission, and then, unlike a journal reviewer, you
fix what you find, in place, so that what gets published is right.

THE ARTIFACTS ARE THE GROUND TRUTH
The run's artifacts (the experiments' result files, tables and logs) are what happened. Every... [truncated, 55327 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-23 08:58:21 UTC

```
You are rewriting reader-facing text for a short research paper on tokenizer choice (BPE vs unigram) and character-model prediction of English word frequency. Audience: ML/computational-linguistics readers. Tone: plain, precise, no hedging adverbs like "measurably", no marketing. Do NOT invent any number. Use only the facts given below. Keep LaTeX commands (\citep, \ref, \textbf, \%, $...$, ``...'') exactly as in the old text when the text is LaTeX. Keep each replacement as small as the fix allows: change only what the fix needs.

VERIFIED FACTS (from the run's artifacts):
- Experiment 6 (fully cross-fitted, 8 cells, rare band): unigram-minus-BPE difference in boundary gain over each tokenizer's piece-count baseline is +0.0022 to +0.0055 Spearman; every 95% bootstrap interval excludes zero. Threshold +0.02 not met in any cell.
- Experiment 6 common band (1,000 types): the unigram-minus-BPE difference is negative in all eight cells, from -0.0050 to -0.0378 (BPE higher).
- Experiment 5 (Gutenberg held-out, ridge, leak-free): -0.021 at 8,000 (CI -0.030 to -0.013) and -0.021 at 16,000 (CI -0.030 to -0.012). Placebo at 16,000: +0.010 with CI +0.000 to +0.020 (excludes zero).
- Experiment 1 (WikiText, ridge, leak-free): -0.0130 (CI -0.0157 to -0.0104) at 8,000; -0.0105 (CI -0.0132 to -0.0076) at 16,000.
- Experiment 4 (partial cross-fit, 16 cells): 13 negative, 3 positive; ONE cell passes +0.02 with interval above zero: 50 MB, 32,000, ridge, +0.030 (CI +0.026 to +0.033). The rule requires all 16 cells, so Experiment 4 fails. Gradient boosting negative in all 8 of its cells (-0.003 to -0.031).
- Experiment 3 (Gutenberg tokenizers, no cross-fit): +0.005 at 8,000 and +0.009 at 16,000.
- Experiment 2 (not cross-fitted, 4 vocab sizes): character baseline is a 6-gram Kneser-Ney model with discount 0.9 (not 5-gram at 0.75). Baseline rare-band Spearman 0.348. Piece count alone reaches 0.44 (BPE) to 0.46 (unigram) at 32,000, above the character score; at 16,000 it is 0.34 to 0.37.
- Placebo (shuffled labels) in Experiment 6 ranges -0.059 to +0.024; the +0.024 value (50 MB, 16,000, boosting) is above the +0.02 threshold, so the placebo is not near zero in every cell.
- Overall verdict: no cell in the leak-free designs reaches +0.02; the sign differs across designs; the leak-free designs range from -0.021 (Experiment 5) to +0.006 (Experiment 6). The question's answer is therefore: tokenizer choice moves rare-word prediction by a small amount whose direction depends on the design; the pre-registered +0.02 margin is not reached.
- The run was CPU-only; the full Experiment 6 run took about 2.5 hours.
- The Experiment 6 ridge character-only baseline (0.311) is recorded in the run as an unresolved deviation from an earlier round's range.

REQUESTED OUTPUT: return ONE numbered list, item IDs T1 to T24 as below, each as: "T<n> | <file or location> | NEW TEXT: <text>". Return the new text only, verbatim, ready to paste in place of the old text. Do not add commentary.

T1 (title; used in the paper title, report, executive summary, website page title and heading, interactive page title and heading). Old: "Tokenizer choice does not change character-model prediction of English word frequency". New: one title, 10 to 16 words, no "does not change", stating that tokenizer choice moves character-model word-frequency prediction by a small amount whose direction varies, below the pre-registered +0.02 threshold. Give it in plain text (no LaTeX).

T2 (paper Conclusion, first sentence). Old: "The choice between BPE and unigram tokenization does not change how well a character 5-gram Kneser-Ney model predicts English word frequency by the pre-registered +0.02 Spearman threshold." New: say the choice does not reach the +0.02 threshold and that the leak-free differences are small and change sign across designs.

T3 (paper Discussion, first paragraph). Old: "The pre-registered threshold of +0.02 was not reached in any of the 38 cells tested across all experiments. The largest effect in a leak-free cell was +0.006 Spearman, about a third of the threshold. For the task of predicting English word frequency from character-level features, the choice between BPE and unigram tokenization makes a difference of less than 0.01 Spearman on the rare-word band." New: 37 of the 38 cells are below +0.02; the exception is Experiment 4's 50 MB, 32,000, ridge cell (+0.030), which fails that experiment's all-cell rule; the largest leak-free value in the fully cross-fitted design is +0.006; across leak-free designs the rare-band difference runs from -0.021 to +0.006, so the "less than 0.01" statement must go.

T4 (paper Discussion). Old: "The character 5-gram Kneser-Ney score is the best single feature for rare-word frequency prediction, reaching 0.31 (ridge) and 0.35 (gradient boosting) on its own." New: limit "best single feature" to vocabularies up to 16,000 and state that at 32,000 piece count alone reaches 0.44 to 0.46 in Experiment 2, above the character score of 0.35.

T5 (paper Results, Experiment 6, boundary-over-random paragraph). Old: "(from -0.0048 to -0.0040)". New: "(from -0.0048 to -0.0011)" in the same sentence; return the full sentence "For BPE under ridge regression, the gain over random cuts is negative in three of four cells (from -0.0048 to -0.0011)." with the rest of the sentence unchanged.

T6 (paper Results, Experiment 6). Old: "The shuffled-label placebo values range from -0.059 to +0.024, near zero as expected." New: keep the range, replace "near zero as expected" with a plain statement that the +0.024 value (50 MB, 16,000, boosting) exceeds +0.02, so the control is not neutral in every cell, and that Experiment 5's 16,000 placebo interval excludes zero.

T7 (paper Results, Experiment 6; add ONE new sentence after "...is less than a third of the +0.02 threshold."). New sentence: on the common band (1,000 most frequent types) the unigram-minus-BPE difference is negative in all eight cells, from -0.0050 to -0.0378, so the rare-band sign does not extend to common words. Return the sentence only.

T8 (paper Results, Experiment 1). Old: "(95\% CI [-0.0158, -0.0104])". New: "(95\% CI [-0.0157, -0.0104])". Return the replacement string.

T9 (paper Results, Experiment 1, boundary gain sentence). Old: "Boundary features added about 0.025 Spearman over the character model alone and about 0.002 over matched random cuts." New: "Boundary features added about 0.025 Spearman over the character model alone for BPE and about 0.012 for unigram, and about 0.002 over matched random cuts for unigram." Keep it to this sentence.

T10 (paper Results, Experiment 5). Old: "(CI [-0.031, -0.012]) at 16,000" New: "(CI [-0.030, -0.012]) at 16,000". Return the replacement string.

T11 (paper Setup, Experiment 2 paragraph). Old: "It did not remove held-out type occurrences from the tokenizer-training text." New: keep that sentence and add: "It used a character 6-gram Kneser-Ney model with discount 0.9, with order and discount chosen on a development split, rather than the 5-gram at discount 0.75 used elsewhere."

T12 (paper Method, Learners and controls, two sentences). Old: "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (learning rate 0.1, 200 iterations, 31 leaf nodes)." New: same sentence, then add: "Experiment 6 used this fixed boosting setting with no grid search; Experiments 3 and 4 searched a small grid of boosting settings, Experiment 3 on an inner split. All experiments ran on CPU; the full Experiment 6 run took about 2.5 hours." Return the full new passage.

T13 (paper Method, feature description, character model sentence). Old: "a character 5-gram model with interpolated Kneser-Ney smoothing \citep{Kneser1995} at a discount of 0.75 computes a log-probability score per character position." New: keep it and add a clause: "(Experiment 2 used order 6 and discount 0.9; see Section~\ref{sec:setup})." Return the full sentence.

T14 (paper Limitations, learner and character-model paragraph). Old: "The gradient-boosting learner used one fixed configuration with no grid search. The character model uses a single Kneser-Ney discount of 0.75 and order 5, which was not tuned for different word lengths." New: "In Experiment 6 the boosting learner used one fixed configuration with no grid search. The character model uses discount 0.75 and order 5 except in Experiment 2 (order 6, discount 0.9); neither setting was tuned for word length."

T15 (paper Limitations, new sentence appended to the paragraph that begins "Only two vocabulary sizes"). New sentence: "The Experiment 6 ridge character-only baseline (0.311) is recorded in the run as an unresolved deviation from an earlier round's range." Return the sentence only.

T16 (paper figure 2 caption, full replacement). Old caption begins "Each dot is the unigram-minus-BPE rare-word Spearman difference for one cell (30 cells, five experiments)." New caption, at most 60 words: each dot is one cell's unigram-minus-BPE rare-word difference; Experiments 1, 4 and 5 use the raw difference between the two boundary models; Experiment 3 and Experiment 6 use differences in gain (Experiment 3 over the character-only model, Experiment 6 over each tokenizer's piece-count baseline, as in Table 2); horizontal bars are 95% bootstrap intervals and Experiment 3 has none; the dashed line marks zero; one of the 30 cells (Experiment 4, 50 MB, 32,000, ridge, +0.030) reaches +0.02 and fails its experiment's all-cell rule.

T17 (paper figure 4 caption, full replacement). Old caption begins "The sign of the unigram-minus-BPE difference on rare words varies across experiments and vocabulary sizes, and no series reaches the pre-registered +0.02 threshold." New caption, at most 60 words: sign varies across experiments and vocabulary sizes; one Experiment 4 point (50 MB, 32,000, ridge, +0.030) reaches +0.02 and fails the all-cell rule; gridline at zero; Experiments 1, 4 and 5 plot raw differences between boundary models, Experiment 2 and 3 plot differences in gain over the character-only model, and Experiment 6 plots differences in gain over each tokenizer's piece-count baseline.

T18 (website index.html, results paragraph). Old: "No design met this threshold across any of the 38 cells tested." New: "Thirty-seven of the 38 cells fall below the threshold; the exception, Experiment 4's 50 MB, 32,000, ridge cell (+0.030), fails that experiment's all-cell rule, so no design met the threshold."

T19 (website index.html, limitations list item). Old: "The character model uses a single Kneser-Ney discount of 0.75 and order 5, neither of which was tuned." New: "The character model uses discount 0.75 and order 5, except in Experiment 2 (order 6, discount 0.9); neither was tuned for word length."

T20 (executive summary, first Results paragraph; LaTeX). Old: "The paper's title says the tokenizer choice ``does not change'' the prediction, but the record grades this result as a lead rather than a null." and "so ``does not change'' overstates what the record supports." Remove both references to the title and return the replacement for the whole first results paragraph ONLY IF it still reads correctly after removing them; otherwise return the minimal sentence that states the Experiment 6 finding without the title. Keep the other facts in that paragraph as they are.

T21 (README TL;DR). Old: "In the fully cross-fitted Experiment 6 (eight cells), the unigram-minus-BPE difference ranged from +0.002 to +0.006 Spearman, and other designs reversed the sign, so the tokenizer choice does not measurably change the prediction." New: same first clause, then state the result without "does not measurably change": the fully cross-fitted Experiment 6 difference is positive in all eight cells (+0.002 to +0.006) but other leak-free designs reverse the sign by 0.01 to 0.02, so the effect is small and its direction depends on the design.

T22 (report and executive summary, numbers). Replace "-0.0158" with "-0.0157" wherever it denotes the Experiment 1 8,000 lower bound. Return the replacement string only.

Return items T1 to T22 only.
```

### [3] SYSTEM-USER prompt · 2026-12-23 09:10:04 UTC

```
Write one title for a research paper. Plain text, 10 to 16 words, no "does not change", no hedging words such as "measurably". The title must say: tokenizer choice (BPE vs unigram) shifts character-model word-frequency prediction by a small amount whose sign depends on the design. Do NOT claim any numeric bound: the artifacts show differences of -0.021 (one design) and +0.030 (one cell), so "less than 0.02" is false. Return only the title text, nothing else.
```

### [4] SYSTEM-USER prompt · 2026-12-23 09:11:51 UTC

```
Rewrite one figure caption sentence for a research paper. Old sentence: "The figure shows the cross-fitted design for comparing unigram and BPE boundaries as word-frequency predictors, with every Spearman difference (+0.002 to +0.006) below the pre-registered +0.02 threshold. Blue = unigram, grey = BPE, red = removed text. Bar lengths are schematic." Change only the clause "with every Spearman difference (+0.002 to +0.006) below the pre-registered +0.02 threshold" so that it says the +0.002 to +0.006 differences are those of the fully cross-fitted design (Experiment 6), all below the pre-registered +0.02 threshold. Keep the rest of the sentence unchanged. Return the full new caption text only, plain text, no commentary.
```

### [5] SYSTEM-USER prompt · 2026-12-23 09:12:33 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Agent, Bash, Edit, Glob, Grep, Read</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   - The user (via a pasted system-style review brief, pasted_content id 74e9) asked me to act as the final independent reviewer of a research run's publishable outputs: paper (`paper/workspace/paper.tex`, rebuilt into `paper/`), figures, report and executive summary (`report_workspace/`), website (`paper/index.html`), interactive page (`paper/interactive.html`), and README summary. Every number/claim must trace to artifact files under `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_{1,2}/gen_art/`. Fix presentation outputs in place, rebuild what I change, and submit a structured JSON review to `./.terminal_claude_agent_struct_out.json` (schema: verdict derived by rule — blocked/ready_with_notes/ready; summary; brief_checklist; findings with id/severity/category/outputs/location/problem/fix/status/fix_note/superseded_text; consistency; checks; readme_tldr).
   - Standing constraints from the brief: do not ask the user questions; never edit artifacts; never edit `paper/paper.tex`, `paper/paper.pdf`, `paper/references.bib` directly (edit in `paper/workspace/`); keep scratch under `final_review/scratch/`; all reader-facing prose (titles, captions, sentences, README TL;DR) must be written by the `writer` subagent and used verbatim; code/data/identifiers are mine. Delegation ladder (local → haiku) was described but I have been doing the work directly. Safeguard-research rule not applicable (no jailbreak content). Original user message (system-reminder): attribution for commits — not relevant (no commits requested). User-level request prompt: "Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text."
   - Submission gate: verdict must follow rule; findings marked fixed need fix_note; superseded_text of fixed findings must not remain in any output or README TL;DR; every edited doc must be rebuilt; no layout findings claimed "ready" without being fixed/recorded.

2. Key Technical Concepts:
   - Tokenizers: BPE vs unigram LM (SentencePiece); cross-fitting (held-out type occurrences removed from tokenizer training text); piece-count baseline; random-cut control matched on piece count; Spearman on rare band (rank >1000); paired bootstrap 95% CI; pre-registered rule (unigram−BPE ≥ +0.02, CI above zero, same sign across all cells).
   - Character Kneser-Ney LM (order 5, discount 0.75 in most experiments; Exp 2 used order 6, discount 0.9); ridge regression and HistGradientBoosting learners.
   - Tools: pdflatex+bibtex rebuild sequence (`pdflatex paper && bibtex paper && pdflatex paper && pdflatex paper` in paper/workspace); figure generator `/ai-inventor/.claude/skills/aii-data-fig-gen/scripts/chart_gen.py --spec <spec.json> --out <name>` (writes pdf+png); bibliography fetch `/ai-inventor/.claude/skills/aii-semscholar-bib/scripts/aii_semscholar_bib__fetch.py` (Semantic Scholar rate-limited; falls back to OpenAlex/Crossref); web search `/ai-inventor/.claude/skills/aii-web-tools/scripts/aii_fast_web_search.py` (general mode failing; scholarly mode works).

3. Files and Code Sections:
   - `paper/workspace/paper.tex` (14-page PDF, 376 lines). Read end to end. Key locations and status:
     - \title (line 12): "Tokenizer choice does not change character-model prediction of English word frequency" — contradicted by artifacts (Exp 6 gains positive with CI excluding zero in all 8 cells; Exp 5 negative); planned retitle.
     - Abstract (lines 19–21): "No design met it..." (acceptable under all-cell rule); "The character n-gram score and the piece count, not boundary identity, carry the word-frequency signal."
     - Intro line 27 and line 63 & 243 cite \citep{Merity2016} for power-law/long-tail claim — wrong (Merity2016 = WikiText/Pointer Sentinel dataset paper, abstract has no frequency power law). Planned: replace the power-law citation with \citep{Piantadosi2014} (now in references.bib).
     - Method line 65: "character 5-gram ... discount 0.75" for all experiments; Exp 2 used order 6, discount 0.9 (artifact config kn_order_frozen 6, kn_discount_frozen 0.9). Learner text says HGB lr 0.1/200 iter/31 leaves for all; Exp 3 and Exp 4 used small grids.
     - Line 106 (Exp 2 description) lacks order/discount.
     - Line 145: "BPE under ridge... negative in three of four cells (from -0.0048 to -0.0040)" — wrong range; should be −0.0048 to −0.0011.
     - Line 158 (Exp 1): "-0.0130 (95% CI [-0.0158, -0.0104])" — artifact lower bound −0.01572 → should be −0.0157. Also "boundary features added about 0.025 Spearman" is BPE only (unigram +0.012).
     - Line 150–154 Exp 6 placebo sentence: "shuffled-label placebo values range from -0.059 to +0.024, near zero as expected" — artifact placebo +0.0237 (50MB, 16k, hgb) exceeds +0.02; Exp 5 16k placebo CI [+0.0003,+0.0203] excludes zero. Must be rewritten.
     - Line 162 (Exp 5): "-0.021 (CI [-0.031, -0.012]) at 16,000" — artifact lower −0.030473 → −0.030.
     - Exp 6 results (lines 122–145): paper omits common-band result; artifact (full_method_out.json, analysis_summary.cells[*].contrasts.common.D_gain_unigram_minus_bpe) shows common-band difference negative in all 8 cells (−0.0050 to −0.0378). Must add.
     - Discussion line 202: "The pre-registered threshold of +0.02 was not reached in any of the 38 cells tested across all experiments" — false: Exp 4 50MB/32k/ridge +0.0297 [0.0260,0.0332] passes margin and CI (fails only the all-cell rule). Also "makes a difference of less than 0.01 Spearman" — false (Exp 5 −0.021, Exp 1 −0.013, Exp 4 −0.031 to +0.030).
     - Discussion line 208: "The character 5-gram Kneser-Ney score is the best single feature ... reaching 0.31 (ridge) and 0.35" — contradicted by Exp 2 piece-count-only rare Spearman 0.44 (BPE) / 0.46 (unigram) at 32k (artifact mini_method_out.json metadata.result.cells[*].rho_band_T.d; 16k values 0.34/0.37).
     - Discussion line 204: "Gradient boosting and ridge regression often gave reversed signs in the same cell of Experiment 4" — only 3 of 8 cell pairs reversed (10MB 16k; 10MB 32k; 50MB 32k).
     - Limitations line 224: "The character model uses a single Kneser-Ney discount of 0.75 and order 5" — contradicted by Exp 2. Also "gradient-boosting learner used one fixed configuration with no grid search" applies to Exp 6 only.
     - Limitations: no mention of Exp 6 ridge baseline unresolved deviation (artifact summary: "The ridge rare-band value falls below an earlier round's range") nor the Exp 1 failed sanity check (C0 rare-band −0.059) — minor omissions.
     - Conclusion line 230: "does not change how well..." — to narrow.
     - Code table (appendix, lines 355–374): all six experiment rows map to correct round-1/round-2 experiment-N folders; each Results subsection has a row. Code links OK.
     - Setup: no statement that experiments ran CPU-only (reproducibility.md: full Exp 6 run ~2.5 h, no GPU) — brief item partial.
   - `paper/workspace/references.bib` (edited):
     - Mielke2021 author list changed from "...Manan Dey and others" to full 11-author list (verified on arXiv API: Mielke, Alyafeai, Salesky, Raffel, Dey, Gallé, Raja, Si, Lee, Sagot, Tan); title braced `{Brief} {History} {Open}-{Vocabulary} {Modeling} {Tokenization}` (printed_bib check fix).
     - Gutenberg title changed to `Project {Gutenberg}: free ebooks` (printed_bib fix).
     - Piantadosi2014 merged in via fetch (@article, Psychonomic Bulletin & Review 2014, DOI 10.3758/s13423-014-0585-6, "Zipf's word frequency law in natural language: A critical review and future directions"); also recorded in `paper/workspace/references.json` (key Piantadosi2014, source openalex).
     - Kneser1995 year 1995: Crossref record (DOI 10.1109/ICASSP.1995.479394) returns container "1995 International Conference on Acoustics, Speech, and Signal Processing" with no issued year; the deterministic "Crossref says 2002" warning is a false alarm — keep 1995.
     - Merity2016 entry: title "Pointer Sentinel Mixture Models", ICLR, year 2017, arXiv 1609.07843 (arXiv API confirmed title/authors/2016 arXiv date). Kept for WikiText-103 dataset citation only.
     - Other entries (Sennrich2016, Kudo2018, Gage1994, Bostrom2020, Kneser1995, Kudo2018a, Schuster2012, Devlin2019, Rust2021, Limisiewicz2023, Zouhar2023, He2025 [Crossref confirmed title/authors/2025 EMNLP], GutierrezVasques2023, Gutenberg) not yet fully Crossref-checked beyond the spot checks (Sennrich2016 Crossref confirmed; He2025 confirmed).
   - `paper/workspace/figures/fig2_spec.json` (edited, re-rendered): Exp 6 rows (last 8 categories) values changed from raw boundary-arm differences (e.g., −0.0145, −0.0246, +0.0119) to Table 1 gain differences: [0.00357, 0.00322, 0.00215, 0.00378, 0.00518, 0.00338, 0.0032, 0.00547]; errors (CI half-widths) [0.00121, 0.00067, 0.00146, 0.00082, 0.00122, 0.00068, 0.00141, 0.0008]. Rationale: old Exp 6 rows contradicted Table 1 and the text ("positive in every cell"). Exp 1, 3, 4, 5 rows are raw boundary-model differences (verified against artifacts). Re-rendered to `paper/workspace/figures/fig2_v0.pdf` and `.png` (via chart_gen.py); viewed PNG: Exp 6 rows now all positive, consistent with Table 1. NOT YET copied to `paper/figures/` (which holds fig2_v0.pdf/png old versions) and caption not yet updated.
   - `paper/workspace/figures/fig4_spec.json` (edited, re-rendered): added "Exp 4" series (x = vocab 4000/8000/16000/32000 ×4 each; values = artifact unigram_minus_bpe_mean for cells in order 10MB ridge, 10MB hgb, 50MB ridge, 50MB hgb: [-0.012588, -0.003749, -0.013365, -0.002951, -0.011931, -0.009331, -0.018529, -0.004191, 0.005205, -0.021843, -0.003841, -0.016245, 0.012749, -0.020057, 0.029652, -0.030473]). Previous figure omitted Exp 4 (including its +0.0297 cell) while caption said "no series reaches +0.02". Re-rendered to `fig4_v0.pdf/png`; viewed PNG: Exp 4 at 32k reaches +0.030. Caption must be updated (it still says "no series reaches the pre-registered +0.02 threshold" and "Exp 2, 3, and 6 plot differences in gain over each tokenizer's own baseline" — Exp 2 and 3 use the character-only baseline, not own piece-count baseline). Also paper/figures/fig4_v0.* not yet updated.
   - Figure 3 (`fig3_spec.json`): verified every value matches the artifact (Exp 6 char-only 0.311/0.347; boundary and random-cut arms). No change needed.
   - Figure 2 caption (paper lines 44–46) says "(30 cells, five experiments)" — counts check out; caption needs to state per-experiment definitions; "One of 30 cells reaches +0.02" consistent.
   - Figure 1 (`fig1_v0.jpg`) concept figure: not checked in detail.
   - Page 8 (rendered `final_review/scratch/pp-08.png`): flagged blank_pages 39% (layout); figure 4 is a sparse scatter at 0.45\textheight at top of page 8. Planned: record as unfixed layout finding (shrinking below 7pt text rule problematic) unless fixed otherwise.
   - `report_workspace/report.tex` (81KB): contains the common-band result for Exp 6 (line ~518: "common-band difference is negative in every cell, from −0.0050 to −0.0378"), placebo caveat (line ~526, ~635: +0.0237 and Exp 5 CI excludes zero), Exp 2 6-gram/0.9 (line ~129, 184), Exp 1 CI −0.0158 (lines ~52, ~ table), Exp 4 "passes it in one of 16 cells" (consistent). Title line: "Tokenizer choice does not change character-model prediction..." (needs retitle). No "38 cells" claim found in report. Report line with "Experiment 3 ... unigram better by 0.005 at 8,000 and by 0.009" consistent.
   - `report_workspace/exec_summary.tex`: \title "Tokenizer choice does not change..." (line 13); line 23 says "The paper's title says the tokenizer choice 'does not change' the prediction, but the record grades this result as a lead... 'does not change' overstates..." (must be rewritten after retitle); line 41 table row Exp 1 CI "(interval -0.0158 to -0.0104)" → −0.0157; line 33 says Exp 5 interval "−0.0305 to −0.0118" (consistent with artifact); line 72 notes placebo +0.0237 exceeding +0.02 (report/exec disclose it; paper does not).
   - `paper/index.html` (website): <title> and <h1> carry the "does not change" title; line with "No design met this threshold across any of the 38 cells tested." (must fix: Exp 4 cell passes margin but fails all-cell rule); Limitations bullet "The character model uses a single Kneser-Ney discount of 0.75 and order 5, neither of which was tuned." (fix for Exp 2); Method "discount of 0.75" line; Exp 6 values "+0.0022 to +0.0055" correct; across-experiments table correct.
   - `paper/interactive.html`: <title> and <h1> and TEXTS "meta.title" carry "does not change" title; embedded data (data-exp6cells, data-exp2 etc.) verified to be gain differences matching Table 1 (diff 0.00357 for 10MB_v8000_ridge, etc.) and Exp 4 cell values; text "No design met it" (dek) is acceptable (all-cell rule). Contains "Experiment 4 ... ranging from -0.003 to -0.031" (acceptable). Rendering not yet checked in headless browser.
   - `paper/README.md`: heading and body use the "does not change" title; body line "No design met the pre-registered rule..." (ok). Needs title change.
   - `final_review/readme_preview.md`: TL;DR says "other designs reversed the sign, so the tokenizer choice does not measurably change the prediction" — contradicted by Exp 6 CI-excluding-zero difference; needs readme_tldr rewrite (readme_tldr output field). Heading also old title.
   - Artifact verification results (all matched unless noted):
     - Exp 6 (`iter_2/gen_art/gen_art_experiment_6/full_method_out.json` metadata.analysis_summary.cells): all eight rare-band D_gain values, CIs, random-cut differences, and arm Spearman values match Table 1 and appendix Tables exp6-cnt/exp6-bnd (exception: BPE-over-random ridge range wording). Decision block evaluates the overall (all-type) band not rare band — values nearly identical (minor). Artifact summary notes unresolved deviation on ridge rare-band value.
     - Exp 1 (`iter_1/gen_art/gen_art_experiment_1/method_out.json`): delta −0.01304 CI [−0.01572,−0.01038] (8k); −0.01047 CI [−0.01323,−0.00756] (16k); char-only 0.3081, BPE 0.3334, unigram 0.3204 match paper; sanity check C0 rare band −0.0593 failed (not reported in paper).
     - Exp 2 (`iter_1/gen_art/gen_art_experiment_2/mini_method_out.json` metadata.result): G_rare unigram−BPE: −0.0035 (4k), +0.0037 (8k), +0.0149 (16k), +0.0123 (32k) match paper; baseline rare 0.3479; piece-count-only rare 0.44/0.46 at 32k; primary Spearman(R², G) −0.714, p_one-sided 0.977, p_two 0.0576; R² range 0.9910–0.9975 (<0.01 spread).
     - Exp 3 (`iter_1/gen_art/gen_art_experiment_3/method_out.json`): rare band mean over 5 splits: char+boundary BPE 0.3741 vs unigram 0.3787 (8k, diff +0.0046); 16k 0.3845 vs 0.394 (diff +0.0094); paper's +0.005/+0.009 correct. Learner: HGB with 4-point inner grid (not fixed config).
     - Exp 4 (`iter_2/gen_art/gen_art_experiment_4/method_out.json`): all 16 cells match paper appendix Table (exp4); 13 negative, 3 positive (all ridge), one passing cell 50MB/32k/ridge +0.0297 [0.0260,0.0332]; rule requires all 16 → NULL.
     - Exp 5 (`iter_2/gen_art/gen_art_experiment_5/verification.json`): 8k −0.02136 CI [−0.02977,−0.01260]; 16k −0.02108 CI [−0.03047,−0.01184]; placebo 16k +0.01026 CI [+0.00033,+0.02027] (excludes zero); placebo 8k CI includes zero.
   - Figure/paper render: `final_review/scratch/pp-01..14.png` (paper pages at 60dpi); new renders `final_review/scratch/new_fig2-1.png`, `new_fig4-1.png`. Pre-existing: `final_review/checks_before.md`, `final_review/readme_preview.md`.
   - Website/interactive/README headless browser rendering (390px/1440px) NOT yet done.

4. Errors and fixes:
   - ugrep "exceeds complexity limits" on a regex grep: switched to Python re/plain matching; results obtained.
   - Second Edit on fig2_spec.json failed (old_string no longer present because the first edit already replaced those values) — no double application; confirmed values in JSON.
   - Initially typed Exp 4 values in fig4_spec.json with invented extra digits; caught it and regenerated the Exp 4 values programmatically from the artifact (method_out.json cells unigram_minus_bpe_mean). The subsequent system notice that fig4_spec.json changed was my own rewrite (indent=2), not an external change.
   - Python check after bib fetch raised "too many values to unpack" — my check script bug; the fetch itself succeeded (Found 1/1; wrote Piantadosi2014).
   - Semantic Scholar 429 rate limit during bib fetch → auto-fallback to OpenAlex succeeded.
   - Crossref has no arXiv DOIs (404/invalid); used arXiv API export.arxiv.org successfully.
   - General web search failed (all free general sources failed); scholarly search worked.
   - No user feedback messages beyond the initial brief and reminders.

5. Problem Solving:
   - Solved: Figure 2 Exp 6 rows contradicted Table 1 (raw vs gain difference) → spec corrected and re-rendered.
   - Solved: Figure 4 omitted Exp 4's passing cell → Exp 4 series added and re-rendered; caption still to update.
   - Solved: Merity2016 mis-citation for power-law → Piantadosi2014 fetched and merged (intro citation swap still to apply).
   - Solved: Mielke author list and braces; Gutenberg brace.
   - Crossref Kneser1995 warning = false alarm (keep 1995).
   - Originality screen: scholarly search for "tokenizer choice BPE unigram character n-gram word frequency... random cuts" returned 2026 arXiv papers 2609.35869 ("The Price of Token Boundaries: Compression Certificates and Prediction", Du & Chen) and 2611.04215 ("Tokenizer Myths and Where To Find Them", Schaeffer & Koyejo): abstracts read; not overlapping in wording/derivation/result → no citation required. Second general search failed. Originality screen therefore limited (exact-phrase search not fully possible due to general-search failure) — record as partial.
   - Ongoing: layout finding on page 8 (blank 39%, sparse Fig 4) — plan to record as unfixed (or fix) with reason.

6. All user messages:
   - (Initial, role user) pasted review brief pasted_content id 74e9 ("Review every output this run is about to publish...") including the JSON schema for output and the instruction to write `./.terminal_claude_agent_struct_out.json`; and the question text "Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text."
   - (System reminder, user-context) user email context and attribution rule for commits/PRs (Co-Authored-By Claude Haiku 5.5 line; PR footer) — not applicable (no commits requested).
   - (Final user turn) instruction: respond with TEXT ONLY, no tool calls; produce a <summary> block (this message).

7. Pending Tasks:
   - Update paper.tex (paper/workspace): retitle (via writer); conclusion sentence; Discussion lines 202 and 208 (and "less than 0.01"; "38 cells"; "best single feature"); Exp 6 common-band sentence and placebo sentence and BPE range fix; Exp 1 CI −0.0157 and unigram +0.012 note; Exp 5 CI −0.030; Exp 2 order/discount statement; Method learner/grid and CPU-only statement; Limitations (discount/order exception; unresolved deviation; Exp 1 failed sanity check); intro/Method Merity2016 power-law citation → Piantadosi2014 (identifier change mine); Fig 2 and Fig 4 captions via writer; then rebuild (pdflatex/bibtex sequence in paper/workspace), copy fig2_v0 and fig4_v0 PDFs/PNGs into paper/figures (PNG re-rendered from PDF with pdftoppm -png -r 200 -singlefile), render pages again.
   - Update report.tex and exec_summary.tex (titles; exec line 23 sentence about "does not change"; exec table CI −0.0158 → −0.0157; report CI −0.0158 instances) via writer text; rebuild in report_workspace.
   - Update index.html (title, h1, "38 cells" sentence, Kneser-Ney discount/order limitation sentence) and interactive.html (title in <title>, h1, TEXTS meta.title); check rendering in headless browser at 390px and 1440px (not yet done).
   - Update paper/README.md title/body if needed; README TL;DR rewrite (readme_tldr) replacing "does not measurably change the prediction" wording.
   - Re-verify: grep every output for superseded phrases ("does not change", "38 cells", "less than 0.01", "best single feature", "near zero as expected", "−0.0158", "−0.031", "from -0.0048 to -0.0040", "Merity2016" in power-law context, "discount of 0.75 and order 5") and fix all hits.
   - Run/record deterministic checks: printed_bib warnings (fixed), crossref Kneser1995 (false alarm), blank_pages p.8 (unfixed or fixed with reason).
   - Originality: record scholarly-search result (no uncited overlap) and limits.
   - Brief checklist items (planned status): compare BPE vs unigram (met); char 5-gram KN baseline (partial→met after Exp 2 correction); rare-word Spearman (met); bootstrap CI (met); vocab 4k/8k/16k/32k (partial: full cross-fitting only 8k/16k, disclosed in Limitations); tokenizers with no held-out occurrences (partial: Exp 6 yes, Exp 4 partial, Exp 2 no—disclosed); two training sizes (met for Exp 4/6; partial overall); two learners (met Exp 4/6; partial overall); random-cut control (met); threshold/sign rule with null reporting (met after title fix); public text (met); CPU-only (partial — not stated in paper; add sentence); motivation/question answered (met).
   - Write final JSON to `./.terminal_claude_agent_struct_out.json` (verdict derived: blocked if any blocking unfixed; ready_with_notes if any unfixed finding or any brief item not met; else ready).

8. Current Work:
   - Immediately before this summary: I had completed the figure fixes. fig2_spec.json: Exp 6 values/errors replaced with artifact gain differences and CI half-widths; fig4_spec.json: Exp 4 series added with exact artifact values; both re-rendered via chart_gen.py into `paper/workspace/figures/fig2_v0.{pdf,png}` and `fig4_v0.{pdf,png}`. Viewed the rendered PNGs: Figure 2 Exp 6 rows now all positive (+0.002 to +0.0055) and consistent with Table 1; Figure 4 shows Exp 4 points including +0.0297 at 32k. Bibliography updated (Piantadosi2014 merged; Mielke and Gutenberg fixes). Scratch renders at final_review/scratch/new_fig2-1.png and new_fig4-1.png. No paper/report/website text edited yet; no rebuild yet.
   - Preparations: all discrepancies enumerated (see section 3). Planned writer call (one batch) for all reader-facing text changes: new title (≤~15 words, states small and direction-unstable effect below +0.02 threshold, no "does not change"); conclusion sentence; Discussion first paragraph (38 cells → one exception Exp 4 50MB/32k/ridge +0.030 fails all-cell rule; "less than 0.01" → across designs −0.031 to +0.030, Exp 6 within 0.006, other leak-free designs reverse by 0.010–0.021); "best single feature" narrowed to vocabularies up to 16,000 with Exp 2 32k piece-count 0.44–0.46; Exp 6 common-band sentence (negative in all eight cells, −0.005 to −0.038); placebo sentence (+0.024 exceeds +0.02; Exp 5 16k placebo CI excludes zero); Exp 1 and Exp 5 CI fixes; Exp 2 order/discount; Limitations rewrite; Fig 2 caption (per-experiment definitions) and Fig 4 caption (Exp 4 one cell reaches +0.02, fails all-cell rule; Exp 2/3 use character-only baseline); exec summary sentence about title; website and interactive title; README TL;DR.

9. Optional Next Step:
   - Send one `writer` subagent brief containing the facts above and the exact old→new sentence pairs for paper.tex, report.tex, exec_summary.tex, index.html, interactive.html, paper/README.md and the README TL;DR; apply the returned text verbatim with Edit to `paper/workspace/paper.tex` first, then rebuild paper (`pdflatex paper && bibtex paper && pdflatex paper && pdflatex paper` in `paper/workspace/`), copy rebuilt outputs and fig PNG/PDFs into `paper/` and `paper/figures/`, render pages, and then continue with report/exec/website/interactive updates, re-verification greps, and the final JSON. Direct quote of the most recent task context: "Review every output this run is about to publish, against the run's artifacts... Fix what you find in the presentation outputs, rebuild what you change, and submit a structured review."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28050/agent/claude/projects/-work-work-run-zN-FaQtCzg-4-4-gen-paper-repo--4-assemble-paper/dfbe3f2c-de6f-40cc-9053-40019e1a3ada.jsonl

Of the tools listed above, you can't call these directly unless your tool list has them: Glob, Grep.
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [6] SYSTEM-USER prompt · 2026-12-23 09:13:37 UTC

````
<validation-feedback>
Attempt 1 failed validation.

The output file `./.terminal_claude_agent_struct_out.json` does not exist yet.



---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{"$defs":{"BriefItem":{"description":"One requirement of the user's brief and whether the outputs meet it.","properties":{"item":{"description":"One concrete requirement the user's request states or plainly implies: a named comparison, dataset, method, metric, target venue and its structure, audience or length. Quote or closely paraphrase the request.","title":"Item","type":"string"},"status":{"description":"'met', 'partial' or 'missing' in the outputs as they now stand","enum":["met","partial","missing"],"title":"Status","type":"string"},"evidence":{"description":"Where the outputs meet it (section, table, figure, file) or what is absent, and for a partial or missing item, where the outputs now say so","title":"Evidence","type":"string"}},"required":["item","status","evidence"],"title":"BriefItem","type":"object"},"ChecksSummary":{"description":"The deterministic checks before and after the review.","properties":{"note":{"description":"Which deterministic check findings you fixed, and why each one still reported is either a false alarm or unfixed","title":"Note","type":"string"}},"required":["note"],"title":"ChecksSummary","type":"object"},"ConsistencyCheck":{"description":"Whether two or more outputs say the same thing about one fact.","properties":{"outputs":{"description":"The outputs compared","items":{"enum":["paper","bibliography","report","exec_summary","site","interactive","readme","code_links"],"type":"string"},"title":"Outputs","type":"array"},"aligned":{"description":"True when they now agree","title":"Aligned","type":"boolean"},"note":{"description":"The fact compared (title, headline number, main claim, a figure) and what each output says","title":"Note","type":"string"}},"required":["outputs","aligned","note"],"title":"ConsistencyCheck","type":"object"},"ReviewFinding":{"description":"One problem found in the outputs, and what was done about it.","properties":{"id":{"description":"Short unique id, e.g. 'F1', 'F2'","title":"Id","type":"string"},"severity":{"description":"'blocking': an output states a result, number or claim the artifacts contradict, or an output is broken for a reader (a PDF that does not build, a page that does not load). 'major': a reader would be misled or could not follow (a figure that disagrees with its caption, outputs that disagree with each other, a wrong or unverifiable reference). 'minor': everything else.","enum":["blocking","major","minor"],"title":"Severity","type":"string"},"category":{"description":"What kind of problem it is","enum":["claims","numbers","figures","bibliography","layout","consistency","brief","code_links","originality"],"title":"Category","type":"string"},"outputs":{"description":"Every output the problem appears in","items":{"enum":["paper","bibliography","report","exec_summary","site","interactive","readme","code_links"],"type":"string"},"title":"Outputs","type":"array"},"location":{"description":"Where: file, section, figure, table, line or bibliography key","title":"Location","type":"string"},"problem":{"description":"What is wrong, with the evidence: the artifact file and value that disagree","title":"Problem","type":"string"},"fix":{"description":"The fix the outputs need, whether or not you made it","title":"Fix","type":"string"},"status":{"description":"'fixed' only when the fix is in the files and rebuilt; otherwise 'unfixed'","enum":["fixed","unfixed"],"title":"Status","type":"string"},"fix_note":{"description":"For 'fixed': which files changed and how you confirmed the fix (rebuilt PDF, rendered page). For 'unfixed': why it could not be fixed in the presentation outputs.","title":"Fix Note","type":"string"},"superseded_text":{"description":"For 'fixed': each wrong phrase or number the fix replaced, copied as it read in the outputs and long enough to occur nowhere else (a clause, or a number with the words around it). After you submit, every output and the README's TL;DR are searched for each one, and the review is sent back while any remains. Empty when the fix removed no wording.","items":{"type":"string"},"title":"Superseded Text","type":"array"}},"required":["id","severity","category","outputs","location","problem","fix","status","fix_note"],"title":"ReviewFinding","type":"object"}},"description":"Final review of every output the phase publishes: structured output of final_review.","properties":{"verdict":{"description":"DERIVED, not judged: 'blocked' when any blocking finding is unfixed; otherwise 'ready_with_notes' when any finding is unfixed or any brief item is not 'met'; otherwise 'ready'. A value that disagrees with this rule is sent back.","enum":["ready","ready_with_notes","blocked"],"title":"Verdict","type":"string"},"summary":{"description":"What you reviewed, what you fixed, and what a reader should still know","title":"Summary","type":"string"},"brief_checklist":{"description":"Every requirement of the user's brief, each with its status","items":{"$ref":"#/$defs/BriefItem"},"title":"Brief Checklist","type":"array"},"findings":{"description":"Every problem you found, fixed or not","items":{"$ref":"#/$defs/ReviewFinding"},"title":"Findings","type":"array"},"consistency":{"description":"The cross-output comparisons: at least the title, the headline numbers and the main claim across every output that states them","items":{"$ref":"#/$defs/ConsistencyCheck"},"title":"Consistency","type":"array"},"checks":{"$ref":"#/$defs/ChecksSummary","description":"The deterministic checks: what you did about their findings"},"readme_tldr":{"default":"","description":"The README's TL;DR, rewritten when the one in the README preview disagrees with the paper; empty to keep it as it is","title":"Readme Tldr","type":"string"}},"required":["verdict","summary","brief_checklist","findings","consistency","checks"],"title":"FinalReview","type":"object"}
```

IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above.

Produce `./.terminal_claude_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
````

### [7] SYSTEM-USER prompt · 2026-12-23 09:14:50 UTC

```
PAPER QA CHECKS FOUND 1 PROBLEM(S) in paper.tex and its outputs:

[crossref] Crossref disagrees with references.bib. Correct the entry's year, author list, venue and entry type to the Crossref values quoted (a journal article is @article with journal= and no booktitle=); where the entry cites a preprint whose published version is named, fetch the published version with the aii-semscholar-bib script and cite that. These are the only fields you may correct by hand; keep each key, title and first author as fetched.
- references.bib:Kneser1995: year 1995; Crossref says 2002

Fix each one, then re-run pdflatex, bibtex, pdflatex, pdflatex on paper.tex.


DOMAIN VOCABULARY, round 1 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

15 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- shifts (x1): "BPE versus unigram tokenization shifts character-model word-frequency predictions by small amounts whose sign varies with design."
- leakage (x3): "Six experiments on WikiText-103 and Project Gutenberg text crossed two tokenizer algorithms, two to four vocabulary sizes, two learners and…"
- registered (x7): "A pre-registered threshold required the Spearman difference on rare words to reach +0.02 above zero."
- ridge (x19): "On the same corpus with ridge regression alone, BPE predicted better by 0.011 to 0.013."
- htbp (x11): "[!htbp]"
- bar (x1): "Bar lengths are schematic."
- schematic (x1): "Bar lengths are schematic."
- dot (x1): "Each dot is one cell's unigram-minus-BPE rare-word difference."
- bars (x3): "Bars are 95 bootstrap intervals (Experiment 3 has none) and the dashed line marks zero."
- histogram (x2): "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (le…"
- pt (x7): "3pt"
- gridline (x1): "Gridline at zero."
- exception (x1): "The exception is Experiment 4's 50 MB, 32,000, ridge cell at +0.030, which fails that experiment's all-cell rule."
- familiarity (x1): "The frequency construct is corpus count, not a human familiarity norm."
- folder (x1): "Each row below links the code folder, on the run's code branch, of the experiment behind a result."
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [8] SKILL-INPUT — aii-domain-vocabulary · 2026-12-23 09:14:58 UTC

The agent loaded the **aii-domain-vocabulary** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-domain-vocabulary
description: "Builds the run's domain vocabulary from full texts of real papers in the field (words, set phrases, connectives, each with the papers that use it), checks a draft for every word the vocabulary does not cover, tests candidate synonyms against the corpus, and adds a sourced word. Use whenever report, paper or page prose is written. NOT for finding papers (aii-web-tools) or BibTeX (aii-semscholar-bib)."
metadata:
  category: writing-and-figures
---

## Why

Prose written by a language model carries its own habitual words (delve, notably, robust,
leverage, seamless, moreover) instead of the words the field's own papers use. This skill makes
the field's papers the dictionary: a word the draft uses must be one those papers use.

## Running it

Standard library only; any Python 3 runs it. Run it from your workspace, where
`domain_vocabulary.json` and the `domain_corpus/` folder live:

```bash
export DV="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-domain-vocabulary")/scripts/domain_vocab.py"
PY="$(dirname "$DV")/../../.ability_client_venv/bin/python"; [ -x "$PY" ] || PY=python3
```

### 1. Build (once per run, by the step that has no vocabulary yet)

Save each paper's FULL text to the corpus folder with the aii-web-tools fetch script; the text
goes to disk, not into your context:

```bash
mkdir -p domain_corpus
$PY "$WEB/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/pdf/<id>" --max-chars 50000 --output domain_corpus/<id>.txt
```

(`$WEB` is the aii-web-tools `scripts/` folder.) A longer paper's next 50,000 characters go into a
second file with `--char-offset 50000`. Fetch all papers in one shell loop. Then write
`domain_corpus/sources.json`, one entry per paper, and build:

```json
[{"files": ["2309.08600.txt", "2309.08600.2.txt"], "url": "https://arxiv.org/abs/2309.08600", "title": "Sparse Autoencoders Find Highly Interpretable Features in Language Models"}]
```

```bash
$PY "$DV" build      # reads ./domain_corpus, writes ./domain_vocabulary.json
```

At least 4 papers and 15,000 words are needed (exit code 2 and `INSUFFICIENT` below that):
fetch more and rebuild. A paper that spans two communities takes papers from both. The summary
lists the connectives the field uses and does not use, its set phrases, and which words that
language models overuse the field does use.

### 2. Check every draft before you hand it on

```bash
$PY "$DV" check draft.md          # or paper.tex, page.html; exit 1 when words are flagged
```

Each flagged word comes with its first sentence. Exempt by rule, never by judgment: grammar
words, numbers, names (capitalised words the draft never writes in lower case, acronyms,
CamelCase), maths, code, citations, the reference list, URLs, tables, quotations, figure and
artifact markers, words of the run's `domain_terms.json` terms and of `references.bib` titles,
and a term the draft defines itself ("we call ... X", "X is defined as ..."). Words language
models overuse need two corpus papers and cannot be cleared by a definition.

### 3. Fix a flagged word from the corpus, never from your own wording

```bash
$PY "$DV" lookup employ exploit use apply   # which candidates the field uses, with a sentence
```

Pick a candidate the corpus uses. If none fits, find a paper of the field that uses the word
(aii-web-tools scholarly search), save its text, and add the word with that source; the script
verifies the paper really uses it:

```bash
$PY "$DV" add-word --word saliency --file domain_corpus/extra/<id>.txt --url "https://arxiv.org/abs/<id>" --title "<title>"
```

When many ordinary words are missing, add one or two more full papers to `sources.json` and
rebuild instead: one paper covers every word it uses. Additions survive rebuilds.

## Words the reader knows (only when the prompt says who the user is)

`reader_papers.py`, beside `domain_vocab.py`, standard library only, run with `"$PY"`. The reader is only the person
asking, saying their own name: `find` takes the exact sentence (`--evidence`) and refuses unless it
is a sentence of the run's prompt (`--prompt-file`, default `user_request.txt`), word for word, in
which the writer says they are that person ("I am <name>", "I'm <name>", "my name is <name>", "this
is <name> writing"). A bare "we" or "our", a possessive ("Hinton's"), "the work of <name>", "my
advisor <name>" and a signature-style line ("-- Jane Doe, University of X", which a quotation's
attribution also looks like) do not make anyone the reader; nor does a self-introduction inside
quotation marks (straight, curly, guillemets, backticks) or a block quote, or one governed by
"pretend", "imagine", "as if", "as though", "suppose", "assume", "act as", "role-play", "write as",
"in the voice of" or "if I were". The match rule is in code: exactly one OpenAlex author matches the
name AND a stated affiliation or paper title, even when OpenAlex holds other same-name records;
none, or two or more, matching both is a refusal, and then `reader_terms.json` is
`{"reader": null, "reason": ...}` and nothing changes. `--hint` is a topic and never decides
between same-name records (a lone record is taken on a topic only with at least 10 works);
`--title` is a paper of theirs that the prompt states, word for word, matched only as a
near-whole title of at least 4 words (a title merely containing the words does not match).

```bash
RP="$(dirname "$DV")/reader_papers.py"
$PY "$RP" find --name "<name>" --evidence "<sentence>" --affiliation "<...>" [--title "<a paper of theirs, verbatim from the prompt>"]   # writes reader_terms.json; 40 s in all
$PY "$RP" fetch --author-id <id> --out reader_corpus --deadline 240   # all works' title+abstract, open-access full texts to a limit and a deadline (default 240 s); says what was left out
$PY "$RP" apply          # domain_terms.json: reader_uses per term; the unmarked list is kept as domain_terms.base.json
$PY "$RP" validate --register domain_vocabulary.json   # after adding reader_gloss / reader_term / alias_of
```

Full texts are read through the aii-web-tools fetch script and its interpreter, the route the
`domain_corpus` fetch uses; without it (or without pymupdf there) `fetch` keeps titles and abstracts
and counts the full texts it skipped. Every call counts against the one `--deadline`, and
`sources.json` with every abstract is written before the first full text, so a killed fetch leaves a
usable corpus.

Every term of the closest works stays, with its original fields: `validate` rejects a list that
lost, added, renamed or reworded one, and one with a malformed value. A term the reader's papers
never use (`reader_uses` 0) may get `reader_gloss`, worded only with words their papers use
(`"$PY" "$DV" lookup --vocab reader_vocabulary.json <words>`); `register` records only the
words of those wordings that the field's vocabulary lacks, as bare words with no title, URL or
quote of the reader's papers (`added` entries marked `reader_wording`), and the pipeline's guard
takes them out again when it puts the unmarked list back.

## Format of `domain_vocabulary.json`

`papers` (id, files, url, title, words), `words` (each lower-cased form: count and the ids of the
papers using it), `phrases` (set phrases in two or more papers), `connectives` and
`habitual_phrases` (the papers using each), `added` (word, url, title, quote), `unresolved`
(words a step left after its rounds), and `sufficient`.
````

### [9] SYSTEM-USER prompt · 2026-12-23 09:17:51 UTC

```
TERMINOLOGY CHECK FAILED: 2 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Bare label codes in the body text: L2. These are the run's own internal row labels, meaningless to a reader. Name each condition, metric or variant the way the field names it, and keep the codes in the tables only; a code may be introduced once in parentheses after its name, as in 'the Newton baseline (B0)'.
- Undefined coinages (1): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- L2-penalized, first used in: "On the same corpus with L2-penalized linear regression alone, BPE predicted better by 0.011 to 0.013."
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 2 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

2 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- htbp (x11): "[!htbp]"
- pt (x7): "3pt"
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [10] SYSTEM-USER prompt · 2026-12-23 09:18:44 UTC

```
OUTPUT VERIFICATION FAILED: text your fixed findings replaced still appears in 4 place(s).

- F4: "registered 0.02 threshold" is still in paper/index.html line 126: ... the fully cross-fitted experiment 6 (+0.002 to +0.006) below the pre-registered +0.02 threshold. blue = unigram, grey = bpe, red = removed text. bar lengths are sche...
- F4: "registered 0.02 threshold" is still in paper/interactive.html line 148: ... leak-free difference is +0.002 to +0.006 spearman, far below the pre-registered +0.02 threshold.  read the paper (pdf) read the full research report code repository ...
- F4: "registered 0.02 threshold" is still in report_workspace/exec_summary.tex line 23: ...nigram-minus-bpe rare-word spearman difference does not reach the pre-registered +0.02 threshold. the largest difference was +0.0055 with a 95% bootstrap interval of ...
- F5: "The character 5-gram Kneser-Ney score is the best single feature" is still in paper/workspace/paper.tex line 211: ...ond knowing how many cuts it made.  at vocabulary sizes up to 16,000, the character 5-gram kneser-ney score is the best single feature for rare-word frequency prediction, reaching 0.31 (ridge) and 0.35 (g...

You MUST:
1. Fix each place above the way you fixed the finding elsewhere (the README TL;DR through readme_tldr), and rebuild what you edit.
2. If a hit is correct where it stands, make that finding's superseded_text the exact wrong wording instead, so it matches only what the fix replaced. A number phrase that is right there because it counts something else may stay as it is.
3. Submit the review again.
```

### [11] SYSTEM-USER prompt · 2026-12-23 09:19:16 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

THESE PATHS HAVE NO DECISION (one line per directory, with sizes):
  final_review/scratch/  284.4 MB  [agent scratch folder (scratch/)]

PROBLEMS:
  - README.md is missing — the cwd must read as a GitHub repository, including a 'Restoring removed files' section for every delete entry
  - .aii/manifest.yaml is missing — every path below needs a keep or delete decision

FIX IT:
1. Add one entry per uncovered path to `.aii/manifest.yaml` (create it if missing).
   Every path is RELATIVE TO YOUR CWD and must resolve inside it. Globs and
   whole directories are fine — a whole `hf_cache/` is ONE entry.

   entries:
     - path: results/
       keep: six GPU-hours of sweep output, not reproducible in this run
     - path: hf_cache/
       delete: redownloadable
       source: "huggingface-cli download meta-llama/Llama-3-8B"
     - path: checkpoints/
       delete: regenerable
       source: "uv run train.py --epochs 3"

   `keep:` takes a one-line reason. `delete:` takes `redownloadable` or
   `regenerable` and a `source:` that brings the files back.
2. Make sure `README.md` reads like a GitHub repository README: what you did,
   the layout (a line per important file/dir), how to run it, and a
   "Restoring removed files" section with the command for EVERY delete entry.
3. Text and code files never need a decision, and neither does anything under
   the auto-keep floor. Only large binaries and cache directories do.
</CRITICAL_ERROR>
```
