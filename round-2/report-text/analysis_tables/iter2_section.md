# Iteration 2

## Why this iteration ran what it ran

Six items from the iteration-1 review shaped the experiments in this iteration. The experiment 2 mini run, which trained tokenizers on 1,000,000 words, was executed in iteration 1 but never reported, and its unigram-minus-BPE sign at vocabulary sizes 4,000, 16,000 and 32,000 differs from the full run. Experiment 2 also trained tokenizers on text that still contained held-out type occurrences. Because the tokenizer text was not cross-fitted, the positive readings at vocabulary sizes 16,000 and 32,000 and the token-count reading at 32,000 cannot be separated from leakage. Table 3's shuffled-count control came from a permuted-label script, not from the main method, and the report did not say so. The full run of experiment 2 recorded a partial correlation of +0.40, a degenerate propagated interval and a stability claim, all omitted from the report. The literature-review artifact [ARTIFACT:art_MfUZdRsuS3tw] listed three uncited sources and was not itself cited. The positive observations had not been compared with the nearest published work.

We kept the claim margin at +0.02, so confirmation now requires the unigram-minus-BPE difference to reach at least +0.02 with a 95% bootstrap confidence interval above zero. This must hold at every vocabulary size and every tokenizer-training size, with the same sign throughout. The design also requires cross-fitted tokenizer text, a random-cut control matched on piece count, and two learners. No single artifact produced in this iteration met all of these conditions. Experiment 4 covers four vocabulary sizes, two tokenizer-training sizes and two learners, but removes only held-out rare types from the tokenizer text, leaving a partial leak for common-band types. Experiment 6 is fully cross-fitted with two tokenizer-training sizes and two learners, but covers only vocabulary sizes 8,000 and 16,000. Experiment 5 is fully cross-fitted on Project Gutenberg text with two vocabulary sizes and ridge regression only.

## Experiment 4: cross-fitted rare-band test at four vocabulary sizes and two learners

We took all WikiText-103 [4] word types that are lowercase, at least two characters long and appear three or more times in the training set, giving 218,224 types. These were split into a common band (rank 1 to 1,000) and a rare band of 217,224 types (rank above 1,000). We divided the held-out types into two halves stratified by band, with 108,612 rare types in each half. For each half, the tokenizer-training text is the WikiText-103 raw training corpus with every occurrence of that half's rare types removed. Removal was verified to give zero rare held-out types in each 50 MB text file. We trained byte-pair encoding (BPE) [1] and unigram language model [2] tokenizers using SentencePiece [3] at vocabulary sizes 4,000, 8,000, 16,000 and 32,000. Each tokenizer was trained on 10 MB and on 50 MB of the filtered text.

The character-level predictor is a 5-gram model with Kneser-Ney smoothing [6] at discount 0.75. We compared four feature conditions, all predicting log word count. The base uses word length and piece count, and the second adds the character Kneser-Ney score. The third adds tokenizer boundary features, and the fourth replaces them with random cuts matched on piece count and averaged over five seeds. Each condition was fitted with ridge regression (alpha grid 0.1, 1, 10, 100) and with HistGradientBoosting (four hyperparameter settings). We drew 2,000 bootstrap resamples per cell. The decision rule was written before scoring. It requires all 16 cells to show a mean-of-halves unigram-minus-BPE Spearman rank correlation difference of at least +0.02, with the bootstrap lower bound above zero and the same sign. [ARTIFACT:art_J3CbJciWjz78]

The table below settles whether the rare-band unigram-minus-BPE difference meets the margin at every vocabulary size, tokenizer-training size and learner.

