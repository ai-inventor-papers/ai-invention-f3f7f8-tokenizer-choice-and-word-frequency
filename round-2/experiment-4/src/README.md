# Tokenizer type and word frequency (BPE vs unigram)

## Question

Does the choice of tokenizer, BPE or unigram sentencepiece, change how well a character 5-gram Kneser-Ney baseline predicts English word frequencies? The construct is corpus frequency (log count in WikiText-103 raw train), not a human frequency norm such as SUBTLEX. All claims are about corpus frequency in English on one corpus, with no morphology gold standard and no external validity claim.

## Design

- Word types are maximal lowercase `[a-z]+` runs of length 2 or more with corpus count at least 3 (218,224 types). The rare band is rank greater than 1000 (217,224 types).
- Split: stratified by band, `RandomState(0)`, two halves of 108,612 held-out types each.
- For each held-out half, the tokenizer training text is the corpus with every occurrence of that half's rare types removed (exact `[a-z]+` run match, verified zero leakage in the 50 MB text).
- Sentencepiece BPE and unigram models, vocab sizes 4k / 8k / 16k / 32k, `character_coverage=1.0`, trained on the first 10 MB and first 50 MB of that text. This gives 16 cells per half per tokenizer, so 64 tokenizer models total.
- Feature sets: (a) word length and piece count, (b) a plus letter score (boundary-free baseline), (c) b plus boundary indicators (cut after prefix lengths 2 through 5 and before suffix lengths 2 through 5, plus max and min piece length), (d) b plus random cuts matched on piece count (5 seeds, averaged at the Spearman level).
- Letter score is the mean character log-probability from an interpolated character 5-gram language model with absolute discounting at 0.75 and continuation counts, out-of-fold for training-side rows.
- Learners: ridge regression and histogram gradient boosting. The setting is picked on an inner 80/20 split of the training side.
- Target: log count. Metric: Spearman correlation on held-out rare types. Paired bootstrap with 2000 resamples.
- Grid: 2 sizes x 4 vocabs x 2 learners = 16 cells.

## Decision rule

Fixed before scoring in `results/config_and_decision_rule.json`. The result is CONFIRMED only if all 16 cells have mean unigram-minus-BPE at least +0.02 over the two halves, paired bootstrap 95 % lower bound above 0, and one sign throughout. Otherwise the result is NULL.

## Result

**NULL** (rule not met). Only one of 16 cells passes: 50 MB, vocab 32k, ridge (+0.0297, CI [+0.0260, +0.0332]).

| size | vocab | learner | unigram minus BPE (mean of 2 halves) | 95 % CI | sign |
|------|-------|---------|--------------------------------------|---------|------|
| 10 MB | 4000 | ridge | -0.0126 | [-0.0153, -0.0099] | - |
| 10 MB | 4000 | hgb | -0.0037 | [-0.0053, -0.0022] | - |
| 10 MB | 8000 | ridge | -0.0119 | [-0.0150, -0.0087] | - |
| 10 MB | 8000 | hgb | -0.0093 | [-0.0113, -0.0075] | - |
| 10 MB | 16000 | ridge | +0.0052 | [+0.0018, +0.0085] | + |
| 10 MB | 16000 | hgb | -0.0218 | [-0.0241, -0.0196] | - |
| 10 MB | 32000 | ridge | +0.0127 | [+0.0095, +0.0160] | + |
| 10 MB | 32000 | hgb | -0.0201 | [-0.0223, -0.0176] | - |
| 50 MB | 4000 | ridge | -0.0134 | [-0.0158, -0.0110] | - |
| 50 MB | 4000 | hgb | -0.0030 | [-0.0044, -0.0015] | - |
| 50 MB | 8000 | ridge | -0.0185 | [-0.0214, -0.0155] | - |
| 50 MB | 8000 | hgb | -0.0042 | [-0.0059, -0.0025] | - |
| 50 MB | 16000 | ridge | -0.0038 | [-0.0072, -0.0004] | - |
| 50 MB | 16000 | hgb | -0.0162 | [-0.0185, -0.0139] | - |
| 50 MB | 32000 | ridge | +0.0297 | [+0.0260, +0.0332] | + |
| 50 MB | 32000 | hgb | -0.0305 | [-0.0332, -0.0275] | - |

