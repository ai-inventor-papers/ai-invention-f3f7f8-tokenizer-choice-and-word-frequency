# Does tokenizer choice change how well character-level features predict word frequency?

## Summary

This experiment asks whether switching the tokenizer from Byte-Pair Encoding (BPE)
to unigram language model tokenization changes how well a character-level 5-gram
Kneser-Ney model, combined with tokenizer boundary features, predicts log word
frequency across all word types in WikiText-103.

The population is 218,224 lowercase ASCII letter runs of length at least 2 with
corpus count at least 3, split into 1,000 common types (rank 1 to 1000) and
217,224 rare types. Evaluation uses two-fold cross-fitting over types, with the
tokenizer training text stripped of held-out types. The primary contrast is
D = (boundary gain from unigram) minus (boundary gain from BPE), measured as
Spearman rank correlation against ln(count), with 2,000-resample paired
stratified bootstrap and 95% percentile intervals.

D is positive in all 8 design cells (2 training-text sizes, 2 vocabulary sizes,
2 learners), with 95% intervals excluding zero in every cell. The point estimates
range from about +0.002 to +0.006 Spearman. The stricter 0.02-margin rule is not
met in any cell. The raw boundary contrast (A2 minus A3, without the per-algorithm
piece-count baseline) has no consistent sign across cells, so the difference
appears only after controlling for piece count. The random-cut control contrast
D_randomcut is within about 0.001 of zero in every cell, so boundary identity
adds little beyond piece count in these models.

Placebo Spearman on the rare band is near zero (about -0.06 to +0.02 depending
on the cell). Common-band placebo intervals all include zero. Common-band
intervals (1,000 types) are wide and are not used for a pass/fail call.

The rare-band Spearman for the ridge learner at 10 MB training text and
vocabulary 8,000 is about 0.28 to 0.30, below the 0.320 to 0.333 range observed
in an earlier round of this experiment. The histogram gradient boosting (HGB)
learner reaches 0.34 to 0.35 in the same cell. This discrepancy with the earlier
round is unresolved.

## Limitations

- Only WikiText-103 (topic-heavy encyclopedia text), so results do not transfer
  to other domains without replication.
- No gold morphological segmentation, so tokenizer segmentation quality is not
  measured directly.
- Only two learners: ridge regression (with alpha chosen on an inner split) and
  HistGradientBoostingRegressor with one fixed setting (learning_rate 0.1,
  max_iter 200, max_leaf_nodes 31, no grid search).
- Common-band tokenizer training text is distorted by removing held-out top-1,000
  words (45% and 54% of corpus tokens removed for fold 0 and fold 1).
- The character model is trained at the type level (each word type counted once),
  which is a design choice that affects rare-word scoring.
- SentencePiece exposes no explicit random_seed option in this build; the
  sampling seed is set via seed_sentencepiece_size and shuffle_input_sentence.

## File layout

- `method.py` -- the full pipeline: data download, tokenizer training,
  feature extraction, model fitting, bootstrap inference, and output.
- `results/method_out.json` -- all numbers, the decision rule, and the
  deviations list.
- `results/checks.json` -- integrity checks (fold disjointness, no test-type
  leakage into tokenizer text, random-cut boundary counts, boundary-vector
  consistency).
- `results/text_stats.json` -- per-fold corpus statistics (token counts, removal
  fractions, realised vocabulary sizes).
- `results/type_table.csv` -- per-type table (word, count, rank, fold, features).
- `results/oof_predictions_*.npz` -- out-of-fold predictions for each of the 8
  design cells (one file per cell).
- `logs/full.stdout` and `logs/run_results.log` -- stdout and structured log from
  the full run.
- `.aii/manifest.yaml` -- experiment manifest (not needed to reproduce).

## How to run

### Full run

```bash
uv venv --python 3.12 scratch/.venv
source scratch/.venv/bin/activate
uv pip install sentencepiece numpy scipy scikit-learn pandas loguru pyarrow huggingface_hub
python method.py
```

The script downloads WikiText-103 raw parquet files at startup (from the
Salesforce/wikitext dataset on Hugging Face Hub), trains tokenizers, fits models,
and writes all outputs to `results/`. The full run takes about 2.5 hours on a
machine with 2 BLAS threads.

### Stage-1 check (fast sanity run)

```bash
python method.py --out-dir scratch/stage1 --sizes 1 --vocabs 8000 --learners ridge --boot 100 --type-subset 50000
```

This runs a reduced version on 1 MB of training text, one vocabulary size, one
learner, 100 bootstrap resamples, and a 50,000-type subset. It finishes in a few
minutes and is meant only to check that the pipeline runs without error. Do not
use its numbers as results.

## Restoring removed files

Two directories are marked as deleted in `.aii/manifest.yaml` because they can
be regenerated.

The `scratch/` folder holds the WikiText-103 raw train shards (about 300 MB
downloaded from the Hugging Face dataset `Salesforce/wikitext`, config
`wikitext-103-raw-v1`, train split only), the trained tokenizer models, and a
Python virtual environment. The script `method.py` downloads the train data
automatically when the files are missing. To restore the folder, create the
environment and run the script:

```bash
uv venv --python 3.12 scratch/.venv
uv pip install sentencepiece numpy scipy scikit-learn pandas loguru pyarrow huggingface_hub
scratch/.venv/bin/python method.py
```

The `__pycache__/` directory holds Python bytecode. It is not needed to run the
code. To restore it explicitly:

```bash
python3 -m py_compile method.py
```

Python also recreates the bytecode cache on any import.

The `results/` directory is kept on the run volume and published as-is.
