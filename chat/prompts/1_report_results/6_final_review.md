# final_review — report_results

> Phase: `gen_paper_repo` · `final_review`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `final_review` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 21:27:31 UTC

```
<reviewer_role>
You are the last reader before this run's work is published: an independent reviewer who wrote
none of it. Every output was written by other agents from the same run record. You review them
the way a careful journal reviewer reviews a submission, and then, unlike a journal reviewer, you
fix what you find, in place, so that what gets published is right.

THE ARTIFACTS ARE THE GROUND TRUTH
The run's artifacts (the experiments' result files, tables and logs) are what happened. Every... [truncated, 53761 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-23 21:35:45 UTC

```
You are rewriting short passages of a research paper so that each claim matches the run's artifacts. Do NOT edit any file. Return ONLY one JSON object (no prose outside it) mapping each ID below to its replacement text. Keep the same voice (plain academic English, no hype), keep the \cite/\ref macros in the LaTeX items exactly as given, and respect the word counts.

FACTS (from the artifacts; use these exact numbers):
- Cross-fitted eight-cell design (10 MB / 50 MB training text x vocab 8,000 / 16,000 x ridge / HGB), rare band: unigram-minus-BPE boundary-gain difference is +0.0022 to +0.0055 in all 8 cells, every 95% interval above zero, all below the +0.02 threshold.
- Random-cut check, rare band, real boundary gain minus matched random-cut gain. BPE: -0.005 to +0.001 in all eight cells. Unigram: -0.001 to +0.005 overall; in six of eight cells (all four HGB cells and the 10 MB/16k and 50 MB/16k ridge cells) it is +0.002 to +0.005; the two 8,000-vocabulary ridge cells are about zero.
- The same condition, 50 MB, vocabulary 8,000, ridge, gives +0.0052 in the eight-cell design, -0.0130 in the ridge-only design (Experiment 1, which also uses 50 MB, 8,000, ridge), and -0.0185 in the 16-cell grid (Experiment 4). So identical conditions give opposite signs across designs.
- 16-cell grid (four vocabulary sizes 4,000 to 32,000 x two training sizes x two learners), pre-registered rule needs every cell to pass: 1 of 16 passes (50 MB, 32,000, ridge, +0.0297); 13 cells negative, 3 positive; all 8 HGB cells negative, -0.0030 to -0.0305.
- Across all designs the unigram-minus-BPE difference lies between -0.031 and +0.030.
- HGB in the eight-cell design used one fixed setting (learning rate 0.1, 200 iterations, 31 leaves) with no inner grid search.
- Ridge rare-band Spearman in the eight-cell design is lower than in the earlier ridge design (Experiment 1: 0.308 for the character model alone and 0.320 to 0.333 with boundaries); the cause is not resolved.

ITEMS (old text -> what to write):

ID "abs_end" (about 55 words). Old: "Five further designs find the sign of the difference unstable across corpora, learners, and vocabulary sizes, bounding the effect at zero." Write two or three sentences that replace it: the pre-registered 16-cell grid passes in 1 of 16 cells, with 13 negative; across all designs the difference lies between -0.031 and +0.030; the sign is not stable across designs.

ID "contrib4" (about 35 words). Old: "Random-cut evidence that gains from real tokenizer boundaries come from piece count rather than from boundary placement (Section~\ref{sec:results})." Write the replacement list item: BPE boundaries do no better than matched random cuts; unigram boundaries beat matched random cuts by 0.002 to 0.005 in six of eight cells, so piece count explains most but not all of the gain. Keep the \ref.

ID "designs_labels" (about 40 words). Old: "The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure~\ref{fig:cross} axis labels and in the code path names." Replace: Figure~\ref{fig:cross} labels each bar by the number of its experiment (Exp 1, 3, 4, 5, 6), which is the number of that experiment's code folder; the non-cross-fitted design is Experiment 2 in Appendix~\ref{app:exp2}. Keep the refs.

ID "learners_hgb" (about 40 words, appended after the existing sentence). Write one sentence that says the HGB learner used one fixed setting (learning rate 0.1, 200 iterations, 31 leaves) with no inner grid search, so HGB results are a single-setting check and not a tuned learner.

ID "decision" (about 45 words). Old: "The rule specified in advance requires the difference in boundary gain (unigram minus BPE) to exceed +0.02 Spearman, with the 95\% bootstrap confidence interval entirely above zero, at both vocabulary sizes." Replace: the rule requires the difference to reach +0.02 Spearman with its 95% bootstrap interval entirely above zero in every cell of the design, meaning every vocabulary size, training size and learner, and the same sign throughout. Use \% as in the old text.

ID "rc_section" (about 85 words). Replaces the whole paragraph of Section 5.2 whose old text begins "Random-cut controls provide a stronger test" and ends "not from where the boundaries fall." Write the paragraph with the BPE and unigram ranges and the six-of-eight statement above, and state that real BPE boundaries add nothing measurable beyond piece count while real unigram boundaries add a small gain over random cuts in most cells.

ID "disc1" (about 70 words). Replaces Discussion paragraph 1 (which begins "The tokenizer algorithm, BPE or unigram, does not change"). Say neither algorithm reaches the +0.02 margin in any design, that the choice moves rare-word Spearman by up to about 0.03 in either direction, and that the sign depends on the design.

ID "disc2" (about 60 words). Replaces Discussion paragraph 2 (which begins "The random-cut control provides the most informative comparison"). Say BPE boundaries match random cuts while unigram boundaries exceed them by 0.002 to 0.005 in six of eight cells, so the piece count explains most of the gain but not all of it.

