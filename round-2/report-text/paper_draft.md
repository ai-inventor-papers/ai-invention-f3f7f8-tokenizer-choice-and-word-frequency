# Framework

Language models are compared by the accuracy or compression they achieve on held-out text. Tokenization, the step that maps raw text to subword units, is part of that process, and two widely used tokenizers in SentencePiece produce different subword boundaries for the same word. Whether the choice between byte-pair encoding and the unigram language-model tokenizer changes how well a simple model predicts word frequency has not been evaluated directly.

We evaluate whether a character 5-gram Kneser-Ney baseline with binary boundary features from tokenizer segmentation predicts log word frequency better under unigram segmentation than under BPE. The hypothesis places the advantage among words ranked above 1,000, a set we call the rare band. The pre-specified criterion requires the unigram-BPE Spearman rank correlation difference in the rare band to reach at least +0.02 at both vocabulary sizes evaluated. The 95% bootstrap interval must be above zero, and the direction must be the same at both sizes. If the difference is zero or the direction flips, the character model already absorbs the boundary signal and the tokenizer choice does not matter for this task. We call the L2-penalized linear model ridge regression, which we call ridge: a linear model on log count whose coefficients are shrunk toward zero by a squared-weight penalty. We call a feature a pure-noise feature when it is a random number with no relation to the words, and a public-domain text one whose copyright is no longer in force. A power-function fit is a straight-line fit of log frequency on log rank.

# Iteration 1

## Why this strategy

BPE builds a vocabulary by greedily merging the most frequent symbol pairs [1], while the unigram language-model tokenizer [2] starts from a large candidate set and prunes by likelihood. Both are implemented in SentencePiece [3]. Prior work on morphological quality [5] reports that unigram segmentation aligns more closely with linguistic morphemes than BPE, but that finding comes from snippet-level evaluation and does not evaluate word-frequency prediction. Character-level Kneser-Ney smoothing [6] sees no tokenizer at all, so it provides a baseline against which any boundary-based gain is measured.

Three experiments were carried out in sequence on WikiText-103 [4]. Experiment 1 evaluated the pre-specified contrast with cross-fitted tokenizers and an L2-penalized linear model. Experiment 2 varied vocabulary size over four values and evaluated a pre-specified alignment statistic. Experiment 3 used tokenizers trained on out-of-domain text from Project Gutenberg, a public-domain text collection that we call Gutenberg, with a non-linear learner, removing the possibility that the tokenizers saw the held-out words.

## Experiment 1: cross-fitted tokenizers, L2-penalized linear model

The experiment used 218,770 lowercase word types from the WikiText-103 raw train split, each with count at least 3. [ARTIFACT:art_MKGQb1BjF9-W] Types were split into a common band (ranks 1 to 1,000, 500 train and 500 test) and a rare band (217,770 types, 108,885 train and 108,885 test). Two SentencePiece tokenizers, BPE and unigram, were trained on 50 MB of text, about 10.7 million tokens each, at vocabulary sizes 8,000 and 16,000, both achieved exactly. Cross-fitting removed the change in segmentation from an earlier single-corpus design. The tokenizer that segments test words was trained with test-type occurrences removed, and the one for training words with training-type occurrences removed.

The predictor was an L2-penalized linear model on log count with features from four groups: a character 5-gram Kneser-Ney score per letter, word length, piece count, and binary boundary features. Controls included the character model alone (C0), random cuts matched to each tokenizer's piece counts (mean of 5 seeds), and word length plus token count without the character model (C5). Two further controls were pure-noise features (N0) and a control that shuffles counts across types.

**Table 1.** Experiment 1, Spearman rank correlation with log count on held-out types, by feature condition. Rare band: 108,885 test types (rank above 1000). Common band: 500 test types. Intervals: 95% paired bootstrap interval, 2,000 resamples, rare band.

| Condition | Rare, 8k | Rare 95% CI, 8k | Rare, 16k | Rare 95% CI, 16k | Common, 8k | Common, 16k |
|---|---|---|---|---|---|---|
| Character model only (C0) | 0.3081 | [0.3030, 0.3137] | 0.3081 | [0.3030, 0.3137] | -0.0593 | -0.0593 |
| Character model + BPE boundaries (C1) | 0.3334 | [0.3284, 0.3388] | 0.3331 | [0.3280, 0.3384] | 0.0260 | 0.0132 |
| Character model + unigram boundaries (C2) | 0.3204 | [0.3151, 0.3259] | 0.3226 | [0.3174, 0.3280] | -0.0401 | -0.0338 |
| Character model + random cuts, unigram-matched (C3) | 0.3178 | [0.3126, 0.3231] | 0.3190 | [0.3138, 0.3245] | -0.0454 | -0.0294 |
| Character model + random cuts, BPE-matched (C4) | 0.3320 | [0.3269, 0.3374] | 0.3310 | [0.3259, 0.3363] | 0.0010 | -0.0108 |
| Length + unigram token count, no character model (C5) | 0.1921 | [0.1862, 0.1978] | 0.2229 | [0.2171, 0.2286] | -0.0096 | -0.0285 |
| Length + BPE token count, no character model (C5B) | 0.2493 | [0.2437, 0.2550] | 0.2581 | [0.2527, 0.2635] | 0.0413 | 0.0420 |
| Character model + pure-noise features (N0, control) | -0.0027 | [-0.0084, 0.0033] | -0.0027 | [-0.0084, 0.0033] | -0.0669 | -0.0669 |

**Table 2.** Experiment 1, paired contrasts (difference in Spearman correlation, first condition versus second). Rare band unless marked. Intervals: 95% paired bootstrap interval. The criterion required the primary contrast to be at least +0.02 with the interval above zero at both sizes.

| Contrast | Rare, 8k | Rare 95% CI, 8k | Rare, 16k | Rare 95% CI, 16k |
|---|---|---|---|---|
| Unigram-BPE difference (C2 − C1), primary | -0.0130 | [-0.0157, -0.0104] | -0.0105 | [-0.0132, -0.0076] |
| Unigram − random, unigram-matched (C2 − C3) | 0.0026 | [0.0013, 0.0038] | 0.0037 | [0.0022, 0.0051] |
| BPE − random, BPE-matched (C1 − C4) | 0.0015 | [0.0006, 0.0023] | 0.0021 | [0.0012, 0.0031] |
| BPE − character model only (C1 − C0) | 0.0253 | [0.0223, 0.0284] | 0.0250 | [0.0219, 0.0280] |
| Unigram − length and token count (C2 − C5) | 0.1283 | [0.1237, 0.1331] | 0.0997 | [0.0955, 0.1041] |

**Table 3.** Experiment 1, control check: a permutation of the held-out labels (observed counts assigned to other held-out types), computed by `recheck_headline.py` and written to `results/recheck_headline.json`. The `method.py` script has no shuffle control, and the headline values in that file match the report's Table 2 rare-band values (-0.0130 and -0.0105). *(Correction, iteration 2.)*

| Statistic | 8k observed | 8k control | 16k observed | 16k control |
|---|---|---|---|---|
| Unigram − BPE (rare) | -0.0130 [-0.0158, -0.0104] | -0.0006 [-0.0035, 0.0022] | -0.0105 [-0.0132, -0.0076] | -0.0018 [-0.0047, 0.0013] |

The unigram-BPE Spearman difference in the rare band was -0.0130 at vocabulary size 8,000 (bootstrap interval -0.0158 to -0.0104) and -0.0105 at 16,000 (interval -0.0132 to -0.0076). The direction is the reverse of the hypothesis at both sizes, so BPE predicted slightly better than unigram, and the criterion was not met. Boundary features added about 0.025 Spearman over the character model alone but beat matched random cuts only slightly. The difference between unigram boundaries and unigram-matched random cuts was +0.0026 and +0.0037 at the two vocabulary sizes, and the difference between BPE boundaries and BPE-matched random cuts was +0.0015 and +0.0021. The length-plus-token-count condition (C5) fell short of the boundary model by about 0.10 to 0.13 Spearman. The control passed, with its bootstrap interval including zero.

