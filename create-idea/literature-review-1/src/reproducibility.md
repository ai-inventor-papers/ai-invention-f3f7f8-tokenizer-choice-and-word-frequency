# Reproducibility: literature review for the tokenizer and word-frequency hypothesis

## What was actually done
- Tools: built-in WebSearch (mode: standard) for discovery, then built-in WebFetch for full pages.
- No code was run. No API keys or environment variables were needed by the search tool.

## Search queries, in order
1. `BPE vs unigram tokenizer character n-gram word frequency prediction` (standard)
2. `tokenization effect on word frequency distribution Zipf law subword vocabulary` (standard)

Both were run in one batch, at roughly 2026-12-22.

## Pages read
Fetched with WebFetch (a small model answered a prompt over the page text, so quoted phrases are that model's extraction, not verbatim text; no exact-quote grep was run):
- https://arxiv.org/abs/2004.03720 (abstract page, read ~2026-12-22): authors Kaj Bostrom and Greg Durrett, 2020, Findings of EMNLP 2020.
- https://arxiv.org/abs/2305.17179 (abstract page): authors Tomasz Limisiewicz, Jiří Balhar, David Mareček, 2023. The PDF fetch returned compressed bytes and could not be read.
- https://aclanthology.org/2025.emnlp-main.1421/ (landing page): "Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law", He, Zeng, Jiang. The PDF fetch also failed.

Snippet only (not fetched): arXiv 2002.11004, Hugging Face tokenizer summary, arXiv 2411.17669.

Corrections made after fetching: an earlier draft named the 2004.03720 authors incorrectly, and it attributed suffix-preference and vocabulary-allocation findings to 2305.17179 that the abstract does not support. Both are removed. The EMNLP 2025 paper does not define a score under the name "Zipf alignment score" on its landing page.

## Known limitations
- Only three abstract-level pages were read; two PDFs could not be parsed.
- Two searches are far too few to support a claim that no prior work exists. The summary's sentence "No prior work studies..." overstates what was checked; this round only establishes that the two queries surfaced no direct test.
- The alternative phrasings and the cross-field core-mechanism search required by the process were not run.

## How to retrace this
1. Run the two queries above with any search tool that returns titles and URLs.
2. Fetch the remaining URLs (the Hugging Face page, arXiv 2002.11004, arXiv 2411.17669) and the full PDFs of 2305.17179 and the EMNLP 2025 paper, and check the `answer` claims against them.
3. Run additional searches for word-frequency prediction by tokenizer, and for Zipf-alignment work, before relying on the novelty claim.