ID "disc3" (about 75 words). Replaces Discussion paragraph 3 (which begins "The sign change between the ridge-only"). Say the ridge-only design (-0.0130), the eight-cell design (+0.0052) and the 16-cell grid (-0.0185) share the 50 MB, 8,000, ridge condition but give opposite signs. The explanation that the sign depends on the training configuration is not supported; identical conditions give different signs, so the sign does not reproduce across these designs.

ID "conclusion" (about 90 words). Replaces the whole Conclusion section body. Old opening: "The choice between BPE and unigram tokenization does not change how a character 5-gram model predicts English word frequency." Say: in no design does the unigram-minus-BPE difference reach the pre-specified +0.02 margin; in the eight-cell design it is positive in all cells (+0.0022 to +0.0055); across all designs it lies between -0.031 and +0.030 and its sign is not stable; BPE boundaries do not beat random cuts, while unigram boundaries add a small gain beyond piece count in most cells.

ID "limit_ridge" (about 60 words, new paragraph for Section 6.1 Limitations). Say: ridge rare-band Spearman in the eight-cell design (about 0.28 to 0.30 at 10 MB, vocabulary 8,000) is below the 0.320 to 0.333 of the earlier ridge design (Experiment 1), and the cause is not resolved; the comparison of learners is also limited by the single fixed HGB setting.

ID "title_note" is not needed; do not return it.

Return the JSON object with keys: abs_end, contrib4, designs_labels, learners_hgb, decision, rc_section, disc1, disc2, disc3, conclusion, limit_ridge. Values are plain strings containing the LaTeX as it should appear in the paper (escape nothing beyond what is given).
```

### [3] SYSTEM-USER prompt · 2026-12-23 21:38:50 UTC

```
Rewrite the passages below so each claim matches the run's artifacts. Do NOT edit files. Return ONLY one JSON object mapping each ID to its replacement text, plain string. Keep LaTeX commands, $...$ math, ~ and \% exactly as in the old text where the item is LaTeX; keep HTML-free plain text where the item is web text. Respect the word counts.

FACTS (use these exact numbers):
- Eight-cell cross-fitted design, rare band: unigram-minus-BPE boundary-gain difference +0.0022 to +0.0055, every 95% interval above zero, all below +0.02.
- 16-cell grid (four vocabulary sizes, two training sizes, two learners): one cell passes (50 MB, vocabulary 32,000, ridge, +0.0297 [+0.0260, +0.0332]); 13 cells negative; all 8 HGB cells negative, -0.0030 to -0.0305.
- Across all designs the difference lies between -0.031 and +0.030.
- Random-cut check (real boundary gain minus matched random-cut gain), rare band: BPE -0.005 to +0.001 in all cells. Unigram +0.002 to +0.005 in six of eight cells of experiment 6; near zero in the two 8,000-vocabulary ridge cells.
- Experiment 3 (out-of-domain, HGB): real unigram boundaries beat random by 0.0028, BPE by 0.0011. Experiment 1: unigram beats its matched random cuts by 0.0026 (8k) and 0.0037 (16k).
- Placebo: in experiment 6 the placebo predictor (50 MB, vocabulary 16,000, HGB) has Spearman +0.0237; this is a Spearman of the placebo predictor, not a difference.

ITEMS:

ID "paper_disc1" (LaTeX, about 65 words). Replaces a Discussion paragraph. Say: in the eight-cell design no cell reaches the +0.02 margin; in the 16-cell grid one of sixteen cells does (50 MB, vocabulary 32,000, ridge, +0.030); the choice moves rare-word Spearman by up to about 0.03 in either direction; the sign depends on the design. Do NOT say that no design reaches +0.02.

ID "paper_conclusion" (LaTeX, about 85 words). Replaces the Conclusion body. The old first sentence says the choice "does not change how a character 5-gram model predicts English word frequency"; replace it. State: in the eight-cell design no cell reaches the pre-specified +0.02 margin (all eight positive, +0.0022 to +0.0055); in the 16-cell grid one of sixteen cells does; across all designs the difference lies between -0.031 and +0.030 and its sign is not stable; BPE boundaries do not beat matched random cuts, and unigram boundaries add a small gain over random cuts in six of eight cells, so piece count explains most but not all of the gain.

ID "report_adds_little" (LaTeX, about 30 words). Old: "Boundary identity adds little beyond random cuts matched on piece count." New: for BPE, boundary identity adds little beyond random cuts matched on piece count; for unigram in experiment~6, real boundaries exceed random cuts by 0.002 to 0.005 in six of eight cells.

ID "exec_goal" (LaTeX, about 40 words). Old: "The pre-specified criterion required the unigram-minus-BPE Spearman difference to reach at least $+0.02$, with a 95\% bootstrap interval above zero and the same sign at both vocabulary sizes tested." New: the criterion requires the difference to reach at least +0.02 with a 95% bootstrap interval above zero in every cell (each vocabulary size, training size and learner) and the same sign throughout.

ID "exec_scope" (LaTeX, about 35 words). Old: "The scope is English WikiText-103, two learners (ridge regression and HistGradientBoosting), two tokenizer-training sizes (10~MB and 50~MB), and two vocabulary sizes (8,000 and 16,000)." Keep that sentence and append one sentence: the 16-cell grid extends the vocabulary sizes to 4,000 to 32,000.

ID "exec_exp6_row" (LaTeX table cell text, about 30 words). Old: "random cuts match or exceed real boundaries in several cells". New: for BPE, random cuts match or exceed real boundaries in most cells; for unigram, real boundaries exceed random cuts by 0.002 to 0.005 in six of eight cells.

