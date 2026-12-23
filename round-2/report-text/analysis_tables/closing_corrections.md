=== CLOSING ===

Six experiments tested how the choice between byte-pair encoding [1] and the unigram language model [2] in SentencePiece [3] affects a character 5-gram Kneser-Ney [6] model's prediction of English word frequency. The model uses binary boundary features from the tokenizer's segmentation. The measure is the Spearman rank correlation difference on words ranked above 1,000, with a pre-registered margin of +0.02.

Experiment 1 [ARTIFACT:art_MKGQb1BjF9-W] cross-fitted two SentencePiece tokenizers on WikiText-103 [4] at vocabulary sizes 8,000 and 16,000 with ridge regression, finding -0.0130 and -0.0105 on the rare band. Experiment 2 [ARTIFACT:art_Z0mnFASLt1PZ] ran ridge regression across four vocabulary sizes on partly leaked WikiText-103 tokenizers, and the unigram-minus-BPE sign changed with vocabulary size and reversed in the unreported mini run. Experiment 3 [ARTIFACT:art_W6i_c3XsbtmX] trained tokenizers on out-of-domain Project Gutenberg text and used gradient boosting, giving +0.0046 at 8,000 and +0.0094 at 16,000. Experiment 4 [ARTIFACT:art_J3CbJciWjz78] crossed four vocabulary sizes, two training sizes, and two learners on partly leaked WikiText-103, finding thirteen of sixteen cells negative, three positive, and one passing the 0.02 margin. Experiment 5 [ARTIFACT:art_F4ORJqwVs9Ey] replicated on 50 Gutenberg books with fully cross-fitted WikiText tokenizers and ridge regression, finding -0.0214 at 8,000 and -0.0211 at 16,000. Experiment 6 [ARTIFACT:art_zeFVpPlIN4Ry] ran a fully cross-fitted WikiText design with two training sizes, two vocabulary sizes, and two learners, finding the rare-band difference positive in all eight cells (+0.0022 to +0.0055).

No design reaches the pre-registered 0.02 margin with a consistent sign across all its cells. The sign differs between designs. Experiment 6 (leakage-free, WikiText) is positive in all eight cells, experiment 4 (partial leak, WikiText) is mixed, and experiments 1 and 5 (both leakage-free) are negative. The one consistently positive design, experiment 6, has differences of 0.002 to 0.006 Spearman, well below the margin. Boundary identity adds little beyond random cuts matched on piece count. The gap between tokenizer boundaries and random cuts was 0.001 to 0.004 Spearman across the experiments that measured it. In experiment 6, the BPE boundary gain over random cuts under ridge was at or below zero in three of four cells (-0.0048 to +0.0003). The character 5-gram Kneser-Ney score and the piece count carry most of the predictive signal. At vocabulary size 32,000 in experiment 2, piece count alone reached 0.44 to 0.46 on the rare band against 0.47 to 0.48 for the full boundary model.

The common-band comparison is a dead end. The character model's Spearman on the top 1,000 words was -0.0593 in experiment 1, so the common-band sanity check fails. In experiment 4 the common-band held-out types stayed in the tokenizer text. The common-band unigram-minus-BPE values in that design (+0.12 to +0.40 across sixteen cells) are therefore exposed to the leakage path.

The Zipf-alignment statistic from experiment 2 is a dead end. The R-squared of the power-function fit to the token frequency rank curve [7] varied by only 0.0065 across eight configurations, below the 0.01 threshold for identifiability. The statistic is therefore confounded with vocabulary size. The full run's propagated 95% interval collapsed to a single point (-0.7143, -0.7143). The notes' claim that the rank order was stable across bootstrap resamples is unsupported because the counts are not in the record.

The token-count alternative is a dead end. Experiment 3 rejected it, with the boundary model exceeding the token-count condition by 0.09 to 0.13 Spearman. In experiment 2 the token-count reading at vocabulary size 32,000 is not separable from the leakage path.

Three anomalies remain open. Adding piece count to the length-and-character-score base lowers rare-band Spearman in every cell of experiment 6 (0.281 against 0.311 at 10 MB, vocabulary 8,000, ridge). The ridge boundary model's rare-band Spearman at 10 MB, vocabulary 8,000 is about 0.29 to 0.30 in experiments 4 and 6. Experiment 1 reached 0.33 and experiment 2 reached 0.38 at the same vocabulary size, and the gap is unresolved. The experiment 5 placebo at vocabulary size 16,000 has a bootstrap interval of [+0.0003, +0.0203] on the unigram-minus-BPE difference, which excludes zero, and the artifact summary does not mention it.

Three questions remain open. First, why do the leakage-free designs disagree in sign, with experiment 6 positive on WikiText and experiment 5 negative on Gutenberg? Corpus, predictor population, and learner grid are confounded across these two experiments, and a same-corpus check that varies only the predictor population would separate them. Second, why does adding piece count to the character-score base lower rare-band Spearman in experiment 6, when piece count adds signal in every other design? A design that ablates piece count with the same cross-fitting and learner grid as experiment 6 would settle this. Third, does the sign of the mini-versus-full flip in experiment 2 come from the difference in tokenizer-training size or from the leakage path? A cross-fitted version of experiment 2 at both training sizes would answer this, but the question is not separable in the current record.

=== REFERENCES ===

# References

[1] Rico Sennrich, B. Haddow, Alexandra Birch. Neural Machine Translation of Rare Words with Subword Units. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1715-1725, 2016. https://doi.org/10.18653/v1/P16-1162

[2] Taku Kudo. Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates. Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 66-75, 2018. https://doi.org/10.18653/v1/P18-1007

