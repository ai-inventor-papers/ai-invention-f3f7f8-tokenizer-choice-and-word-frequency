# Tokenizer boundary features and character n-gram word-frequency prediction

## What this does

A character-level 5-gram model predicts word frequency from letter sequences alone. This experiment asks how much adding tokenizer boundary information improves that prediction, and whether the improvement differs between BPE and unigram sentencepiece tokenizers. The target is WikiText-103 raw (218,744 word types: lowercased ASCII letter runs of length 2 or more, each seen at least 3 times). Tokenizers are trained on an out-of-domain corpus of 54 public-domain Project Gutenberg books (about 41 MB), so they cannot copy Wikipedia counts. Full reproduction steps are in `reproducibility.md`.

## Question and answer

**How does the choice of tokenizer (BPE vs unigram LM) change how well a character 5-gram baseline predicts English word frequency, measured as the increment from tokenizer boundary features?**

The character model alone uses no tokenizer; the tokenizer enters only through boundary features added to it. Unigram boundaries raised the rare-band Spearman correlation by 0.005 more than BPE boundaries at vocabulary size 8000, and by 0.009 more at 16000. Both differences had 95% bootstrap intervals that excluded zero in all five splits, so the effect is real and always favours unigram. It fell below the pre-registered 0.02 margin at both vocabulary sizes, so the main hypothesis is disconfirmed by the size criterion. Real boundaries beat matched random boundaries by only 0.001 to 0.003.

**Does token count alone match the boundary model on rare words?** No. The boundary model beat the number of pieces alone by about 0.09 to 0.13 Spearman points across all four tokenizer and vocabulary combinations, with every split interval excluding zero. Character features supply most of this gap (character-only Spearman is 0.349 on rare words, against 0.25 to 0.30 for the number of pieces alone).

## Layout

- `method.py` -- full experiment (stages, arms, metrics, bootstrap, decisions); writes the output JSON files
- `tests.py` -- unit checks (segmentation, Kneser-Ney normalisation, fold leakage)
- `fetch_gutenberg.py` -- builds `data/tok_corpus.txt` from Project Gutenberg IDs
- `make_tables.py` -- renders `results/results.md` from `results/method_out.json`
- `make_card_figure.py` -- renders `card/figure.png` (slide figure)
- `audit_check.py` -- independent re-derivation of headline numbers and a placebo check
- `restore.sh` -- rebuilds `.venv`, `data/wikitext103` and `data/tok_corpus.txt` when missing
- `pyproject.toml` -- pinned dependencies; `reproducibility.md` -- step-by-step reproduction
- `method_out.json`, `full_method_out.json` -- results in the exp_gen_sol_out datasets layout (examples are the held-out word types of split 0; statistics under `metadata`)
- `mini_method_out.json`, `preview_method_out.json` -- first three examples, the preview with strings cut to 200 characters
- `data/wikitext103/` -- WikiText-103 raw parquet files, split into four row-halves of the two original training shards (see `reproducibility.md`)
- `data/tok_corpus.txt` -- tokenizer training corpus (kept)
- `tokenizers/` -- trained sentencepiece models and vocabularies (BPE and unigram at 8000 and 16000)
- `results/method_out.json` -- same content as the root `method_out.json`
- `results/results.md` -- result tables per vocabulary size
- `results/run.log`, `results/tokenizer_train.log`, `results/pilot.log` -- run logs
- `results/method_out_pilot.json` -- pilot output (2000 types)
- `.aii/manifest.yaml` -- retention decisions for heavy paths

## How to run

Requires Python 3.12 and the pinned packages in `pyproject.toml`.

```bash
./restore.sh                         # environment and data, if missing
.venv/bin/python tests.py            # unit checks
uv run method.py --pilot             # 2000-type check, about 1.5 minutes
.venv/bin/python method.py           # full grid, about 45 minutes
.venv/bin/python make_tables.py      # tables from the saved JSON
.venv/bin/python audit_check.py      # independent re-derivation of headline numbers
```

## Results summary

Detailed tables are in `results/results.md`. The character 5-gram model alone reached Spearman 0.349 on rare words (rank above 1000), against 0.059 for word length. Adding the number of pieces raised the best arm to 0.384 (BPE, 16000) and 0.391 (unigram, 16000). Boundary gap features added a further 0.001 (BPE) to 0.003 (unigram) beyond the number of pieces plus characters. The partial Spearman of the boundary arm given the number of pieces was 0.24 to 0.29.

## Deviations from the plan

- Tokenizer corpus is about 41 MB, not the planned 50 MB.
- Gap vector padded to the longest type (24 columns) instead of 15, to keep every boundary position.
- Hyperparameter grid has 4 settings (learning rate 0.05 and 0.1 times max_iter 200 and 500) per the pseudocode.
- Early stopping is off in HistGradientBoostingRegressor.
- The Kneser-Ney unit check tests conditional normalisation, not string-mass normalisation.
- Common-band statistics are point estimates (no bootstrap intervals for the common band).
- The same-corpus sensitivity arm was not run.
- The bootstrap uses a rank-once approximation (ranks taken over the full rare band, then resampled).
- The WikiText-103 training shards are stored as four row-halves so that each file stays under 100 MB; the rows are identical to the originals.

## Limitations

- English only, on WikiText-103.
- Two vocabulary sizes (8000 and 16000).
- No gold morphological segmentation, so tokenizer boundary quality is not measured directly.
- One learner (HistGradientBoostingRegressor) with a small hyperparameter grid.
- Tokenizers are out of domain for Wikipedia words, which shrinks any tokenizer-specific effect and makes a null result less informative about in-domain tokenizers.
- The bootstrap covers held-out types only, not training-split or tokenizer-corpus variance.
- A confidence interval that covers zero is not evidence of no difference.
- The rank-once bootstrap is an approximation.
- The pilot (2000 types) tested code only.

## Restoring removed files

Two heavy paths are removed after the round and can be rebuilt.

| Path | Restore command |
|---|---|
| `.venv/` | `./restore.sh` (creates the virtual environment and installs the pinned dependencies) |
| `data/wikitext103/` | `./restore.sh` (downloads Salesforce/wikitext raw parquet via huggingface_hub; the originals have the same rows as the split parts) |

The tokenizer corpus `data/tok_corpus.txt` is kept in the repository but can be rebuilt with `.venv/bin/python fetch_gutenberg.py` if missing; `restore.sh` runs this step automatically when the file is absent.