Robustness to the Kneser-Ney discount was examined at values 0.5 and 0.9 with point estimates only. The primary contrast became -0.0132 and -0.0128 at vocabulary size 8,000, so the direction was stable.

Several deviations and dead ends were recorded. The cross-fitting procedure was a correction after the first design, in which training occurrences remained in the tokenizer corpus. The baseline's training-half scores were computed on the other split. A control check required the character model to score above zero Spearman on common words, but the value was -0.0593 at vocabulary size 8,000. The experiment's report attributes this to a property of the per-letter score feature on the top 1,000 words rather than a code error. The file `band_a_diagnostic.txt` in the experiment 1 results gives the test-half rank correlations behind that attribution, -0.2678 for the per-letter score on the common band and +0.2334 on the rare band. *(Correction, iteration 2.)* Fifty Project Gutenberg texts were downloaded and counted but not scored in this experiment, and morphological quality of the segmentations was not measured because no gold standard was available.

[FIGURE:fig2]

## Experiment 2: vocabulary range and alignment statistic

WikiText-103 train articles were split 50/50 into half A and half B. [ARTIFACT:art_Z0mnFASLt1PZ] Half A provided 10,000,260 words for tokenizer training and 5,000,000 words for the alignment fit. Half B contained 198,716 word types with count at least 2, split into 99,357 train types and 99,359 test types, of which 98,859 fell in the rare band and 500 in the common band. Eight configurations were evaluated, crossing BPE and unigram with vocabulary sizes 4,000, 8,000, 16,000, and 32,000.

The baseline was a character 6-gram interpolated Kneser-Ney model with a single discount of 0.9, fed to an L2-penalized linear model at alpha 10. The n-gram order was chosen on a 10% dev split, where it reached a per-character perplexity of 8.740 against 19.487 for a character unigram model. The baseline rare-band Spearman was 0.3479.

The boundary gain G is defined as the difference between the boundary model Spearman and the baseline, and the matched-random-cut control C is the same calculation with random cuts averaged over 5 seeds. The pre-specified primary statistic was the Spearman correlation across the 8 configurations between G and the alignment R-squared of a power-function fit to the token frequency rank curve. This correlation was -0.714, with an exact two-sided permutation p of 0.058 and one-sided p of 0.977 over 40,320 permutations. Within BPE alone the rank correlation was -1.0 over four configurations, and within unigram it was -0.4. R-squared varied by only 0.0065 across configurations, below the 0.01 identifiability threshold, so the statistic is not determined at this vocabulary range and is confounded with vocabulary size. The statistic varied only slightly with the rare-band threshold: rank cut 500 gave -0.714 and rank cut 2,000 gave -0.643.

**Table 4.** Experiment 2, eight tokenizer configurations. Rare band (rank above 1000), 98,859 test types; character 6-gram baseline Spearman 0.3479. G is the boundary gain over that baseline, C the gain from random cuts matched to the same piece count (mean of 5 seeds). Intervals: 95% bootstrap interval (1,000 resamples). R² is the power-function fit of the alignment curve over the top 1,000 ranks.

| Tokenizer | Vocab | Alignment R² | Boundaries, rare correlation | Tokens only, rare correlation | G [95% CI] | C [95% CI] | G − C |
|---|---|---|---|---|---|---|---|
| bpe | 4,000 | 0.9975 | 0.3662 | 0.2609 | 0.0182 [0.0156, 0.0206] | 0.0195 [0.0173, 0.0217] | -0.0013 |
| bpe | 8,000 | 0.9971 | 0.3784 | 0.2907 | 0.0304 [0.0277, 0.0331] | 0.0311 [0.0285, 0.0337] | -0.0007 |
| bpe | 16,000 | 0.9932 | 0.4078 | 0.3438 | 0.0599 [0.0568, 0.0631] | 0.0589 [0.0558, 0.0619] | 0.0010 |
| bpe | 32,000 | 0.9910 | 0.4716 | 0.4423 | 0.1237 [0.1200, 0.1274] | 0.1211 [0.1174, 0.1249] | 0.0025 |
| unigram | 4,000 | 0.9973 | 0.3626 | 0.2407 | 0.0147 [0.0125, 0.0168] | 0.0175 [0.0153, 0.0196] | -0.0028 |
| unigram | 8,000 | 0.9939 | 0.3820 | 0.2923 | 0.0341 [0.0316, 0.0366] | 0.0362 [0.0336, 0.0389] | -0.0022 |
| unigram | 16,000 | 0.9937 | 0.4227 | 0.3652 | 0.0748 [0.0715, 0.0779] | 0.0744 [0.0710, 0.0777] | 0.0003 |
| unigram | 32,000 | 0.9945 | 0.4839 | 0.4642 | 0.1360 [0.1323, 0.1394] | 0.1322 [0.1285, 0.1357] | 0.0037 |

**Table 5.** Experiment 2, Unigram-BPE difference at matched vocabulary size, rare band. Differences of the boundary-model correlation and of the gain G; the baseline is shared, so the two differences are equal. The experiment reports no interval for this difference.

| Vocab | Boundary correlation, Unigram − BPE | Gain G, Unigram − BPE | Tokens-only correlation, Unigram − BPE |
|---|---|---|---|
| 4,000 | -0.0035 | -0.0035 | -0.0203 |
| 8,000 | 0.0036 | 0.0036 | 0.0016 |
| 16,000 | 0.0148 | 0.0148 | 0.0214 |
| 32,000 | 0.0123 | 0.0123 | 0.0219 |

[FIGURE:fig1]

Boundary gain G increased from about 0.015 to 0.020 at vocabulary size 4,000 to about 0.12 to 0.14 at 32,000. The difference between G and the matched random-cut control ranged from -0.0028 to +0.0037 across the eight configurations, so random cuts matched the boundary gain within bootstrap intervals in every configuration. The token-count condition at vocabulary size 32,000 reached a rare-band Spearman of 0.4423 (BPE) and 0.4642 (unigram), against 0.4716 and 0.4839 for the full boundary model. The shuffled-label baseline in `audit/rederive_output.json` had a mean of -0.00019 and a maximum absolute value of 0.00755 for the rare-band Spearman. The random-cut control is the separate column of Table 4. *(Correction, iteration 2.)*

The unigram-BPE difference on the boundary model was -0.0035 at 4,000, +0.0036 at 8,000, +0.0148 at 16,000, and +0.0123 at 32,000. At 16,000 and 32,000 the per-configuration gain intervals do not overlap, but no formal test was applied to this difference, so it is an observation and not a confirmed finding.

Several deviations were recorded. The character model used single-discount interpolated Kneser-Ney rather than the three-discount modified variant. Its order was 6, where the plan named an order of about 5. The Kneser-Ney order and discount were chosen on a 10% dev split of the training types (perplexity 8.740). A validation split listed in the plan was not used, and the record does not say what it was planned for. *(Correction, iteration 2.)* SentencePiece failed in parallel processes, so new processes replaced them, and no explicit random seed was set for SentencePiece training.

The tokenizers in this experiment were trained on half A, which contains articles from the same corpus as the target counts in half B. Unlike experiment 1, the record does not report that held-out type occurrences were removed from the tokenizer training corpus. The record gives no reason for leaving this design without the cross-fitting that experiment 1 introduced, and this iteration did not correct it. Experiment 2 is the only WikiText design of iteration 1 without cross-fitting, and its positive values at 16,000 and 32,000 cannot be separated from that path. *(Correction, iteration 2.)* This design leaves open a path by which piece counts carry frequency information from the target words, a path that experiment 1 prevented by cross-fitting. This experiment did not examine that path.