| Size | Vocab | Learner | Unigram minus BPE, rare (mean of 2 halves) | 95% CI | Sign | Passes rule | Boundary-over-length+piece+KN gain (BPE / unigram) | Boundary-over-random-cut gain (BPE / unigram) | Common band rho (BPE / unigram, 2-half mean) |
|---|---|---|---|---|---|---|---|---|---|
| 10MB | 4000 | ridge | -0.0126 | [-0.0153, -0.0099] | - | no | -0.0127 / -0.0050 | -0.0045 / -0.0054 | -0.316 / -0.099 |
| 10MB | 4000 | hgb | -0.0037 | [-0.0053, -0.0022] | - | no | +0.0012 / +0.0020 | +0.0014 / +0.0023 | -0.277 / +0.084 |
| 10MB | 8000 | ridge | -0.0119 | [-0.0150, -0.0087] | - | no | -0.0120 / -0.0067 | -0.0019 / -0.0059 | -0.323 / -0.101 |
| 10MB | 8000 | hgb | -0.0093 | [-0.0113, -0.0075] | - | no | +0.0003 / +0.0043 | +0.0007 / +0.0049 | -0.174 / +0.085 |
| 10MB | 16000 | ridge | +0.0052 | [+0.0018, +0.0085] | + | no | -0.0012 / -0.0047 | +0.0012 / -0.0030 | -0.323 / -0.096 |
| 10MB | 16000 | hgb | -0.0218 | [-0.0241, -0.0196] | - | no | +0.0002 / +0.0048 | +0.0005 / +0.0052 | -0.118 / +0.079 |
| 10MB | 32000 | ridge | +0.0127 | [+0.0095, +0.0160] | + | no | +0.0071 / -0.0034 | +0.0063 / -0.0019 | -0.316 / -0.097 |
| 10MB | 32000 | hgb | -0.0201 | [-0.0223, -0.0176] | - | no | -0.0001 / +0.0029 | +0.0005 / +0.0038 | -0.059 / +0.073 |
| 50MB | 4000 | ridge | -0.0134 | [-0.0158, -0.0110] | - | no | -0.0077 / -0.0037 | -0.0035 / -0.0033 | +0.276 / -0.126 |
| 50MB | 4000 | hgb | -0.0030 | [-0.0044, -0.0015] | - | no | +0.0012 / +0.0016 | +0.0015 / +0.0018 | +0.424 / +0.105 |
| 50MB | 8000 | ridge | -0.0185 | [-0.0214, -0.0155] | - | no | -0.0142 / -0.0040 | -0.0021 / -0.0069 | -0.323 / -0.170 |
| 50MB | 8000 | hgb | -0.0042 | [-0.0059, -0.0025] | - | no | +0.0003 / +0.0037 | +0.0005 / +0.0042 | -0.231 / +0.018 |
| 50MB | 16000 | ridge | -0.0038 | [-0.0072, -0.0004] | - | no | -0.0038 / +0.0003 | +0.0002 / -0.0028 | -0.324 / -0.160 |
| 50MB | 16000 | hgb | -0.0162 | [-0.0185, -0.0139] | - | no | -0.0001 / +0.0083 | +0.0008 / +0.0088 | -0.142 / +0.041 |
| 50MB | 32000 | ridge | +0.0297 | [+0.0260, +0.0332] | + | yes | +0.0045 / +0.0037 | +0.0020 / +0.0011 | -0.322 / -0.155 |
| 50MB | 32000 | hgb | -0.0305 | [-0.0332, -0.0275] | - | no | +0.0000 / +0.0015 | +0.0010 / +0.0023 | -0.085 / +0.038 |

**Table 9** shows the rare-band unigram-minus-BPE Spearman difference in experiment 4, with boundary gains and common-band correlations, across the 16 conditions defined by tokenizer-training size, vocabulary size and learner.

[FIGURE:fig4]

Of the 16 cells, 13 are negative and 3 are positive. All three positive cells use ridge regression, at 10 MB vocabulary 16,000 (+0.0052), 10 MB vocabulary 32,000 (+0.0127) and 50 MB vocabulary 32,000 (+0.0297). All eight HistGradientBoosting cells are negative, from -0.0030 to -0.0305. The sign depends on the learner. At each of the three settings where ridge is positive, HistGradientBoosting is negative. The 50 MB ridge cell at vocabulary 32,000 is the only one that meets the margin, at +0.0297 with a 95% interval of [+0.0260, +0.0332], but the rule requires all 16 cells to pass, so it fails.

The boundary gain over random cuts is mixed. For BPE under ridge it ranges from -0.0045 to +0.0063 with no consistent sign, and under HistGradientBoosting it is uniformly small and positive at +0.0005 to +0.0015. For unigram tokenizers, the ridge gain ranges from -0.0069 to +0.0011 and is negative in seven of eight cells. HistGradientBoosting gives positive unigram gains in all four cells, at +0.0018 to +0.0088.

