# Experiment notes

## Design summary

The experiment tests whether BPE and unigram language-model tokenizer boundaries carry word-frequency information beyond what a character n-gram language model already captures. The corpus is WikiText-103 raw train (about 83.7 million words). An interpolated Kneser-Ney 6-gram character model with Spearman rank correlation as the evaluation metric predicts log word frequency by ridge regression. Eight tokenizer cells (BPE and unigram at vocabulary sizes 4,000, 8,000, 16,000, and 32,000) add boundary features. A random segmentation control draws cut points uniformly at random while keeping the same piece count per word, averaged over 5 seeds.

## Key findings

The boundary features raise Spearman rho on rare test types (rank above 1000) from 0.348 to between 0.363 and 0.484 across cells. Larger vocabulary sizes produce larger gains. The random segmentation control matches the boundary gain in all 8 cells, with overlapping 95% bootstrap confidence intervals everywhere. The gain is therefore carried by piece count alone, which acts as a frequency proxy because common words receive fewer subword pieces.

The tokens-per-word-only condition (no character model features) reaches Spearman 0.442 to 0.464 at vocabulary size 32,000, close to the full boundary condition at 0.472 to 0.484.

## Pre-registered test outcome

The primary statistic is the Spearman rank correlation across all 8 cells between alignment R-squared and boundary gain. The observed value is -0.714, with an exact permutation test two-sided p-value of 0.058. The rank order of the gain was stable across all 1,000 bootstrap resamples. The alignment R-squared spans only 0.0065 across cells, below the 0.01 identifiability threshold, so the correlation is confounded with vocabulary size and is reported as not identifiable.

The pre-registered confirmation condition is not met. The disconfirmation condition (negative correlation sign within both tokenizer types) is met: BPE rho = -1.0 and unigram rho = -0.4 across 4 cells each. Partial correlation of R-squared and gain given log vocabulary size is +0.40.

## Sensitivity

Changing the rank cut from 1,000 to 500 leaves the 8-cell Spearman at -0.714. A rank cut of 2,000 gives -0.643. The baseline Spearman on all test types (both frequency bands pooled) is 0.354, close to the rare-band value of 0.348. The dataset contains 198,716 word types with count at least 2 in half B, split into 99,357 train and 99,359 test types.