## Experiment 3: out-of-domain tokenizers, gradient boosting

The experiment used 218,744 lowercase word types from WikiText-103 raw, restricted to letter sequences of length at least 2 seen at least 3 times. [ARTIFACT:art_W6i_c3XsbtmX] Of these, 217,744 fell in the rare band and 1,000 in the common band. Tokenizers were trained on about 41 MB of text from 54 Project Gutenberg public-domain texts, separate from Wikipedia, at vocabulary sizes 8,000 and 16,000, both achieved exactly. The character model was a 5-gram Kneser-Ney with discount 0.75, cross-fitted in five splits. The learner was a HistGradientBoostingRegressor with 31 leaves, with learning rate and iteration count selected from a 2 by 2 set of settings on an inner split. Types were randomly halved five times, and 2,000 bootstrap resamples were drawn over rare-band types in each split.

**Table 6.** Experiment 3, vocabulary 8,000, as written in the experiment's results document. Mean ± SD over five random splits of the types; rare band 217,744 types (rank above 1000); tokenizers trained on Project Gutenberg text; learner HistGradientBoostingRegressor.

Spearman rank correlation with ln(count), mean ± SD over 5 random type splits (held-out half B). Rare band = global frequency rank above 1000; common band = rank 1000 or less (about 500 held-out types per split). Partial Spearman = boundary-model prediction correlated with ln(count) after removing rank(token count).

| Tokenizer | Condition | Rare band rho | All types rho | Common band rho | Partial rho given token count (rare) | MAE on ln count |
|---|---|---|---|---|---|---|
| bpe | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0943 ± 0.0085 | 1.3217 ± 0.0010 |
| bpe | token count only (tpw) | 0.2677 ± 0.0012 | 0.2768 ± 0.0013 | 0.2058 ± 0.0439 | -0.0040 ± 0.0040 | 1.2088 ± 0.0015 |
| bpe | token count + length | 0.2883 ± 0.0014 | 0.2969 ± 0.0015 | 0.0943 ± 0.0418 | 0.1120 ± 0.0010 | 1.1927 ± 0.0016 |
| bpe | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2594 ± 0.0034 | 1.1965 ± 0.0027 |
| bpe | character + token count | 0.3729 ± 0.0016 | 0.3809 ± 0.0016 | 0.1020 ± 0.0447 | 0.2700 ± 0.0028 | 1.1387 ± 0.0023 |
| bpe | character + token count + boundary gaps | 0.3741 ± 0.0018 | 0.3820 ± 0.0018 | 0.1008 ± 0.0450 | 0.2716 ± 0.0030 | 1.1373 ± 0.0022 |
| bpe | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3731 ± 0.0018 | 0.3810 ± 0.0018 | 0.1018 ± 0.0451 | 0.2702 ± 0.0030 | 1.1387 ± 0.0021 |
| unigram | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0876 ± 0.0081 | 1.3217 ± 0.0010 |
| unigram | token count only (tpw) | 0.2522 ± 0.0015 | 0.2613 ± 0.0016 | 0.1868 ± 0.0367 | -0.0007 ± 0.0038 | 1.1959 ± 0.0010 |
| unigram | token count + length | 0.2703 ± 0.0018 | 0.2788 ± 0.0018 | 0.2767 ± 0.0332 | 0.1060 ± 0.0012 | 1.1855 ± 0.0010 |
| unigram | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2726 ± 0.0032 | 1.1965 ± 0.0027 |
| unigram | character + token count | 0.3760 ± 0.0019 | 0.3839 ± 0.0019 | 0.1886 ± 0.0420 | 0.2894 ± 0.0028 | 1.1266 ± 0.0016 |
| unigram | character + token count + boundary gaps | 0.3787 ± 0.0019 | 0.3867 ± 0.0019 | 0.1847 ± 0.0431 | 0.2932 ± 0.0028 | 1.1213 ± 0.0015 |
| unigram | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3761 ± 0.0019 | 0.3840 ± 0.0020 | 0.1862 ± 0.0414 | 0.2895 ± 0.0028 | 1.1266 ± 0.0016 |

Paired differences on the rare band (point estimate per split, then mean ± SD over splits, and the bootstrap 95% interval of the first split):

| Statistic | Tokenizer | Split points | Mean ± SD | Bootstrap 95% CI (split 0) | Equivalence view: CI inside ±0.01 (splits) |
|---|---|---|---|---|---|
| D_unigram_bpe | unigram minus bpe | +0.0044, +0.0052, +0.0038, +0.0040, +0.0058 | +0.0046 ± 0.0008 | [+0.0025, +0.0063] | 5/5 |
| D_random | bpe | +0.0011, +0.0010, +0.0014, +0.0012, +0.0010 | +0.0011 ± 0.0002 | [+0.0006, +0.0016] | 5/5 |
| D_random | unigram | +0.0029, +0.0027, +0.0027, +0.0026, +0.0030 | +0.0028 ± 0.0002 | [+0.0022, +0.0035] | 5/5 |
| D_main | bpe | +0.0012, +0.0013, +0.0010, +0.0014, +0.0008 | +0.0011 ± 0.0002 | [+0.0005, +0.0018] | 5/5 |
| D_main | unigram | +0.0029, +0.0026, +0.0028, +0.0026, +0.0029 | +0.0028 ± 0.0001 | [+0.0022, +0.0037] | 5/5 |
| D_count | bpe | +0.1090, +0.1089, +0.1057, +0.1045, +0.1039 | +0.1064 ± 0.0024 | [+0.1044, +0.1135] | 0/5 |
| D_count | unigram | +0.1285, +0.1300, +0.1256, +0.1241, +0.1246 | +0.1266 ± 0.0026 | [+0.1235, +0.1337] | 0/5 |

**Table 7.** Experiment 3, vocabulary 16,000, as written in the experiment's results document. Same conventions as Table 6.

Spearman rank correlation with ln(count), mean ± SD over 5 random type splits (held-out half B). Rare band = global frequency rank above 1000; common band = rank 1000 or less (about 500 held-out types per split). Partial Spearman = boundary-model prediction correlated with ln(count) after removing rank(token count).

