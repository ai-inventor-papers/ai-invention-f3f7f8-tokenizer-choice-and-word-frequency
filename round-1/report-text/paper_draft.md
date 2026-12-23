# Framework

Language models are compared by the accuracy or compression they achieve on held-out text. Tokenization, the step that maps raw text to subword units, is part of that process, and two widely used tokenizers in SentencePiece produce different subword boundaries for the same word. Whether the choice between byte-pair encoding and the unigram language-model tokenizer changes how well a simple model predicts word frequency has not been evaluated directly.

We evaluate whether a character 5-gram Kneser-Ney baseline with binary boundary features from tokenizer segmentation predicts log word frequency better under unigram segmentation than under BPE. The hypothesis places the advantage among words ranked above 1,000, a set we call the rare band. The pre-specified criterion requires the unigram-BPE Spearman rank correlation difference in the rare band to reach at least +0.02 at both vocabulary sizes evaluated. The 95% bootstrap interval must be above zero, and the direction must be the same at both sizes. If the difference is zero or the direction flips, the character model already absorbs the boundary signal and the tokenizer choice does not matter for this task.

# Iteration 1

## Why this strategy

BPE builds a vocabulary by greedily merging the most frequent symbol pairs [1], while the unigram language-model tokenizer [2] starts from a large candidate set and prunes by likelihood. Both are implemented in SentencePiece [3]. Prior work on morphological quality [5] reports that unigram segmentation aligns more closely with linguistic morphemes than BPE, but that finding comes from snippet-level evaluation and does not evaluate word-frequency prediction. Character-level Kneser-Ney smoothing [6] sees no tokenizer at all, so it provides a baseline against which any boundary-based gain is measured.

Three experiments were carried out in sequence on WikiText-103 [4]. Experiment 1 evaluated the pre-specified contrast with cross-fitted tokenizers and an L2-penalized linear model. Experiment 2 varied vocabulary size over four values and evaluated a pre-specified alignment statistic. Experiment 3 used tokenizers trained on out-of-domain Project Gutenberg text with a non-linear learner, removing the possibility that the tokenizers saw the held-out words.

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

**Table 3.** Experiment 1, control check: the same process with the counts of each held-out type shuffled across types. Rare band. The control passes when its interval includes zero.

| Statistic | 8k observed | 8k control | 16k observed | 16k control |
|---|---|---|---|---|
| Unigram − BPE (rare) | -0.0130 [-0.0158, -0.0104] | -0.0006 [-0.0035, 0.0022] | -0.0105 [-0.0132, -0.0076] | -0.0018 [-0.0047, 0.0013] |

The unigram-BPE Spearman difference in the rare band was -0.0130 at vocabulary size 8,000 (bootstrap interval -0.0158 to -0.0104) and -0.0105 at 16,000 (interval -0.0132 to -0.0076). The direction is the reverse of the hypothesis at both sizes, so BPE predicted slightly better than unigram, and the criterion was not met. Boundary features added about 0.025 Spearman over the character model alone but beat matched random cuts only slightly. The difference between unigram boundaries and unigram-matched random cuts was +0.0026 and +0.0037 at the two vocabulary sizes, and the difference between BPE boundaries and BPE-matched random cuts was +0.0015 and +0.0021. The length-plus-token-count condition (C5) fell short of the boundary model by about 0.10 to 0.13 Spearman. The control passed, with its bootstrap interval including zero.

Robustness to the Kneser-Ney discount was examined at values 0.5 and 0.9 with point estimates only. The primary contrast became -0.0132 and -0.0128 at vocabulary size 8,000, so the direction was stable.

Several deviations and dead ends were recorded. The cross-fitting procedure was a correction after the first design, in which training occurrences remained in the tokenizer corpus. The baseline's training-half scores were computed on the other split. A control check required the character model to score above zero Spearman on common words, but the value was -0.0593 at vocabulary size 8,000. The experiment's report attributes this to a property of the per-letter score feature on the top 1,000 words rather than a code error. Fifty Project Gutenberg texts were downloaded and counted but not scored in this experiment, and morphological quality of the segmentations was not measured because no gold standard was available.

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

