# Tokenizer choice and word-frequency prediction

## Summary

Language models split text into subword units using a tokenizer before training. Two widely used algorithms, Byte-Pair Encoding (BPE) and the unigram language model, differ in how they segment words. BPE builds its vocabulary by iteratively merging the most frequent adjacent character pairs. The unigram algorithm fits a probabilistic model over candidate subwords and prunes low-probability pieces. At a fixed vocabulary size, unigram segmentation is reported to preserve morphological boundaries such as stems and suffixes, whereas BPE fragments words at positions set by corpus frequency alone. The proposed hypothesis: a character-level n-gram baseline predicts English word frequencies more accurately when token boundaries come from a unigram tokenizer than from BPE, with the largest advantage for rare words. The closest literature found in this round's search supports the premise (tokenizer morphology differences, and a 2025 EMNLP paper arguing vocabulary size should follow Zipf's-law alignment of token frequencies) but no direct test of word-frequency prediction by tokenizer type. Two abstracts (arXiv 2004.03720, arXiv 2305.17179) and the EMNLP 2025 landing page were fetched; the rest are snippet-only. The hypothesis is untested.

## Research Findings

Bostrom and Durrett compare BPE with unigram LM tokenization and report unigram subword units align more closely with morphology, with unigram matching or outperforming BPE across tasks in English and Japanese [2]. Limisiewicz and colleagues study vocabulary overlap across languages in multilingual tokenizers, finding overlap can hurt some tasks [3]. He, Zeng and Jiang argue vocabulary size should be chosen by how closely token frequencies follow Zipf's law, and that downstream performance tracks this alignment [5]. Hugging Face documentation describes BPE as a frequency-based merge rule and unigram as choosing the highest-probability segmentation [4, snippet only]. A protein-sequence study compares subword tokenizers against Zipf-type laws [6, snippet only]. None of the fetched or snippet sources tests whether tokenizer type changes how well a character n-gram model predicts English word frequencies, so the hypothesis stays open.

## Sources

[1] [Language-Independent Tokenisation Rivals Language-Specific Tokenisation for Word Similarity Prediction](https://arxiv.org/pdf/2002.11004) — Compares tokenisation methods for word-similarity prediction; reports language-independent methods competitive with language-specific ones. Seen in search snippet only; not a test of word-frequency prediction. Snippet only; not fetched.

[2] [Byte Pair Encoding is Suboptimal for Language Model Pretraining](https://ar5iv.labs.arxiv.org/html/2004.03720) (Kaj Bostrom, Greg Durrett; 2020) — Fetched abstract page. Compares BPE with unigram LM tokenization in fine-tuned masked LMs on English and Japanese. Reports unigram recovers subword units that align more closely with morphology, avoids BPE's greedy construction, and matches or outperforms BPE across tasks. Does not measure word-frequency prediction.

[3] [Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages](https://arxiv.org/pdf/2305.17179) (Tomasz Limisiewicz, Jiří Balhar, David Mareček; 2023) — Fetched abstract page. Proposes criteria for lexical quality and vocabulary overlap in multilingual subword tokenizers. Reports cross-language vocabulary overlap can hurt some tasks (POS tagging, dependency labeling). Does not study word frequency, Zipf or n-gram predictors; the earlier suffix and vocabulary-allocation claims were not confirmed.

[4] [Transformers documentation: tokenizer summary](https://huggingface.co/docs/transformers/tokenizer_summary) — Describes BPE as a frequency-based merge rule and Unigram as selecting the highest-probability segmentation at inference. Documentation page; snippet only. Snippet only; not fetched.

[5] [Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.1421.pdf) (Yanjin He, Qingkai Zeng, Meng Jiang; 2025) — Fetched landing page (EMNLP 2025, pp. 28009-28021). Argues vocabulary size should be chosen by how closely token frequencies follow Zipf's law, and that downstream performance tracks this alignment. The page does not define a score under the name Zipf alignment score. Does not test word-frequency prediction by a character n-gram model.

[6] [Linguistic Laws Meet Protein Sequences: A Comparative Analysis of Subword Tokenization Methods](https://arxiv.org/pdf/2411.17669) — Compares subword tokenizers against Zipf-type laws on protein sequences; per search snippet, reports BPE aligns well with Zipf across vocabulary sizes and SentencePiece has a flatter slope. Not English text. Snippet only. Snippet only; not fetched.

## Verification

Numbered citations resolve to unique listed sources. Passage checks test text occurrence, not claim truth or entailment. Author/year metadata and locators are not independently verified. Details: `research_verification.json`.

No optional exact passages supplied; no passage checks performed.

## Follow-up Questions

- Does the boundary advantage of unigram over BPE persist when the vocabulary size is matched and rare words are evaluated separately?
- Does a Zipf alignment score predict the character n-gram word-frequency score across vocabulary sizes?
- Do the full texts of [2] and [5] report word-level or rare-word results that the abstracts do not show?

---
*Generated by AI Inventor Pipeline*