| Tokenizer | Condition | Rare band rho | All types rho | Common band rho | Partial rho given token count (rare) | MAE on ln count |
|---|---|---|---|---|---|---|
| bpe | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0840 ± 0.0071 | 1.3217 ± 0.0010 |
| bpe | token count only (tpw) | 0.2947 ± 0.0012 | 0.3039 ± 0.0012 | 0.1360 ± 0.0436 | -0.0032 ± 0.0014 | 1.1706 ± 0.0011 |
| bpe | token count + length | 0.3083 ± 0.0013 | 0.3169 ± 0.0013 | 0.0896 ± 0.0736 | 0.0961 ± 0.0010 | 1.1594 ± 0.0011 |
| bpe | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2400 ± 0.0030 | 1.1965 ± 0.0027 |
| bpe | character + token count | 0.3838 ± 0.0017 | 0.3917 ± 0.0017 | 0.0620 ± 0.0385 | 0.2582 ± 0.0024 | 1.1131 ± 0.0018 |
| bpe | character + token count + boundary gaps | 0.3845 ± 0.0020 | 0.3925 ± 0.0020 | 0.0657 ± 0.0401 | 0.2593 ± 0.0031 | 1.1123 ± 0.0019 |
| bpe | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3838 ± 0.0019 | 0.3917 ± 0.0019 | 0.0616 ± 0.0425 | 0.2582 ± 0.0029 | 1.1131 ± 0.0017 |
| unigram | length only | 0.0594 ± 0.0009 | 0.0649 ± 0.0009 | 0.3283 ± 0.0214 | -0.0816 ± 0.0065 | 1.3217 ± 0.0010 |
| unigram | token count only (tpw) | 0.2901 ± 0.0010 | 0.2991 ± 0.0010 | 0.1080 ± 0.0414 | -0.0022 ± 0.0020 | 1.1622 ± 0.0009 |
| unigram | token count + length | 0.2995 ± 0.0012 | 0.3080 ± 0.0013 | 0.2844 ± 0.0304 | 0.0861 ± 0.0025 | 1.1543 ± 0.0008 |
| unigram | character 5-gram features | 0.3491 ± 0.0024 | 0.3557 ± 0.0023 | 0.1250 ± 0.0347 | 0.2505 ± 0.0032 | 1.1965 ± 0.0027 |
| unigram | character + token count | 0.3908 ± 0.0019 | 0.3987 ± 0.0019 | 0.1378 ± 0.0454 | 0.2762 ± 0.0027 | 1.1021 ± 0.0018 |
| unigram | character + token count + boundary gaps | 0.3940 ± 0.0018 | 0.4018 ± 0.0018 | 0.1379 ± 0.0417 | 0.2810 ± 0.0028 | 1.0975 ± 0.0019 |
| unigram | character + token count + random gaps (draw 1, mean of 5 in D_random) | 0.3910 ± 0.0017 | 0.3989 ± 0.0017 | 0.1394 ± 0.0449 | 0.2765 ± 0.0025 | 1.1021 ± 0.0017 |

Paired differences on the rare band (point estimate per split, then mean ± SD over splits, and the bootstrap 95% interval of the first split):

| Statistic | Tokenizer | Split points | Mean ± SD | Bootstrap 95% CI (split 0) | Equivalence view: CI inside ±0.01 (splits) |
|---|---|---|---|---|---|
| D_unigram_bpe | unigram minus bpe | +0.0093, +0.0091, +0.0096, +0.0092, +0.0100 | +0.0094 ± 0.0004 | [+0.0074, +0.0110] | 0/5 |
| D_random | bpe | +0.0008, +0.0012, +0.0011, +0.0005, +0.0005 | +0.0008 ± 0.0003 | [+0.0003, +0.0013] | 5/5 |
| D_random | unigram | +0.0034, +0.0030, +0.0032, +0.0029, +0.0027 | +0.0031 ± 0.0003 | [+0.0028, +0.0040] | 5/5 |
| D_main | bpe | +0.0008, +0.0017, +0.0011, +0.0002, -0.0001 | +0.0008 ± 0.0007 | [+0.0002, +0.0015] | 5/5 |
| D_main | unigram | +0.0035, +0.0030, +0.0038, +0.0028, +0.0025 | +0.0031 ± 0.0006 | [+0.0028, +0.0042] | 5/5 |
| D_count | bpe | +0.0920, +0.0919, +0.0897, +0.0885, +0.0869 | +0.0898 ± 0.0022 | [+0.0881, +0.0960] | 0/5 |
| D_count | unigram | +0.1055, +0.1067, +0.1029, +0.1025, +0.1017 | +0.1038 ± 0.0022 | [+0.1009, +0.1104] | 0/5 |

Actual vocabulary sizes: bpe_8000 = 8000, unigram_8000 = 8000, bpe_16000 = 16000, unigram_16000 = 16000

Control checks: {"raw_spearman_len_vs_y_rare_B": -0.058, "raw_spearman_ntok_vs_y_rare_B_bpe_8000": -0.2673, "raw_spearman_ntok_vs_y_rare_B_bpe_16000": -0.2947, "raw_spearman_ntok_vs_y_rare_B_unigram_8000": -0.2521, "raw_spearman_ntok_vs_y_rare_B_unigram_16000": -0.2905, "length_only_spearman_rare": 0.0598, "char_minus_length_only_rare": 0.2916, "tpw_only_spearman_rare": 0.2673, "n_bootstrap": 2000, "min_bootstrap_width": 0.0009, "bootstrap_not_degenerate": false}

[FIGURE:fig3]

The combined rare-band unigram-BPE difference was +0.0046 at vocabulary size 8,000 and +0.0094 at 16,000, as reported in the paired-difference rows of Table 6 and Table 7. Individual split values at 8,000 ranged from +0.0044 to +0.0058, with bootstrap intervals that did not include zero in each split, and at 16,000 the split intervals again did not include zero. Both combined differences fall below the pre-specified threshold of 0.02, so the main hypothesis is not supported by the size criterion.

Boundaries exceeded matched random cuts by a small amount. For BPE the gap was +0.0011 (8,000) and +0.0008 (16,000), and for unigram it was +0.0028 (8,000) and +0.0031 (16,000). The token-count contrast, defined as the difference between the boundary model and the token-count condition, was 0.106 and 0.090 for BPE and 0.127 and 0.104 for unigram. All four values exceed the 0.01 threshold set for the token-count rule, so token count alone does not replace the character model in this experiment.

The experiment's report notes its bootstrap check for stable intervals as failed, with a minimum bootstrap interval length of 0.0009. The bootstrap intervals therefore reflect only held-out type sampling over one fixed tokenizer and corpus. The five-split spread, with SD 0.0008 for the 8,000 unigram-BPE difference, gives a more accurate sense of the uncertainty.

Recorded deviations: the Gutenberg corpus was 41 MB rather than the planned 50, the gap vector was padded to the longest word type to keep every boundary position, the learner used a 2 by 2 set of settings, early stopping was omitted, and the Kneser-Ney check tests exact conditional normalisation (the probabilities of the next symbol sum to one for each history) instead of the total mass of strings up to length four, which is not one by construction. *(Correction, iteration 2.)* A planned same-corpus robustness condition was cut under the time limit. The bootstrap ranks the rare band once rather than within each resample.

## Across the three experiments

**Table 8.** Unigram-BPE Spearman difference in the rare band in each experiment, with the factors that differed between them. The pre-specified threshold was +0.02 with the interval above zero at both sizes. Experiment 2 reports no interval on this contrast; its values are differences of the boundary-model correlation in Table 4.

| Experiment | Learner | Tokenizer training text | Vocabulary sizes | Unigram − BPE, rare band |
|---|---|---|---|---|
| 1, cross-fitted | L2-penalized linear model | WikiText-103 training text, 50 MB, held-out type occurrences removed | 8,000; 16,000 | -0.0130; -0.0105 |
| 2, alignment range | L2-penalized linear model | WikiText-103 half A, about 10 million words; held-out removal not in the record | 4,000; 8,000; 16,000; 32,000 | -0.0035; +0.0036; +0.0148; +0.0123 |
| 3, out-of-domain | HistGradientBoostingRegressor | Project Gutenberg, about 41 MB | 8,000; 16,000 | +0.0046; +0.0094 |

The direction of the unigram-BPE difference in the rare band is not stable across experiments. Experiment 1 (L2-penalized linear model, cross-fitted WikiText tokenizers) found BPE better by 0.013 at vocabulary size 8,000 and by 0.011 at 16,000. Experiment 2 (L2-penalized linear model, WikiText half-A tokenizers, four sizes) found BPE better by 0.004 at 4,000, then unigram better by 0.004 at 8,000, by 0.015 at 16,000, and by 0.012 at 32,000. Experiment 3 (gradient boosting, Gutenberg tokenizers) found unigram better by 0.005 at 8,000 and by 0.009 at 16,000. The pre-specified threshold of 0.02 was not reached in any configuration.

The three experiments differ in tokenizer corpus, learner, and vocabulary size, and they were not designed to separate these factors. No single experiment separates the tokenizer effect from the training-corpus effect. Across all experiments that measured it, boundary positions beyond piece count contributed about 0.001 to 0.004 rare-band Spearman.

