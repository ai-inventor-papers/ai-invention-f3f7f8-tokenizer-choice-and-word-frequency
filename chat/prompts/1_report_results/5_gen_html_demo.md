# gen_html_demo — report_results

> Phase: `gen_paper_repo` · `gen_html_demo`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_html_demo` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 18:36:40 UTC

```
<design_philosophy>
You are building ONE explorable web page for a research result. The reader should come away
having SEEN the result in the run's own data, because they operated it: they switched between
the conditions the run compared, dragged a threshold and watched the numbers move, pointed at a
mark to see which model or item it was, filtered down to the cases where the method failed, and
put an input beside its output. The page explains through interaction. It is not the paper with
nicer ... [truncated, 53489 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-23 18:40:48 UTC

```
You write all reader-facing text for ONE interactive web page that companions a research paper. Do not write any files. Return ONLY one JSON object (no prose around it) mapping each key below to its text. Plain text only: no HTML tags, no TeX, no markdown. Use Unicode minus (−) or a plain hyphen for negative numbers, consistently. Keep sentences short and plain, in the paper's own terms. Do not add claims, numbers or interpretation beyond what is given here.

THE PAPER
Title (fixed, do not change): "Unigram tokenization does not improve word-frequency prediction over BPE"
Question: Does choosing BPE (byte-pair encoding) or unigram (unigram language model, via SentencePiece) tokenization change how well character features predict English word frequency?
Method: a character 5-gram model with interpolated Kneser-Ney smoothing gives a score per word. The tokenizer's boundary positions are added as binary features, plus the number of pieces. Predictors are ridge regression or histogram gradient boosting (HGB). Evaluation: Spearman rank correlation between predicted and observed log word frequency on held-out rare word types (frequency rank above 1,000). Corpus: WikiText-103 (English Wikipedia) and, for one design, Project Gutenberg books. There are 218,224 word types; 1,000 are common and 217,224 rare.
Boundary gain for a tokenizer = Spearman of the boundary model minus Spearman of the piece-count-only model. The boundary model uses character features, piece count and boundary positions. The piece-count-only model uses character features and piece count without boundary positions. Primary contrast = unigram boundary gain minus BPE boundary gain.
Pre-registered decision rule: the difference (unigram minus BPE) must reach +0.02 Spearman with its 95% bootstrap confidence interval entirely above zero, at both vocabulary sizes. Result: the test fails. All eight cells of the cross-fitted design are positive, between +0.0022 and +0.0055, all below the +0.02 threshold. The representative cell (10 MB training text, vocabulary 8,000, ridge) gives +0.0036. Five further designs show the sign is unstable: the ridge-only design favours BPE by 0.0130 at vocabulary 8,000; the Gutenberg cross-domain evaluation favours BPE by 0.0214; the out-of-domain tokenizer design (HGB, five random splits) favours unigram by 0.0046; the 16-cell vocabulary grid has one passing cell (50 MB, vocabulary 32,000, ridge, +0.0297), and all eight HGB cells in the grid are negative, reaching −0.0305. The page holds these five designs plus the eight-cell design; the grid is 16 cells.
Random-cut control: boundaries placed at uniformly random positions with the same piece count. Across the eight cells, real unigram boundaries differ from matched random cuts by between −0.0007 and +0.0052 Spearman; real BPE boundaries by between −0.0048 and +0.0007. The paper concludes the small gains come from piece count rather than boundary placement.
Shuffled-label control: the boundary model retrained on permuted frequency labels; it scores far below the real model.
Cross-fitting: word types split into two disjoint folds; each fold's held-out types are removed from the tokenizer training text.
Limitations the paper states: one language (English), two corpus families (WikiText-103, Project Gutenberg); target is corpus word frequency, not a human perceived-frequency norm; vocabulary sizes 4,000 to 32,000 are below current large-model vocabularies of 50,000 to 250,000 tokens; the confidence intervals resample word types only and do not include tokenizer training seeds, learner hyperparameter choices or character model training; cross-fitting removes held-out word types from tokenizer training text, unlike deployed tokenizers, which see frequent words. The paper does not evaluate morphological quality of segmentations.
Not included on this page: a non-cross-fitted preliminary design (paper appendix), which is left out.
Worked example word: "nanotechnology" (rare band, observed ln count 4.927, corpus count 138). The paper's appendix says BPE at vocabulary 8,000 gives 3 pieces and unigram gives 2. The output file does not store the segmentation.
Figure: a three-panel method schematic; the caption below is fixed, copy it exactly.

KEYS AND WHAT EACH NEEDS

Header and navigation
- "lead": 2 sentences introducing this interactive companion: it lets the reader operate views drawn from the study's recorded outputs.
- "skip": "Skip to main content"
- "nav_label": "Page sections"
- "nav_finding": "The finding"; "nav_how": "How it works"; "nav_explore": "Explore the evidence"; "nav_try": "Try it"; "nav_fail": "Where it fails"; "nav_about": "Data and glossary"
- "link_paper": "Read the paper (PDF)"; "link_report": "Read the full research report"; "link_code": "Code repository"
- "scope": one or two sentences saying this page holds five of the paper's six designs (all eight cells of the cross-fitted design and all 16 cells of the vocabulary grid are shown), and names the left-out design: the non-cross-fitted preliminary design in the appendix.

Section 1, the finding
- "finding_q": the question, as a heading-length question.
- "finding_answer": 2-3 sentences: the answer in plain language, with the number "+0.0036 Spearman" for the representative cell, the eight-cell range +0.0022 to +0.0055, and the +0.02 threshold. Say the test fails. Do not overstate.
- "cond_legend": "Choose the conditions for the cell"
- "cond_training": "Training text"; "cond_vocab": "Vocabulary size"; "cond_learner": "Learner"
- "opt_10mb": "10 MB"; "opt_50mb": "50 MB"; "opt_8000": "8,000"; "opt_16000": "16,000"; "opt_ridge": "Ridge"; "opt_hgb": "HGB"
- "chart_cells_title": "Unigram minus BPE difference in boundary gain, rare words, eight cells"
- "chart_cells_axis": "Difference in Spearman (unigram minus BPE)"
- "chart_cells_threshold": "Threshold +0.02"
- "chart_cells_alt": one sentence describing the chart for a screen reader: eight rows, one per cell, each a dot with an interval, a dashed line at the +0.02 threshold and a line at zero. Use {n} for 8 if you like, but write literal "eight".
- "arms_title": "Rare-word Spearman for the selected cell"
- "arms_axis": "Spearman, rare words"
- "arm_char": "Character model alone"; "arm_pc_uni": "Piece count only, unigram"; "arm_bd_uni": "Piece count plus unigram boundaries"; "arm_pc_bpe": "Piece count only, BPE"; "arm_bd_bpe": "Piece count plus BPE boundaries"; "arm_shuffle": "Shuffled-label control"
- "finding_takeaway_tpl": one or two sentences that update with the selection. Use these slots exactly: {cell} (e.g. "10 MB, vocabulary 8,000, ridge"), {gain_u} (unigram boundary gain, signed, 4 decimals), {gain_b} (BPE boundary gain), {d} (difference, signed, 4 decimals), {lo} and {hi} (its 95% interval), {pass_word} (filled with pass_yes or pass_no). Say what the selected cell shows against the +0.02 threshold.
- "pass_yes": "meets the +0.02 threshold with its interval above zero"; "pass_no": "falls short of the +0.02 threshold"

Section 2, how it works
- "how_q": question heading: "What happens to one word between the tokenizer and the prediction?"
- "how_intro": 2 sentences: the stepper walks one real word through the method using the values the run recorded. The worked word is "nanotechnology".
- "fig_alt": alt text for the schematic. It shows (a) the word "nanotechnology" with ln(count) 4.9, split into three pieces by BPE and two by unigram, (b) features built from the word: character scores, length, piece count and boundary vector, (c) a ridge or HGB model that predicts ln(count), and the boundary gain compared with a +0.02 threshold.
- "fig_caption": copy exactly: "The pipeline tokenizes a word (a), extracts features (b), and predicts log frequency (c). Across 8 cells, the unigram boundary gain exceeds BPE by only +0.002 to +0.006, below the +0.02 threshold (orange dashed line). Grey and blue mark BPE and unigram splits. Bars in (b) are schematic, and bars in (c) are medians over 8 cells."
- "stepper_label": "Stages of the method"; "stepper_prev": "Previous stage"; "stepper_next": "Next stage"
- "stepper_live_tpl": "Stage {n} of {total}: {title}"
- "stage_titles": a list of five short titles in order: "Word type", "Tokenize", "Extract features", "Predict ln(count)", "Compare with the observed count"
- For each stage i = 1..5 give four strings: "s{i}_in" (what goes in), "s{i}_do" (what is done), "s{i}_out" (what comes out, with slots), "s{i}_why" (why this stage is there). Labels for these four are fixed in the page, so just write the sentences.
  - s1_out: use slots {word}, {chars} (character count), {count} (corpus count), {ln} (ln count), {rank} (frequency rank).
  - s2_out: say the output file does not store the segmentation; the paper's worked example gives 3 pieces with BPE and 2 with unigram at vocabulary 8,000.
  - s3_out: say the file keeps the predictions, not these per-word inputs.
  - s4_out: use slots {pc_u} (piece count only, unigram), {bd_u} (with unigram boundaries), {pc_b} (piece count only, BPE), {bd_b} (with BPE boundaries), {fold} (the fold that held the word out). Predictions are ln count.
  - s5_out: use slots {ln} (observed), {e_pc_u}, {e_bd_u}, {e_pc_b}, {e_bd_b}: absolute errors of each prediction against the observed value.

Section 3, explore the evidence
- "explore_q": heading question: "Where does the boundary gain hold, and where does it reverse?"
- Item browser:
  - "items_q": "What does the method do to one word?"
  - "items_intro": 2-3 sentences. The page embeds 2,000 of the 218,224 word types: all 1,000 common types and 1,000 rare types drawn with a fixed random seed. Predictions come from the representative cell (10 MB, vocabulary 8,000, ridge). Each word is scored in the fold that held it out.
  - "items_band_label": "Word band"; "items_band_all": "All words"; "items_band_common": "Common, top 1,000"; "items_band_rare": "Rare, beyond 1,000"
  - "items_fail_toggle": "Only words where unigram boundaries move the prediction further from the observed count"
  - "items_search_label": "Search for a word"; "items_sort_label": "Sort by"; "items_sort_rank": "Frequency rank"; "items_sort_word": "Word"; "items_sort_change": "Change in error from unigram boundaries"
  - "items_count_tpl": "Showing {shown} of {total} embedded words."
  - "items_none": "No word matches these filters."
  - "items_takeaway_tpl": one or two sentences using {word}, {ln} (observed ln count), {dir} (filled with dir_closer, dir_further or dir_same), {e_pc} and {e_bd} (absolute errors before and after unigram boundaries).
  - "dir_closer": "moves the prediction closer to"; "dir_further": "moves the prediction further from"; "dir_same": "leaves the prediction the same distance from"
  - "items_fail_tpl": one sentence using {n_fail} and {shown}: how many of the words shown are further from the observed count after unigram boundaries are added.
  - "detail_word": "Word"; "detail_observed": "Observed ln(count)"; "detail_count": "Corpus count"; "detail_rank": "Frequency rank"; "detail_fold": "Held-out fold"; "detail_before": "Before: piece count only"; "detail_after": "After: with boundaries"; "detail_unigram": "Unigram"; "detail_bpe": "BPE"; "detail_error": "Absolute error"; "detail_pred": "Predicted ln(count)"
- Grid:
  - "grid_q": "Does the sign hold across vocabulary sizes and learners?"
  - "grid_intro": 2 sentences. The 16-cell grid crosses four vocabulary sizes (4,000 to 32,000), two training-text sizes (10 MB, 50 MB) and two learners (ridge, HGB). Each dot is a cell's mean over two cross-fitted halves, with its 95% bootstrap interval.
  - "grid_filter_label": "Show cells"; "grid_f_all": "All 16"; "grid_f_ridge": "Ridge"; "grid_f_hgb": "HGB"; "grid_f_neg": "Negative"; "grid_f_pos": "Positive"; "grid_f_pass": "Passes threshold"
  - "grid_count_tpl": "{label} ({n})" (label then count in parentheses)
  - "grid_takeaway_tpl": one or two sentences using {shown} (cells shown), {neg} (negative among them), {pos} (positive among them), {pass} (meeting +0.02 with the interval above zero among them).
  - "grid_axis": "Difference in Spearman (unigram minus BPE)"; "grid_title": "Vocabulary grid, sixteen cells"
- Five designs table:
  - "design_title": "Five designs at vocabulary 8,000"
  - "design_intro": one sentence: the difference is unigram minus BPE on rare words, at vocabulary 8,000, for each design.
  - "design_col_design": "Design"; "design_col_cond": "Conditions"; "design_col_diff": "Difference"; "design_col_ci": "95% interval"
  - "design_row1": "Cross-fitted eight-cell"; "design_row2": "Ridge-only cross-fitted"; "design_row3": "Out-of-domain tokenizer (Gutenberg text)"; "design_row4": "Extended vocabulary grid"; "design_row5": "Cross-domain evaluation (Gutenberg books)"
  - "design_cond1": "10 MB, ridge"; "design_cond2": "50 MB, ridge"; "design_cond3": "HGB, five random splits"; "design_cond4": "10 MB, ridge"; "design_cond5": "50 MB, ridge"
  - Note: the out-of-domain row's interval is for the first of five splits, not pooled, and the table says so. Write "design_note": one sentence saying that for the out-of-domain row the difference is the mean over five random splits and the interval is that of the first split.
  - The table also gets a row for the cross-fitted eight-cell design at 10 MB with HGB and at 50 MB with ridge. Write "design_cond6": "10 MB, HGB"; "design_cond7": "50 MB, ridge" for the cross-fitted rows, and "design_row1b": "Cross-fitted eight-cell" (second row of that design).
- Random-cut control:
  - "rc_q": "Does where the boundaries fall matter beyond the piece count?"
  - "rc_intro": 2 sentences. Each dot is the gain of real boundaries over random cuts with the same piece count, in one cell, for one tokenizer. Near zero means random cuts do as well as the real boundaries.
  - "rc_tok_label": "Tokenizer"; "rc_tok_uni": "Unigram"; "rc_tok_bpe": "BPE"; "rc_tok_both": "Both"
  - "rc_axis": "Boundary gain minus random-cut gain (Spearman)"; "rc_title": "Real boundaries against random cuts, eight cells"
  - "rc_takeaway_tpl": one or two sentences using {min_u}, {max_u} (range over the eight cells for unigram, signed, 4 decimals) and {min_b}, {max_b} (BPE range).

Section 4, try it
- "try_q": "What if the threshold were set elsewhere?"
- "try_intro": 2 sentences. The slider reapplies the decision rule to the recorded cell differences and their 95% intervals: a cell passes when its difference reaches the threshold and its interval lies above zero. It does not re-run the models or the bootstrap.
- "try_label": "Threshold for the difference in Spearman"
- "try_out_tpl": one sentence using {t} (threshold), {n8} (passing among the eight cells), {n16} (passing among the 16 grid cells).
- "try_takeaway_tpl": one sentence on what the setting shows, using {t} and {n8} and {n16}. At +0.02 the paper's rule gives zero of eight and one of sixteen.
- "try_no_live": one or two sentences saying why there is no live re-run of the method: it needs SentencePiece tokenizers trained on tens of megabytes and a bootstrap over 218,224 word types, so it does not run exactly in a few dozen lines of JavaScript.

Section 5, where it fails
- "fail_q": "Where does the claimed direction break down?"
- "fail_intro": 2-3 sentences: the eight HGB grid cells are all negative, reaching −0.0305. The ridge-only design and the Gutenberg cross-domain design both favour BPE at vocabulary 8,000. The random-cut comparison shows small gains that match piece count alone.
- "fail_limits_title": "What the paper does not show"
- "lim_1" to "lim_6": one sentence each, plain, drawn from the limitations list above (languages and corpora; corpus frequency rather than a human norm; vocabulary sizes below large-model vocabularies; intervals omit seeds, hyperparameters and character-model training; cross-fitting differs from deployed tokenizers; morphological quality not evaluated).

Footer and glossary
- "footer_links": "Links"
- "prov_title": "Where each view's data comes from"; "prov_intro": one sentence: each view is built from a file of the run's outputs; the list names the file.
- "prov_1": "Finding, random-cut and try-it views: the eight-cell cross-fitted design, file gen_art_experiment_6 full_method_out.json (rare-band arm scores and contrasts, per cell)."
- "prov_2": "Item browser: gen_art_experiment_6 full_method_out.json (per-word records and predictions for the representative cell; 2,000 of 218,224 embedded)."
- "prov_3": "Vocabulary grid and try-it view: gen_art_experiment_4 full_method_out.json (16 cells with means, intervals and pass flags)."
- "prov_4": "Five-designs table: gen_art_experiment_1 method_out.json (ridge-only), gen_art_experiment_3 mini_method_out.json (out-of-domain tokenizer, pooled and split intervals), gen_art_experiment_4 full_method_out.json (grid cells), gen_art_experiment_5 method_out.json (cross-domain) and gen_art_experiment_6 full_method_out.json (eight-cell design)."
- "gloss_title": "Glossary"; "gloss_intro": one sentence: hover, focus or tap a term in the text to read its definition here or in its tooltip.
- Glossary entries (term and definition, each definition one or two sentences, in the paper's own wording where possible): keys "term_bpe" / "def_bpe" (byte-pair encoding: joins the most frequent adjacent pairs until a target vocabulary size is reached); "term_unigram" / "def_unigram" (unigram language model: prunes a large candidate vocabulary by likelihood cost); "term_spearman" / "def_spearman" (Spearman rank correlation between predicted and observed log word frequency on held-out rare word types); "term_boundary_gain" / "def_boundary_gain" (Spearman of the boundary model minus that of the piece-count-only model); "term_piece_count" / "def_piece_count"; "term_boundary_vector" / "def_boundary_vector" (binary, length equal to the word's character count minus one, with a one at each position where the tokenizer places a cut); "term_pc_only" / "def_pc_only" (piece-count-only model: character features and piece count, without boundary positions); "term_kn" / "def_kn" (character 5-gram model with interpolated Kneser-Ney smoothing; it assigns a mean character log-probability to each word); "term_cross_fit" / "def_cross_fit" (two disjoint folds of word types; each fold's held-out types are removed from the tokenizer training text); "term_random_cut" / "def_random_cut" (boundaries at uniformly random positions with the same piece count); "term_shuffled" / "def_shuffled" (the boundary model retrained on permuted frequency labels); "term_rare" / "def_rare" (word types ranked beyond 1,000 by frequency; the top 1,000 form the common band); "term_bootstrap" / "def_bootstrap" (95% intervals from a paired bootstrap over word types, 2,000 resamples); "term_threshold" / "def_threshold" (the pre-registered rule: the unigram-minus-BPE difference must reach +0.02 with its interval above zero); "term_hgb" / "def_hgb" (histogram gradient boosting: a nonlinear learner); "term_ridge" / "def_ridge" (ridge regression: a linear learner that gives a stable baseline).
- "cite_none": not needed; omit.

Return one JSON object containing every key named above (the glossary terms are keys term_*/def_*). Values are strings unless the key is named as a list (stage_titles). Check that every key listed is present.
```

### [3] SYSTEM-USER prompt · 2026-12-23 18:44:14 UTC

```
Write short plain-English UI labels for a web page about a study comparing BPE and unigram tokenization for predicting English word frequency. Do not write any files. Return ONLY one JSON object with exactly these keys and string values, no prose around it:
- "stage_in": label above the text saying what goes into a pipeline stage (e.g. "What goes in")
- "stage_do": label for what is done in a stage (e.g. "What is done")
- "stage_out": label for what comes out, with the note that values are recorded by the run (e.g. "What comes out, as recorded")
- "stage_why": label for why the stage is there (e.g. "Why this stage")
- "items_list_label": heading of a scrollable list of words the reader can select (e.g. "Embedded words")
- "items_detail_label": heading of the panel showing the selected word side by side before and after (e.g. "Selected word, before and after")
Keep each under six words. Plain text, no markup.
```

### [4] SYSTEM-USER prompt · 2026-12-23 18:48:33 UTC

```
[Image: original 390x15921, displayed at 49x2000. Multiply coordinates by 7.96 to map to original image.]
```

### [5] SYSTEM-USER prompt · 2026-12-23 18:48:50 UTC

```
Rewrite one template string for a web page so it reads correctly for any count, including 1. Do not write files. Return ONLY one JSON object with key "grid_takeaway_tpl".

Current text (to change): "Of the {shown} cells shown, {pos} are positive, {neg} are negative, and {pass} meet the +0.02 threshold with the interval above zero."

Requirements: keep the placeholders {shown}, {pos}, {neg}, {pass} exactly as written, keep the meaning (counts of cells shown, positive, negative, and meeting the +0.02 threshold with the interval above zero), and make the wording grammatical when a count is 1 or 0 (for example avoid "1 cells" and "1 are"). Use wording like "Among the N cells shown: P positive, G negative, and Q meeting..." style only if it reads naturally; choose the simplest form that stays correct for all counts. One or two sentences, plain text.
```

### [6] SYSTEM-USER prompt · 2026-12-23 18:51:03 UTC

```
SITE VERIFICATION FAILED: 1 problem(s) in interactive.html.

- ui-text has no data-source naming the artifact file it came from

You MUST:
1. Fix every problem listed above in interactive.html.
2. Keep the page ONE self-contained file — all CSS and JavaScript inline, no external scripts, stylesheets or web fonts, nothing fetched at load time.
3. Point every image at figures/<filename>, where <filename> is a browser-renderable image that really exists in your figures/ folder. A vector PDF figure needs a PNG rendered beside it first; reference the PNG.
4. Keep the page a complete document that opens with <!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
5. Re-open the page and confirm it still renders before finishing.
```
