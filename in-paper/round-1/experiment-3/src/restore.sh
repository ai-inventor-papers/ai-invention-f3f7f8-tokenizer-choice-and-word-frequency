#!/usr/bin/env bash
# Rebuilds the two removable heavy paths: the Python environment and the WikiText-103 raw parquet files.
# The Gutenberg tokenizer corpus (data/tok_corpus.txt) is rebuilt by fetch_gutenberg.py if missing.
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  uv venv .venv
  uv pip install --python .venv/bin/python sentencepiece scikit-learn numpy scipy datasets pyarrow
fi
if [ ! -d data/wikitext103 ]; then
  .venv/bin/python -c "from huggingface_hub import snapshot_download as s; s(repo_id='Salesforce/wikitext', repo_type='dataset', allow_patterns=['wikitext-103-raw-v1/*'], local_dir='data/_dl')"
  mv data/_dl/wikitext-103-raw-v1 data/wikitext103
  rm -rf data/_dl
fi
if [ ! -f data/tok_corpus.txt ]; then
  .venv/bin/python fetch_gutenberg.py
fi
echo "restored"