## Hypothesis status after iteration 1

The hypothesis is not confirmed. In experiment 1 the direction was the reverse of the prediction, with BPE outperforming unigram, and the confidence intervals fell entirely on the wrong side of zero. In experiments 2 and 3 the unigram advantage was positive at some vocabulary sizes but never reached the threshold of 0.02. The direction differed between experiments 1 and 3 at vocabulary sizes 8,000 and 16,000, so the same-direction criterion also failed.

Three alternative hypotheses were considered. The Zipf alignment alternative, that the boundary gain tracks a power-function alignment statistic, was not determined because R-squared varied by only 0.0065 across configurations, below the 0.01 threshold. The alternative that the character model's remaining errors contain tokenizer-specific patterns was not carried out. The token-count alternative, that piece count alone captures the boundary signal, holds in experiment 2 at vocabulary size 32,000, where the token-count condition reached 0.44 to 0.46 against 0.47 to 0.48 for the full boundary model. It fails in experiment 3, where the contrast between boundary model and token-count condition was 0.09 to 0.13.

Open questions remain after this iteration. No experiment removed the cross-half frequency path in every design: experiment 1 prevented it by cross-fitting, while experiment 2 did not, and experiment 3 avoided it by using out-of-domain text. No same-corpus robustness condition exists for experiment 3, and morphological quality of the segmentations was never measured.

# Iteration 2

## Why this iteration ran what it ran

Six items from the iteration-1 review shaped the experiments in this iteration. The experiment 2 mini run, which trained tokenizers on 1,000,000 words, was executed in iteration 1 but never reported, and its unigram-minus-BPE sign at vocabulary sizes 4,000, 16,000 and 32,000 differs from the full run. Experiment 2 also trained tokenizers on text that still contained held-out type occurrences. Because the tokenizer text was not cross-fitted, the positive readings at vocabulary sizes 16,000 and 32,000 and the token-count reading at 32,000 cannot be separated from leak. Table 3's shuffled-count control came from a permuted-label script, not from the main method, and the report did not say so. The full run of experiment 2 recorded a partial correlation of +0.40, a singular combined interval and a consistency claim, all omitted from the report. The literature review [ARTIFACT:art_MfUZdRsuS3tw] listed three sources that were not cited and was not itself cited. The positive observations had not been compared with the nearest published work.

We kept the claim threshold at +0.02, so confirming the hypothesis now requires the unigram-minus-BPE difference to reach at least +0.02 with a 95% bootstrap confidence interval above zero. This must hold at every vocabulary size and every tokenizer-training size, with the same sign throughout. The design also requires cross-fitted tokenizer text, a random-cut control matched on piece count, and two learners. No single output produced in this iteration met all of these conditions. Experiment 4 covers four vocabulary sizes, two tokenizer-training sizes and two learners, but removes only held-out rare types from the tokenizer text, leaving a partial leak for common-band types. Experiment 6 is fully cross-fitted with two tokenizer-training sizes and two learners, but covers only vocabulary sizes 8,000 and 16,000. Experiment 5 is fully cross-fitted on Project Gutenberg text with two vocabulary sizes and ridge regression only.

## Experiment 4: cross-fitted rare-band test at four vocabulary sizes and two learners

We took all WikiText-103 [4] word types that are lowercase, at least two characters long and appear three or more times in the training set, giving 218,224 types. These were split into a common band (rank 1 to 1,000) and a rare band of 217,224 types (rank above 1,000). We divided the held-out types into two halves balanced by band, with 108,612 rare types in each half. For each half, the tokenizer-training text is the WikiText-103 raw training corpus with every occurrence of the rare types of that half removed. Dropping these types was verified to give zero rare held-out types in each 50 MB text file. We trained byte-pair encoding (BPE) [1] and unigram language model [2] tokenizers using SentencePiece [3] at vocabulary sizes 4,000, 8,000, 16,000 and 32,000. Each tokenizer was trained on 10 MB and on 50 MB of the filtered text.

The character-level predictor is a 5-gram model with Kneser-Ney smoothing [6] at discount 0.75. We compared four feature conditions, all predicting log word count. The base uses word length and piece count, and the second adds the character Kneser-Ney score. The third adds tokenizer boundary features, and the fourth replaces them with random cuts matched on piece count and averaged over five seeds. Each condition was fitted with ridge regression (alpha grid 0.1, 1, 10, 100) and with HistGradientBoosting (four hyperparameter settings). We drew 2,000 bootstrap resamples per cell. The decision rule was written before scoring. It requires all 16 cells to show a mean-of-halves unigram-minus-BPE Spearman rank correlation difference of at least +0.02, with the bootstrap lower bound above zero and the same sign. [ARTIFACT:art_J3CbJciWjz78]

The table below settles whether the rare-band unigram-minus-BPE difference meets the threshold at every vocabulary size, tokenizer-training size and learner.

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

Of the 16 cells, 13 are negative and 3 are positive. All three positive cells use ridge regression, at 10 MB vocabulary 16,000 (+0.0052), 10 MB vocabulary 32,000 (+0.0127) and 50 MB vocabulary 32,000 (+0.0297). All eight HistGradientBoosting cells are negative, from -0.0030 to -0.0305. The sign depends on the learner. At each of the three settings where ridge is positive, HistGradientBoosting is negative. The 50 MB ridge cell at vocabulary 32,000 is the only one that meets the threshold, at +0.0297 with a 95% interval of [+0.0260, +0.0332], but the rule requires all 16 cells to pass, so it fails.

The boundary gain over random cuts is mixed. For BPE under ridge it ranges from -0.0045 to +0.0063 with no consistent sign, and under HistGradientBoosting it is uniformly small and positive at +0.0005 to +0.0015. For unigram tokenizers, the ridge gain ranges from -0.0069 to +0.0011 and is negative in seven of eight cells. HistGradientBoosting gives positive unigram gains in all four cells, at +0.0018 to +0.0088.

A partial leak remains in this design. The output removed only the rare types of each half from the tokenizer-training text, because removing all held-out types (common-band and rare-band together) would have discarded about 45% of the corpus. Dropping only the rare types took 16.7% and 16.9% of scanned tokens. Common-band held-out types stayed in the tokenizer-training text, so the common-band values are affected. Common-band Spearman correlation for unigram tokenizers is negative in all eight ridge cells and positive in all eight HistGradientBoosting cells. For BPE it is negative in 14 of 16 cells and positive only in the two 50 MB, 4,000-vocabulary cells. These numbers are not evidence because the common-band check fails and the values are exposed to leak.

The result is NULL. One of 16 cells passes the pre-specified rule.

## Experiment 5: Gutenberg replication, leak-free

We drew 50 public-domain texts from Project Gutenberg, selected by a fixed random seed from a pool of 62,013 English texts. The rare band has 26,970 types (rank above 1,000 in the Gutenberg vocabulary). The predictor was trained on 193,287 WikiText-103 types. Tokenizers were trained on 50 MB of WikiText text with the rare-band types removed, and the number of rare-type occurrences in the tokenizer text was verified to be zero. Vocabulary sizes are 8,000 and 16,000, both realised exactly. The learner is ridge regression with alpha chosen by 5-fold cross-validation on the predictor population.

We compared five feature conditions. The first is the character Kneser-Ney 5-gram score alone. The second uses word length and piece count. The third combines the character score with length and piece count. The fourth adds tokenizer boundary features to the combined condition. The fifth replaces boundary features with random cuts averaged over five seeds. The decision rule requires the boundary condition's unigram-minus-BPE difference to reach +0.02 with the bootstrap lower bound above zero in both vocabulary cells, the same sign, and boundary gains over random cuts positive for both tokenizers. The unigram-minus-BPE difference is negative at both vocabulary sizes. [ARTIFACT:art_F4ORJqwVs9Ey]

