# Reproducing the tokenizer and word-frequency results

This folder is one artifact of a public GitHub repository. Clone the repository, then `cd` into this folder. Every path below is relative to this folder; the code anchors all paths on its own location.

## 1. Environment

- Operating system used for the run: Linux (x86_64, Ubuntu-compatible). The run used 4 worker processes; no GPU is used anywhere. Peak memory of a cell worker was a few GB.
- Python: 3.12 (the run used 3.12.14). `uv` is needed to create the environment (the run used uv 0.6.14).
- Create the environment with the pinned versions:

```
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
```

`requirements.lock.txt` is the exact output of `uv pip freeze` from the environment used for the run. `pyproject.toml` lists the same packages with `==` pins. The pinned packages include `sentencepiece==0.2.3`, `numpy==2.5.5`, `scipy==1.18.1`, `pandas==3.1.2`, `datasets==5.2.0` and `pyarrow==27.0.0`.

Environment variables: none are needed. No API keys are used and no paid service is called.

## 2. Data

The input is the public WikiText-103 raw training split from the Hugging Face dataset `Salesforce/wikitext` (config `wikitext-103-raw-v1`), licence CC BY-SA 3.0. The two training shards are `train-00000-of-00002.parquet` and `train-00001-of-00002.parquet`. They are placed in `scratch/wt103/`, which is not in the published repository. Download them with:

```
bash restore.sh
```

`restore.sh` also creates `.venv/` from `requirements.lock.txt` if it is missing. No user-uploaded data is used.

## 3. Commands, in order

All commands run from this folder.

1. Quick end-to-end check on 1M words (about 5 minutes on the run's machine):

```
.venv/bin/python method.py --mini
```

It writes `results/mini/mini_method_out.json`, `logs/mini_checks.log` and `logs/mini_run.log`.

2. Full run (about 50 minutes on 4 workers):

```
.venv/bin/python method.py
```

The run uses seed 0 everywhere. It trains 8 SentencePiece models in a spawned child process (BPE and unigram, vocabulary targets 4000, 8000, 16000, 32000; `num_threads=4`), then runs one child process per cell (at most 4 at a time) for the alignment statistic and the three feature conditions, then one child process per cell for the 1000-resample paired bootstrap. Child processes are used because forked workers aborted when SentencePiece had run in the parent. The run writes `method_out.json`, `logs/run.log`, `logs/checks.log`, the per-cell worker logs in `logs/`, the tokenizer models in `tokenizers/`, and the split files in `splits/`.

3. Write the schema-form output (no recomputation; reads the saved result object):

```
.venv/bin/python method.py --finalize
```

`method_out.json` is then in the exp_gen_sol_out layout: one dataset group with 99,359 examples, one per held-out test word type. Each example has the word as `input`, its log10 count as `output`, and `predict_*` fields with each method's prediction (baseline, and for each of the 8 cells the boundary `_bnd`, tokens-per-word `_tpw` and random-control `_ctl` predictions, rounded to 3 decimals). The complete result object, with cells and statistics, is under `metadata.result`. The predictions are read from `results/raw/`, the saved outputs of the full run; no value is estimated. Mini and preview variants come from the aii-json formatter:

```
python3 /ai-inventor/.claude/skills/aii-json/scripts/aii_json_format_mini_preview.py --format exp_gen_sol_out --input method_out.json
```

Validation: `aii_json_validate_schema.py --format exp_gen_sol_out --file method_out.json` passes for the full, mini and preview files. The formatter writes the full copy indented (157 MB), which exceeds the limit, so `full_method_out.json` is copied from the compact `method_out.json` afterwards.

4. Independent re-derivation of the headline numbers, with a shuffled-label placebo check:

```
.venv/bin/python results/audit/rederive.py > results/audit/rederive_output.json
```

It reads `results/raw/` and `results/cells/` directly, uses scipy's `spearmanr`, and enumerates all 8! orderings for the primary test. Its output matches `method_out.json`.

## 4. Hardware and runtime of the run

- Machine: Linux host with many shared cores; the pipeline used 4 worker processes plus the main process. No GPU, no Apple silicon, no CUDA.
- Tokenizer training: about 3 s per BPE model, 30 to 42 s per unigram model.
- Per cell alignment and features: 400 to 500 s per cell with 4 running in parallel.
- Bootstrap: about 1,870 s for all 8 cells.
- Total full run: about 50 minutes.

## 5. Which outputs to expect, and where they appear

- `method_out.json` (full; schema form), `full_method_out.json` (byte-identical copy of `method_out.json`, about 84 MB, under the 100 MB limit), `mini_method_out.json` and `preview_method_out.json` (shortened views). Key fields, all under `metadata.result`:
  - `cells`: for each of the 8 tokenizer cells, the alignment exponent and R squared, Spearman in the rare band for each condition, the rare gain G, the random-control gain C, and the bootstrap 95% intervals.
  - `primary`: the 8-cell Spearman between R squared and G (-0.714), its exact permutation p (one-sided 0.977, two-sided 0.058), and the propagated interval (degenerate at -0.714).
  - `secondary`: within-tokenizer correlations (BPE -1.0, unigram -0.4) and the partial correlation given log vocabulary size (+0.40).
  - `sensitivity`: 8-cell Spearman with rank cuts 500 (-0.714) and 2000 (-0.643).
  - `baseline_a`: baseline Spearman in the rare band (0.348) and overall (0.354).
  - `config`: frozen Kneser-Ney order 6 and discount 0.9, ridge alpha 10.
- `results/raw/`: per-test-type predictions for each cell (`*.npz`), the baseline predictions, bootstrap arrays (`*.npy`), and `types_with_split.tsv`.
- `results/notes.md` and `README.md`: the text version of the results, and the design and limits.
- `logs/checks.log`: the automated checks (round-trip, power-law recovery, KN sanity, baseline sanity, bootstrap and permutation counts, leakage). All pass in the full run.
- `results/audit/rederive_output.json`: the independent re-derivation and placebo results.

The numbers appear in `README.md` (results table) and `results/notes.md` (findings).

## 6. Known differences from the plan

- Single-discount interpolated Kneser-Ney instead of the modified three-discount variant.
- Kneser-Ney order 6 was chosen by dev tuning (plan said about 5).
- The validation split was not used.
- SentencePiece was not explicitly seeded (the `random_seed` option is not accepted by this SentencePiece version).
- No figure was produced.