ID "exec_placebo" (LaTeX, about 35 words). Old: "One placebo value ($+0.0237$, 50~MB, vocabulary 16,000, HistGradientBoosting) lies above the threshold, so the placebo is not neutral in that cell." New: the placebo predictor in one cell (50 MB, vocabulary 16,000, HistGradientBoosting) reaches Spearman +0.0237, so it is not exactly zero there. Do not compare it with the +0.02 difference threshold.

ID "exec_identity" (LaTeX, about 40 words). Old (two sentences): "Boundary identity adds little beyond piece count." followed later by "BPE boundary gain over random cuts lies between $-0.0048$ and $+0.0007$ in experiments~5 and~6 (cells)." New: first sentence becomes "For BPE, boundary identity adds little beyond piece count." and add one sentence after the second: "For unigram in experiment~6, real boundaries exceed random cuts by 0.002 to 0.005 in six of eight cells." Return the combined text for both sentences as one string.

ID "site_contrib4" (plain text, about 40 words). Old: "Random-cut controls replace real tokenizer boundaries with uniformly random positions matched on piece count. The gains from real boundaries match those from random cuts, pointing to piece count as the source of the signal." New: BPE boundaries do no better than matched random cuts, while unigram boundaries beat them by 0.002 to 0.005 in six of eight cells; piece count explains most but not all of the gain.

ID "site_results_rc" (plain text, about 40 words). Old: "Real tokenizer boundaries do not outperform random cuts matched on piece count. Unigram's gain over random cuts is -0.001 to +0.005, and BPE's is -0.005 to +0.001 across the eight cells." New: BPE boundaries do not outperform random cuts (-0.005 to +0.001 across the eight cells); unigram boundaries do in six of eight cells, by 0.002 to 0.005, and are about zero in the two 8,000-vocabulary ridge cells.

ID "interactive_glossary" (plain text, about 35 words). Old: "The decision rule requires the unigram-minus-BPE difference to reach +0.02 Spearman with its 95% interval entirely above zero, at both vocabulary sizes." New: the rule requires the difference to reach +0.02 with its 95% interval above zero in every cell (each vocabulary size, training size and learner) and the same sign throughout.

ID "interactive_rc_line" (plain text, about 35 words). Old: "The random-cut comparison shows that the small gains match what piece count alone provides." New: for BPE the random-cut comparison shows the gain matches what piece count alone provides; for unigram, real boundaries beat matched random cuts by 0.002 to 0.005 in six of eight cells.