The tables below show the per-condition Spearman values and the pre-specified contrasts for the Gutenberg replication.

| Condition | 8k Spearman | 8k 95% CI | 16k Spearman | 16k 95% CI |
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
| Unigram minus BPE, C3 (pre-specified) | -0.0214 | [-0.0298, -0.0126] | -0.0211 | [-0.0305, -0.0118] |
| Unigram minus BPE, C4 mean (exploratory) | -0.0228 | [-0.0310, -0.0143] | -0.0241 | [-0.0336, -0.0148] |
| BPE boundary gain over C2 | +0.0041 | [-0.0003, +0.0084] | +0.0056 | [+0.0014, +0.0100] |
| BPE random-cut gain over C2 | +0.0044 | [+0.0026, +0.0063] | +0.0092 | [+0.0074, +0.0109] |
| BPE boundaries over random cuts | -0.0003 | [-0.0039, +0.0033] | -0.0036 | [-0.0074, +0.0002] |
| Unigram boundary gain over C2 | +0.0024 | [-0.0023, +0.0070] | +0.0011 | [-0.0033, +0.0056] |
| Unigram random-cut gain over C2 | +0.0012 | [-0.0012, +0.0036] | +0.0016 | [-0.0009, +0.0041] |
| Unigram boundaries over random cuts | +0.0011 | [-0.0024, +0.0049] | -0.0005 | [-0.0040, +0.0030] |

**Table 11** shows the contrasts between conditions in experiment 5, including the pre-specified unigram-minus-BPE difference and boundary gains over random cuts, and settles that the difference is negative at both vocabulary sizes.

- Shuffled-label control 8000: 200 permuted label sets, mean +0.00020, sd 0.00480, 2.5 to 97.5% -0.0090 to +0.0085, share at or above +0.02 0.000. Bootstrap on the shuffled-label control difference: -0.0003, CI [-0.0088, +0.0084].
- Shuffled-label control 16000: 200 permuted label sets, mean -0.00004, sd 0.00502, 2.5 to 97.5% -0.0107 to +0.0082, share at or above +0.02 0.000. Bootstrap on the shuffled-label control difference: +0.0103, CI [+0.0003, +0.0203].

The shuffled-label control at vocabulary 8,000 is centered near zero, as expected. The shuffled-label control at vocabulary 16,000 is not. The verification file reports a bootstrap on the shuffled-label control difference of +0.0103 with a 95% confidence interval of [+0.0003, +0.0203], which excludes zero. The output summary does not mention this result. If the shuffled-label control itself produces a different from zero tokenizer difference, the scoring population is not neutral and the contrast is harder to interpret. This is unresolved.

Both pre-specified cells are negative (-0.0214 at vocabulary 8,000 and -0.0211 at 16,000), with intervals entirely below zero. The boundary gain over random cuts is at or below zero for both tokenizers at both vocabulary sizes, and all four boundary-over-random-cut intervals cross zero.

The result is NOT confirmed. The difference is negative in both cells. The boundary gain over random cuts is about zero.

## Experiment 6: all word types, two folds, cross-fitted

This experiment evaluates the full WikiText-103 vocabulary with cross-fitting. We used 218,224 word types (lowercase runs of two or more letters with count 3 or more), split into 1,000 common-band and 217,224 rare-band types. Two folds of 109,112 test types each were created, with 500 common-band types in each fold. For each fold, the tokenizer-training text is the corpus with that fold's test-type occurrences removed. The checks in `checks.json` confirm zero test-type occurrences in every tokenizer text file. The corpus removed fraction was 45.2% for fold 0 and 54.4% for fold 1. Tokenizer-training sizes are 10 MB and 50 MB, and vocabulary sizes are 8,000 and 16,000, both realised exactly. This experiment covers only two of the four planned vocabulary sizes, as 4,000 and 32,000 are not included.

The learners are ridge regression (alpha chosen per cell) and HistGradientBoosting with one fixed setting (learning rate 0.1, 200 iterations, 31 leaves, no inner grid). The fixed HistGradientBoosting setting is a deviation from the plan, which called for a grid search. The character-level predictor is a 5-gram model with Kneser-Ney smoothing at discount 0.75. Random cuts were averaged over five seeds. The shuffled-label control retrains the predictor on permuted training targets, averaged over three permutation seeds. We drew 2,000 bootstrap resamples per cell. Ten conditions were compared. The base is word length plus the character Kneser-Ney score. Adding the unigram or BPE piece count gives two intermediate conditions. The full models add either boundary features or random cuts for each tokenizer type. Two conditions drop the character score and use only length and piece count, one per tokenizer. The unigram-minus-BPE difference in the rare band is positive in all eight cells. [ARTIFACT:art_zeFVpPlIN4Ry]

The tables below show each condition's rare-band Spearman value and the contrasts between tokenizer types.

| Cell (size MB, vocab, learner) | A0 | A1u | A1b | A2 | A3 | A4 | A5 | A6u | A6b | P (shuffled-label control) |
|---|---|---|---|---|---|---|---|---|---|---|
| 10MB_v8000_ridge | 0.3106 | 0.2811 | 0.2992 | 0.2843 | 0.2988 | 0.2848 | 0.3029 | 0.2103 | 0.2453 | -0.0546 |
| 10MB_v8000_hgb | 0.3473 | 0.3359 | 0.3489 | 0.3400 | 0.3498 | 0.3365 | 0.3493 | 0.2192 | 0.2513 | -0.0022 |
| 10MB_v16000_ridge | 0.3106 | 0.2862 | 0.2764 | 0.2916 | 0.2797 | 0.2898 | 0.2808 | 0.2255 | 0.2433 | -0.0593 |
| 10MB_v16000_hgb | 0.3473 | 0.3170 | 0.3439 | 0.3208 | 0.3439 | 0.3179 | 0.3443 | 0.2320 | 0.2516 | -0.0044 |
| 50MB_v8000_ridge | 0.3106 | 0.2723 | 0.3020 | 0.2764 | 0.3010 | 0.2771 | 0.3058 | 0.1942 | 0.2465 | -0.0441 |
| 50MB_v8000_hgb | 0.3473 | 0.3417 | 0.3484 | 0.3459 | 0.3493 | 0.3422 | 0.3486 | 0.2022 | 0.2523 | -0.0059 |
| 50MB_v16000_ridge | 0.3106 | 0.2670 | 0.2716 | 0.2749 | 0.2764 | 0.2718 | 0.2760 | 0.2173 | 0.2428 | -0.0105 |
| 50MB_v16000_hgb | 0.3473 | 0.3189 | 0.3400 | 0.3248 | 0.3405 | 0.3196 | 0.3406 | 0.2248 | 0.2507 | 0.0237 |

**Table 12** shows the per-condition rare-band Spearman rank correlation in experiment 6 for eight cells (two tokenizer-training sizes, two vocabulary sizes, two learners), including the shuffled-label control, and settles how each feature set contributes to prediction.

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

**Table 13** shows the unigram-minus-BPE contrasts in experiment 6 by band, with boundary gains and boundary-over-random-cut differences, and settles that the rare-band difference is positive in every cell but below the +0.02 threshold.

[FIGURE:fig5]

The rare-band unigram-minus-BPE difference is positive in all eight cells, with values from +0.0022 to +0.0055, and every 95% confidence interval excludes zero. The +0.02 threshold is not met in any cell. The common-band difference is negative in every cell, from -0.0050 to -0.0378. For ridge, all four common-band intervals exclude zero (from -0.031 to -0.038). For HistGradientBoosting, three of four common-band intervals cross zero.

