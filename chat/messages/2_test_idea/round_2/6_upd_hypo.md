# upd_hypo — test_idea

> Phase: `invention_loop` · round 2 · `upd_hypo`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `upd_hypo` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-23 01:23:40 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-23 01:24:13 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A hypothesis re... [truncated, 98423 chars total]
```

### [3] TOOL CALL — Write · 2026-12-23 01:25:21 UTC

```
File: /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/upd_hypo/upd_hypo/.terminal_claude_agent_struct_out.json

{
  "title": "Tokenizer choice and rare-word frequency",
  "hypothesis": "Under a symmetric exclusion design, at matched vocabulary size (8k and 16k first, then 4k and 32k), a unigram-LM tokenizer and a BPE tokenizer differ in how much their boundary features raise a character 5-gram Kneser-Ney model's Spearman correlation with log word frequency on held-out rare word types (rank beyond 1,000), by at least 0.02 with a paired bootstrap 95% CI excluding zero. The sign of the unigram-minus-BPE difference must be the same on WikiText-103 held-out text and on Project Gutenberg held-out text, and across both learners (ridge regression and histogram gradient boosting) and both tokenizer-training sizes. Symmetric exclusion means the tokenizer text excludes every word type that appears in either the predictor population or the scored population, so piece-count features are produced under the same condition for both. Each boundary gain is reported beside a random-cut control matched on piece count, and a shuffled-label placebo is run in every cell. Confirmed only if the unigram-minus-BPE difference is at least +0.02 with a CI above zero in every cell, with the same sign throughout. A sign that flips across corpora, learners, training sizes or vocabulary sizes is reported as a null about tokenizer choice, not as a finding. The overall-band (all word types) contrast is reported under the same design, with the common band (rank 1 to 1,000) shown separately.",
  "relation_rationale": "Same frame; claim kept, test tightened to symmetric exclusion after sign flip on Gutenberg",
  "confidence_delta": "decreased",
  "key_changes": [
    "Kept the claim and the 0.02 margin; did not shrink the margin to the size of the observed sign-stable difference.",
    "Required symmetric exclusion: tokenizer text now excludes every type in both the predictor and the scored populations, removing the asymmetry the reviewer and exp 5 identified.",
    "Added sign stability across held-out corpora: WikiText-103 and Project Gutenberg must show the same unigram-minus-BPE sign, since exp 5 reversed the exp 6 direction on Gutenberg (-0.021).",
    "Kept the random-cut control and shuffled-label placebo beside every gain, because exp 4 and exp 6 show random cuts matching real boundaries and one placebo cell above +0.02.",
    "Named the overall (all word types) band as a required output under the same design, with the common band reported separately because its direction reverses in some cells.",
    "Dropped the Zipf-alignment and tokens-per-word alternates: both were tested and came back null (exp 2 and exp 3).",
    "Confidence lowered: the one sign-stable difference (exp 6, +0.002 to +0.006) missed the bar by about a factor of four, its boundary mechanism is absent beyond piece count, and exp 5 reverses it on a second corpus."
  ],
  "strands": [
    {
      "artifact": "art_J3CbJciWjz78",
      "state": "null",
      "why": "13 of 16 cells negative; one cell passes (50MB, 32k, ridge, +0.0297); HGB negative in all 8; unigram 10MB/32k realised only 22,443 pieces."
    },
    {
      "artifact": "art_F4ORJqwVs9Ey",
      "state": "null",
      "why": "Gutenberg held-out: unigram minus BPE -0.021 at 8k and 16k, CIs below zero; boundary gain over random cuts about zero; one learner. Opposite sign."
    },
    {
      "artifact": "art_zeFVpPlIN4Ry",
      "state": "lead",
      "why": "Unigram minus BPE +0.002 to +0.006 in all 8 cells, CIs exclude zero; misses 0.02 bar; random cuts match real boundaries; placebo +0.0237 in one cell."
    }
  ],
  "evidence_state": "lead",
  "request_ledger": [
    {
      "part": "Measure whether tokenizer choice (BPE vs unigram) measurably changes word-frequency prediction",
      "status": "partial",
      "evidence": "exp 4 mixed (13 of 16 cells negative); exp 5 -0.021 on Gutenberg; exp 6 +0.002 to +0.006 on WikiText; exp 1 -0.013 and -0.011. Sign not stable across settings.",
      "closes_with": "Symmetric-exclusion test on WikiText and Gutenberg held-out text, both learners, both training sizes, 8k and 16k."
    },
    {
      "part": "Use a small character-level n-gram model as the predictor",
      "status": "done",
      "evidence": "Character 5-gram Kneser-Ney baseline in exp 4, exp 5 and exp 6; baseline rare-band Spearman 0.348 in exp 2.",
      "closes_with": ""
    },
    {
      "part": "Compare the two tokenizers at a matched vocabulary size",
      "status": "partial",
      "evidence": "exp 4 covers 4k to 32k cross-fitted, but unigram 10MB/32k realised 22,443 pieces; exp 5 and exp 6 cover only 8k and 16k.",
      "closes_with": "Cross-fitted matched-size cells at 4k, 8k, 16k and 32k with realised piece counts reported for every cell."
    },
    {
      "part": "Measure prediction quality on English public text",
      "status": "done",
      "evidence": "WikiText-103 (exp 4, exp 6) and Project Gutenberg held-out text (exp 5).",
      "closes_with": ""
    },
    {
      "part": "Run as a small CPU-only study",
      "status": "done",
      "evidence": "All six experiments ran CPU-only with recorded scripts and outputs.",
      "closes_with": ""
    },
    {
      "part": "Measure the effect on all word types, not only the rare band",
      "status": "partial",
      "evidence": "exp 6 reports overall-band gains (+0.002 to +0.006, unigram ahead); common band reverses in some cells; no symmetric-exclusion overall-band run.",
      "closes_with": "The unigram-minus-BPE contrast on all word types under symmetric exclusion, with the common band reported separately."
    }
  ],
  "direction_options": [
    {
      "move": "deepen",
      "target": "exp 6 unigram-minus-BPE lead (8 cells, +0.002 to +0.006) rerun under symmetric exclusion on WikiText and Gutenberg",
      "case_for": "The only sign-stable tokenizer difference in the run. One design change removes the confound the reviewer named and tests whether the exp 5 sign flip is domain or asymmetry. Closes rows 1 and 3.",
      "case_against": "The lead shrank (exp 3 +0.009 at 16k; exp 6 +0.002 to +0.006), the random-cut control matches real boundaries so the boundary mechanism is absent, and the bar is missed by about 4x. Deepening may have stopped paying.",
      "share": "main"
    },
    {
      "move": "extend",
      "target": "a third held-out public corpus with the same design, for the domain sign question",
      "case_for": "Would show whether the sign depends on the held-out domain, which is the crux of whether any tokenizer effect is real.",
      "case_against": "Adds a body before the asymmetry confound is settled. With three slots, a third corpus displaces the check that the current lead needs first.",
      "share": "none"
    },
    {
      "move": "cover",
      "target": "all word types (overall band), unigram-minus-BPE under symmetric exclusion",
      "case_for": "Part of the request is untested in a clean design; exp 6 overall band exists only under the asymmetric design. Closes row 6.",
      "case_against": "The overall band is dominated by common words, where the direction reverses in some cells, so it may add a noisier answer than the rare-band claim.",
      "share": "secondary"
    },
    {
      "move": "widen",
      "target": "screen of candidate explanations for the sign change (domain, learner, training size, exclusion asymmetry, vocabulary size)",
      "case_for": "Gives a population of explanations for a sign that changes across settings and could identify the controlling factor.",
      "case_against": "A cheap screen on the same bodies of evidence will produce a candidate by chance, and no held-out confirmation remains in one iteration.",
      "share": "none"
    },
    {
      "move": "pivot",
      "target": "unigram vs BPE at matched compression rather than matched vocabulary size",
      "case_for": "Matched vocabulary may be the wrong match, since the two algorithms reach different compression at the same size. Untested candidate.",
      "case_against": "No evidence the match changes the sign; it re-runs the same contrast under a different match, and the lead in hand has not been cleaned.",
      "share": "none"
    },
    {
      "move": "declare",
      "target": "write up the run as a mixed, sign-unstable negative about tokenizer choice",
      "case_for": "Honest closure of the main question under current evidence: no sign-stable effect reaches the bar.",
      "case_against": "Only permitted on the final iteration or with no budget left. The lead has not been tested under the controls that could kill or confirm it, so declaring now abandons the run's last test.",
      "share": "none"
    }
  ],
  "move": "deepen",
  "move_rationale": "Exp 6 is the only sign-stable tokenizer difference; its asymmetric-exclusion confound is cheapest to remove, and the Gutenberg sign flip needs settling first.",
  "direction_plan": "2 slots deepen: symmetric-exclusion rerun of the exp 6 setting on WikiText and Gutenberg held-out text, both learners, 8k and 16k, with random-cut and placebo controls (rows 1 and 3). 1 slot cover: the same design on all word types, common band shown separately (row 6).",
  "untried_candidates": [
    "Symmetric-exclusion tokenizer training (exclude predictor and scored types alike) on WikiText and Gutenberg",
    "Third held-out public corpus with the same design, for the domain sign question",
    "Unigram vs BPE at matched compression rather than matched vocabulary size",
    "Tokenizer-training size beyond 50 MB",
    "Same-corpus tokenizer sensitivity arm (not run in exp 3)",
    "Predictor beyond ridge and histogram gradient boosting",
    "Novelty check against tokenization-efficiency work (Zouhar et al. 2023); literature check only"
  ],
  "coverage": "partial",
  "coverage_statement": "The next iteration answers the sign-stability part of the BPE-versus-unigram question under symmetric exclusion on two held-out corpora, and begins the all-word-types part.",
  "candidates_considered": 6,
  "relation_type": "evolution",
  "artifact_relations": [
    {"from_id": "art_MfUZdRsuS3tw", "to_id": "art_J3CbJciWjz78", "relation_type": "background", "relation_rationale": "Literature review frames the BPE-versus-unigram question; no prior test of frequency prediction"},
    {"from_id": "art_MKGQb1BjF9-W", "to_id": "art_J3CbJciWjz78", "relation_type": "similarities", "relation_rationale": "Both find BPE slightly ahead of unigram on rare words at 8k and 16k"},
    {"from_id": "art_Z0mnFASLt1PZ", "to_id": "art_J3CbJciWjz78", "relation_type": "extends", "relation_rationale": "Extends the 4k to 32k design with cross-fitting and a second learner"},
    {"from_id": "art_W6i_c3XsbtmX", "to_id": "art_J3CbJciWjz78", "relation_type": "differences", "relation_rationale": "Exp 3 showed unigram ahead; exp 4 mostly shows BPE ahead"},
    {"from_id": "art_MfUZdRsuS3tw", "to_id": "art_F4ORJqwVs9Ey", "relation_type": "background", "relation_rationale": "Literature review gives the premise and the prior claim being tested"},
    {"from_id": "art_MKGQb1BjF9-W", "to_id": "art_F4ORJqwVs9Ey", "relation_type": "extends", "relation_rationale": "Extends the cross-fitted exp 1 design to Gutenberg held-out text"},
    {"from_id": "art_W6i_c3XsbtmX", "to_id": "art_F4ORJqwVs9Ey", "relation_type": "differences", "relation_rationale": "Exp 3 unigram-positive on WikiText; exp 5 BPE-positive on Gutenberg"},
    {"from_id": "art_MfUZdRsuS3tw", "to_id": "art_zeFVpPlIN4Ry", "relation_type": "background", "relation_rationale": "Literature review gives the premise for the boundary-identity question"},
    {"from_id": "art_MKGQb1BjF9-W", "to_id": "art_zeFVpPlIN4Ry", "relation_type": "differences", "relation_rationale": "Exp 1 BPE slightly ahead; exp 6 unigram ahead by 0.002 to 0.006"},
    {"from_id": "art_W6i_c3XsbtmX", "to_id": "art_zeFVpPlIN4Ry", "relation_type": "extends", "relation_rationale": "Extends the exp 3 design to two learners and two tokenizer-training sizes"},
    {"from_id": "art_Z0mnFASLt1PZ", "to_id": "art_zeFVpPlIN4Ry", "relation_type": "similarities", "relation_rationale": "Both show unigram ahead and random cuts matching the boundary gain"}
  ]
}
```

### [4] TOOL RESULT — Write · 2026-12-23 01:25:21 UTC

```
{"type": "create", "filePath": "/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/upd_hypo/upd_hypo/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Tokenizer choice and rare-word frequency\",\n  \"hypothesis\": \"Under a symmetric exclusion design, at matched vocabulary size (8k and 16k first, then 4k and 32k), a unigram-LM tokenizer and a BPE tokenizer differ in how much their boundary features raise a character 5-gram Kneser-Ney model's Spearman correlation with log word frequency on held-out rare word types (rank beyond 1,000), by at least 0.02 with a paired bootstrap 95% CI excluding zero. The sign of the unigram-minus-BPE difference must be the same on WikiText-103 held-out text and on Project Gutenberg held-out text, and across both learners (ridge regression and histogram gradient boosting) and both tokenizer-training sizes. Symmetric exclusion means the tokenizer text excludes every word type that appears in either the predictor population or the scored population, so piece-count features are produced under the same condition for both. Each boundary gain is reported beside a random-cut control matched on piece count, and a shuffled-label placebo is run in every cell. Confirmed only if the unigram-minus-BPE difference is at least +0.02 with a CI above zero in every cell, with the same sign throughout. A sign that flips across corpora, learners, training sizes or vocabulary sizes is reported as a null about tokenizer choice, not as a finding. The overall-band (all word types) contrast is reported under the same design, with the common band (rank 1 to 1,000) shown separately.\",\n  \"relation_rationale\": \"Same frame; claim kept, test tightened to symmetric exclusion after sign flip on Gutenberg\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Kept the claim and the 0.02 margin; did not shrink the margin to the size of the observed sign-stable difference.\",\n    \"Required symmetric exclusion: tokenizer text now excludes every type in both the predictor and the scored populations, removing the asymmetry the reviewer and exp 5 identified.\",\n    \"Added sign stability across held-out corpora: WikiText-103 and Project Gutenberg must show the same unigram-minus-BPE sign, since exp 5 reversed the exp 6 direction on Gutenberg (-0.021).\",\n    \"Kept the random-cut control and shuffled-label placebo beside every gain, because exp 4 and exp 6 show random cuts matching real boundaries and one placebo cell above +0.02.\",\n    \"Named the overall (all word types) band as a required output under the same design, with the common band reported separately because its direction reverses in some cells.\",\n    \"Dropped the Zipf-alignment and tokens-per-word alternates: both were tested and came back null (exp 2 and exp 3).\",\n    \"Confidence lowered: the one sign-stable difference (exp 6, +0.002 to +0.006) missed the bar by about a factor of four, its boundary mechanism is absent beyond piece count, and exp 5 reverses it on a second corpus.\"\n  ],\n  \"strands\": [\n    {\n      \"artifact\": \"art_J3CbJciWjz78\",\n      \"state\": \"null\",\n      \"why\": \"13 of 16 cells negative; one cell passes (50MB, 32k, ridge, +0.0297); HGB negative in all 8; unigram 10MB/32k realised only 22,443 pieces.\"\n    },\n    {\n      \"artifact\": \"art_F4ORJqwVs9Ey\",\n      \"state\": \"null\",\n      \"why\": \"Gutenberg held-out: unigram minus BPE -0.021 at 8k and 16k, CIs below zero; boundary gain over random cuts about zero; one learner. Opposite sign.\"\n    },\n    {\n      \"artifact\": \"art_zeFVpPlIN4Ry\",\n      \"state\": \"lead\",\n      \"why\": \"Unigram minus BPE +0.002 to +0.006 in all 8 cells, CIs exclude zero; misses 0.02 bar; random cuts match real boundaries; placebo +0.0237 in one cell.\"\n    }\n  ],\n  \"evidence_state\": \"lead\",\n  \"request_ledger\": [\n    {\n      \"part\": \"Measure whether tokenizer choice (BPE vs unigram) measurably changes word-frequency prediction\",\n      \"status\": \"partial\",\n      \"evidence\": \"exp 4 mixed (13 of 16 cells negative); exp 5 -0.021 on Gutenberg; exp 6 +0.002 to +0.006 on WikiText; exp 1 -0.013 and -0.011. Sign not stable across settings.\",\n      \"closes_with\": \"Symmetric-exclusion test on WikiText and Gutenberg held-out text, both learners, both training sizes, 8k and 16k.\"\n    },\n    {\n      \"part\": \"Use a small character-level n-gram model as the predictor\",\n      \"status\": \"done\",\n      \"evidence\": \"Character 5-gram Kneser-Ney baseline in exp 4, exp 5 and exp 6; baseline rare-band Spearman 0.348 in exp 2.\",\n      \"closes_with\": \"\"\n    },\n    {\n      \"part\": \"Compare the two tokenizers at a matched vocabulary size\",\n      \"status\": \"partial\",\n      \"evidence\": \"exp 4 covers 4k to 32k cross-fitted, but unigram 10MB/32k realised 22,443 pieces; exp 5 and exp 6 cover only 8k and 16k.\",\n      \"closes_with\": \"Cross-fitted matched-size cells at 4k, 8k, 16k and 32k with realised piece counts reported for every cell.\"\n    },\n    {\n      \"part\": \"Measure prediction quality on English public text\",\n      \"status\": \"done\",\n      \"evidence\": \"WikiText-103 (exp 4, exp 6) and Project Gutenberg held-out text (exp 5).\",\n      \"closes_with\": \"\"\n    },\n    {\n      \"part\": \"Run as a small CPU-only study\",\n      \"status\": \"done\",\n      \"evidence\": \"All six experiments ran CPU-only with recorded scripts and outputs.\",\n      \"closes_with\": \"\"\n    },\n    {\n      \"part\": \"Measure the effect on all word types, not only the rare band\",\n      \"status\": \"partial\",\n      \"evidence\": \"exp 6 reports overall-band gains (+0.002 to +0.006, unigram ahead); common band reverses in some cells; no symmetric-exclusion overall-band run.\",\n      \"closes_with\": \"The unigram-minus-BPE contrast on all word types under symmetric exclusion, with the common band reported separately.\"\n    }\n  ],\n  \"direction_options\": [\n    {\n      \"move\": \"deepen\",\n      \"target\": \"exp 6 unigram-minus-BPE lead (8 cells, +0.002 to +0.006) rerun under symmetric exclusion on WikiText and Gutenberg\",\n      \"case_for\": \"The only sign-stable tokenizer difference in the run. One design change removes the confound the reviewer named and tests whether the exp 5 sign flip is domain or asymmetry. Closes rows 1 and 3.\",\n      \"case_against\": \"The lead shrank (exp 3 +0.009 at 16k; exp 6 +0.002 to +0.006), the random-cut control matches real boundaries so the boundary mechanism is absent, and the bar is missed by about 4x. Deepening may have stopped paying.\",\n      \"share\": \"main\"\n    },\n    {\n      \"move\": \"extend\",\n      \"target\": \"a third held-out public corpus with the same design, for the domain sign question\",\n      \"case_for\": \"Would show whether the sign depends on the held-out domain, which is the crux of whether any tokenizer effect is real.\",\n      \"case_against\": \"Adds a body before the asymmetry confound is settled. With three slots, a third corpus displaces the check that the current lead needs first.\",\n      \"share\": \"none\"\n    },\n    {\n      \"move\": \"cover\",\n      \"target\": \"all word types (overall band), unigram-minus-BPE under symmetric exclusion\",\n      \"case_for\": \"Part of the request is untested in a clean design; exp 6 overall band exists only under the asymmetric design. Closes row 6.\",\n      \"case_against\": \"The overall band is dominated by common words, where the direction reverses in some cells, so it may add a noisier answer than the rare-band claim.\",\n      \"share\": \"secondary\"\n    },\n    {\n      \"move\": \"widen\",\n      \"target\": \"screen of candidate explanations for the sign change (domain, learner, training size, exclusion asymmetry, vocabulary size)\",\n      \"case_for\": \"Gives a population of explanations for a sign that changes across settings and could identify the controlling factor.\",\n      \"case_against\": \"A cheap screen on the same bodies of evidence will produce a candidate by chance, and no held-out confirmation remains in one iteration.\",\n      \"share\": \"none\"\n    },\n    {\n      \"move\": \"pivot\",\n      \"target\": \"unigram vs BPE at matched compression rather than matched vocabulary size\",\n      \"case_for\": \"Matched vocabulary may be the wrong match, since the two algorithms reach different compression at the same size. Untested candidate.\",\n      \"case_against\": \"No evidence the match changes the sign; it re-runs the same contrast under a different match, and the lead in hand has not been cleaned.\",\n      \"share\": \"none\"\n    },\n    {\n      \"move\": \"declare\",\n      \"target\": \"write up the run as a mixed, sign-unstable negative about tokenizer choice\",\n      \"case_for\": \"Honest closure of the main question under current evidence: no sign-stable effect reaches the bar.\",\n      \"case_against\": \"Only permitted on the final iteration or with no budget left. The lead has not been tested under the controls that could kill or confirm it, so declaring now abandons the run's last test.\",\n      \"share\": \"none\"\n    }\n  ],\n  \"move\": \"deepen\",\n  \"move_rationale\": \"Exp 6 is the only sign-stable tokenizer difference; its asymmetric-exclusion confound is cheapest to remove, and the Gutenberg sign flip needs settling first.\",\n  \"direction_plan\": \"2 slots deepen: symmetric-exclusion rerun of the exp 6 setting on WikiText and Gutenberg held-out text, both learners, 8k and 16k, with random-cut and placebo controls (rows 1 and 3). 1 slot cover: the same design on all word types, common band shown separately (row 6).\",\n  \"untried_candidates\": [\n    \"Symmetric-exclusion tokenizer training (exclude predictor and scored types alike) on WikiText and Gutenberg\",\n    \"Third held-out public corpus with the same design, for the domain sign question\",\n    \"Unigram vs BPE at matched compression rather than matched vocabulary size\",\n    \"Tokenizer-training size beyond 50 MB\",\n    \"Same-corpus tokenizer sensitivity arm (not run in exp 3)\",\n    \"Predictor beyond ridge and histogram gradient boosting\",\n    \"Novelty check against tokenization-efficiency work (Zouhar et al. 2023); literature check only\"\n  ],\n  \"coverage\": \"partial\",\n  \"coverage_statement\": \"The next iteration answers the sign-stability part of the BPE-versus-unigram question under symmetric exclusion on two held-out corpora, and begins the all-word-types part.\",\n  \"candidates_considered\": 6,\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": [\n    {\"from_id\": \"art_MfUZdRsuS3tw\", \"to_id\": \"art_J3CbJciWjz78\", \"relation_type\": \"background\", \"relation_rationale\": \"Literature review frames the BPE-versus-unigram question; no prior test of frequency prediction\"},\n    {\"from_id\": \"art_MKGQb1BjF9-W\", \"to_id\": \"art_J3CbJciWjz78\", \"relation_type\": \"similarities\", \"relation_rationale\": \"Both find BPE slightly ahead of unigram on rare words at 8k and 16k\"},\n    {\"from_id\": \"art_Z0mnFASLt1PZ\", \"to_id\": \"art_J3CbJciWjz78\", \"relation_type\": \"extends\", \"relation_rationale\": \"Extends the 4k to 32k design with cross-fitting and a second learner\"},\n    {\"from_id\": \"art_W6i_c3XsbtmX\", \"to_id\": \"art_J3CbJciWjz78\", \"relation_type\": \"differences\", \"relation_rationale\": \"Exp 3 showed unigram ahead; exp 4 mostly shows BPE ahead\"},\n    {\"from_id\": \"art_MfUZdRsuS3tw\", \"to_id\": \"art_F4ORJqwVs9Ey\", \"relation_type\": \"background\", \"relation_rationale\": \"Literature review gives the premise and the prior claim being tested\"},\n    {\"from_id\": \"art_MKGQb1BjF9-W\", \"to_id\": \"art_F4ORJqwVs9Ey\", \"relation_type\": \"extends\", \"relation_rationale\": \"Extends the cross-fitted exp 1 design to Gutenberg held-out text\"},\n    {\"from_id\": \"art_W6i_c3XsbtmX\", \"to_id\": \"art_F4ORJqwVs9Ey\", \"relation_type\": \"differences\", \"relation_rationale\": \"Exp 3 unigram-positive on WikiText; exp 5 BPE-positive on Gutenberg\"},\n    {\"from_id\": \"art_MfUZdRsuS3tw\", \"to_id\": \"art_zeFVpPlIN4Ry\", \"relation_type\": \"background\", \"relation_rationale\": \"Literature review gives the premise for the boundary-identity question\"},\n    {\"from_id\": \"art_MKGQb1BjF9-W\", \"to_id\": \"art_zeFVpPlIN4Ry\", \"relation_type\": \"differences\", \"relation_rationale\": \"Exp 1 BPE slightly ahead; exp 6 unigram ahead by 0.002 to 0.006\"},\n    {\"from_id\": \"art_W6i_c3XsbtmX\", \"to_id\": \"art_zeFVpPlIN4Ry\", \"relation_type\": \"extends\", \"relation_rationale\": \"Extends the exp 3 design to two learners and two tokenizer-training sizes\"},\n    {\"from_id\": \"art_Z0mnFASLt1PZ\", \"to_id\": \"art_zeFVpPlIN4Ry\", \"relation_type\": \"similarities\", \"relation_rationale\": \"Both show unigram ahead and random cuts matching the boundary gain\"}\n  ]\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [5] ASSISTANT · 2026-12-23 01:25:24 UTC

```
The revised hypothesis is written to `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/upd_hypo/upd_hypo/.terminal_claude_agent_struct_out.json`. I did not run the schema validator on it; I checked the field length limits by hand.

**Decision: `deepen`, on the exp 6 lead.** It is the only result where unigram beats BPE in all eight cells with intervals above zero. The effect is small (+0.002 to +0.006) and misses the 0.02 bar. I kept the claim and the bar, and tightened the test so the lead can be confirmed or killed. Confidence decreased.

**Strands (this round's three artifacts):**
- **art_J3CbJciWjz78 (exp 4): null.** 13 of 16 cells negative, one passing cell, and the 10 MB / 32k unigram cell realised only 22,443 pieces.
- **art_F4ORJqwVs9Ey (exp 5): null.** On Gutenberg held-out text, BPE leads by 0.021 at both sizes, which reverses the WikiText direction. Boundary gain over random cuts is about zero.
- **art_zeFVpPlIN4Ry (exp 6): lead.** Sign-stable across eight cells, but it misses the bar, random cuts match the real boundaries, and one placebo cell reaches +0.0237.

The round summary is therefore `lead`.

**Other options weighed (six candidates):**
- `extend` to a third corpus: deferred, since the asymmetry confound must be fixed first.
- `cover` all word types: kept as the secondary option, one slot.
- `widen` over explanations for the sign change: rejected, because no held-out confirmation fits in one iteration.
- `pivot` to matched compression: untested, but it re-runs the same contrast under a different match.
- `declare`: not chosen, since the lead has not yet been tested under the controls that could confirm or kill it.

**Direction plan:** two slots deepen (symmetric-exclusion rerun on WikiText and Gutenberg, both learners, 8k and 16k), one slot cover (all word types under the same design).

**Choices to check:**
- **"Final iteration" conflict.** The prompt says this is the final iteration, yet the revision feeds a next one. I chose `deepen` rather than `declare` for that reason. If no further iteration will run, `declare` is the permitted move and the write-up should carry the mixed result.
- **Symmetric exclusion** means tokenizer text excludes every type in both the predictor and scored populations. This is my fix for the asymmetry the reviewer flagged, and it changes the design beyond the original claim.
- **Dropped alternates:** Zipf alignment (exp 2) and tokens-per-word (exp 3) both came back null, so I removed them from the candidate list.
- **Artifact relations** for exp 4, 5 and 6 point only to earlier-iteration artifacts. Relations among same-iteration artifacts are omitted by the rule, so exp 6 does not link to exp 4 even though they share a design.
```