The sign is mixed: 13 cells are negative and 3 are positive. At 10 MB vocab 16k, 10 MB vocab 32k, and 50 MB vocab 32k the sign flips between learners (ridge positive, hgb negative), so the effect is not stable across learners. The gradient-boosting learner is negative in all eight of its cells.

Boundary gains over random cuts (feature set c minus d, mean over halves) are between -0.007 and +0.009 in every cell, near zero.

As a descriptive aside on the common band (not part of the decision), unigram minus BPE on held-out common types is positive in all 16 cells (between +0.12 and +0.40). This covers 500 items per half and is only descriptive.

## Deviations from the plan

(a) The tokenizer text removes only held-out rare types, not all held-out types. Removing all held-out types removed about 45 % of the text because common function words fell in the held-out set. The rare-only version removed 16.7 % and 16.9 % of scanned tokens for the two halves. Removal statistics are recorded in the run logs.

(b) Unigram sentencepiece at 10 MB with vocab 32000 could not reach 32k pieces on this text. It was trained with `hard_vocab_limit=False` and produced 22,443 pieces in both halves. BPE reached 32,000. The 50 MB unigram 32k run reached 32,000. Realised vocabulary sizes are recorded in `results/method_out.json`.

(c) The bootstrap uses a rank-once approximation: ranks are computed once on the full held-out set and gathered at each resample's indices. Point estimates use exact Spearman.

(d) The character language model is interpolated absolute-discounting order-5 with continuation counts, not modified Kneser-Ney.

(e) The random-cut control uses 5 seeds, averaged at the Spearman level.

(f) No figure was produced in this run.

## Limitations

Confidence intervals capture only resampling of held-out items. They do not capture variability from the choice of split (one split per half), from tokenizer training (one training per configuration), or from corpus sampling. The sign flips suggest that these sources of variability matter. Substrings of removed words remain in other words, so a partial leak remains and was not separately ablated. The experiment covers only English, one corpus (WikiText-103 raw train, CC BY-SA), corpus frequency as the target, no morphological gold standard, and no external validity claim.

## Layout

- `method.py` -- full pipeline: corpus counting, split, tokenizer text, sentencepiece training, KN letter scores, features, learners, bootstrap, decision
- `results/method_out.json` -- 16-cell table, decision, per-half values, realised vocabularies, deviations (schema exp_gen_sol_out-compatible)
- `results/config_and_decision_rule.json` -- configuration and decision rule, written before scoring
- `results/predictions_<size>_<vocab>_h<half>.npz` -- per-word predictions for held-out rare types, float32, kept
- `results/mini_check.json` -- sanity-check run: one half, 10 MB, 8k, 200 resamples
- `logs/` -- run logs
- `restore.sh` -- rebuilds `scratch/` and reruns
- `.aii/manifest.yaml` -- heavy-path decisions
- `scratch/` -- data, tokenizer text, models, caches (not kept)

## How to run

```bash
uv venv .venv && VIRTUAL_ENV=.venv uv pip install sentencepiece numpy scipy scikit-learn pyarrow loguru jsonschema
bash restore.sh
```

This downloads two WikiText-103 raw train parquet shards (about 314 MB) and runs the grid. It takes about 30 minutes on 2 shared vCPUs.

For a quick check:

```bash
.venv/bin/python method.py --mini
```

## Restoring removed files

Two entries in `.aii/manifest.yaml` have delete decisions.

**scratch/** (regenerable). Rebuilt by `bash restore.sh`, which re-downloads the WikiText-103 raw parquet from `https://huggingface.co/datasets/Salesforce/wikitext` and regenerates text, models, and caches.

```bash
bash restore.sh
```

**.venv/** (regenerable).

```bash
uv venv .venv && VIRTUAL_ENV=.venv uv pip install sentencepiece numpy scipy scikit-learn pyarrow loguru jsonschema
```

The `results/` directory stays in the workspace and is kept on the run's volume. Workspace-relative paths are `results/method_out.json`, `results/config_and_decision_rule.json`, and so on.