[3] Taku Kudo, John Richardson. SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing. Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pp. 66-71, 2018. https://doi.org/10.18653/v1/D18-2012

[4] Stephen Merity, Caiming Xiong, James Bradbury, R. Socher. Pointer Sentinel Mixture Models. International Conference on Learning Representations, 2017. https://doi.org/10.48550/arXiv.1609.07843

[5] Kaj Bostrom, Greg Durrett. Byte Pair Encoding is Suboptimal for Language Model Pretraining. Findings of the Association for Computational Linguistics: EMNLP 2020, pp. 4617-4624, 2020. https://doi.org/10.48550/arXiv.2004.03720

[6] R. Kneser, H. Ney. Improved backing-off for M-gram language modeling. 1995 International Conference on Acoustics, Speech, and Signal Processing, pp. 181-184, 1995. https://doi.org/10.1109/ICASSP.1995.479394

[7] Yanjin He, Qingkai Zeng and Meng Jiang. Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law. Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 27997-28009, 2025. https://doi.org/10.18653/v1/2025.emnlp-main.1421

[8] Vilém Zouhar, Clara Meister, Juan Luis Gastaldi, Li Du, Mrinmaya Sachan and Ryan Cotterell. Tokenization and the Noiseless Channel. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 5184-5207, 2023. https://doi.org/10.18653/v1/2023.acl-long.284

=== CORRECTIONS ===

OLD: **Table 3.** Experiment 1, control check: the same process with the counts of each held-out type shuffled across types. Rare band. The control passes when its interval includes zero.
NEW: **Table 3.** Experiment 1, control check: a permutation of the held-out labels (observed counts assigned to other held-out types), computed by recheck_headline.py and written to results/recheck_headline.json. The method.py script has no shuffle control, and the headline values in that file match the report's Table 2 rare-band values (-0.0130 and -0.0105). *(Correction, iteration 2.)*
WHY: The earlier caption did not name the script or file that produced the numbers and described the control as shuffled counts.

OLD: The control had a mean of -0.0002 and a maximum absolute value of 0.0075.
NEW: The shuffled-label baseline in audit/rederive_output.json had a mean of -0.00019 and a maximum absolute value of 0.00755 for the rare-band Spearman. The random-cut control is the separate column of Table 4. *(Correction, iteration 2.)*
WHY: The sentence reported the placebo, not the random-cut control.

OLD: The validation split was unused.
NEW: The Kneser-Ney order and discount were chosen on a 10% dev split of the training types (perplexity 8.740). A validation split listed in the plan was not used, and the record does not say what it was planned for. *(Correction, iteration 2.)*
WHY: The two splits were run together under one sentence.

OLD: Unlike experiment 1, the record does not report that held-out type occurrences were removed from the tokenizer training corpus.
NEW: Unlike experiment 1, the record does not report that held-out type occurrences were removed from the tokenizer training corpus. The record gives no reason for leaving this design without the cross-fitting that experiment 1 introduced, and this iteration did not correct it. Experiment 2 is the only WikiText design of iteration 1 without cross-fitting, and its positive values at 16,000 and 32,000 cannot be separated from that path. *(Correction, iteration 2.)*
WHY: A reader could not tell whether the choice was deliberate.

OLD: Recorded deviations: the Gutenberg corpus was 41 MB rather than the planned 50, the gap vector was padded to the longest word type to keep every boundary position, the learner used a 2 by 2 set of settings, and early stopping was omitted.
NEW: Recorded deviations: the Gutenberg corpus was 41 MB rather than the planned 50, the gap vector was padded to the longest word type to keep every boundary position, the learner used a 2 by 2 set of settings, early stopping was omitted, and the Kneser-Ney check tests exact conditional normalisation (the probabilities of the next symbol sum to one for each history) instead of the total mass of strings up to length four, which is not one by construction. *(Correction, iteration 2.)*
WHY: The artifact's deviation list records this change and the earlier list omitted it.

OLD: The experiment's report attributes this to a property of the per-letter score feature on the top 1,000 words rather than a code error.
NEW: The experiment's report attributes this to a property of the per-letter score feature on the top 1,000 words rather than a code error. The file band_a_diagnostic.txt in the experiment 1 results gives the test-half rank correlations behind that attribution, -0.2678 for the per-letter score on the common band and +0.2334 on the rare band. *(Correction, iteration 2.)*
WHY: The common-band failure was not tied to the file that explains it.

=== METADATA ===

title: Tokenizer choice and character-model prediction of English word frequency
abstract: Subword tokenization splits words into smaller pieces, and different algorithms place those boundaries at different positions. Six experiments measured how boundary features from the unigram language model tokenizer and from byte-pair encoding compare in a character 5-gram Kneser-Ney model's prediction of English word frequency. The pre-registered margin was +0.02 Spearman rank correlation on words ranked above 1,000. Designs varied the tokenizer-training corpus (WikiText-103, Project Gutenberg), vocabulary size from 4,000 to 32,000, and the learner, with cross-fitting to prevent leakage in four of six experiments. The unigram-minus-BPE difference ranged from -0.021 to +0.009 across leakage-free cells. No design reached the margin with a consistent sign. Boundary identity added 0.001 to 0.004 Spearman over random cuts matched on piece count.
summary: The unigram-minus-BPE Spearman rank correlation difference on the rare band ranges from -0.021 to +0.009 across leakage-free designs. No design reaches the pre-registered +0.02 margin with a consistent sign, and boundary identity adds 0.001 to 0.004 Spearman over random cuts matched on piece count. The character 5-gram Kneser-Ney score and piece count carry most of the word-frequency signal that tokenizer boundaries carry.
figure_captions: not needed.