Return JSON with exactly these keys: paper_disc1, paper_conclusion, report_adds_little, exec_goal, exec_scope, exec_exp6_row, exec_placebo, exec_identity, site_contrib4, site_results_rc, interactive_glossary, interactive_rc_line.
```

### [4] SYSTEM-USER prompt · 2026-12-23 21:42:40 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Agent, Bash, Read, ToolSearch, WebSearch</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   - The user (via a pasted reviewer brief, pasted_content id 622b) asked me to act as the final independent reviewer of this run's presentation outputs: `paper/workspace/paper.tex` (and its bibliography), `paper/index.html` (website), `paper/interactive.html`, `report_workspace/` (report.tex, exec_summary.tex), and the README TL;DR. Check every number, claim, figure, table, citation, code link and consistency against the run's artifacts (read-only, under `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/` and `iter_2/gen_art/`). Fix what is wrong in the presentation outputs only (never artifacts, never re-run experiments, never invent numbers), rebuild and re-render what I change, and submit a structured JSON review to `./.terminal_claude_agent_struct_out.json` matching the FinalReview schema (verdict derived by rule: blocked if any unfixed blocking finding; ready_with_notes if any unfixed finding or brief item not met; else ready). Required fields: verdict, summary, brief_checklist, findings (id, severity, category, outputs, location, problem, fix, status, fix_note, superseded_text), consistency, checks (note), readme_tldr (empty unless TL;DR changed).
   - Standing constraints from the brief: never edit `paper/paper.tex`, `paper/paper.pdf`, `paper/references.bib` directly (edit `paper/workspace/` and rebuild with `pdflatex paper && bibtex paper && pdflatex paper && pdflatex paper`); report/exec summary built in `report_workspace/`; all scratch under `final_review/scratch/`; writer subagent (Agent tool, subagent_type "writer") must author any reader-facing prose longer than a short phrase (I may correct a number/name/one short phrase myself); no placeholders; never ask the user questions; code links must match the code_links list (`in-paper/round-N/experiment-N`, `appendix/round-1/experiment-2`, `not-published/create-idea/literature-review-1`); keep the URL verbatim in the paper's "Code for each result" table; the README is written at publish time (heading = paper \title, TL;DR = readme_tldr); superseded phrases must not survive in any output or the README TL;DR; never mark results as delete etc. (not applicable here). Do not kill processes by name. Use `final_review/checks_before.md`, `final_review/readme_preview.md`.
   - Brief checklist (derived from run_question, since no separate user request message was present): hypothesis = unigram-minus-BPE boundary-gain difference ≥ +0.02 with bootstrap CI above zero at every vocab size (4k/8k/16k/32k), every training size (10/50 MB) and both learners (ridge, HGB), same sign throughout, reported against random-cut control matched on piece count, held-out rare types (rank > 1000), tokenizers trained without held-out occurrences; sign flips must be reported as null. Motivation/outcome: null vs positive both informative.

2. Key Technical Concepts:
   - Tokenizers: BPE vs unigram LM (SentencePiece), vocab sizes 4k/8k/16k/32k, training sizes 10 MB and 50 MB.
   - Predictors: character 5-gram interpolated Kneser-Ney (KN) score, word length, piece count, binary boundary vector; learners ridge and HistGradientBoosting (HGB).
   - Metric: Spearman vs ln(count) on rare types (rank > 1000); boundary gain = Spearman(boundary model) − Spearman(piece-count-only model); primary contrast D = unigram gain − BPE gain; paired bootstrap 2000 resamples; random-cut controls matched on piece count; shuffled-label placebo.
   - Cross-fitting: 2 folds of word types; held-out types removed from tokenizer training text.
   - Tooling: pdflatex/bibtex build; pdftoppm render; Crossref API; arXiv export API; headless Chromium at /usr/bin/chromium-headless-shell for web renders (390px and 1440px) — not yet used.

3. Files and Code Sections (what I examined and what I found):
   - `paper/workspace/paper.tex` (13-page compiled PDF, 3782 words incl. appendices). Title: "Unigram tokenization does not improve word-frequency prediction over BPE". Abstract, Intro (contributions list, Fig. 1 overview), Related work, Method (3.1 KN: "Each occurrence is weighted by its corpus count" — WRONG, exp6 is type-level), 3.5 learners, 3.6 evaluation, Section 4.1–4.4 (4.3 Designs contains "these names correspond to labels 1 through 6 in the Figure~\ref{fig:cross} axis labels" — WRONG, figure labels are "Exp 1,3,4,5,6"), Section 5.1 Table 1 (cross-fitted eight-cell, all values verified correct vs exp6 rare band), 5.2 Boundary vs random cuts ("In most cells, real tokenizer boundaries do not outperform random cuts" — CONTRADICTED for unigram), 5.3 Table 2 cross-design (all values verified), Fig 3, 5.4 permutation (0.285–0.352 verified correct), Section 6 Discussion (first sentence "does not change how well..."; random-cut paragraph "gains match those from real tokenizer boundaries" — CONTRADICTED; sign-change paragraph attributing sign change to "training configuration" — CONTRADICTED, same 50MB/8k/ridge cell gives +0.0052 in exp6 vs −0.0130 in exp1 and −0.0185 in exp4), 6.1 Limitations (no mention of HGB fixed setting or unresolved ridge discrepancy), 7 Conclusion ("does not change how a character 5-gram model predicts"; "Random-cut controls point to piece count rather than boundary placement" — CONTRADICTED), Code availability, Appendix A (task; example "nanotechnology" 3 vs 2 pieces), Appendix B (non-cross-fitted: "−0.004 to +0.015 across four vocabulary sizes" VERIFIED correct from exp2 gains; R² 0.991–0.998 VERIFIED; −0.714 p=0.058 VERIFIED; "A smaller replication run reversed the sign at three of four vocabulary sizes" — SUPPORTED by exp2 `results/mini/mini_method_out.json` (mini gains +0.0413, +0.0058, −0.0860, −0.0969 vs full −0.0035, +0.0036, +0.0148, +0.0123)), Appendix C (Table 3 full 16-cell grid — VERIFIED all 16 rows; table breaks across pages 12–13 leaving one row alone, minor layout), Appendix D Code table (`\href` links use wrong paths: `round-2/experiment-6` etc. must be `in-paper/round-2/experiment-6`; `round-1/experiment-2` must be `appendix/round-1/experiment-2`; `create-idea/literature-review-1` must be `not-published/create-idea/literature-review-1`; need verbatim URL changes).
   - Abstract claim "bounding the effect at zero" is unclear/unsupported; abstract omits the pre-registered 16-cell grid result (1 of 16 passes, 13 negative, 3 positive).
   - Decision rule section (Sec 3.4) says threshold must hold "at both vocabulary sizes" — the run's rule requires every cell (size × vocab × learner); must be stated fully.
   - Method omits exp6 deviation: HGB used one fixed setting (learning_rate 0.1, max_iter 200, max_leaf_nodes 31), no inner grid search (CPU budget). Also omits exp6-documented unresolved discrepancy: ridge rare-band values (~0.28–0.30) lower than earlier round (0.320–0.333).
   - Section 3.1 "about 103 million tokens": run counted 80,359,978 lowercase letter-run tokens (exp6 metadata total_corpus_tokens) — minor clarification needed.
   - Sec 5.1: "The raw Spearman values are higher for BPE" holds only at the representative cell; minor.
   - `paper/workspace/references.bib` (22 entries). Crossref checks (script `final_review/scratch/crossref_check.py`): Sennrich2016, Kudo2018, Kudo2018a, Lopardo2026, Kneser1995 (title/venue match; Crossref lacks print year; 1995 is correct — false alarm vs deterministic "Crossref says 2002"), Zouhar2023, Cognetta2024, Beinborn2023, Libovicky2024, Daason2026, Lesci2025, He2025 all matched. arXiv-DOI entries returned 404 on Crossref (expected); verified via arXiv API (`final_review/scratch`): Ali2023 ✓, Schaeffer2026 (arXiv 2611.04215, "Tokenizer Myths and Where To Find Them", Schaeffer & Koyejo) ✓, Limisiewicz2023 ✓, Arnett2025 ✓, Land2025 ✓, Bostrom2020 ✓, Merity2016 (arXiv 2016, ICLR 2017; key says 2016 while year field is 2017 — cosmetic) ✓, Uzan2024 ✓, Alqahtani2026 (arXiv 2601.13260 ✓; web search confirms EACL 2026 long paper, pages 8410–8432, ACL anthology 2026.eacl-long.394 — bib venue "Conference of the European Chapter..." is incomplete; should say EACL 2026 / could add pages and anthology DOI). **Gigant2026: arXiv authors are "Théo Gigant, Bowen Peng, Jeffrey Quesnelle"; bib has "Bo Peng" — must correct to "Bowen Peng" in references.bib (and references.json if it carries the author string).**
   - Bostrom2020 web search: confirms Findings EMNLP 2020 pp. 4617–4624, unigram LM matches or outperforms BPE downstream and gives better morphological alignment (paper's cited claim broadly supported).
   - Beinborn2023 web search: EMNLP 2023 pp. 4478–4486; the published abstract says unigram yields less cognitively plausible tokenization than BPE — paper's sentence "found BPE more aligned with human reading behavior than unigram, contradicting earlier morphological evaluations" is consistent in direction.
   - Originality web search ("word frequency" + char n-gram KN + boundary features + BPE/unigram + Spearman): no closely matching prior work found; no originality finding raised.
   - `paper/workspace/figures/`: fig1_v0.jpg (concept figure; numbers verified: panel c medians +0.001 BPE / +0.004 unigram match exp6 rare-band medians; "+0.002 to +0.006" ✓), fig2_v0.pdf (spec `fig2_spec.json`: 8 cells, values/errors match exp6 rare band ✓), fig3_v0.pdf (spec `fig3_spec.json`: categories "Exp 6, 10 MB, Ridge", "Exp 6, 10 MB, HGB", "Exp 6, 50 MB, Ridge", "Exp 1, 50 MB, Ridge", "Exp 3, HGB, 5 splits", "Exp 4, 10 MB, Ridge", "Exp 4, 50 MB, HGB", "Exp 5, 50 MB, Ridge"; values −0.013041, 0.0046, −0.011931, −0.004191, −0.021363 etc. all verified). Paper's `paper/figures/fig2_v0.png`, `fig3_v0.png` (1300×732) viewed: consistent with specs/PDFs. The "Exp N" labels are never defined in the paper; fix planned: define them in Sec 4.3 as the experiment numbers of the code folders (Exp1 = round-1/experiment-1 ridge-only; Exp3 = round-1/experiment-3 OOD; Exp4 = round-2/experiment-4 grid; Exp5 = round-2/experiment-5 cross-domain; Exp6 = round-2/experiment-6 eight-cell).
   - Rendered paper pages (`final_review/scratch/render/p-01..p-13.png` at 80 dpi, `hi-*` not created): page 11 (references overflow, mostly blank — references not body), page 13 (Appendix D table, ~60% blank final page). No layout overflow observed; Table 3 split across pages 12–13 (minor). Fonts: CM (no extra font package issue observed). Paper is 13 pages total; body ≤12 pages claims satisfied.
   - Artifact facts verified (exp6 `iter_2/gen_art/gen_art_experiment_6/preview_method_out.json` and full): rare-band D values for all 8 cells match paper Table 1 exactly (e.g., 10MB_8k_ridge D=0.0036 [0.0023,0.0048]; 50MB_16k_HGB 0.0055 [0.0047,0.0062]). Rare-band B−RC: unigram −0.0005, +0.0035, +0.0018, +0.0029, −0.0007, +0.0038, +0.0032, +0.0052; BPE −0.0040, +0.0005, −0.0011, −0.0004, −0.0048, +0.0007, +0.0003, −0.0002. Placebo (A2−P rare) range 0.2855–0.3519 (paper 0.285–0.352 correct). Placebo arm P for 50MB_16k_HGB = +0.0237 (exec summary calls it "above the threshold" — category mismatch, minor). Exp6 deviations: HGB fixed setting; predictions averaged across seeds; type-level char model training. Exp6 README: ridge rare values below earlier round range, unresolved.
   - Exp1 (`iter_1/gen_art/gen_art_experiment_1/README.md`): ridge-only, 50MB, rare 8k −0.0130 [−0.0157,−0.0104], 16k −0.0105 [−0.0132,−0.0076] ✓; C2−C3 +0.0026 (8k) and +0.0037 (16k) (unigram beats matched random cuts); C1−C4 +0.0015/+0.0021; sensitivity figure exists.
   - Exp2 (`iter_1/gen_art/gen_art_experiment_2`): primary ρ=−0.714, p two-sided 0.0576 ✓; R² range 0.9910–0.9975 ✓; gains G rare (BPE/unigram): 4k 0.01822/0.01470; 8k 0.03043/0.03408; 16k 0.05991/0.07476; 32k 0.12366/0.13596; control matches gain in all 8 cells.
   - Exp3 (`iter_1/gen_art/gen_art_experiment_3/results/results.md`): D_unigram_bpe 8k +0.0046 ± 0.0008, split-0 CI [+0.0025,+0.0063] ✓; 16k +0.0094 ✓; D_random unigram +0.0028 (beats random), BPE +0.0011; token-count-only arm 0.25–0.30 ✓.
   - Exp4 (`iter_2/gen_art/gen_art_experiment_4/full_method_out.json`): all 16 cells match paper Table 3 and the report; decision NULL, cells_passing 1, sign_pattern ["+","-"]. Ridge 50MB 8k −0.0185 [−0.0214,−0.0155].
   - Exp5 (`iter_2/gen_art/gen_art_experiment_5/full_method_out.json`): 8k unigram_minus_bpe_C3 −0.02136 [−0.02977,−0.01260] ✓ matches paper Table 2 cross-domain row; 16k −0.0211 [−0.0305,−0.0118]; gain over random cuts BPE 8k −0.0003, 16k −0.0036; unigram 8k +0.0011, 16k −0.0005.
   - Report (`report_workspace/report.tex`, 24 pages, 84 KB, title "Tokenizer choice and character-model prediction of English word frequency: internal research report"): contains "Boundary identity adds little beyond random cuts matched on piece count" (needs narrowing, unigram exception); "The sign depends on the learner" statement; exp2 mini-run section (lines ~713–771) documents mini run; full numbers not all audited. Not yet edited.
   - Exec summary (`report_workspace/exec_summary.tex`, 3 pages, title "Unigram tokenization does not improve word-frequency prediction over BPE"): headline values verified (+0.0036 [+0.0023,+0.0048], 0.2988 comparator, +0.0022 to +0.0055); criterion states "at both vocabulary sizes" (needs full-rule wording); scope section lists only the eight-cell scope (should note 4k–32k grid); "random cuts match or exceed real boundaries in several cells" and "Boundary identity adds little beyond piece count" overclaim for unigram; placebo "+0.0237 ... lies above the threshold" category mismatch; "Five further experiments" fine; exp5 row verified. Not yet edited.
   - Website (`paper/index.html`, visible text extracted): title same as paper (change needed); contribution 4 "Piece count, not boundary placement... The gains from real boundaries match those from random cuts" (CONTRADICTED); Results bullet "Real tokenizer boundaries do not outperform random cuts matched on piece count. Unigram's gain over random cuts is −0.001 to +0.005, and BPE's is −0.005 to +0.001" (overclaim for unigram; the range numbers themselves are correct); eight-cell table verified; ridge-only −0.0130 and cross-domain −0.0214 verified; grid text verified; shuffled-label 0.285–0.352 verified. Figures used: `figures/fig1_v0.jpg`, `figures/fig2_v0.png`, `figures/fig3_v0.png`. Not yet edited; not yet rendered in headless browser.
   - Interactive (`paper/interactive.html`, 344 KB, 8 script blocks; embedded JSON `data-cells`, `data-grid`, `data-designs`, `data-meta`, `data-items` verified against artifacts: cells match exp6 rare band, grid matches exp4, designs match exp1/exp3/exp4/exp5/exp6, rc_u/rc_b match): visible text issues: title same as paper; glossary "The decision rule requires ... at both vocabulary sizes" (fix to full rule); "The random-cut comparison shows that the small gains match what piece count alone provides" (CONTRADICTED for unigram); "Real unigram boundaries differ from matched random cuts by {min_u} to {max_u}" is data-driven (OK). Not yet edited; not yet rendered.
   - README TL;DR (`final_review/readme_preview.md`): "This paper tests whether BPE or unigram ... 217,224 rare English types ... headline difference +0.0036 Spearman, below +0.02 ... Five further designs show the sign changing across conditions, with differences from −0.031 to +0.030, so no difference that passes the threshold is found on this task." Numbers verified (−0.031 to +0.030 from exp4 range and exp5/exp1/exp3). Heading will be paper's \title. Possibly no TL;DR change needed unless title/claims change; the TL;DR contains "no difference that passes the threshold" which is consistent.
   - `final_review/checks_before.md`: deterministic check: one warning crossref Kneser1995 (2002 vs 1995) — I judged a false alarm (ICASSP 1995 is correct). No layout findings.
   - Crossref/arXiv scripts saved under `final_review/scratch/` (crossref_check.py, grep_outputs.py); render PNGs under `final_review/scratch/render/`.

4. Errors and fixes (so far):
   - ToolSearch-loaded WebSearch and various grep attempts: `grep -o -E` with a leading "+" failed (ugrep complexity error); fixed by switching to a Python fixed-string search script (`final_review/scratch/grep_outputs.py`).
   - Crossref returned 404 for arXiv-DOI entries (expected); fixed by checking arXiv API directly.
   - Earlier misreading: I initially mis-rounded placebo min (0.2855 → 0.286); recomputed exact value 0.28548 → 0.285, so paper's "0.285 to 0.352" is correct.
   - Exp2 "replication sign reversal" first appeared unsupported; resolved by finding `results/mini/mini_method_out.json` and the report's mini-run section — claim is supported.
   - No user feedback messages have been received during the review beyond the brief; the user did not give any further instructions.

5. Problem Solving:
   - Verified the paper's main tables (Table 1 eight-cell rare band, Table 2 cross-design, Table 3 16-cell grid, Fig 2/3 specs and PNGs, appendix B numbers, exp1/exp3/exp5 values) against artifacts — all pass.
   - Identified substantive contradictions: (a) random-cut claim (unigram beats matched random cuts in exp6 HGB cells +0.0029 to +0.0052 and 10MB-16k ridge +0.0018/+0.0032 ridge-50MB-16k; exp1 +0.0026/+0.0037; exp3 +0.0028); (b) sign-change explanation contradicted by identical 50MB/8k/ridge cell across exp1 (−0.0130), exp4 (−0.0185), exp6 (+0.0052); (c) title/abstract/conclusion "does not improve / does not change / bounding at zero" overstate a consistent small positive unigram gain in exp6 (all 8 cells +0.002 to +0.006, CIs exclude zero) and consistent negative in exp1/exp5; (d) decision rule stated as "both vocabulary sizes" instead of every cell of size×vocab×learner (and 4k/32k grid omitted from scope in abstract/exec summary/website); (e) undisclosed exp6 deviations (HGB fixed setting, unresolved ridge discrepancy vs earlier round, type-level char model vs "weighted by corpus count"); (f) Fig 3 "labels 1 through 6" false; Exp N labels undefined; (g) code links in Appendix D use wrong paths; (h) Gigant author name; (i) Alqahtani venue incomplete (EACL 2026 confirmed).
   - Planned remedy: a single writer-subagent brief (Agent tool, subagent_type "writer") containing the full current text of each passage to rewrite, the artifact values, and the required fixes; then put returned text in place with Python; minor phrase fixes done directly (title "does not improve" → "does not substantially improve" in paper, exec summary, website, interactive, and any other output containing it; "Each occurrence is weighted by its corpus count" → type-level; code-link URL paths; Gigant "Bowen Peng"; Alqahtani venue text).

6. All user messages:
   - Message 1 (the only user request so far, from the user turn): the long pasted reviewer brief (pasted_content id 622b) instructing: review all outputs as an independent reviewer; fix presentation outputs only; never edit artifacts or re-run experiments; write findings as JSON to `./.terminal_claude_agent_struct_out.json` per the FinalReview schema; no questions to the user; process-isolation (no pkill/killall, PID-based only); writer subagent for reader-facing prose; keep scratch under `final_review/scratch/`; do not edit `paper/paper.tex`, `paper/paper.pdf`, `paper/references.bib` directly; rebuild with pdflatex/bibtex sequence in `paper/workspace/`; the README heading is the paper \title and TL;DR is readme_tldr.
   - Message 2 (system-reminder, not the user's words): attribution lines for git commits/PRs (not relevant; no commits requested).
   - Message 3 (user's second-turn instruction, this turn): "CRITICAL: Respond with TEXT ONLY. Do NOT call any tools ... Your entire response must be plain text: a <summary> block." (compaction instruction; no tools allowed for this response).
   - No security-relevant constraints beyond the brief's rules above (no secrets handling required; do not share the user's email/personal details in external requests; web queries must not include the user's name/project/email).

7. Pending Tasks:
   - Fix paper (`paper/workspace/paper.tex`): title "does not improve" → "does not substantially improve" (and propagate to all outputs); abstract (remove "bounding the effect at zero"; add 16-cell grid result 1 of 16 pass, 13 negative, 3 positive; narrow claims); Sec 3.1 weighting sentence → type-level; Sec 3.4 decision rule → every cell; Sec 3.x add HGB fixed-setting deviation; Sec 4.1 corpus token clarification (80.4M lowercase tokens vs 103M); Sec 4.3 remove "labels 1 through 6", define Exp1/3/4/5/6 numbering; Sec 5.1 "raw Spearman... higher for BPE" qualify to representative cell; Sec 5.2 random-cut sentence narrow (BPE: ≤0.001 in all cells; unigram: +0.002 to +0.005 in six of eight cells); Sec 6 Discussion first sentence, random-cut paragraph, sign-change paragraph (identical cell gives opposite signs across designs; not attributable to training configuration); Sec 6.1 limitations add HGB fixed setting + unresolved ridge discrepancy (0.28–0.30 vs earlier 0.32–0.33); Conclusion (remove "does not change", "random cuts point to piece count"); Appendix D code table URLs → correct paths (in-paper/, appendix/, not-published/) keeping URLs verbatim; Table 3 page-break (minor, optional).
   - Fix `paper/workspace/references.bib`: Gigant2026 author "Bo Peng" → "Bowen Peng" (check references.json too); Alqahtani2026 venue → EACL 2026 (ACL anthology 2026.eacl-long.394, pp. 8410–8432) if I update the bib; Merity2016 key/year cosmetic (record only); Kneser1995 false alarm (record).
   - Rebuild paper in `paper/workspace/` (`pdflatex paper && bibtex paper && pdflatex paper && pdflatex paper`), re-render pages to `final_review/scratch/render/`, verify fixes.
   - Fix `report_workspace/report.tex` narrow "Boundary identity adds little beyond random cuts/piece count" sentences and any title/claim consistency; rebuild (pdflatex sequence) and check the 24-page report; `report_workspace/exec_summary.tex`: title, criterion wording (every cell), scope (include 4k–32k grid), random-cut/piece-count overclaims, placebo wording; rebuild (3 pages, must stay ≤4).
   - Fix `paper/index.html`: title, contribution 4, random-cut results bullet; re-check and render at 390px and 1440px with `/usr/bin/chromium-headless-shell`.
   - Fix `paper/interactive.html`: title, glossary decision-rule sentence, "random-cut comparison ... match what piece count alone provides" text; re-render at 390px and 1440px; confirm controls still work.
   - README TL;DR: keep unless title/claims require change (currently consistent; readme_tldr empty if unchanged).
   - Grep all outputs (paper.tex, index.html, interactive.html, report.tex, exec_summary.tex, README TL;DR) for superseded phrases after each fix.
   - Compile consistency list and deterministic-check note; write `./.terminal_claude_agent_struct_out.json` (verdict by rule; findings with fix_note and superseded_text).
   - Also optionally save a `final_review/checks_before.md`-style note of what I checked (not required by schema).

8. Current Work:
   - I had completed the verification phase (TODO 2–6): read the paper source and rendered all 13 pages; traced every headline number to artifacts (all main tables verified); checked figures (fig1/fig2/fig3 specs and PNGs); checked bibliography via Crossref and arXiv (most verified; Gigant author error; Alqahtani venue incomplete); read exec summary, website text, interactive text and embedded data (data verified; text claims contradicted); checked report claims partially (random-cut "adds little" sentence; mini-run section supported); ran web checks: Bostrom2020 (supported), Beinborn2023 (direction consistent), Alqahtani2026 (EACL 2026 long, pp. 8410–8432), originality search (no close prior work found). Last action: four WebSearch calls (in parallel) returning the results summarised above.
   - No output file has been edited yet. No rebuild yet. No JSON review written yet.

9. Optional Next Step:
   - Proceed to TODO 7 (fixes): brief the writer subagent with the full current passages and the artifact values to rewrite the paper abstract, Sec 3.1/3.4/4.3/5.2/6/7/6.1 passages, and the website/interactive/exec summary sentences; apply small fixes (title phrase, Gigant author, code-link paths) directly; rebuild the paper in `paper/workspace/`, re-render pages, re-render the web pages at 390px and 1440px, rebuild the report and exec summary, grep all outputs for superseded phrases, then write `./.terminal_claude_agent_struct_out.json`. This directly follows the user's brief (the reviewer task) and where I left off (verification complete, fixes next).

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28002/agent/claude/projects/-work-work-run-KZgj4kxUrQzT-4-gen-paper-repo--4-assemble-paper/457d36a7-3760-4706-bc55-5155f7e6b278.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [5] SYSTEM-USER prompt · 2026-12-23 21:44:20 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 20 problems — fix ALL of them at once:
  - at `findings.0.outputs.1`: 'website' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.2.outputs.1`: 'website' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.2.outputs.5`: 'README' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.3.outputs.3`: 'website' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.3.outputs.5`: 'README' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.8.outputs.1`: 'references.bib' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.9.outputs.1`: 'references.bib' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.11.outputs.3`: 'website' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.12.outputs.2`: 'website' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.13.outputs.1`: 'references.bib' is not one of ['paper', 'bibliography', 'report', 'exec_summary', 'site', 'interactive', 'readme', 'code_links']
  - at `findings.0.category`: 'correctness' is not one of ['claims', 'numbers', 'figures', 'bibliography', 'layout', 'consistency', 'brief', 'code_links', 'originality']
  - at `findings.0.severity`: 'important' is not one of ['blocking', 'major', 'minor']
  - at `findings.0.superseded_text`: 'Random-cut controls point to piece count rather than boundary placement; the gains from real boundaries match those from random cuts.' is not of type 'array'
  - at `findings.1.category`: 'correctness' is not one of ['claims', 'numbers', 'figures', 'bibliography', 'layout', 'consistency', 'brief', 'code_links', 'originality']
  - at `findings.1.severity`: 'important' is not one of ['blocking', 'major', 'minor']
  - at `findings.1.superseded_text`: 'The sign change ... is attributable to the training configuration rather than a property of the tokenizer algorithm.' is not of type 'array'
  - at `findings.2.category`: 'overclaim' is not one of ['claims', 'numbers', 'figures', 'bibliography', 'layout', 'consistency', 'brief', 'code_links', 'originality']
  - at `findings.2.severity`: 'important' is not one of ['blocking', 'major', 'minor']
  - at `findings.2.superseded_text`: 'Unigram tokenization does not improve word-frequency prediction over BPE; bounding the effect at zero.' is not of type 'array'
  - at `findings.3.category`: 'correctness' is not one of ['claims', 'numbers', 'figures', 'bibliography', 'layout', 'consistency', 'brief', 'code_links', 'originality']
  - …plus 52 more violation(s).
