# Does tokenizer choice change how well a character-level baseline predicts word frequency?

A pre-registered replication on Project Gutenberg of an earlier WikiText contrast, testing whether BPE and unigram tokenizers (sentencepiece, vocabularies 8 000 and 16 000) differ in the frequency information their segmentation boundaries add to a frozen character-level predictor. Earlier WikiText runs gave mixed signs: unigram minus BPE was -0.013 (8 000) and -0.011 (16 000) in one run, and +0.005 (8 000) and +0.009 (16 000) in another, where random cuts matched most of the gain. This experiment repeats the test on a held-out population with stricter leakage rules.

## Question

How does the choice of subword tokenizer (BPE vs. unigram, at two vocabulary sizes) change Spearman rank correlation between a frozen predictor's output and held-out English word frequencies, when tokenizer boundary indicators are added as features?

## Design

**Held-out population.** 50 Project Gutenberg English texts, sampled with `random.Random(0).sample` over the English-language catalogue rows and sorted by id. Boilerplate between the standard START and END markers was stripped. Tokens are maximal runs of `a-z` (length at least 2) on lowercased text. Word types with count at least 3 form the vocabulary (27 970 types). The rare band is defined as types ranked beyond the top 1 000, giving 26 970 types.

**Predictor training population.** WikiText-103 raw train split (Salesforce/wikitext), types with count at least 3 (218 224 types), minus the 26 970 rare-band types, leaving 193 287 predictor-population types.

**Tokenizers.** Sentencepiece BPE and unigram models at target vocabularies 8 000 and 16 000, character coverage 1.0, all four with realised vocabulary equal to target. Trained on 50 MB of WikiText train articles (first half by article after shuffling with seed 0), with every occurrence of a rare-band word removed before training. A leakage check confirmed zero rare-band occurrences in the tokenizer training text.

**Features.** Boundary indicators at character-gap positions 1 through 19, piece count, and word length. The character model is an interpolated Kneser-Ney 5-gram over characters, with discounts fitted per order, trained on the predictor population weighted by WikiText counts. Predictor-population rows use out-of-fold scores (5 folds); rare-band rows use the model trained on the full predictor population.

**Frozen predictor.** Ridge regression with alpha chosen by 5-fold cross-validation on the predictor population, predicting log count. The frozen predictor is scored on the rare band by Spearman rank correlation with log Gutenberg count.

**Conditions.**

| Label | Features |
|---|---|
| Character model only | Character-model score alone |
| Length and piece count | Word length and tokenizer piece count |
| Boundary-free | Character model, length, and piece count |
| Boundary | Boundary-free features plus the tokenizer's boundary indicators |
| Random-cut control | Boundary-free features plus random-cut positions matched in number to the tokenizer's internal cuts (averaged over 5 seeds) |

**Uncertainty.** Paired bootstrap over rare-band types (2 000 resamples, same resample indices for every arm), 95% percentile intervals.

**Decision rule (fixed before running).** A vocabulary-size cell passes if unigram minus BPE on the boundary condition is at least +0.02 and its interval lower bound is above zero. Overall confirmation requires both cells to pass, the same sign, and gain over random cuts positive for both tokenizers in both cells.

## Results

The hypothesis was **not confirmed**. Both cells fail the decision rule.

### Vocabulary 8 000

| Condition | BPE | Unigram |
|---|---|---|
| Character model only | 0.089 | 0.089 |
| Boundary-free | 0.223 | 0.204 |
| Boundary | 0.227 [0.216, 0.239] | 0.206 [0.194, 0.217] |
| Random-cut control | 0.227 | 0.205 |

Unigram minus BPE on the boundary condition: -0.021 [-0.030, -0.013]. The sign is opposite to the hypothesis direction and matches the sign of one earlier WikiText run (-0.013 at 8 000, -0.011 at 16 000).

Boundary gain over boundary-free: BPE +0.004 [-0.000, 0.008], unigram +0.002 [-0.002, 0.007]. Random-cut gain over boundary-free: BPE +0.004 [0.003, 0.006], unigram +0.001 [-0.001, 0.004]. Gain of boundaries over random cuts: BPE -0.000 [-0.004, 0.003], unigram +0.001 [-0.002, 0.005]. The boundary effect is matched by random cuts of the same number.

### Vocabulary 16 000

| Condition | BPE | Unigram |
|---|---|---|
| Character model only | 0.089 | 0.089 |
| Boundary-free | 0.206 | 0.189 |
| Boundary | 0.211 [0.199, 0.222] | 0.190 [0.178, 0.201] |
| Random-cut control | 0.215 | 0.191 |

Unigram minus BPE on the boundary condition: -0.021 [-0.031, -0.012]. Again entirely below zero.

Boundary gain over boundary-free: BPE +0.006 [0.001, 0.010], unigram +0.001 [-0.003, 0.006]. Random-cut gain over boundary-free: BPE +0.009 [0.007, 0.011], unigram +0.002 [-0.001, 0.004]. Gain of boundaries over random cuts: BPE -0.004 [-0.007, 0.000], unigram -0.001 [-0.004, 0.003]. The boundary features do not outperform random cuts at this vocabulary size either.

