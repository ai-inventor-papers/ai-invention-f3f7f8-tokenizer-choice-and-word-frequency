# Tokenizer choice and word-frequency prediction

Internal research report, iteration 1.

## What this folder holds

This folder contains the text, figures, bibliography and build scripts for one iteration of a study on tokenizer boundaries and word-frequency prediction. The study asks how BPE versus unigram language-model tokenizer (both SentencePiece) boundaries change how well a character 5-gram Kneser-Ney model predicts English word frequency. Three experiments were run in iteration 1. The preset confirmation rule (unigram minus BPE rare-band Spearman of at least +0.02 with interval above zero at both vocabulary sizes) was not met in any experiment, and the sign of the difference differed across experiments. Experiment code and outputs live in the artifact folders on the run's storage volume, not here.

## Layout

- `paper_draft.md` -- the report text (framing, iteration 1 section, what has been learned so far, references). Contains the table and figure markers.
- `figures/fig1_v0.pdf` and `figures/fig1_v0.png` -- boundary gain G and random control C by vocabulary size, experiment 2.
- `figures/fig2_v0.pdf` and `figures/fig2_v0.png` -- rare-band rank correlation by condition, experiment 1.
- `figures/fig3_v0.pdf` and `figures/fig3_v0.png` -- paired contrasts, experiment 3.
- `figures/fig*_spec.json` -- chart specs the figures were drawn from (numbers taken from the artifacts' output files).
- `references.bib` and `references.json` -- bibliography for the six cited works. `references.json` records each entry's source.
- `build_tables.py` -- reads the three artifacts' output files and writes `tables_iter1.md` (every table in the report).
- `paper_prose_iter1.md` -- the prose with table placeholders.
- `assemble_report.py` -- inserts the tables and the reference list into the prose to write `paper_draft.md`.
- `.aii/manifest.yaml` -- the file-decision manifest (no heavy files in this folder, so no entries).

Artifact IDs cited in the report: `art_MKGQb1BjF9-W` (experiment 1), `art_Z0mnFASLt1PZ` (experiment 2), `art_W6i_c3XsbtmX` (experiment 3).

## How to run

From this folder, run:

```
python3 build_tables.py
python3 assemble_report.py
```

`build_tables.py` reads artifact output files under the run's `gen_art` folders. Paths are set at the top of the script.

Figures are rendered with the aii-data-fig-gen skill:

```
python3 <skill>/scripts/chart_gen.py --spec figures/fig1_spec.json --out figures/fig1_v0
```

## Restoring removed files

Nothing in this folder was removed, and no entry in the manifest is marked for deletion.