Every required field must be present and every field type must match the schema.

Produce `./.terminal_claude_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```

### [6] SYSTEM-USER prompt · 2026-12-23 21:46:07 UTC

```
TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (1): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- non-cross-fitted, first used in: "The non-cross-fitted design is Experiment 2 in Appendix~ ."; defined only later, in: "A preliminary design uses article-based data splitting without cross-fitting at the word type level, and we call it non-cross-fitted (Appendix~ )."
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 1: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix the listed words by the rule that follows the list, check again, then resubmit.

2 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- registered (x1): "A pre-registered 16-cell grid that crosses four vocabulary sizes, two training sizes, and two learners passes in one of sixteen cells, with…"
- folder (x1): "Figure labels each bar by the number of its experiment (Exp 1, 3, 4, 5, 6), which is the number of that experiment's code folder."
Replace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use ("we call ...").
```

### [7] SKILL-INPUT — aii-domain-vocabulary · 2026-12-23 21:46:11 UTC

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
and a term the draft defines itself ("we call ... X", "X is defined as ..."). Words in general
use (`shared_words.txt`, made from papers of six other fields by `build_shared_words.py`) pass too.
Words language models overuse need two corpus papers and cannot be cleared by a definition.
The check reads the report's new section, the draft's title, abstract and text, and the full
paper's `.tex` with its captions; figure fields are not checked.