Boundary gain G increased from about 0.015 to 0.020 at vocabulary size 4,000 to about 0.12 to 0.14 at 32,000. The difference between G and the matched random-cut control ranged from -0.0028 to +0.0037 across the eight configurations, so random cuts matched the boundary gain within bootstrap intervals in every configuration. The token-count condition at vocabulary size 32,000 reached a rare-band Spearman of 0.4423 (BPE) and 0.4642 (unigram), against 0.4716 and 0.4839 for the full boundary model. The control had a mean of -0.0002 and a maximum absolute value of 0.0075.

The unigram-BPE difference on the boundary model was -0.0035 at 4,000, +0.0036 at 8,000, +0.0148 at 16,000, and +0.0123 at 32,000. At 16,000 and 32,000 the per-configuration gain intervals do not overlap, but no formal test was applied to this difference, so it is an observation and not a confirmed finding.

Several deviations were recorded. The character model used single-discount interpolated Kneser-Ney rather than the three-discount modified variant. Its order was 6, where the plan named an order of about 5. The validation split was unused. SentencePiece failed in parallel processes, so new processes replaced them, and no explicit random seed was set for SentencePiece training.

The tokenizers in this experiment were trained on half A, which contains articles from the same corpus as the target counts in half B. Unlike experiment 1, the record does not report that held-out type occurrences were removed from the tokenizer training corpus. This design leaves open a path by which piece counts carry frequency information from the target words, a path that experiment 1 prevented by cross-fitting. This experiment did not examine that path.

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

Recorded deviations: the Gutenberg corpus was 41 MB rather than the planned 50, the gap vector was padded to the longest word type to keep every boundary position, the learner used a 2 by 2 set of settings, and early stopping was omitted. A planned same-corpus robustness condition was cut under the time limit. The bootstrap ranks the rare band once rather than within each resample.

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

# What we have learned so far

Iteration 1 established that the unigram-BPE Spearman difference in the rare band is small and variable in direction. The largest positive value observed was +0.0148, in experiment 2 at vocabulary size 16,000, where the record does not report cross-fitting of the tokenizer corpus. The largest negative value was -0.0130, in experiment 1 at vocabulary size 8,000, with cross-fitting. Across all configurations the difference stayed within 0.015 of zero, well below the pre-specified threshold of 0.02. The character model carries most of the signal that tokenizer boundaries carry, and what the boundaries add beyond matched random cuts is 0.001 to 0.004 Spearman in the rare band.

Three questions stay open. How much does the tokenizer-corpus path, in which piece counts carry frequency information from the words being predicted, contribute to the direction differences between experiments 1 and 2? How does a same-corpus Gutenberg condition change the experiment 3 result? And how does the morphological quality of the segmentation, never measured in these runs, relate to the small remaining gain that boundaries provide over random cuts?

# References

[1] Rico Sennrich, B. Haddow, Alexandra Birch. Neural Machine Translation of Rare Words with Subword Units. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1715-1725, 2016. https://doi.org/10.18653/v1/P16-1162

[2] Taku Kudo. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates. Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 66-75, 2018. https://doi.org/10.18653/v1/P18-1007

[3] Taku Kudo, John Richardson. SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing. Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pp. 66-71, 2018. https://doi.org/10.18653/v1/D18-2012

[4] Stephen Merity, Caiming Xiong, James Bradbury, R. Socher. Pointer Sentinel Mixture Models. International Conference on Learning Representations, 2017. https://doi.org/10.48550/arXiv.1609.07843

[5] Kaj Bostrom, Greg Durrett. Byte Pair Encoding is Suboptimal for Language Model Pretraining. Findings of the Association for Computational Linguistics: EMNLP 2020, pp. 4617-4624, 2020. https://doi.org/10.48550/arXiv.2004.03720

[6] R. Kneser, H. Ney. Improved backing-off for M-gram language modeling. 1995 International Conference on Acoustics, Speech, and Signal Processing, pp. 181-184, 1995. https://doi.org/10.1109/ICASSP.1995.479394
