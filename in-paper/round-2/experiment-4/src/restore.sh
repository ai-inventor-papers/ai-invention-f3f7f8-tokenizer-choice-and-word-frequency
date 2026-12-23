#!/usr/bin/env bash
# Rebuilds everything under scratch/ (WikiText-103 raw parquet, tokenizer text, sentencepiece models, caches)
# and then reruns the full grid. Run from the workspace root after creating .venv (see README).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p scratch/data
BASE=https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1
curl -sL -o scratch/data/train-00000.parquet "$BASE/train-00000-of-00002.parquet"
curl -sL -o scratch/data/train-00001.parquet "$BASE/train-00001-of-00002.parquet"
.venv/bin/python method.py