A partial leak remains in this design. The artifact removed only each half's rare types from the tokenizer-training text, because removing all held-out types (common and rare together) would have discarded about 45% of the corpus. The rare-only removal took 16.7% and 16.9% of scanned tokens. Common held-out types stayed in the tokenizer-training text, so the common-band values are contaminated. Common-band rho for unigram tokenizers is negative in all eight ridge cells and positive in all eight HistGradientBoosting cells. For BPE it is negative in 14 of 16 cells and positive only in the two 50 MB, 4,000-vocabulary cells. These numbers are not evidence because the common-band sanity check fails and the values are exposed to leakage.

The verdict is NULL. One of 16 cells passes the pre-registered rule.

## Experiment 5: Gutenberg replication, leakage-free

We drew 50 public-domain books from Project Gutenberg, selected by a fixed random seed from a pool of 62,013 English texts. The rare band has 26,970 types (rank above 1,000 in the Gutenberg vocabulary). The predictor was trained on 193,287 WikiText-103 types. Tokenizers were trained on 50 MB of WikiText text with the rare-band types removed, and the number of rare-type occurrences in the tokenizer text was verified to be zero. Vocabulary sizes are 8,000 and 16,000, both realised exactly. The learner is ridge regression with alpha chosen by 5-fold cross-validation on the predictor population.

We compared five feature conditions. The first is the character Kneser-Ney 5-gram score alone. The second uses word length and piece count. The third combines the character score with length and piece count. The fourth adds tokenizer boundary features to the combined condition. The fifth replaces boundary features with random cuts averaged over five seeds. The decision rule requires the boundary condition's unigram-minus-BPE difference to reach +0.02 with the bootstrap lower bound above zero in both vocabulary cells, the same sign, and boundary gains over random cuts positive for both tokenizers. The unigram-minus-BPE difference is negative at both vocabulary sizes. [ARTIFACT:art_F4ORJqwVs9Ey]

The tables below show the per-condition Spearman values and the pre-registered contrasts for the Gutenberg replication.

| Arm | 8k Spearman | 8k 95% CI | 16k Spearman | 16k 95% CI |
|---|---|---|---|---|
| C0 character KN 5-gram only | 0.0887 | [0.0765, 0.1004] | 0.0887 | [0.0766, 0.1007] |
| C1 length + piece count, BPE | 0.1706 | [0.1587, 0.1825] | 0.1632 | [0.1516, 0.1740] |
| C1 length + piece count, unigram | 0.1369 | [0.1252, 0.1486] | 0.1294 | [0.1177, 0.1411] |
| C2 KN + length + piece count, BPE | 0.2232 | [0.2116, 0.2346] | 0.2055 | [0.1931, 0.2166] |
| C2 KN + length + piece count, unigram | 0.2035 | [0.1922, 0.2151] | 0.1889 | [0.1770, 0.2008] |
| C3 C2 + boundary gaps, BPE | 0.2273 | [0.2156, 0.2385] | 0.2111 | [0.1991, 0.2220] |
| C3 C2 + boundary gaps, unigram | 0.2059 | [0.1944, 0.2173] | 0.1900 | [0.1782, 0.2011] |
| C4 C2 + random cuts, BPE (mean of 5 seeds) | 0.2276 | n/a (mean of seeds) | 0.2147 | n/a (mean of seeds) |
| C4 C2 + random cuts, unigram (mean of 5 seeds) | 0.2048 | n/a (mean of seeds) | 0.1906 | n/a (mean of seeds) |

**Table 10** shows the per-condition Spearman rank correlation on 26,970 Gutenberg rare types at vocabulary sizes 8,000 and 16,000, with 95% bootstrap confidence intervals where applicable.

