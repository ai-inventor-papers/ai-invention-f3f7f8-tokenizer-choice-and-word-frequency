# Does tokenizer choice change character-model word-frequency prediction?

This experiment asks how the choice of subword tokenizer (BPE or unigram language-model tokenizer) affects a small character n-gram language model that predicts English word frequencies. The corpus is the WikiText-103 raw train split (about 83.7 million words, 29,445 articles). Articles are split 50/50 into half A (tokenizer training and token counting) and half B (word-frequency targets). An interpolated Kneser-Ney character 6-gram with ridge regression serves as the baseline. Eight tokenizer cells (two algorithms times four vocabulary sizes) add boundary features to this baseline. A random segmentation control replaces learned boundaries with uniformly random cut points that keep the same piece count per word.

The boundary features raise the Spearman rank correlation on rare test types (rank above 1000) from 0.348 to between 0.363 and 0.484, depending on the cell. The random segmentation control matches this gain in every cell, so the improvement is carried by piece count, not by where the boundaries fall. Under the pre-registered rules this counts as frequency re-encoding, not a segmentation effect.

## Repository layout

    method.py                  Full pipeline (all conditions, bootstrap, permutation test)
    method_out.json            All reported numbers
    results/mini/              1M-word end-to-end check outputs
    results/cells/*.json       Per-cell outputs (8 files)
    results/raw/               Per-test-type predictions (.npz), bootstrap arrays (.npy), types_with_split.tsv (word, count, rank, band, split)
    splits/                    Article split, type split, type table
    tokenizers/                8 SentencePiece models, vocab files, training times
    logs/                      Run and check logs
    restore.sh                 Script to rebuild removed directories
    .aii/manifest.yaml         Experiment manifest

## How to run

End-to-end mini check (about 5 minutes, 1M words):

    .venv/bin/python method.py --mini

Full run (about 50 minutes on 4 workers):

    .venv/bin/python method.py

Both commands write results to method_out.json and the results/ directory.

## Results

Baseline Spearman rank correlation on rare test types (band T, rank above 1000): 0.348.

| Tokenizer | Vocab size | Alignment R-sq | Gain G [95% CI] | Control C [95% CI] | With boundaries | Tokens only |
|---|---|---|---|---|---|---|
| BPE | 4,000 | 0.998 | 0.018 [0.016, 0.021] | 0.020 [0.017, 0.022] | 0.366 | 0.261 |
| BPE | 8,000 | 0.997 | 0.030 [0.028, 0.033] | 0.031 [0.029, 0.034] | 0.378 | 0.291 |
| BPE | 16,000 | 0.993 | 0.060 [0.057, 0.063] | 0.059 [0.056, 0.062] | 0.408 | 0.344 |
| BPE | 32,000 | 0.991 | 0.124 [0.120, 0.127] | 0.121 [0.117, 0.125] | 0.472 | 0.442 |
| Unigram | 4,000 | 0.997 | 0.015 [0.013, 0.017] | 0.018 [0.015, 0.020] | 0.363 | 0.241 |
| Unigram | 8,000 | 0.994 | 0.034 [0.032, 0.037] | 0.036 [0.034, 0.039] | 0.382 | 0.292 |
| Unigram | 16,000 | 0.994 | 0.075 [0.072, 0.078] | 0.074 [0.071, 0.078] | 0.423 | 0.365 |
| Unigram | 32,000 | 0.995 | 0.136 [0.132, 0.139] | 0.132 [0.129, 0.136] | 0.484 | 0.464 |

Gain G is the Spearman difference between the boundary-augmented condition and the baseline on rare test types. Control C is the same difference for the random segmentation control (5 random seeds, averaged). "With boundaries" and "Tokens only" are the Spearman correlations for those conditions on rare test types. Bootstrap 95% confidence intervals are from 1,000 resamples stratified by frequency band.

The pre-registered primary statistic, the Spearman rank correlation across all 8 cells between alignment R-squared and gain G, is -0.714 (exact permutation test, two-sided p = 0.058). The rank order of G did not change across all 1,000 bootstrap resamples.

## Interpretation

The boundary gain and the random segmentation control overlap in all 8 cells. The improvement therefore does not depend on where the tokenizer places boundaries. It is carried by piece count, which is itself a frequency proxy because frequent words receive fewer pieces. At vocabulary size 32,000 the tokens-per-word-only condition reaches Spearman 0.442 to 0.464, compared with 0.472 to 0.484 for the full boundary condition.

The pre-registered confirmation condition (gain exceeds control, positive alignment-to-gain correlation) is not met. The disconfirmation condition (negative correlation sign within both tokenizer types) is met: BPE rho = -1.0 and unigram rho = -0.4 across 4 cells each. The alignment R-squared varies by only 0.0065 across cells, below the 0.01 identifiability threshold. The 8-cell correlation is therefore confounded with vocabulary size and is not identifiable at this design size.

These results are from English Wikipedia text only, one corpus, 8 cells, with no 12-cell extension.

## Deviations from plan

- The character model uses single-discount interpolated Kneser-Ney smoothing, not the three-discount modified variant.
- The Kneser-Ney order is 6, chosen by tuning on a 10% dev split of train types. The plan called for order around 5.
- The validation split is unused.
- SentencePiece training aborted when called from forked workers, so subprocess workers replaced the process pool.
- SentencePiece training was not explicitly seeded.
- No figure was produced.

## Restoring removed files

The directories `.venv/`, `scratch/` and `__pycache__/` are removed after the round to save space.

To restore the Python environment:

    uv venv .venv && uv pip install --python .venv/bin/python sentencepiece numpy scipy datasets pandas pyarrow

To restore `scratch/` (downloads WikiText-103 shards from the Hugging Face Hub and rebuilds intermediates):

    bash restore.sh

To restore `__pycache__/`, run the command below; Python also recreates it on the next import.

    python -m py_compile method.py

A full rerun after restoring both:

    .venv/bin/python method.py

This takes about 50 minutes on 4 workers.
