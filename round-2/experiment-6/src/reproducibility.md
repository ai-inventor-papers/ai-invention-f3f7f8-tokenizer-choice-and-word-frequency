# Reproducibility

## Getting the artifact

This folder is one folder of a public GitHub repository. Clone the repository and change into this folder. All paths below are relative to it.

## System and Python

The run used Ubuntu (any recent LTS works), Python 3.12, and the uv package manager. Create the environment and install dependencies as follows.

```bash
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -r pyproject.toml
```

The file pyproject.toml pins every package to the exact version the run used, taken from the environment's freeze. Some listed packages (for example huggingface-hub, httpx2) are not imported by method.py and can be dropped; they are transitive dependencies that were present in the environment at run time.

## Data and keys

The only download is WikiText-103 raw (Hugging Face dataset Salesforce/wikitext, configuration wikitext-103-raw-v1, train split, licensed CC BY-SA 3.0). The script method.py fetches it automatically into scratch/wikitext via huggingface_hub snapshot_download. No API key and no environment variables are required. No user-uploaded inputs were used.

## Exact commands

### Full run

```bash
uv run python method.py
```

The defaults are `--out-dir results --sizes 10,50 --vocabs 8000,16000 --learners ridge,hgb --boot 2000 --seed 0 --tok-cap 2000000 --type-subset 0`.

### Quick check

A reduced run that finishes in minutes:

```bash
python method.py --out-dir scratch/stage1 --sizes 1 --vocabs 8000 --learners ridge --boot 100 --type-subset 50000
```

### Export only

```bash
uv run python method.py --export-only
```

Or equivalently `scratch/.venv/bin/python method.py --export-only`. This rebuilds full_method_out.json from the saved results (results/type_table.csv, results/oof_predictions_10MB_v8000_ridge.npz, and results/method_out.json) without re-running the model fitting or the bootstrap. It writes one example per word type (218,224 total) in the datasets layout of the aii-json exp_gen_sol_out schema, with the analysis summary under top-level metadata. Per-example predictions are given for the headline cell 10MB_v8000_ridge only (arms A1u, A2, A1b, A3, P). The other seven cells' predictions stay in results/oof_predictions_<cell>.npz.

The export-only path was run after the schema change. The full model fitting was not re-run for that change, because the saved outputs are unchanged.

### Run environment

The script pins BLAS and OpenMP threads to 2 internally (OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS, all set at the top of method.py). The full run took about 2.5 hours on a Linux host. Peak memory was a few GB. No GPU is needed.

### Seeds

The split seed is 0. Random-cut boundary seeds are 0 through 4. Placebo permutation seeds are 0, 1, and 2. SentencePiece's own sampling seed is internal in this build and is not exposed as a parameter.

## Outputs and where they appear

The full run writes the following files.

- `results/method_out.json` contains all numbers, the decision, and the deviations. The primary contrast is `contrasts.overall.D_gain_unigram_minus_bpe` per cell.
- `results/checks.json` contains integrity checks (fold disjointness, boundary-vector consistency, test-type leakage counts).
- `results/text_stats.json` contains corpus and segment statistics per fold and size.
- `results/type_table.csv` lists every word type with its count, ln_count, rank, band, and fold.
- `results/oof_predictions_<cell>.npz` stores out-of-fold predictions per cell. Each file holds arrays A0, A1u, A1b, A2, A3, A4, A5, A6u, A6b, P, plus y, fold, and common.

Three variant JSON files appear in the top-level folder.

- `full_method_out.json` (52 MB, exp_gen_sol_out layout, passes schema validation).
- `mini_method_out.json` (first three examples, validates).
- `preview_method_out.json` (first three examples with strings truncated to 200 characters, validates).

The mini and preview files were made with the aii-json formatter (aii_json_format_mini_preview.py --format exp_gen_sol_out). The file results/method_out.json is the analysis summary kept in the results folder.

The primary decision that the paper reads is in results/method_out.json.

## Independent re-derivation

The script scratch/audit.py recomputes the point estimate of the primary contrast from the results/oof_predictions_*.npz files using scipy.stats.spearmanr (a different code path from the pipeline). It also runs a shuffled-label placebo. The point estimates match the pipeline to the fourth decimal place, and the placebo values are within plus or minus 0.001 of zero. Bootstrap intervals were not re-derived independently. The scratch/ directory is regenerable and not published.

## Deviations

These are the entries in the "deviations" field of results/method_out.json, copied verbatim.

1. HistGradientBoostingRegressor uses one fixed setting (learning_rate 0.1, max_iter 200, max_leaf_nodes 31) and no inner grid search (fallback cut 1 of the plan, for CPU budget).
2. Random-cut and placebo arms: predictions are averaged across seeds; Spearman is computed on the averaged predictions.
3. Type-level training: each training-fold word type is counted once in the character model.
4. Tokenizer text and training are lowercased, so the tokenizers see the same case-folded letter runs as the word types.
5. Per-algorithm piece-count baseline: A1 and A6 use each tokenizer's own piece count; boundary gains are measured against it.
6. SentencePiece trainer exposes no random_seed option in this build; the sampling seed is set via seed_sentencepiece_size and shuffle_input_sentence, with SentencePiece's internal seed.

## Known discrepancy

The rare-band Spearman of the ridge learner at 10 MB, 8000 vocabulary is below the range from an earlier round. This discrepancy is unresolved.