| Contrast | 8k point | 8k 95% CI | 16k point | 16k 95% CI |
|---|---|---|---|---|
| Unigram minus BPE, C3 (pre-registered) | -0.0214 | [-0.0298, -0.0126] | -0.0211 | [-0.0305, -0.0118] |
| Unigram minus BPE, C4 mean (exploratory) | -0.0228 | [-0.0310, -0.0143] | -0.0241 | [-0.0336, -0.0148] |
| BPE boundary gain over C2 | +0.0041 | [-0.0003, +0.0084] | +0.0056 | [+0.0014, +0.0100] |
| BPE random-cut gain over C2 | +0.0044 | [+0.0026, +0.0063] | +0.0092 | [+0.0074, +0.0109] |
| BPE boundaries over random cuts | -0.0003 | [-0.0039, +0.0033] | -0.0036 | [-0.0074, +0.0002] |
| Unigram boundary gain over C2 | +0.0024 | [-0.0023, +0.0070] | +0.0011 | [-0.0033, +0.0056] |
| Unigram random-cut gain over C2 | +0.0012 | [-0.0012, +0.0036] | +0.0016 | [-0.0009, +0.0041] |
| Unigram boundaries over random cuts | +0.0011 | [-0.0024, +0.0049] | -0.0005 | [-0.0040, +0.0030] |

**Table 11** shows the contrasts between conditions in experiment 5, including the pre-registered unigram-minus-BPE difference and boundary gains over random cuts, and settles that the difference is negative at both vocabulary sizes.

- Placebo 8000: 200 permuted label sets, mean +0.00020, sd 0.00480, 2.5 to 97.5 percent -0.0090 to +0.0085, share at or above +0.02 0.000. Bootstrap on the placebo difference: -0.0003, CI [-0.0088, +0.0084].
- Placebo 16000: 200 permuted label sets, mean -0.00004, sd 0.00502, 2.5 to 97.5 percent -0.0107 to +0.0082, share at or above +0.02 0.000. Bootstrap on the placebo difference: +0.0103, CI [+0.0003, +0.0203].

The placebo at vocabulary 8,000 is centered near zero, as expected. The placebo at vocabulary 16,000 is not. The verification file reports a bootstrap on the placebo difference of +0.0103 with a 95% confidence interval of [+0.0003, +0.0203], which excludes zero. The artifact summary does not mention this result. If the placebo itself produces a nonzero tokenizer difference, the scoring population is not neutral and the contrast is harder to interpret. This is unresolved.

Both pre-registered cells are negative (-0.0214 at vocabulary 8,000 and -0.0211 at 16,000), with intervals entirely below zero. The boundary gain over random cuts is at or below zero for both tokenizers at both vocabulary sizes, and all four boundary-over-random-cut intervals cross zero.

The verdict is NOT confirmed. The difference is negative in both cells. The boundary gain over random cuts is about zero.

## Experiment 6: all word types, two folds, cross-fitted

This experiment tests the full WikiText-103 vocabulary with strict cross-fitting. We used 218,224 word types (lowercase runs of two or more letters with count 3 or more), split into 1,000 common and 217,224 rare types. Two folds of 109,112 test types each were created, with 500 common types in each fold. For each fold, the tokenizer-training text is the corpus with that fold's test-type occurrences removed. The integrity checks in checks.json confirm zero test-type occurrences in every tokenizer text file. The corpus removed fraction was 45.2% for fold 0 and 54.4% for fold 1. Tokenizer-training sizes are 10 MB and 50 MB, and vocabulary sizes are 8,000 and 16,000, both realised exactly. This experiment covers only two of the four planned vocabulary sizes, as 4,000 and 32,000 are absent.

The learners are ridge regression (alpha chosen per cell) and HistGradientBoosting with one fixed setting (learning rate 0.1, 200 iterations, 31 leaves, no inner grid). The fixed HistGradientBoosting setting is a deviation from the plan, which called for a grid search. The character-level predictor is a 5-gram model with Kneser-Ney smoothing at discount 0.75. Random cuts were averaged over five seeds. The placebo refits the predictor on permuted training targets, averaged over three permutation seeds. We drew 2,000 bootstrap resamples per cell. Ten conditions were compared. The base is word length plus the character Kneser-Ney score. Adding the unigram or BPE piece count gives two intermediate conditions. The full models add either boundary features or random cuts for each tokenizer type. Two conditions drop the character score and use only length and piece count, one per tokenizer. The unigram-minus-BPE difference in the rare band is positive in all eight cells. [ARTIFACT:art_zeFVpPlIN4Ry]

The tables below show each condition's rare-band Spearman value and the contrasts between tokenizer types.

