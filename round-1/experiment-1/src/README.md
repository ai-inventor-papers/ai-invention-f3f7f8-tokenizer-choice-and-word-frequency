# Does tokenizer choice change word-frequency prediction?

## Question

Does training a BPE or a unigram (SentencePiece) tokenizer change how well word boundaries predict log corpus frequency of English word types, beyond a boundary-free character 5-gram Kneser-Ney baseline? The hypothesis was directional: unigram boundaries predict rare-word frequency better than BPE, by at least 0.02 Spearman rho on the rare band, at both vocabulary sizes 8k and 16k.

## Decision

NULL. The sign of the effect ran opposite to the hypothesis at both vocabulary sizes. The pre-registered confirmation rule required delta >= 0.02 (unigram minus BPE) with the lower bound of the 95% CI above zero at both sizes, same sign. That rule was not met. BPE boundaries scored slightly higher than unigram boundaries on the rare band. Both differences are small, about 0.01 rho, but their bootstrap CIs exclude zero, so the sign is reliable on this corpus.

## Data

WikiText-103 raw (Salesforce/wikitext, config wikitext-103-raw-v1, Hugging Face Hub, CC BY-SA). Lowercased `[a-z]+` runs are word types. The corpus has 218,770 types with count >= 3 over train+validation+test (84.1M tokens). Rank band A covers ranks 1 to 1000, band B ranks beyond 1000. Within each band a `RandomState(0)` permutation splits types into halves, TRAIN and TEST. Band A test has 500 items, band B test has 108,885 items.

## Method

Tokenizer corpora are the first 50 MB of the WikiText-103 train text, with every whitespace token containing a removed-half type deleted. Two cross-fitted corpora handle leakage: rmTEST (TEST-type occurrences removed) segments TEST words, rmTRAIN (TRAIN-type occurrences removed) segments TRAIN words. Each word is therefore segmented by a tokenizer that never saw that word's occurrences. Four tokenizer configurations per corpus: BPE and unigram at 8000 and 16000 vocabulary (SentencePiece, character coverage 1.0, identity normalisation).

Features per word: `char_lp_per_char` (character 5-gram interpolated Kneser-Ney, absolute discount 0.75, trained on TRAIN with type counts as weights; TRAIN words scored out-of-fold in 5 folds, TEST words scored by a model trained on all TRAIN), word length, token count, and 21 binary boundary indicators (15 positions from the left, 6 from the right).

Conditions:

- **C0** character model and length only (boundary-free baseline)
- **C1** BPE boundaries
- **C2** unigram boundaries
- **C3** random segmentations matched to the unigram piece count (mean over 5 seeds)
- **C4** random segmentations matched to the BPE piece count (mean over 5 seeds)
- **C5** length and unigram token count only (no character model)
- **C5B** length and BPE token count only (no character model)
- **N0** pure Gaussian noise (sanity)

Ridge regression (RidgeCV, 13 alphas, 5-fold) predicts log count, fitted on TRAIN. Evaluation is Spearman rho on TEST types, overall, band A and band B. Paired, band-stratified bootstrap with 2000 resamples gives 95% percentile CIs.

## Results

Spearman rho on band B (TEST), point estimates at vocabulary sizes 8k / 16k:

| Condition | 8k | 16k |
|---|---|---|
| C0 boundary-free char model | 0.308 | 0.308 |
| C1 BPE | 0.333 | 0.333 |
| C2 unigram | 0.320 | 0.323 |
| C3 random matched to unigram | 0.318 | 0.319 |
| C4 random matched to BPE | 0.332 | 0.331 |
| C5 length + unigram token count | 0.192 | 0.223 |
| C5B length + BPE token count | 0.249 | 0.258 |
| N0 pure noise | -0.003 | -0.003 |

**Primary contrast** (delta = rho(C2) minus rho(C1), band B): at 8k, -0.0130, 95% CI [-0.0157, -0.0104]; at 16k, -0.0105, 95% CI [-0.0132, -0.0076]. The fraction of bootstrap resamples with delta <= 0 is 1.000 at both sizes. Overall (all TEST items) the primary delta is -0.0134 at 8k and -0.0107 at 16k.

**Secondary contrasts** (band B; 8k, with 16k in parentheses):

- C2 minus C3: +0.0026 [0.0013, 0.0038] (+0.0037 [0.0022, 0.0051])
- C1 minus C4: +0.0015 [0.0006, 0.0023] (+0.0021 [0.0012, 0.0031])
- C1 minus C0: +0.0253 [0.0223, 0.0284] (+0.0250 [0.0219, 0.0280])
- C2 minus C5: +0.1283 [0.1237, 0.1331] (+0.0997 [0.0955, 0.1041])

Sensitivity to the Kneser-Ney discount (8k, point estimates only): D=0.5 gives delta -0.0132, D=0.9 gives delta -0.0128.

Mean pieces per word (TEST words): BPE 8k 3.47, unigram 8k 3.54, BPE 16k 3.12, unigram 16k 3.14.

Random-segmentation controls sit below both real segmentations, so boundary structure carries some signal beyond the piece count alone, but unigram boundaries are not the better source of that signal.

![Forest plot of band-B contrasts with 95% bootstrap CIs at 8k and 16k.](figures/fig_band_b_contrasts.png)

## Failed sanity check

