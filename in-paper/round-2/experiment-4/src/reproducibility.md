# Reproducing the tokenizer-type word-frequency experiment

## 1. Getting the artifact

This folder is one directory of a public GitHub repository. Clone the
repository and change into this folder. All paths below are relative to it.

## 2. System and Python

The run used Python 3.12.14 on Ubuntu. Install uv (see
https://github.com/astral-sh/uv), then create a virtual environment and
install the pinned dependencies.

```bash
uv venv .venv
VIRTUAL_ENV=.venv uv pip install \
  attrs==26.1.0 cloudpickle==3.1.3 joblib==1.6.0 jsonschema==4.26.0 \
  jsonschema-specifications==2025.9.1 loguru==0.8.0 narwhals==2.31.0 \
  numpy==2.5.5 pyarrow==27.0.0 referencing==0.37.0 rpds-py==2026.9.1 \
  scikit-learn==1.10.0 scipy==1.18.1 sentencepiece==0.2.3 \
  threadpoolctl==3.8.0 typing-extensions==4.16.0
```

These are the exact versions recorded in `pyproject.toml`.

## 3. Data

The experiment uses the WikiText-103 raw train split (Salesforce/wikitext on
Hugging Face, CC BY-SA 4.0 licence). The corpus consists of two Parquet
shards. `restore.sh` downloads them from
`https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1/`
into `scratch/data/`. No API keys, no environment variables, and no
user-uploaded files are needed.

## 4. Running the experiment

**Full run.** From the folder root:

```bash
bash restore.sh
```

`restore.sh` downloads the two Parquet shards into `scratch/data/`, then
calls `method.py`. That script counts word types (lowercase runs of at least
two letters with corpus count at least 3), writes tokenizer training text
under `scratch/text/`, trains 64 SentencePiece models (2 halves, 2 sizes,
4 vocabularies, 2 tokenizer types) under `scratch/models/`, computes letter
scores from an order-5 interpolated character model with absolute
discounting, fits ridge and histogram gradient boosting learners, runs a
2000-resample paired bootstrap over held-out rare types, and writes all
results to `results/`.

**Quick check.**

```bash
.venv/bin/python method.py --mini
```

This runs one half, 10 MB of text, vocabulary 8000, 200 bootstrap resamples,
and writes `results/mini_check.json`.

**Re-derivation check.**

```bash
.venv/bin/python audit/rederive.py
```

**Seeds.** The type split uses `RandomState(0)`. Out-of-fold assignment for
the character model uses `RandomState(1)`. Random-cut baselines use seeds 0
through 4. Inner learner selection uses `RandomState(2)`. Bootstrap seeds are
derived from the cell index.

**Hardware.** The run used a 2-vCPU shared CPU machine with 16 GB RAM and no
GPU. Total runtime was about 28 minutes for the full 16-cell grid after the
initial 10 MB cells. The full grid ran in one process per pass with cached
SentencePiece models.

**Passes.** The run was executed in two passes. In the first pass, the 10 MB
unigram model at 32k vocabulary could not reach the requested size with the
hard vocabulary limit, so a second pass retrained that model without the hard
limit (realised vocabulary 22,443 pieces). A mini-run result was discarded
and recomputed.

## 5. Outputs

Results written by the full run:

- `results/method_out.json` contains the 16-cell table, the decision,
  per-half Spearman values, realised vocabulary sizes, and deviations. The
  headline result is the field `metadata.decision`, which is NULL (the
  decision rule was not met). One of 16 cells passes: 50 MB, vocabulary
  32,000, ridge, +0.0297 with a 95 percent bootstrap interval of +0.0260 to
  +0.0332. Files `results/full_method_out.json`,
  `results/mini_method_out.json`, and `results/preview_method_out.json` are
  shortened views.
- `results/config_and_decision_rule.json` records the configuration and the
  decision rule, written before scoring.
- `results/predictions_<size>_<vocab>_h<half>.npz` files hold per-word
  predictions for each held-out rare type set.

The `scratch/` directory (tokenizer text, trained models, caches) is not
committed to the repository. To regenerate it:

```bash
bash restore.sh
```

## 6. Deviations from the plan

- Held-out type removal covers only rare held-out types (rank above 1000),
  not all held-out types. Removing common function words would have discarded
  about 45 percent of the training text.
- The 10 MB unigram model at 32k vocabulary realised 22,443 pieces because
  the requested size was not reachable on that text.
- The bootstrap uses a rank-once approximation: ranks are computed on the
  full held-out set and then gathered per resample. Point estimates use exact
  Spearman.
- The character model uses absolute discounting with order-5 interpolation,
  not modified Kneser-Ney.
- No figure was produced.

## 7. Limitations

- Bootstrap confidence intervals cover item resampling only. They do not
  cover variation from the corpus split, the tokenizer training, or the
  learner initialisation.
- The design uses one split of types into halves and trains one tokenizer per
  setting. Variation across splits and tokenizer seeds is not measured.
