# Reproducing the tokenizer and word-frequency results

This folder is one artifact of a public repository. Everything below is relative to this folder. No API keys, no GPU, no uploaded input files are needed.

## 1. Getting the artifact

Clone the repository that holds this folder, then enter the folder:

```bash
git clone <repository-url> repo
cd repo/<this-artifact-folder>
```

## 2. System and Python

- Ubuntu 22.04 or 24.04 on x86-64 (the full run was made on Linux 6.8, x86-64, glibc 2.36).
- Python 3.12 (3.12.14 was used). Install `uv` (https://docs.astral.sh/uv/).
- No compiler, CUDA, or Docker is needed; all packages ship wheels.

Create the environment with the pinned versions in `pyproject.toml` (generated from the environment that was used, including matplotlib 3.11.2 for the slide figure):

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -r pyproject.toml
```

The exact versions used are also listed in `results/requirements_freeze.txt`. The key ones: numpy 2.5.5, scipy 1.18.1, scikit-learn 1.10.0, sentencepiece 0.2.3, pyarrow 27.0.0, datasets 5.2.0, matplotlib 3.11.2.

`restore.sh` does the same environment setup and also downloads the data (step 3).

## 3. Data and downloads

No environment variables or keys are required.

- **WikiText-103 raw** (Salesforce/wikitext, config `wikitext-103-raw-v1`, CC BY-SA). Run `./restore.sh`, which downloads the parquet files with `huggingface_hub` into `data/wikitext103/`. About 300 MB. The downloaded folder is removed after the round and is re-created this way. To keep every file under the 100 MB publishing limit, the two original training shards were split by row into four parts (`train-00000-of-00002_part1.parquet`, `..._part2.parquet`, and the same for shard 00001). Their text is identical row for row to the originals, and `method.py` reads every `*.parquet` file in the folder, so the counts are the same (218,744 types). A reader who downloads the originals with `restore.sh` gets the same counts.
- **Tokenizer corpus** `data/tok_corpus.txt` (about 41 MB, 54 public-domain Project Gutenberg books). It is kept in the repository. If it is missing, rebuild it with `.venv/bin/python fetch_gutenberg.py`; the list of Gutenberg IDs is in that script. The Gutenberg texts can change over time, so a rebuilt corpus may differ slightly from the one used here.
- **Trained tokenizers** in `tokenizers/` (BPE and unigram, vocabulary 8000 and 16000) are kept. To retrain them, delete `tokenizers/*.model` and `tokenizers/*.vocab`; `method.py` retrains them with the fixed settings (see step 4).

No user-supplied files were used. The run's upload folder was not read as data.

## 4. Commands, in order

All commands are run from this folder. `uv run method.py --pilot` was verified to complete (it resolves the pinned packages from the package index, so it needs network access the first time); the full run was executed as `.venv/bin/python method.py`. Seeds: 0 for sentencepiece and for the analysis; 10000+s, 20000+s, 30000+s and 40000+100s+V for the split, inner-validation, fold and bootstrap generators (s = split 0 to 4).

```bash
./restore.sh                               # environment, WikiText-103 raw, tokenizer corpus (if missing)
.venv/bin/python tests.py                  # unit checks: segmentation, Kneser-Ney normalisation, fold leakage
.venv/bin/python method.py --pilot         # 2000-type check, about 1.5 minutes; writes results/method_out_pilot.json
.venv/bin/python method.py                 # full grid; about 43 minutes; writes results/method_out.json and results/run.log
.venv/bin/python make_tables.py            # writes results/results.md from results/method_out.json

.venv/bin/python make_card_figure.py       # writes card/figure.png
.venv/bin/python audit_check.py            # independent re-derivation of headline numbers (see section 6)
```

What `method.py` does on a full run: counts words over the three WikiText-103 splits; trains four sentencepiece models (`tokenizers/`, `results/tokenizer_train.log` is the log from our run); segments each type; runs five random halves of the types; fits a cross-fitted interpolated Kneser-Ney 5-gram character model; fits histogram gradient boosting for each predictor on the training half (grid chosen on an inner 20% split); scores the held-out half; and computes Spearman, Pearson, MAE, partial Spearman, a 2000-resample bootstrap of held-out rare-band types, and the two pre-registered decision rules.

Hardware used: one shared Linux host (x86-64, shared with other jobs, no GPU). Peak memory was not measured. Wall-clock: 2553 s for the full run.

## 5. What a reader should get

- `method_out.json` and `full_method_out.json` (identical; schema exp_gen_sol_out, validated with the aii-json validator). `datasets[0].examples` holds one example per held-out word type of split 0 (109,372 examples) with the text of the type, its count and rank, and each held-out prediction as `predict_*` strings (length only, character model, character plus boundary gaps and random-gap control, for BPE and unigram at both vocabulary sizes). The top-level `metadata` holds `config`, `per_cell` (every predictor, tokenizer, vocabulary size and split), `statistics_per_split` (paired differences with bootstrap intervals), `decisions`, `deviations` and `sanity_checks`. `mini_method_out.json` (first three examples) and `preview_method_out.json` (first three examples, strings cut to 200 characters) are for quick inspection.
- `results/results.md`: tables per vocabulary size. Headline values to expect (rare-band Spearman, mean over five splits):
  - Unigram minus BPE boundary effect: +0.0046 (vocabulary 8000), +0.0094 (vocabulary 16000). Pre-registered threshold 0.02: not met, so the main hypothesis is disconfirmed.
  - Token count only minus boundary model: about -0.09 to -0.13 (the boundary model is better); direction-3 rule: token count does not survive.
  - Real boundaries minus random boundaries: +0.0008 to +0.0011 (BPE), +0.0028 to +0.0031 (unigram).
- `card/figure.png`: slide figure of the same numbers.

Expected from a rerun on the same inputs: all numbers should match to the printed precision, because all random generators are seeded. A rerun that changes the tokenizer corpus will change the numbers; the realised vocabulary sizes and the band sizes should not.

## 6. Audit of headline numbers

`audit_check.py` recomputes the three differences from the per-cell rows (a different code path from the one that wrote the statistics block) and matches the stored split-0 values to four decimals. It also recounts WikiText-103 with an independent tokenisation and checks the rare-band length correlation with ln(count) (-0.057 against -0.058 stored) and a placebo with permuted counts (-0.002). The model-level placebo (permuted labels through the full pipeline) was not run, because the per-type predictions are not saved; see the limitations in `README.md`.

## 7. Deviations from the plan

See `README.md`, section "Deviations from the plan". In short: tokenizer corpus about 41 MB; gap vector padded to 24 columns; 4-setting learning-rate and iteration grid; early stopping off; the bootstrap ranks the held-out rare band once instead of inside each resample; same-corpus sensitivity arm not run.