| Cell (size MB, vocab, learner) | A0 | A1u | A1b | A2 | A3 | A4 | A5 | A6u | A6b | P (placebo) |
|---|---|---|---|---|---|---|---|---|---|---|
| 10MB_v8000_ridge | 0.3106 | 0.2811 | 0.2992 | 0.2843 | 0.2988 | 0.2848 | 0.3029 | 0.2103 | 0.2453 | -0.0546 |
| 10MB_v8000_hgb | 0.3473 | 0.3359 | 0.3489 | 0.3400 | 0.3498 | 0.3365 | 0.3493 | 0.2192 | 0.2513 | -0.0022 |
| 10MB_v16000_ridge | 0.3106 | 0.2862 | 0.2764 | 0.2916 | 0.2797 | 0.2898 | 0.2808 | 0.2255 | 0.2433 | -0.0593 |
| 10MB_v16000_hgb | 0.3473 | 0.3170 | 0.3439 | 0.3208 | 0.3439 | 0.3179 | 0.3443 | 0.2320 | 0.2516 | -0.0044 |
| 50MB_v8000_ridge | 0.3106 | 0.2723 | 0.3020 | 0.2764 | 0.3010 | 0.2771 | 0.3058 | 0.1942 | 0.2465 | -0.0441 |
| 50MB_v8000_hgb | 0.3473 | 0.3417 | 0.3484 | 0.3459 | 0.3493 | 0.3422 | 0.3486 | 0.2022 | 0.2523 | -0.0059 |
| 50MB_v16000_ridge | 0.3106 | 0.2670 | 0.2716 | 0.2749 | 0.2764 | 0.2718 | 0.2760 | 0.2173 | 0.2428 | -0.0105 |
| 50MB_v16000_hgb | 0.3473 | 0.3189 | 0.3400 | 0.3248 | 0.3405 | 0.3196 | 0.3406 | 0.2248 | 0.2507 | 0.0237 |

**Table 12** shows the per-condition rare-band Spearman rank correlation in experiment 6 for eight cells (two tokenizer-training sizes, two vocabulary sizes, two learners), including the placebo, and settles how each feature set contributes to prediction.

| Cell | Unigram minus BPE, rare (primary) | 95% CI | Unigram minus BPE, overall | 95% CI | Unigram minus BPE, common | 95% CI | Boundary gain U, rare | Boundary gain B, rare | U boundaries over random cuts, rare | B boundaries over random cuts, rare |
|---|---|---|---|---|---|---|---|---|---|---|
| 10MB_v8000_ridge | +0.0036 | [+0.0023, +0.0048] | +0.0035 | [+0.0024, +0.0048] | -0.0363 | [-0.0639, -0.0113] | +0.0032 | -0.0003 | -0.0005 | -0.0040 |
| 10MB_v8000_hgb | +0.0032 | [+0.0026, +0.0039] | +0.0033 | [+0.0026, +0.0039] | -0.0050 | [-0.0192, +0.0093] | +0.0041 | +0.0009 | +0.0035 | +0.0005 |
| 10MB_v16000_ridge | +0.0022 | [+0.0007, +0.0036] | +0.0021 | [+0.0007, +0.0035] | -0.0344 | [-0.0667, -0.0049] | +0.0055 | +0.0033 | +0.0018 | -0.0011 |
| 10MB_v16000_hgb | +0.0038 | [+0.0029, +0.0046] | +0.0039 | [+0.0031, +0.0048] | -0.0108 | [-0.0236, +0.0017] | +0.0037 | -0.0000 | +0.0029 | -0.0004 |
| 50MB_v8000_ridge | +0.0052 | [+0.0039, +0.0063] | +0.0052 | [+0.0041, +0.0064] | -0.0378 | [-0.0625, -0.0138] | +0.0041 | -0.0011 | -0.0007 | -0.0048 |
| 50MB_v8000_hgb | +0.0034 | [+0.0027, +0.0041] | +0.0034 | [+0.0028, +0.0041] | -0.0104 | [-0.0256, +0.0063] | +0.0042 | +0.0008 | +0.0038 | +0.0007 |
| 50MB_v16000_ridge | +0.0032 | [+0.0018, +0.0046] | +0.0031 | [+0.0017, +0.0045] | -0.0306 | [-0.0620, -0.0022] | +0.0080 | +0.0048 | +0.0032 | +0.0003 |
| 50MB_v16000_hgb | +0.0055 | [+0.0047, +0.0062] | +0.0056 | [+0.0047, +0.0064] | -0.0143 | [-0.0269, -0.0012] | +0.0059 | +0.0004 | +0.0052 | -0.0002 |