The plan required rho(C0) > 0 on band A. The observed value is -0.059 (band A, TEST). The run logged an error and continued without stopping for a fix. A diagnostic (results/band_a_diagnostic.txt, script band_a_diagnostic.py) found that the raw character-model feature alone correlates with log count at -0.268 within band A and +0.233 within band B, while word length correlates +0.360 within band A. The top-1000 words are short, high-frequency function words with low per-character probability under the character model, so the sign reversal is a property of the feature in that band, not a defect in the ridge code. Band A results are therefore not a valid check of the character model, and the primary decision (which rests on band B) is unaffected.

## Deviations from the plan

1. **Cross-fitted tokenizers.** The plan called for a single tokenizer corpus (TEST types removed, TRAIN types kept). That design produced a strong train/test segmentation shift. In a 2000-type smoke run, TRAIN band-A words were single pieces 93% of the time under BPE 8k, while TEST band-A words were single pieces 17% of the time. The ridge learned that shift. The cross-fitted design removes it, and the full run uses only the cross-fitted design.
2. **Character model out-of-fold.** TRAIN features are computed out-of-fold (5 folds), not in-sample, to prevent leakage into the ridge training features.
3. **Vocabulary size.** The corpus has 218,770 types with count >= 3, not the 60k to 100k estimated in the plan's sizing note. The count >= 3 rule was kept.
4. **Random controls.** Each seed's rho is computed separately and the mean is reported. The seed spread is in method_out.json (rho_bandB_sd_across_seeds).
5. **Discount sensitivity.** Point estimates only, at 8k only.
6. **Band-A sanity failure.** Described above.
7. **Not computed.** Zipf-alignment and residual-structure alternates were not run. No morphological gold standard was available, so the premise that unigram segmentation keeps stems and suffixes is an untested assumption.

## Limitations

One corpus, one split seed (`RandomState(0)`) for the primary result. The two cross-fitted tokenizers differ in their training text, so TRAIN and TEST features come from two different tokenizers of the same algorithm. Frequency is corpus count, not human familiarity. Results apply to WikiText-103 Wikipedia text.

## Gutenberg reserve

results/gutenberg_ids.json lists 50 English public-domain Project Gutenberg IDs sampled with `RandomState(0)` from the catalogue (62,013 English text entries). results/gutenberg_counts.tsv holds per-book per-word counts (book_id, word, count) from all 50 downloads (50 of 50 succeeded). This reserve is not scored in this round. It is held for a later round.

## File layout

- `method.py` -- full pipeline: corpus counts, split, tokenizers, random controls, character Kneser-Ney, features, ridge, bootstrap, decision. Writes results/, logs/, and the root-level output files (method_out.json and its variants).
- `gutenberg_reserve.py` -- plan step 11 reserve (download, count, do not score).
- `band_a_diagnostic.py` -- diagnostic for the band-A sanity failure.
- `results/types.tsv` -- word types, counts, ranks.
- `results/split.json`, `results/split.tsv` -- split summary and per-type band and split.
- `results/tok_corpus_rmTEST_stats.json`, `results/tok_corpus_rmTRAIN_stats.json` -- tokenizer corpus statistics.
- `results/segmentations_{bpe,unigram}_{8000,16000}.jsonl` -- per-word pieces, boundaries and token counts.
- `method_out.json` -- all numbers, contrasts with CIs, sanity checks, sensitivity, the decision.
- `results/band_a_diagnostic.txt` -- band-A diagnostic output.
- `results/gutenberg_ids.json`, `results/gutenberg_counts.tsv` -- Gutenberg reserve.
- `figures/` -- forest plot (fig_band_b_contrasts.png and .pdf) and its spec JSON.
- `full_method_out.json` -- every TEST type (109,385 per vocabulary size, 218,770 types total) with its observed count and per-condition predictions for both vocabulary sizes, in the exp_gen_sol_out format; 69 MB. Random controls are seed 0 only (C3_s0, C4_s0); all five seeds are summarised in method_out.json.
- `mini_method_out.json` -- the first 3 examples per dataset from full_method_out.json.
- `preview_method_out.json` -- mini_method_out.json with strings cut to 200 characters.
- `logs/` -- run logs (run.log, smoke.log, gutenberg.log, diagnostic.log).

## How to run

Requires Python 3.12.

Full run (about 1 hour on 2 vCPUs, mostly bootstrap; writes results/):

```
uv run method.py
```

Alternatively, `.venv/bin/python method.py`.

Smoke test (about 30 seconds):

```
.venv/bin/python method.py --smoke --n-boot 50
```

Gutenberg reserve:

```
.venv/bin/python gutenberg_reserve.py
```

Diagnostic:

```
.venv/bin/python band_a_diagnostic.py
```

## Restoring removed files

### scratch/

Run `.venv/bin/python method.py` then `.venv/bin/python gutenberg_reserve.py`. The first downloads WikiText-103 raw through the datasets library and retrains the tokenizers. The .venv must be restored first.

### .venv/

```
uv venv .venv && uv pip install -p .venv/bin/python numpy scipy pandas sentencepiece datasets pyarrow requests scikit-learn loguru
```

## Reproducibility

Seeds: split `RandomState(0)`, bootstrap `RandomState(0)`, N0 noise `RandomState(123)`, random controls `RandomState(0..4)`.