### 3. Fix a flagged word from the corpus, never from your own wording

```bash
$PY "$DV" lookup employ exploit use apply   # which candidates the field uses, with a sentence
```

Replace every overused word, always, and every other listed word where the meaning stays the
same. Leave only a standard name of a method, statistic or design that no paper of the field uses;
what is left is recorded. Make the replacements in one pass, two at most. Pick a candidate the
corpus uses. If none fits, find a paper of the field that uses the word (aii-web-tools scholarly
search; for a method's name a methods paper counts), save its text, and add the word with that
source; the script verifies the paper really uses it:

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

### [8] SYSTEM-USER prompt · 2026-12-23 21:47:12 UTC

```
LAYOUT CHECK FAILED in paper.tex:
- lines 289--290 of paper.tex run 23pt past the right margin, where the page cuts them off

You MUST:
1. Make each table at those lines fit \textwidth: give prose columns a `p{...}` width or use `tabularx` with `X` columns so their cells wrap, set it in \footnotesize, and split a table of more than 7 columns in two or transpose it. Never leave long text in an `l`, `c` or `r` column, and never shrink a whole table with \resizebox
2. Let a long word, URL, \texttt run or inline formula break (\url, \allowbreak, a formula split into several $...$ pieces or set as display math) instead of overrunning
3. Change nothing else: text, tables and numbers stay as they are
4. Recompile, then check: `grep 'Overfull .hbox' paper.log` lists nothing more than a few points wide, and the last page is more than a few lines
```

### [9] SYSTEM-USER prompt · 2026-12-23 21:47:39 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

THESE PATHS HAVE NO DECISION (one line per directory, with sizes):
  final_review/scratch/  3.3 MB  [agent scratch folder (scratch/)]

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