**Table 13** shows the unigram-minus-BPE contrasts in experiment 6 by band, with boundary gains and boundary-over-random-cut differences, and settles that the rare-band difference is positive in every cell but below the +0.02 margin.

[FIGURE:fig5]

The rare-band unigram-minus-BPE difference is positive in all eight cells, with values from +0.0022 to +0.0055, and every 95% confidence interval excludes zero. The +0.02 margin is not met in any cell. The common-band difference is negative in every cell, from -0.0050 to -0.0378. For ridge, all four common-band intervals exclude zero (from -0.031 to -0.038). For HistGradientBoosting, three of four common-band intervals cross zero.

The boundary gain over random cuts for BPE under ridge is at or below zero in three of four cells (-0.0040 at 10 MB vocabulary 8,000, -0.0011 at 10 MB vocabulary 16,000, -0.0048 at 50 MB vocabulary 8,000, with +0.0003 at 50 MB vocabulary 16,000). Under HistGradientBoosting, BPE boundary gains are near zero and mixed in sign. For unigram tokenizers under HistGradientBoosting, boundary gains are positive in all four cells (+0.0029 to +0.0052). Under ridge, the unigram boundary gain over random cuts is mixed (-0.0005 and -0.0007 at the two 8,000-vocabulary cells, +0.0018 and +0.0032 at the two 16,000-vocabulary cells).

An unexplained anomaly appears in every cell. Adding piece count to the length-and-character-score condition lowers the rare-band Spearman rather than raising it. At 10 MB vocabulary 8,000, the length-and-character-score condition reaches 0.311 under ridge, but adding the unigram piece count drops it to 0.281. Under HistGradientBoosting the same pair is 0.347 and 0.336. The artifact does not explain this, and it is open.

A level gap persists against the earlier iterations. The ridge BPE boundary model at 10 MB vocabulary 8,000 gives a rare-band Spearman of 0.299, below experiment 1's ridge value of 0.333 and experiment 2's value of 0.378 at the same vocabulary size. Experiment 4 gives 0.286 and 0.291 for its two halves at the same cell, so the gap is not specific to experiment 6. It is unresolved.

Placebo values range from -0.059 (ridge) to +0.024 (HistGradientBoosting at 50 MB vocabulary 16,000), near zero for HistGradientBoosting and negative for ridge.

## Earlier runs the record did not report

### Experiment 2 mini run (1,000,000 tokenizer words)

Experiment 2's main run used the full training corpus to train tokenizers. A mini run trained tokenizers on only 1,000,000 words (13,691 lines) and was executed in iteration 1 but never reported. It matters because the sign of the boundary gain at three of four vocabulary sizes disagrees with the full run. The mini run used 13,849 test types (500 common, 13,349 rare) and 13,849 training types, with a 6-gram Kneser-Ney model at discount 0.9 (chosen by a 10% dev split), ridge regression at alpha 10, five random-cut seeds, 200 bootstrap resamples and 40,320 permutations. [ARTIFACT:art_Z0mnFASLt1PZ]

The tables below show the sign reversal between the mini and full runs and the per-cell detail for the mini run.

| Vocab | Unigram minus BPE, G, mini run | Unigram minus BPE, G, full run |
|---|---|---|
| 4000 | +0.0413 | -0.0035 |
| 8000 | +0.0058 | +0.0036 |
| 16000 | -0.0860 | +0.0148 |
| 32000 | -0.0969 | +0.0123 |

**Table 14** compares the unigram-minus-BPE boundary gain at four vocabulary sizes between the mini and full runs of experiment 2, showing that the sign agrees only at vocabulary 8,000.

