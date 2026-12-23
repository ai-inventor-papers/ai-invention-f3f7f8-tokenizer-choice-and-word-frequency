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

<<T1>>

<<T2>>

<<T3>>

The unigram-BPE Spearman difference in the rare band was -0.0130 at vocabulary size 8,000 (bootstrap interval -0.0158 to -0.0104) and -0.0105 at 16,000 (interval -0.0132 to -0.0076). The direction is the reverse of the hypothesis at both sizes, so BPE predicted slightly better than unigram, and the criterion was not met. Boundary features added about 0.025 Spearman over the character model alone but beat matched random cuts only slightly. The difference between unigram boundaries and unigram-matched random cuts was +0.0026 and +0.0037 at the two vocabulary sizes, and the difference between BPE boundaries and BPE-matched random cuts was +0.0015 and +0.0021. The length-plus-token-count condition (C5) fell short of the boundary model by about 0.10 to 0.13 Spearman. The control passed, with its bootstrap interval including zero.

Robustness to the Kneser-Ney discount was examined at values 0.5 and 0.9 with point estimates only. The primary contrast became -0.0132 and -0.0128 at vocabulary size 8,000, so the direction was stable.

Several deviations and dead ends were recorded. The cross-fitting procedure was a correction after the first design, in which training occurrences remained in the tokenizer corpus. The baseline's training-half scores were computed on the other split. A control check required the character model to score above zero Spearman on common words, but the value was -0.0593 at vocabulary size 8,000. The experiment's report attributes this to a property of the per-letter score feature on the top 1,000 words rather than a code error. Fifty Project Gutenberg texts were downloaded and counted but not scored in this experiment, and morphological quality of the segmentations was not measured because no gold standard was available.

[FIGURE:fig2]

## Experiment 2: vocabulary range and alignment statistic

WikiText-103 train articles were split 50/50 into half A and half B. [ARTIFACT:art_Z0mnFASLt1PZ] Half A provided 10,000,260 words for tokenizer training and 5,000,000 words for the alignment fit. Half B contained 198,716 word types with count at least 2, split into 99,357 train types and 99,359 test types, of which 98,859 fell in the rare band and 500 in the common band. Eight configurations were evaluated, crossing BPE and unigram with vocabulary sizes 4,000, 8,000, 16,000, and 32,000.

The baseline was a character 6-gram interpolated Kneser-Ney model with a single discount of 0.9, fed to an L2-penalized linear model at alpha 10. The n-gram order was chosen on a 10% dev split, where it reached a per-character perplexity of 8.740 against 19.487 for a character unigram model. The baseline rare-band Spearman was 0.3479.

The boundary gain G is defined as the difference between the boundary model Spearman and the baseline, and the matched-random-cut control C is the same calculation with random cuts averaged over 5 seeds. The pre-specified primary statistic was the Spearman correlation across the 8 configurations between G and the alignment R-squared of a power-function fit to the token frequency rank curve. This correlation was -0.714, with an exact two-sided permutation p of 0.058 and one-sided p of 0.977 over 40,320 permutations. Within BPE alone the rank correlation was -1.0 over four configurations, and within unigram it was -0.4. R-squared varied by only 0.0065 across configurations, below the 0.01 identifiability threshold, so the statistic is not determined at this vocabulary range and is confounded with vocabulary size. The statistic varied only slightly with the rare-band threshold: rank cut 500 gave -0.714 and rank cut 2,000 gave -0.643.

<<T4>>

<<T5>>

[FIGURE:fig1]

Boundary gain G increased from about 0.015 to 0.020 at vocabulary size 4,000 to about 0.12 to 0.14 at 32,000. The difference between G and the matched random-cut control ranged from -0.0028 to +0.0037 across the eight configurations, so random cuts matched the boundary gain within bootstrap intervals in every configuration. The token-count condition at vocabulary size 32,000 reached a rare-band Spearman of 0.4423 (BPE) and 0.4642 (unigram), against 0.4716 and 0.4839 for the full boundary model. The control had a mean of -0.0002 and a maximum absolute value of 0.0075.

The unigram-BPE difference on the boundary model was -0.0035 at 4,000, +0.0036 at 8,000, +0.0148 at 16,000, and +0.0123 at 32,000. At 16,000 and 32,000 the per-configuration gain intervals do not overlap, but no formal test was applied to this difference, so it is an observation and not a confirmed finding.

Several deviations were recorded. The character model used single-discount interpolated Kneser-Ney rather than the three-discount modified variant. Its order was 6, where the plan named an order of about 5. The validation split was unused. SentencePiece failed in parallel processes, so new processes replaced them, and no explicit random seed was set for SentencePiece training.

The tokenizers in this experiment were trained on half A, which contains articles from the same corpus as the target counts in half B. Unlike experiment 1, the record does not report that held-out type occurrences were removed from the tokenizer training corpus. This design leaves open a path by which piece counts carry frequency information from the target words, a path that experiment 1 prevented by cross-fitting. This experiment did not examine that path.

## Experiment 3: out-of-domain tokenizers, gradient boosting

The experiment used 218,744 lowercase word types from WikiText-103 raw, restricted to letter sequences of length at least 2 seen at least 3 times. [ARTIFACT:art_W6i_c3XsbtmX] Of these, 217,744 fell in the rare band and 1,000 in the common band. Tokenizers were trained on about 41 MB of text from 54 Project Gutenberg public-domain texts, separate from Wikipedia, at vocabulary sizes 8,000 and 16,000, both achieved exactly. The character model was a 5-gram Kneser-Ney with discount 0.75, cross-fitted in five splits. The learner was a HistGradientBoostingRegressor with 31 leaves, with learning rate and iteration count selected from a 2 by 2 set of settings on an inner split. Types were randomly halved five times, and 2,000 bootstrap resamples were drawn over rare-band types in each split.

<<T6>>

<<T7>>

[FIGURE:fig3]

The combined rare-band unigram-BPE difference was +0.0046 at vocabulary size 8,000 and +0.0094 at 16,000, as reported in the paired-difference rows of Table 6 and Table 7. Individual split values at 8,000 ranged from +0.0044 to +0.0058, with bootstrap intervals that did not include zero in each split, and at 16,000 the split intervals again did not include zero. Both combined differences fall below the pre-specified threshold of 0.02, so the main hypothesis is not supported by the size criterion.

Boundaries exceeded matched random cuts by a small amount. For BPE the gap was +0.0011 (8,000) and +0.0008 (16,000), and for unigram it was +0.0028 (8,000) and +0.0031 (16,000). The token-count contrast, defined as the difference between the boundary model and the token-count condition, was 0.106 and 0.090 for BPE and 0.127 and 0.104 for unigram. All four values exceed the 0.01 threshold set for the token-count rule, so token count alone does not replace the character model in this experiment.

The experiment's report notes its bootstrap check for stable intervals as failed, with a minimum bootstrap interval length of 0.0009. The bootstrap intervals therefore reflect only held-out type sampling over one fixed tokenizer and corpus. The five-split spread, with SD 0.0008 for the 8,000 unigram-BPE difference, gives a more accurate sense of the uncertainty.

Recorded deviations: the Gutenberg corpus was 41 MB rather than the planned 50, the gap vector was padded to the longest word type to keep every boundary position, the learner used a 2 by 2 set of settings, and early stopping was omitted. A planned same-corpus robustness condition was cut under the time limit. The bootstrap ranks the rare band once rather than within each resample.

## Across the three experiments

<<T8>>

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
