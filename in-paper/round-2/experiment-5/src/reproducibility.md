# Reproducing the experiment

Step-by-step instructions for rerunning the full pipeline and verifying the headline result.

## Getting the artifact

Clone the public GitHub repository that contains this experiment and change into the experiment folder:

```bash
cd in-paper/round-2/experiment-5/src
```

All commands below assume this folder is the working directory.

## System requirements

- Ubuntu (tested on 22.04 and later; other Linux distributions with glibc 2.35 or newer should work)
- Python 3.12.14
- uv (any recent version; used to create the virtual environment and install dependencies)
- About 16 GB of RAM
- No GPU required
- About 1 GB of free disk for the scratch directory
- Network access to Project Gutenberg (gutenberg.org) and Hugging Face (huggingface.co)

## Environment setup

Create a virtual environment and install the pinned dependencies from pyproject.toml:

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python .
```

This installs numpy, scipy, sentencepiece, loguru, pyarrow, jsonschema, requests and their transitive dependencies at the exact versions listed in pyproject.toml and locked in uv.lock.

## Data and keys

No API keys, tokens or environment variables are needed. All data is fetched at run time:

- The Project Gutenberg catalogue is downloaded from https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz, and individual book texts are fetched from gutenberg.org.
- The WikiText-103 raw dataset is downloaded from the Hugging Face dataset Salesforce/wikitext (no authentication token needed).

No user-supplied input files are required. A reader who already has a local copy of any input can place it under scratch/ and the pipeline will use it.

## Exact commands, in order

Run each command from the experiment folder.

1. Create the environment (if not already done):

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python .
```

2. Run the full pipeline:

```bash
uv run method.py
```

3. Run the independent verification:

```bash
uv run verify_headline.py
```

## Outputs and where they appear

After both steps finish, the root directory contains:

| File | Contents |
|---|---|
| `method_out.json` | Schema-form output. The metadata.analysis object holds the full analysis (reserve, overlap, Spearman values, bootstrap intervals, decision). The datasets array holds one example per rare-band type with predict_ fields. |
| `full_method_out.json` | Same content as method_out.json. |
| `mini_method_out.json` | First 3 examples from the dataset. |
| `preview_method_out.json` | First 3 examples with strings cut to 200 characters. |
| `scores_frozen_predictor.csv` | Every predictor-population row (out-of-fold) and every rare-band row, with observed log count and predicted columns for each condition. |
| `gutenberg_counts.json` | Gutenberg word types with count at least 3, with rank and count. |
| `reserve_ids.json` | The 50 reserve text ids and any failed downloads. |
| `verification.json` | Output of verify_headline.py: independent re-derivation of both headline contrasts, intervals, and placebo permutations (200 permuted rare-band label sets). |
| `logs/` | Run logs from method.py. |

Headline numbers appear at metadata.analysis.results and metadata.analysis.decision in method_out.json.

## Expected numbers

The headline result is **not confirmed**. Both vocabulary-size cells fail the decision rule.

- Unigram minus BPE on the boundary condition at vocabulary 8 000: -0.021, 95% interval [-0.030, -0.013].
- Unigram minus BPE on the boundary condition at vocabulary 16 000: -0.021, 95% interval [-0.031, -0.012].
- The decision rule required +0.02 and an interval entirely above zero in both cells. Neither cell passes.

These values appear in method_out.json under metadata.analysis.results and metadata.analysis.decision.

The independent re-derivation in verification.json reproduces both contrasts and intervals (-0.0214 [-0.0298, -0.0126] at 8 000 and -0.0211 [-0.0305, -0.0118] at 16 000). The placebo test with 200 permuted rare-band label sets per cell shows a mean difference near zero and standard deviation of about 0.005. No permuted draw reached +0.02 at either vocabulary size. One single permuted draw at 16 000 had an interval excluding zero (+0.010 [0.000, 0.020]), which shows that an interval alone is not a placebo-proof test and that the +0.02 bar is what fails the placebo.

## Run-to-run variation

A first full run of the same code gave unigram minus BPE of -0.023 [-0.032, -0.014] at vocabulary 8 000 and -0.018 [-0.028, -0.008] at vocabulary 16 000, with unigram boundary gain of -0.001 (8 000) and +0.003 (16 000). The second run gave -0.021 [-0.030, -0.013] and -0.021 [-0.031, -0.012]. BPE values moved by less than 0.002 between runs; unigram values moved by up to about 0.003. Sentencepiece training is not bit-reproducible at full scale in this environment (the sentencepiece build has no random_seed option, and the cause was not isolated). The 5-book configuration reproduced byte for byte. Both full runs gave the same decision. The reported numbers throughout are from the second run. Only two full runs were done, so the full distribution of tokenizer-training variance is not known.

## Deviations from the pre-registered plan

These match the limitations listed in the README:

- Only the 50 MB tokenizer-training-size cell was run. Sign stability across training sizes is untested.
- Only one learner (ridge regression) was used.
- The Gutenberg reserve is a new draw, not the earlier round's reserve.
- One tokenizer training run per cell. The sentencepiece build has no random_seed option, so tokenizer training is not explicitly seeded. Run-to-run variation is measured over two runs only.
- No gold morphological segmentation is available.
- Predictor-population words occur in the tokenizer's training text, while rare-band words were removed from it, so piece counts differ in meaning between the two populations.

## Runtime and hardware

The full pipeline took about 12 to 13 minutes on a shared Linux guest with 2 vCPU target. The verification step finishes in under a minute. No GPU is needed. No API keys are required. All data is fetched from Project Gutenberg and Hugging Face at run time, with no user-supplied inputs.
