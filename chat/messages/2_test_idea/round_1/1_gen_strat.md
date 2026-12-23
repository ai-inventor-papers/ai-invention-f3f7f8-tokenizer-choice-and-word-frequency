# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_strat`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_strat_1` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-22 15:59:36 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-22 15:59:42 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A strategy plan... [truncated, 59518 chars total]
```

### [3] TOOL CALL — Skill · 2026-12-22 16:00:04 UTC

```
aii-handbook-auto-computational-linguistics
```

### [4] TOOL RESULT — Skill · 2026-12-22 16:00:04 UTC

```
{"success": true, "commandName": "aii-handbook-auto-computational-linguistics"}
```

### [5] TOOL CALL — Write · 2026-12-22 16:00:30 UTC

```
File: /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_strat/gen_strat_1/.terminal_claude_agent_struct_out.json

{
  "strategies": [
    {
      "title": "Screen three mechanisms for tokenizer effects on frequency",
      "domain_reasoning": "Field: computational linguistics as a science of language, specifically how LM-side measurements are used to make claims about language structure and processing. Principles (handbook, Organizing principles): the measurement instrument is itself under audit, so a claim is judged on whether the measure represents the construct it names [S2]; output is not competence, and a read-out from representations or direct probabilities is stronger evidence than a derived or prompted one [S3]; disagreement and variation are data, so a single headline number is not enough [S7]. What convinces here: controlled comparisons with a matched control and a construct-level measure, reported with uncertainty, and a squib-level contribution needs an overturned or unexpected assumption, not coverage [S9]. Standard moves: a boundary-free baseline and a random-segmentation control with matched token counts, to rule out that any gain is just more features or more tokens; bootstrap over held-out items for intervals; a rank-band split so rare words are not averaged away. Usual failure modes: a confound that explains the effect away (word length and token count are the obvious ones), a tokenizer effect that vanishes at a second vocabulary size, a baseline that was never tuned, and a sample of word types too small in the rare band. The handbook's own crowded list does not cover tokenizer-level word-frequency prediction, but it says map silence is not-yet-checked, so the lane was not verified against a fresh search in this step.",
      "principle_alignment": "Follows: construct validity (the measure is Spearman on held-out word types against observed log frequency, which is what the claim names), controlled comparison (boundary-free baseline and random-segmentation control at matched token count), held-out evaluation (word types split before any scoring, with tokenizers trained only on the training split), and bootstrap intervals over items. Breaks on purpose: it screens three candidate mechanisms on one shared protocol instead of deepening the main hypothesis, because the main claim has never been in a fair comparison with its alternates; the cost is that each candidate is tested at coarser depth. It also uses a single public corpus (WikiText-103) for the screen rather than a multi-corpus design; the second corpus is reserved and not scored here, so the survivor's confirmation is deferred rather than skipped. Credibility is kept by stating the selection rule before any scoring and by saving the reserved corpus counts without looking at their scores.",
      "objective": "Find which of three candidate mechanisms carries any tokenizer (BPE vs unigram) effect on character n-gram word-frequency prediction, using the same corpus, split, baseline and measure for all three, and name one survivor for confirmation on reserved evidence in the next iteration.",
      "rationale": "Only the boundary-feature hypothesis has been in play, and the handbook says its direction is not verified as open. The three candidates can disagree: boundary features (unigram vs BPE segmentation), a cross-size Zipf-alignment account, and a pure token-count account that could explain the boundary effect away. Screening them on identical evidence makes the comparison real and tells the next iteration where depth is worth spending. Each candidate's success produces a distinct sentence for the paper, so no slot is a bet without a result.",
      "artifact_directions": [
        {
          "type": "experiment",
          "objective": "Main candidate: test whether unigram-LM segmentation boundaries improve a character 5-gram predictor of word frequency over BPE boundaries, on held-out word types, overall and for rare words.",
          "approach": "Shared protocol (identical in all three experiments): corpus WikiText-103 raw (Hugging Face Salesforce/wikitext, wikitext-103-raw-v1). Lowercase; word types are maximal [a-z]+ runs; keep types with count at least 3; rank by count. Split types with numpy RandomState(0) into a train half and a test half, stratified by rank band (rank 1000 or below, and beyond 1000). Train sentencepiece BPE and unigram tokenizers at vocabulary sizes 8000 and 16000 on the training split's text (first 50 MB, fixed). Character 5-gram Kneser-Ney model trained only on training-half word tokens weighted by count. Predictor: ridge regression on training types with features = character-model log-probability per character, word length, and boundary features (none / BPE / unigram / random segmentation with the same token count as unigram). Report Spearman between predicted and observed log count on test types, overall and beyond rank 1000, with 2000-resample bootstrap over test types for the difference from the boundary-free baseline. Also write the reserved Project Gutenberg word counts: a fixed list of 50 English public-domain books (IDs recorded, seed 0) counted with the same tokenizer rule, saved as counts only and never scored in this round. Output method_out.json and the reserved counts file.",
          "what_it_would_show": "At matched vocabulary size, unigram boundaries raise the rare-word Spearman over BPE boundaries by at least 0.02 at both 8k and 16k with a bootstrap 95% CI excluding zero, or they do not; a null across both sizes is reported as a finding about the character model.",
          "depends_on": []
        },
        {
          "type": "experiment",
          "objective": "Competing candidate: test whether the tokenizer's token-frequency power-law alignment across vocabulary sizes predicts the rare-word boundary gain, so one measure explains the effect.",
          "approach": "Same corpus, split, character 5-gram baseline, ridge regression and bootstrap as the shared protocol. Sweep vocabulary sizes 4000, 8000, 16000, 32000 for BPE and unigram (8 cells). For each cell fit a power law to the rank-frequency curve of the tokenizer's token counts on the training split (exponent and R squared, log-log least squares over the top 1000 ranks) and compute the rare-word Spearman gain of boundary features over the boundary-free baseline on test types. Selection measure fixed before running: Spearman across the 8 cells between alignment R squared and rare-word gain, with a bootstrap CI over test types propagated into the cell gains. Output method_out.json with the 8-cell table and the correlation.",
          "what_it_would_show": "Across tokenizers and vocabulary sizes, how closely a token distribution follows a power law tracks the rare-word frequency gain; if the correlation holds with its CI excluding zero, a single alignment measure accounts for the boundary effect, and if not, the mechanism is not alignment.",
          "depends_on": []
        },
        {
          "type": "experiment",
          "objective": "Competing candidate and confound check: test whether a plain tokens-per-word count, with no character model, carries the same rare-word frequency signal as the boundary features.",
          "approach": "Same corpus, split, baseline and bootstrap as the shared protocol, at vocabulary sizes 8000 and 16000 for both tokenizers. Three predictors per cell: tokens-per-word alone (no character model); character 5-gram baseline plus tokens-per-word; character 5-gram baseline plus full boundary features (as in the main experiment). Fixed selection measure before running: count-only Spearman on rare test types, compared with the full boundary model; the count survives if it lies within 0.01 of the boundary model and the difference has a bootstrap CI covering zero. Also report partial Spearman of boundary features given tokens-per-word. Output method_out.json.",
          "what_it_would_show": "If tokens-per-word alone matches the boundary model on rare words, the tokenizer effect is a length-and-count artifact and the mechanism is cheaper to state; if it falls short by more than 0.01, segmentation boundaries carry signal the count does not.",
          "depends_on": []
        }
      ],
      "deferred_request_parts": [
        {
          "part": "Confirm the surviving candidate on the reserved Project Gutenberg word counts, which this iteration saves but does not score.",
          "deferred_to_iteration": 2,
          "reason": "Wide screen must select before any reserved evidence is touched; confirmation needs the screen's survivor first."
        },
        {
          "part": "Decide whether the tokenizer effect holds when the claim is made about a whole language model rather than the character n-gram predictor.",
          "deferred_to_iteration": null,
          "reason": "Outside the user's question, which asks about a small character-level n-gram baseline; not reached by this run."
        }
      ],
      "expected_outcome": "After the iteration: a ranked, honestly reported comparison of the three candidates on the same corpus, split, baseline and bootstrap measure, with rare-word Spearman differences, CIs, and both vocabulary sizes; one named survivor under the pre-stated rule, or an explicit statement that none survived; a saved reserved Gutenberg counts file (relative path in the workspace, not scored) that iteration 2 uses to confirm the survivor; and the list of confounds checked.",
      "summary": "Three mechanisms are screened on one shared protocol: unigram-vs-BPE boundary features, cross-size Zipf alignment, and tokens-per-word count. A pre-stated rule picks one survivor, which is confirmed on reserved Gutenberg counts next iteration."
    }
  ]
}
```

### [6] TOOL RESULT — Write · 2026-12-22 16:00:30 UTC

```
{"type": "create", "filePath": "/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_strat/gen_strat_1/.terminal_claude_agent_struct_out.json", "content": "{\n  \"strategies\": [\n    {\n      \"title\": \"Screen three mechanisms for tokenizer effects on frequency\",\n      \"domain_reasoning\": \"Field: computational linguistics as a science of language, specifically how LM-side measurements are used to make claims about language structure and processing. Principles (handbook, Organizing principles): the measurement instrument is itself under audit, so a claim is judged on whether the measure represents the construct it names [S2]; output is not competence, and a read-out from representations or direct probabilities is stronger evidence than a derived or prompted one [S3]; disagreement and variation are data, so a single headline number is not enough [S7]. What convinces here: controlled comparisons with a matched control and a construct-level measure, reported with uncertainty, and a squib-level contribution needs an overturned or unexpected assumption, not coverage [S9]. Standard moves: a boundary-free baseline and a random-segmentation control with matched token counts, to rule out that any gain is just more features or more tokens; bootstrap over held-out items for intervals; a rank-band split so rare words are not averaged away. Usual failure modes: a confound that explains the effect away (word length and token count are the obvious ones), a tokenizer effect that vanishes at a second vocabulary size, a baseline that was never tuned, and a sample of word types too small in the rare band. The handbook's own crowded list does not cover tokenizer-level word-frequency prediction, but it says map silence is not-yet-checked, so the lane was not verified against a fresh search in this step.\",\n      \"principle_alignment\": \"Follows: construct validity (the measure is Spearman on held-out word types against observed log frequency, which is what the claim names), controlled comparison (boundary-free baseline and random-segmentation control at matched token count), held-out evaluation (word types split before any scoring, with tokenizers trained only on the training split), and bootstrap intervals over items. Breaks on purpose: it screens three candidate mechanisms on one shared protocol instead of deepening the main hypothesis, because the main claim has never been in a fair comparison with its alternates; the cost is that each candidate is tested at coarser depth. It also uses a single public corpus (WikiText-103) for the screen rather than a multi-corpus design; the second corpus is reserved and not scored here, so the survivor's confirmation is deferred rather than skipped. Credibility is kept by stating the selection rule before any scoring and by saving the reserved corpus counts without looking at their scores.\",\n      \"objective\": \"Find which of three candidate mechanisms carries any tokenizer (BPE vs unigram) effect on character n-gram word-frequency prediction, using the same corpus, split, baseline and measure for all three, and name one survivor for confirmation on reserved evidence in the next iteration.\",\n      \"rationale\": \"Only the boundary-feature hypothesis has been in play, and the handbook says its direction is not verified as open. The three candidates can disagree: boundary features (unigram vs BPE segmentation), a cross-size Zipf-alignment account, and a pure token-count account that could explain the boundary effect away. Screening them on identical evidence makes the comparison real and tells the next iteration where depth is worth spending. Each candidate's success produces a distinct sentence for the paper, so no slot is a bet without a result.\",\n      \"artifact_directions\": [\n        {\n          \"type\": \"experiment\",\n          \"objective\": \"Main candidate: test whether unigram-LM segmentation boundaries improve a character 5-gram predictor of word frequency over BPE boundaries, on held-out word types, overall and for rare words.\",\n          \"approach\": \"Shared protocol (identical in all three experiments): corpus WikiText-103 raw (Hugging Face Salesforce/wikitext, wikitext-103-raw-v1). Lowercase; word types are maximal [a-z]+ runs; keep types with count at least 3; rank by count. Split types with numpy RandomState(0) into a train half and a test half, stratified by rank band (rank 1000 or below, and beyond 1000). Train sentencepiece BPE and unigram tokenizers at vocabulary sizes 8000 and 16000 on the training split's text (first 50 MB, fixed). Character 5-gram Kneser-Ney model trained only on training-half word tokens weighted by count. Predictor: ridge regression on training types with features = character-model log-probability per character, word length, and boundary features (none / BPE / unigram / random segmentation with the same token count as unigram). Report Spearman between predicted and observed log count on test types, overall and beyond rank 1000, with 2000-resample bootstrap over test types for the difference from the boundary-free baseline. Also write the reserved Project Gutenberg word counts: a fixed list of 50 English public-domain books (IDs recorded, seed 0) counted with the same tokenizer rule, saved as counts only and never scored in this round. Output method_out.json and the reserved counts file.\",\n          \"what_it_would_show\": \"At matched vocabulary size, unigram boundaries raise the rare-word Spearman over BPE boundaries by at least 0.02 at both 8k and 16k with a bootstrap 95% CI excluding zero, or they do not; a null across both sizes is reported as a finding about the character model.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"experiment\",\n          \"objective\": \"Competing candidate: test whether the tokenizer's token-frequency power-law alignment across vocabulary sizes predicts the rare-word boundary gain, so one measure explains the effect.\",\n          \"approach\": \"Same corpus, split, character 5-gram baseline, ridge regression and bootstrap as the shared protocol. Sweep vocabulary sizes 4000, 8000, 16000, 32000 for BPE and unigram (8 cells). For each cell fit a power law to the rank-frequency curve of the tokenizer's token counts on the training split (exponent and R squared, log-log least squares over the top 1000 ranks) and compute the rare-word Spearman gain of boundary features over the boundary-free baseline on test types. Selection measure fixed before running: Spearman across the 8 cells between alignment R squared and rare-word gain, with a bootstrap CI over test types propagated into the cell gains. Output method_out.json with the 8-cell table and the correlation.\",\n          \"what_it_would_show\": \"Across tokenizers and vocabulary sizes, how closely a token distribution follows a power law tracks the rare-word frequency gain; if the correlation holds with its CI excluding zero, a single alignment measure accounts for the boundary effect, and if not, the mechanism is not alignment.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"experiment\",\n          \"objective\": \"Competing candidate and confound check: test whether a plain tokens-per-word count, with no character model, carries the same rare-word frequency signal as the boundary features.\",\n          \"approach\": \"Same corpus, split, baseline and bootstrap as the shared protocol, at vocabulary sizes 8000 and 16000 for both tokenizers. Three predictors per cell: tokens-per-word alone (no character model); character 5-gram baseline plus tokens-per-word; character 5-gram baseline plus full boundary features (as in the main experiment). Fixed selection measure before running: count-only Spearman on rare test types, compared with the full boundary model; the count survives if it lies within 0.01 of the boundary model and the difference has a bootstrap CI covering zero. Also report partial Spearman of boundary features given tokens-per-word. Output method_out.json.\",\n          \"what_it_would_show\": \"If tokens-per-word alone matches the boundary model on rare words, the tokenizer effect is a length-and-count artifact and the mechanism is cheaper to state; if it falls short by more than 0.01, segmentation boundaries carry signal the count does not.\",\n          \"depends_on\": []\n        }\n      ],\n      \"deferred_request_parts\": [\n        {\n          \"part\": \"Confirm the surviving candidate on the reserved Project Gutenberg word counts, which this iteration saves but does not score.\",\n          \"deferred_to_iteration\": 2,\n          \"reason\": \"Wide screen must select before any reserved evidence is touched; confirmation needs the screen's survivor first.\"\n        },\n        {\n          \"part\": \"Decide whether the tokenizer effect holds when the claim is made about a whole language model rather than the character n-gram predictor.\",\n          \"deferred_to_iteration\": null,\n          \"reason\": \"Outside the user's question, which asks about a small character-level n-gram baseline; not reached by this run.\"\n        }\n      ],\n      \"expected_outcome\": \"After the iteration: a ranked, honestly reported comparison of the three candidates on the same corpus, split, baseline and bootstrap measure, with rare-word Spearman differences, CIs, and both vocabulary sizes; one named survivor under the pre-stated rule, or an explicit statement that none survived; a saved reserved Gutenberg counts file (relative path in the workspace, not scored) that iteration 2 uses to confirm the survivor; and the list of confounds checked.\",\n      \"summary\": \"Three mechanisms are screened on one shared protocol: unigram-vs-BPE boundary features, cross-size Zipf alignment, and tokens-per-word count. A pre-stated rule picks one survivor, which is confirmed on reserved Gutenberg counts next iteration.\"\n    }\n  ]\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [7] ASSISTANT · 2026-12-22 16:00:32 UTC

```
I wrote the strategy to `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_strat/gen_strat_1/.terminal_claude_agent_struct_out.json`. It contains one strategy with the three artifact slots filled, as the wide-screen iteration requires. I have not validated the file against the schema.

The strategy screens three candidates on one shared protocol: WikiText-103 word types, a fixed held-out split, a character 5-gram Kneser-Ney baseline, and rare-word Spearman with bootstrap intervals.

1. **Main hypothesis:** unigram vs BPE boundary features at 8k and 16k, with a random-segmentation control.
2. **Zipf alignment:** whether each tokenizer's power-law fit across four vocabulary sizes predicts the rare-word gain.
3. **Tokens-per-word count:** whether a plain count matches the boundary model, which would mean the effect is a length artifact.

Each candidate has a selection rule stated before scoring. The reserved Project Gutenberg counts are saved but not scored, so the survivor's confirmation falls to iteration 2.

Choices I made that you may want to change:
- The domain handbook I read lists this lane as not crowded, but it also says map silence means not yet checked. I did not run a fresh saturation search.
- The Zipf-alignment candidate is tested across only eight cells, so its correlation is weak evidence.
- All three experiments have empty `depends_on`, since no dataset from a previous round exists.
```
