## Get the artifact

This folder is one folder of a public GitHub repository. Clone the repository, then change into this folder.

```bash
cd in-paper/round-1/experiment-1/src
```

All commands below are run from inside this folder. All paths are relative to it.

## System and Python

The original run used Ubuntu Linux (kernel 6.8, 112 visible CPU cores, about 1 TB RAM). The main script is single-threaded except for SentencePiece training, which used 2 threads. A laptop with 16 GB RAM and 2 cores is enough, only slower.

Python 3.12.14 was used. uv 0.6.14 was installed. No GPU is needed. No API keys are needed. The only network access required is to the Hugging Face Hub (to download WikiText-103) and to www.gutenberg.org (for the reserve step).

## Environment

Create a virtual environment and install pinned dependencies.

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
```

requirements.txt pins all 41 packages at the exact versions used in the run, including numpy 2.5.5, scipy 1.18.1, scikit-learn 1.10.0, sentencepiece 0.2.3, datasets 5.2.0, loguru 0.8.0, and jsonschema 4.26.0. pyproject.toml carries the same pins in its dependencies list.

## Data and downloads

The WikiText-103 raw dataset (Salesforce/wikitext, config wikitext-103-raw-v1) is downloaded automatically by the datasets library on the first run. It is about 190 MB compressed. Its licence is CC BY-SA.

The Gutenberg reserve catalogue (pg_catalog.csv, about 21 MB) is downloaded automatically by the reserve script.

No user-uploaded files are needed. No model weights are downloaded.

## Commands in order

Run every command with the virtual environment's Python.

**(a) Smoke test** (about 25 seconds).

```bash
.venv/bin/python method.py --smoke --n-boot 50
```

A fast 2,000-type check. Writes output under scratch/smoke/.

**(b) Full run** (about 55 minutes in the original run, dominated by two bootstraps of 2,000 resamples each).

```bash
uv run method.py
```

Alternatively, `.venv/bin/python method.py`.

Writes results/ and logs/run.log. This is the main experiment.

**(c) Gutenberg reserve** (about 2 minutes).

```bash
.venv/bin/python gutenberg_reserve.py
```

Downloads 50 books. Writes results/gutenberg_ids.json and results/gutenberg_counts.tsv. The reserve corpus is counted but not scored.

**(d) Band-A diagnostic** (about 1 minute).

```bash
.venv/bin/python band_a_diagnostic.py
```

Writes results/band_a_diagnostic.txt.

**(e) Recheck headline** (about 1 minute).

```bash
.venv/bin/python recheck_headline.py
```

Reads full_method_out.json and writes results/recheck_headline.json.

**(f) Figures** (a few seconds each).

```bash
.venv/bin/python make_card_figure_spec.py
```

Reads method_out.json and writes card/card_spec.json. The slide figure (card/figure.png) and the forest plot (figures/fig_band_b_contrasts.png and .pdf) were rendered from their JSON specs using the aii-data-fig-gen tool, which is a separate utility not included in this repository. The shipped PNG and PDF files are the ones produced by that tool.

## Seeds

All random state is set explicitly and the run is deterministic.

- Split: RandomState(0) (numpy).
- Bootstrap: RandomState(0).
- Noise control: RandomState(123).
- Random-cut controls: RandomState(0) through RandomState(4).
- Recheck: numpy default_rng(12345).

Rerunning produces numbers identical to the values printed in method_out.json, to every decimal shown.

## Outputs and where they appear

- method_out.json: headline numbers, contrast table with intervals, decision.
- full_method_out.json: every TEST type (109,385 per vocabulary size, 218,770 types total) with its observed count and per-condition predictions for both vocabulary sizes, in the exp_gen_sol_out format; 69 MB. Random controls are seed 0 only (C3_s0, C4_s0); all five seeds are summarised in method_out.json.
- mini_method_out.json: the first 3 examples per dataset from full_method_out.json.
- preview_method_out.json: mini_method_out.json with strings cut to 200 characters.
- results/split.json and results/split.tsv: train/test word split.
- results/types.tsv: full type list.
- results/tok_corpus_rmTEST_stats.json and results/tok_corpus_rmTRAIN_stats.json: tokenizer corpus statistics.
- results/segmentations_bpe_8000.jsonl, results/segmentations_unigram_8000.jsonl, results/segmentations_bpe_16000.jsonl, results/segmentations_unigram_16000.jsonl: per-word piece segmentations.
- results/band_a_diagnostic.txt: band-A diagnostic output.
- results/recheck_headline.json: independent recheck with placebo.
- results/gutenberg_ids.json and results/gutenberg_counts.tsv: Gutenberg reserve data.
- figures/fig_band_b_contrasts.png and figures/fig_band_b_contrasts.pdf: forest plot.
- card/figure.png: slide figure.
- logs/run.log: full run log.

## Known deviations from the original plan

Tokenizers were cross-fitted (two corpora, one with test-half words removed, one with training-half words removed) instead of using a single corpus. The single-corpus version produced a train/test segmentation shift, so this change was made during the run.

The letter model's training-half scores are out-of-fold.

The vocabulary has 218,770 types, not the 60,000 to 100,000 estimated in the plan.

The band-A sanity check (letter model above zero on common words) failed with a value of -0.059. The file band_a_diagnostic.py diagnoses this failure.

The Gutenberg reserve corpus is downloaded and counted but not scored.

## Restoring large files

The folders scratch/ (about 650 MB, containing WikiText-103 raw text, tokenizer corpora, and SentencePiece models) and .venv/ are not in the repository. Restore them by running the environment setup in step 3 and the full run in step 5(b), which regenerate scratch/ from the downloaded data.