| Tokenizer | Vocab | Alignment R2, mini | Boundary rare Spearman, mini | G, mini [95% CI] | C, mini | G minus C, mini |
|---|---|---|---|---|---|---|
| bpe | 4000 | 0.9972 | 0.3917 | +0.0835 [+0.0736, +0.0940] | +0.0822 | +0.0013 |
| bpe | 8000 | 0.9964 | 0.4794 | +0.1729 [+0.1611, +0.1828] | +0.1699 | +0.0030 |
| bpe | 16000 | 0.9919 | 0.5408 | +0.2286 [+0.2182, +0.2410] | +0.2313 | -0.0028 |
| bpe | 32000 | 0.9927 | 0.5180 | +0.2094 [+0.1975, +0.2197] | +0.2085 | +0.0008 |
| unigram | 4000 | 0.9978 | 0.4333 | +0.1248 [+0.1126, +0.1353] | +0.1238 | +0.0010 |
| unigram | 8000 | 0.9945 | 0.4856 | +0.1787 [+0.1665, +0.1893] | +0.1761 | +0.0026 |
| unigram | 16000 | 0.9932 | 0.4490 | +0.1426 [+0.1329, +0.1526] | +0.1395 | +0.0031 |
| unigram | 32000 | 0.9928 | 0.4182 | +0.1125 [+0.1029, +0.1231] | +0.1087 | +0.0037 |

**Table 15** shows the per-tokenizer alignment, rare-band Spearman, boundary gain and random-cut comparison in the experiment 2 mini run, and settles that the alignment R-squared values are too narrow to identify any relationship with the boundary gain.

[FIGURE:fig6]

The mini run's primary Spearman rank correlation is -0.643 (two-sided p 0.096). The partial correlation of the alignment score and the boundary gain given log vocabulary size is -0.379. Within BPE (n = 4) the rank correlation is -1.0, and within unigram (n = 4) it is +0.4. Sensitivity values are -0.524 at rank cut 500 and -0.548 at rank cut 2,000.

The mini run's unigram-minus-BPE boundary gains are +0.0413 at vocabulary 4,000, +0.0058 at 8,000, -0.0860 at 16,000 and -0.0969 at 32,000. The full run gives -0.0035, +0.0036, +0.0148 and +0.0123. The two agree in sign only at vocabulary 8,000. The mini run's alignment R-squared values span 0.9919 to 0.9978, a range of 0.006, too narrow to identify any relationship between alignment and the boundary gain.

The full run's primary Spearman is -0.714 (two-sided p 0.058) with a partial correlation of +0.401. Its propagated 95% interval is (-0.714, -0.714), degenerate with zero width, so it gives no evidence about stability. The notes.md claim that the rank order was stable across 1,000 bootstrap resamples is unsupported because the propagated interval collapsed and the bootstrap counts were not saved. The full run's primary shows the rank correlation of the eight-cell grid but cannot show that the grid is stable or that the correlation differs from zero. The two-sided p-value is 0.058, not below 0.05.

The experiment 2 full run remains uncross-fitted. The record gives no reason for not cross-fitting it.

### Experiment 1 reruns and smoke runs, and experiment 3 pilot

Experiment 1 included three smoke runs that wrote three-example files and were not used. The full_run_v2 and full_run_v3 are full reruns that reproduce the same headline values (Spearman -0.0130 at vocabulary 8,000 and -0.0105 at vocabulary 16,000) and the same sensitivity values (discount 0.5 gives -0.0132, discount 0.9 gives -0.0128). The full_run_v3 is the final run that wrote the outputs in the workspace. [ARTIFACT:art_MKGQb1BjF9-W]

Experiment 3 included a pilot of one split and 1,000 examples that ran in 86 seconds as a pipeline check. Its numbers are not used. The final output is the run whose log ends with the write of method_out.json, with full, mini and preview results. [ARTIFACT:art_W6i_c3XsbtmX]

## Review response

