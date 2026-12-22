#!/usr/bin/env bash
# Restores what the run deleted after it finished: the Python environment (.venv)
# and the WikiText-103 training shards used as input (scratch/wt103).
# Kept files (method.py, method_out.json, tokenizers/, results/, splits/) are untouched.
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  uv venv -q .venv
  uv pip install -q --python .venv/bin/python -r requirements.lock.txt
fi
mkdir -p scratch/wt103
BASE="https://huggingface.co/datasets/Salesforce/wikitext/resolve/main/wikitext-103-raw-v1"
for f in train-00000-of-00002.parquet train-00001-of-00002.parquet; do
  [ -s "scratch/wt103/$f" ] || curl -sL -o "scratch/wt103/$f" "$BASE/$f"
done
echo "Restored. Re-run the full pipeline with: .venv/bin/python method.py"