The boundary gain over random cuts for BPE under ridge is at or below zero in three of four cells (-0.0040 at 10 MB vocabulary 8,000, -0.0011 at 10 MB vocabulary 16,000, -0.0048 at 50 MB vocabulary 8,000, with +0.0003 at 50 MB vocabulary 16,000). Under HistGradientBoosting, BPE boundary gains are near zero and mixed in sign. For unigram tokenizers under HistGradientBoosting, boundary gains are positive in all four cells (+0.0029 to +0.0052). Under ridge, the unigram boundary gain over random cuts is mixed (-0.0005 and -0.0007 at the two 8,000-vocabulary cells, +0.0018 and +0.0032 at the two 16,000-vocabulary cells).

A problem with no explanation appears in every cell. Adding piece count to the length-and-character-score condition lowers the rare-band Spearman rather than raising it. At 10 MB vocabulary 8,000, the length-and-character-score condition reaches 0.311 under ridge, but adding the unigram piece count drops it to 0.281. Under HistGradientBoosting the same pair is 0.347 and 0.336. The output does not explain this, and it is open.

A level gap persists against the earlier iterations. The ridge BPE boundary model at 10 MB vocabulary 8,000 gives a rare-band Spearman of 0.299, below experiment 1's ridge value of 0.333 and experiment 2's value of 0.378 at the same vocabulary size. Experiment 4 gives 0.286 and 0.291 for its two halves at the same cell, so the gap is not specific to experiment 6. It is unresolved.

Shuffled-label control values range from -0.059 (ridge) to +0.024 (HistGradientBoosting at 50 MB vocabulary 16,000), near zero for HistGradientBoosting and negative for ridge.

## Earlier runs the record did not report

### Experiment 2 mini run (1,000,000 tokenizer words)

Experiment 2's main run used the full training corpus to train tokenizers. A mini run trained tokenizers on only 1,000,000 words (13,691 lines) and was executed in iteration 1 but never reported. It matters because the sign of the boundary gain at three of four vocabulary sizes differs from the full run. The mini run used 13,849 test types (500 common-band, 13,349 rare-band) and 13,849 training types, with a 6-gram Kneser-Ney model at discount 0.9 (chosen by a 10% dev split), ridge regression at alpha 10, five random-cut seeds, 200 bootstrap resamples and 40,320 permutations. [ARTIFACT:art_Z0mnFASLt1PZ]

The tables below show the sign change between the mini and full runs and the per-cell detail for the mini run.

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

The full run's primary Spearman is -0.714 (two-sided p 0.058) with a partial correlation of +0.401. Its combined 95% interval is (-0.714, -0.714), singular with zero width, so it gives no evidence about consistency. The `notes.md` claim that the rank order was stable across 1,000 bootstrap resamples is not supported because the combined interval collapsed and the bootstrap counts were not saved. The full run's primary shows the rank correlation of the eight-cell grid but cannot show that the grid is stable or that the correlation differs from zero. The two-sided p-value is 0.058, not below 0.05.

The experiment 2 full run remains not cross-fitted. The record gives no reason for not cross-fitting it.

### Experiment 1 reruns and test runs, and experiment 3 sample run

Experiment 1 included three test runs that wrote three-example files and were not used. The full_run_v2 and full_run_v3 are full reruns that reproduce the same headline values (Spearman -0.0130 at vocabulary 8,000 and -0.0105 at vocabulary 16,000) and the same sensitivity values (discount 0.5 gives -0.0132, discount 0.9 gives -0.0128). The full_run_v3 is the final run that wrote the outputs in the output files. [ARTIFACT:art_MKGQb1BjF9-W]

Experiment 3 included a sample run of one split and 1,000 examples that ran in 86 seconds as a pipeline check. Its numbers are not used. The final output is the run whose log ends with the write of `method_out.json`, with full, mini and sample results. [ARTIFACT:art_W6i_c3XsbtmX]

## Review response

- The mini run is reported above with its full detail and sign change at three of four vocabulary sizes.
- The leak in experiment 2 and the token-count reading at 32,000 cannot be separated. The experiment 2 full run remains not cross-fitted, and its positive values at vocabulary sizes 16,000 and 32,000 are not used to confirm or rule out the hypothesis.
- Table 3's control source has been verified. The script `recheck_headline.py` and the file `results/recheck_headline.json` confirm that the control used permuted test labels. The headline values in `recheck_headline.json` equal the report's Table 2 values for the rare band to four places (-0.0130 and -0.0105).
- The partial correlation, singular interval and consistency claim are reported above, with the full-run singular interval (-0.714, -0.714) and the consistency claim, which is not supported.
- The literature review is now cited. Its three sources that were not cited (1, 4 and 6) are not relied on in this iteration and are not cited here because this iteration uses none of them.
- The comparison with published work is addressed in "Findings" below, with He, Zeng and Jiang 2025 [7] and Zouhar et al. 2023 [8] as the nearest published neighbours.
- In experiment 2, a 10% dev split chose the Kneser-Ney order, a planned validation split was not used, and the record does not say what it was planned for.
- No reason is recorded for not cross-fitting experiment 2.
- Pilots and reruns are reported above.
- The normalisation-check change in experiment 3 is recorded in the corrections, where the check tests exact conditional normalisation instead of total string mass up to length 4.
- The file `band_a_diagnostic.txt` is cited in the corrections and reports a common-band test correlation of -0.268 between the character score per character and log count.
- The shuffled-label control sentence in experiment 2 is corrected because the earlier report named the shuffled-label control as the random-cut control.

## Findings

The pre-specified threshold of +0.02 is not reached in any design. Experiment 4 passes it in one of 16 cells. Experiments 5 and 6 do not reach it in any cell.

The sign of the unigram-minus-BPE difference is not stable across designs. It is positive in experiment 6 (leak-free, WikiText), mixed in experiment 4 (partial leak, WikiText), and negative in experiment 5 (leak-free, Gutenberg). The two leak-free designs differ in sign, so leak alone does not explain the variation.

The nearest published work addresses different questions. He, Zeng and Jiang 2025 [7] argue that vocabulary size should be chosen by Zipfian alignment of token frequencies, scored on downstream task performance, but do not predict word frequency with a character model. Zouhar et al. 2023 [8] define a tokenizer-efficiency measure related to downstream performance but do not evaluate word-frequency prediction.

Each positive observation has a specific status after this iteration. Experiment 6 gives a leak-free rare-band difference of +0.002 to +0.006 in all eight cells. This run adds the matched random-cut control and the rare-band split, but the BPE boundary gain over random cuts is at or below zero in most ridge cells. The effect is not confirmed. Experiment 4 gives +0.0297 in one ridge cell and +0.0052 and +0.0127 in two others, all with partial leak. The sign flips with the learner, so the effect is not confirmed. Experiment 2 gives +0.0148 and +0.0123 at vocabulary sizes 16,000 and 32,000. These are not cross-fitted and are leak-exposed, and the mini run reverses the sign at both sizes, so they are not confirmed. Experiment 3 from iteration 1 gives +0.0046 and +0.0094 with out-of-domain tokenizers and is not confirmed.

Three lines of investigation are dead ends. The common-band comparison fails its check and is leak-exposed in experiment 4. The Zipf-alignment statistic from experiment 2 is not identifiable in the full run because the combined interval is singular. In the mini run the statistic is -0.643, but the alignment R-squared spans only 0.006, too narrow to identify any relationship. The token-count alternative cannot be separated from leak at the 32,000 reading in experiment 2, and experiment 3 rejects it.

The hypothesis status after iteration 2 is not confirmed, with confidence lowered. There is no effect at the pre-specified size. A small positive difference exists in one leak-free WikiText design (experiment 6), but sign instability across designs prevents confirming the hypothesis.

## What the next iteration takes from this

Five open questions carry forward.