- The mini run is reported above with its full detail and sign reversal at three of four vocabulary sizes.
- The leakage in experiment 2 and the token-count reading at 32,000 cannot be separated. The experiment 2 full run remains uncross-fitted, and its positive values at vocabulary sizes 16,000 and 32,000 are not used to confirm or rule out the hypothesis.
- Table 3's control source has been verified. The script recheck_headline.py and the file results/recheck_headline.json confirm that the control used permuted test labels. The headline values in recheck_headline.json equal the report's Table 2 values for the rare band to four decimal places (-0.0130 and -0.0105).
- The partial correlation, degenerate interval and stability claim are reported above, with the full-run degenerate interval (-0.714, -0.714) and the unsupported stability claim.
- The literature-review artifact is now cited. Its three uncited sources (1, 4 and 6) are not relied on in this iteration and are not cited here because this iteration uses none of them.
- The novelty comparison is addressed in "What was learned" below, with He, Zeng and Jiang 2025 [7] and Zouhar et al. 2023 [8] as the nearest published neighbours.
- In experiment 2, a 10% dev split chose the Kneser-Ney order, a planned validation split was not used, and the record does not say what it was planned for.
- No reason is recorded for not cross-fitting experiment 2.
- Pilots and reruns are reported above.
- The normalisation-check change in experiment 3 is recorded in the corrections, where the check tests exact conditional normalisation instead of total string mass up to length 4.
- The file band_a_diagnostic.txt is cited in the corrections and reports a common-band test correlation of -0.268 between the character score per character and log count.
- The placebo sentence in experiment 2 is corrected because the earlier report incorrectly named the placebo as the random-cut control.

## What was learned

The pre-registered margin of +0.02 is not reached in any design. Experiment 4 passes it in one of 16 cells. Experiments 5 and 6 do not reach it in any cell.

The sign of the unigram-minus-BPE difference is not stable across designs. It is positive in experiment 6 (leakage-free, WikiText), mixed in experiment 4 (partial leak, WikiText), and negative in experiment 5 (leakage-free, Gutenberg). The two leakage-free designs disagree in sign, so leakage alone does not explain the variation.

The nearest published work addresses different questions. He, Zeng and Jiang 2025 [7] argue that vocabulary size should be chosen by Zipfian alignment of token frequencies, scored on downstream task performance, but do not predict word frequency with a character model. Zouhar et al. 2023 [8] define a tokenizer-efficiency measure related to downstream performance but do not test word-frequency prediction.

Each positive observation has a specific status after this iteration. Experiment 6 gives a leakage-free rare-band difference of +0.002 to +0.006 in all eight cells. This run adds the matched random-cut control and the rare-band split, but the BPE boundary gain over random cuts is at or below zero in most ridge cells. The effect is not confirmed. Experiment 4 gives +0.0297 in one ridge cell and +0.0052 and +0.0127 in two others, all with partial leak. The sign flips with the learner, so the effect is not confirmed. Experiment 2 gives +0.0148 and +0.0123 at vocabulary sizes 16,000 and 32,000. These are uncross-fitted and leak-exposed, and the mini run reverses the sign at both sizes, so they are not confirmed. Experiment 3 from iteration 1 gives +0.0046 and +0.0094 with out-of-domain tokenizers and is not confirmed.

Three lines of investigation are dead ends. The common-band comparison fails its sanity check and is leak-exposed in experiment 4. The Zipf-alignment statistic from experiment 2 is not identifiable in the full run because the propagated interval is degenerate. In the mini run the statistic is -0.643, but the alignment R-squared spans only 0.006, too narrow to identify any relationship. The token-count alternative cannot be separated from leakage at the 32,000 reading in experiment 2, and experiment 3 rejects it.

The hypothesis status after iteration 2 is not confirmed, with confidence lowered. There is no effect at the pre-registered size. A small positive difference exists in one leakage-free WikiText design (experiment 6), but sign instability across designs prevents confirmation.

## What the next iteration takes from this

Five open questions carry forward.

Why do the leakage-free designs disagree in sign (experiment 6 positive on WikiText, experiment 5 negative on Gutenberg)? Corpus, predictor population and learner grid are confounded in this comparison. A same-corpus check with both learners on both corpora would settle it.

Why does adding piece count lower rare-band Spearman relative to length plus the character Kneser-Ney score in experiment 6? A feature-ablation study that isolates the piece-count contribution from collinearity with the character score would settle it.

Why is the ridge boundary model's rare-band Spearman at 10 MB vocabulary 8,000 about 0.30 in experiments 4 and 6 but 0.33 to 0.38 in experiments 1 and 2? A comparison of cross-fitted and uncross-fitted designs on the same word types would settle it.

Does the sign flip between the mini and full runs of experiment 2 come from the tokenizer-training size? This cannot be settled without a cross-fitted version of experiment 2.

Does the placebo at vocabulary 16,000 in experiment 5 (bootstrap confidence interval excluding zero) reflect a systematic shift in the scoring population? A larger permutation count or a second independent Gutenberg sample would settle it.