### Exploratory observations

Unigram minus BPE on the random-cut control (averaged over seeds): -0.023 at vocabulary 8 000, -0.024 at vocabulary 16 000. These are not part of the decision rule.

Spearman rank correlation between the character model and log count on the 1 000 most frequent WikiText types is -0.25, so the character-level model does not rank common words well. The earlier round also observed this.

Rare-band median Gutenberg count: 9 (quartiles 4 and 23). WikiText predictor-population median count: 8. Of 26 970 rare-band types, 24 937 (92.5%) occur in WikiText with count at least 3, and 4.5% have WikiText count 0.

Mean pieces per word on the predictor population and the rare band: BPE 8 000 gives 3.40 and 2.94, unigram 8 000 gives 3.67 and 3.34, BPE 16 000 gives 3.06 and 2.66, unigram 16 000 gives 3.35 and 3.05.

## Limitations

1. Only the 50 MB tokenizer-training-size cell was run. Sign stability across training sizes is untested.
2. Only one learner (ridge regression) was used.
3. The Gutenberg reserve is a new draw, not the earlier round's reserve. The catalogue language code is `en`.
4. Run-to-run variation has been measured in part. A first full run of the same code gave unigram minus BPE of -0.023 [-0.032, -0.014] at vocabulary 8 000 and -0.018 [-0.028, -0.008] at vocabulary 16 000, with unigram boundary gain of -0.001 (8 000) and +0.003 (16 000). The second run gave -0.021 [-0.030, -0.013] and -0.021 [-0.031, -0.012]. BPE values moved by less than 0.002 between runs; unigram values moved by up to about 0.003. The sentencepiece build has no `random_seed` option, and the cause of the variation was not isolated. The 5-book configuration reproduced byte for byte. Both full runs gave the same decision. The reported numbers throughout this repository are from the second run. Only two full runs were done, so the full distribution of tokenizer-training variance is not known.
5. No gold morphological segmentation is available, so segmentation quality is not measured directly. A null result on frequency does not show the segmentations are poor.
6. Predictor-population words occur in the tokenizer's training text, while rare-band words were removed from it. Piece counts therefore differ in meaning between the two populations (piece counts are lower on the rare band than on the predictor population), which can bias piece-based conditions. This asymmetry is inherent to the design and is not corrected.
7. Sentence splitting uses a regex split on `'. '` before a capital letter, not a trained sentence splitter. Random cuts match the tokenizer's internal cut count per word.
8. The ridge alpha is chosen per condition and per random-cut seed by cross-validation on the predictor population only. Out-of-fold predictions for the predictor population use the alpha from the full-population fit.
9. The scores file stores the mean prediction over five random-cut seeds. Per-seed Spearman values are in the metadata of the output file.
10. The rare-band bootstrap uses a single stratum, so stratification is moot.

## Repository layout

| File | Contents |
|---|---|
| `method.py` | Full pipeline: reserve draw, word counts, tokenizer text preparation, sentencepiece training, segmentation, Kneser-Ney character model, ridge regression, paired bootstrap, and decision. Run with `uv run method.py`. Use `uv run method.py --mode small` for a 5-book check. |
| `verify_headline.py` | Independent re-derivation of the headline contrasts from the raw scores CSV with scipy spearmanr and a paired bootstrap, plus 200 permuted-label placebo draws. Run with `uv run verify_headline.py`. |
| `pyproject.toml` | Pinned dependencies (Python 3.12.14). |
| `uv.lock` | Lock file for exact dependency resolution. |
| `method_out.json` | Schema-form output. The metadata.analysis object holds the full analysis (reserve, overlap, Spearman values, bootstrap intervals, decision). The datasets array holds one example per rare-band type with predict_ fields. |
| `full_method_out.json` | Same content as method_out.json. |
| `mini_method_out.json` | First 3 examples from the dataset. |
| `preview_method_out.json` | First 3 examples with strings cut to 200 characters. |
| `scores_frozen_predictor.csv` | Every predictor-population row (out-of-fold) and every rare-band row, with observed log count and predicted columns for each condition. |
| `gutenberg_counts.json` | Gutenberg word types with count at least 3, with rank and count. |
| `reserve_ids.json` | The 50 reserve text ids and any failed downloads. |
| `verification.json` | Output of verify_headline.py: independent re-derivation of both headline contrasts, intervals, and placebo permutations. |
| `logs/` | Run logs from method.py. |
| `.aii/manifest.yaml` | Storage decision for the .venv/ directory. |

For full step-by-step reproduction instructions, see `reproducibility.md`.

## How to run

Install the environment and run the pipeline:

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python .
uv run method.py
uv run verify_headline.py
```

The pipeline takes about 12 minutes on 2 vCPUs and needs network access for Project Gutenberg and Hugging Face. Use `uv run method.py --mode small` for a 5-book pipeline check.

## Restoring removed files

One directory is regenerable and may be absent from the repository: `.venv/` (the Python environment). The pipeline creates a `scratch/` folder for downloads when it runs; that folder is a cache and is not part of the repository.

To re-derive all outputs after restoring, run the two commands in the How to run section.

To restore `.venv/`:

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python .
```