Why do the leak-free designs differ in sign (experiment 6 positive on WikiText, experiment 5 negative on Gutenberg)? Corpus, predictor population and learner grid are confounded in this comparison. A same-corpus check with both learners on both corpora would settle it.

Why does adding piece count lower rare-band Spearman relative to length plus the character Kneser-Ney score in experiment 6? A feature-ablation study that isolates the piece-count contribution from its overlap with the character score would settle it.

Why is the ridge boundary model's rare-band Spearman at 10 MB vocabulary 8,000 about 0.30 in experiments 4 and 6 but 0.33 to 0.38 in experiments 1 and 2? A comparison of designs with and without cross-fitting on the same word types would settle it.

Does the sign flip between the mini and full runs of experiment 2 come from the tokenizer-training size? This cannot be settled without a cross-fitted version of experiment 2.

Does the shuffled-label control at vocabulary 16,000 in experiment 5 (bootstrap confidence interval excluding zero) reflect a systematic change in the scoring population? A larger permutation count or a second independent Gutenberg sample would settle it.

# What we have learned so far

Six experiments evaluated how the choice between byte-pair encoding [1] and the unigram language model [2] in SentencePiece [3] affects a character 5-gram Kneser-Ney [6] model's prediction of English word frequency. The model uses binary boundary features from the tokenizer's segmentation. The measure is the Spearman rank correlation difference on words ranked above 1,000, with a pre-specified threshold of +0.02.

Experiment 1 [ARTIFACT:art_MKGQb1BjF9-W] cross-fitted two SentencePiece tokenizers on WikiText-103 [4] at vocabulary sizes 8,000 and 16,000 with ridge regression, finding -0.0130 and -0.0105 on the rare band. Experiment 2 [ARTIFACT:art_Z0mnFASLt1PZ] ran ridge regression across four vocabulary sizes on partially leaked WikiText-103 tokenizers, and the unigram-minus-BPE sign changed with vocabulary size and reversed in the not reported mini run. Experiment 3 [ARTIFACT:art_W6i_c3XsbtmX] trained tokenizers on out-of-domain Project Gutenberg text and used gradient boosting, giving +0.0046 at 8,000 and +0.0094 at 16,000. Experiment 4 [ARTIFACT:art_J3CbJciWjz78] crossed four vocabulary sizes, two training sizes, and two learners on partially leaked WikiText-103, finding thirteen of sixteen cells negative, three positive, and one passing the 0.02 threshold. Experiment 5 [ARTIFACT:art_F4ORJqwVs9Ey] replicated on 50 Gutenberg texts with fully cross-fitted WikiText tokenizers and ridge regression, finding -0.0214 at 8,000 and -0.0211 at 16,000. Experiment 6 [ARTIFACT:art_zeFVpPlIN4Ry] ran a fully cross-fitted WikiText design with two training sizes, two vocabulary sizes, and two learners, finding the rare-band difference positive in all eight cells (+0.0022 to +0.0055).

No design reaches the pre-specified 0.02 threshold with a consistent sign across all its cells. The sign differs between designs. Experiment 6 (leak-free, WikiText) is positive in all eight cells, experiment 4 (partial leak, WikiText) is mixed, and experiments 1 and 5 (both leak-free) are negative. The one consistently positive design, experiment 6, has differences of 0.002 to 0.006 Spearman, well below the threshold. Boundary identity adds little beyond random cuts matched on piece count. In experiments 5 and 6, the BPE boundary gain over random cuts lies between -0.0048 and +0.0007 in every cell, and in experiment 6 it is at or below zero in three of four ridge cells. The character 5-gram Kneser-Ney score and the piece count carry most of the predictive signal. At vocabulary size 32,000 in experiment 2, piece count alone reached 0.44 to 0.46 on the rare band against 0.47 to 0.48 for the full boundary model.

The common-band comparison is a dead end. The character model's Spearman on the top 1,000 words was -0.0593 in experiment 1, so the common-band check fails. In experiment 4 the common-band held-out types stayed in the tokenizer text. The common-band Spearman correlation values in that design are therefore exposed to the leak path and are not used as evidence.

The Zipf-alignment statistic from experiment 2 is a dead end. The R-squared of the power-function fit to the token frequency rank curve [7] varied by only 0.0065 across eight configurations, below the 0.01 threshold for identifiability. The statistic is therefore confounded with vocabulary size. The full run's combined 95% interval collapsed to a single point (-0.7143, -0.7143). The notes' claim that the rank order was stable across bootstrap resamples is not supported because the counts are not in the record.

The token-count alternative is a dead end. Experiment 3 rejected it, with the boundary model exceeding the token-count condition by 0.09 to 0.13 Spearman. In experiment 2 the token-count reading at vocabulary size 32,000 cannot be separated from the leak path.

Three problems remain open. Adding piece count to the length-and-character-score base lowers rare-band Spearman in every cell of experiment 6 (0.281 against 0.311 at 10 MB, vocabulary 8,000, ridge). The ridge boundary model's rare-band Spearman at 10 MB, vocabulary 8,000 is about 0.29 to 0.30 in experiments 4 and 6. Experiment 1 reached 0.33 and experiment 2 reached 0.38 at the same vocabulary size, and the gap is unresolved. The experiment 5 shuffled-label control at vocabulary size 16,000 has a bootstrap interval of [+0.0003, +0.0203] on the unigram-minus-BPE difference, which excludes zero, and the output summary does not mention it.

Three questions remain open. First, why do the leak-free designs differ in sign, with experiment 6 positive on WikiText and experiment 5 negative on Gutenberg? Corpus, predictor population, and learner grid are confounded across these two experiments, and a same-corpus check that varies only the predictor population would separate them. Second, why does adding piece count to the character-score base lower rare-band Spearman in experiment 6? A design that ablates piece count with the same cross-fitting and learner grid as experiment 6 would settle this. Third, does the sign of the mini-versus-full flip in experiment 2 come from the difference in tokenizer-training size or from the leak path? A cross-fitted version of experiment 2 at both training sizes would answer this, but the question cannot be separated in the current record.

# References

[1] Rico Sennrich, B. Haddow, Alexandra Birch. Neural Machine Translation of Rare Words with Subword Units. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1715-1725, 2016. https://doi.org/10.18653/v1/P16-1162

[2] Taku Kudo. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates. Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 66-75, 2018. https://doi.org/10.18653/v1/P18-1007

[3] Taku Kudo, John Richardson. SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing. Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pp. 66-71, 2018. https://doi.org/10.18653/v1/D18-2012

[4] Stephen Merity, Caiming Xiong, James Bradbury, R. Socher. Pointer Sentinel Mixture Models. International Conference on Learning Representations, 2017. https://doi.org/10.48550/arXiv.1609.07843 The bibliographic record fetched for this entry gives 2016; the venue year, 2017, is used in the text.

[5] Kaj Bostrom, Greg Durrett. Byte Pair Encoding is Suboptimal for Language Model Pretraining. Findings of the Association for Computational Linguistics: EMNLP 2020, pp. 4617-4624, 2020. https://doi.org/10.48550/arXiv.2004.03720

[6] R. Kneser, H. Ney. Improved backing-off for M-gram language modeling. 1995 International Conference on Acoustics, Speech, and Signal Processing, pp. 181-184, 1995. https://doi.org/10.1109/ICASSP.1995.479394

[7] Yanjin He, Qingkai Zeng and Meng Jiang. Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law. Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 27997-28009, 2025. https://doi.org/10.18653/v1/2025.emnlp-main.1421

[8] Vilém Zouhar, Clara Meister, Juan Luis Gastaldi, Li Du, Mrinmaya Sachan and Ryan Cotterell. Tokenization and the Noiseless Channel. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 5184-5207, 2023. https://doi.org/10.18653/v1/2023.acl-long.284
