These papers write long, clause-heavy sentences with dense author-year citations, hedge lightly with words such as "may", "suggest" and "we think", and use first-person "we" throughout to state claims and narrate methods.

## Byte Pair Encoding is Suboptimal for Language Model Pretraining (2020) — https://arxiv.org/abs/2004.03720

The success of pretrained transformer lan- guage models (LMs) in natural language processing has led to a wide range of pretraining setups. In particular, these models employ a variety of subword tokenization methods, most notably byte-pair encoding (BPE) (Sennrich et al., 2016; Gage, 1994), the WordPiece method (Schuster and Nakajima, 2012), and unigram language modeling (Kudo, 2018), to segment text. However, to the best of our knowledge, the literature does not contain a direct evaluation of the impact of tokenization on language model pretraining. We analyze differences between BPE and un- igram LM tokenization, ﬁnding that the latter method recovers subword units that align more closely with morphology and avoids problems stemming from BPE’s greedy construction procedure. We then compare the ﬁne-tuned task performance of identical transformer masked language models pretrained with these tokenizations. Across downstream tasks and two languages (English and Japanese), we ﬁnd that the unigram LM tokenization method matches or outperforms BPE. We hope that developers of future pretrained LMs will consider adopting the unigram LM method over the more prevalent BPE.

Large transformers (Vaswani et al., 2017) pre- trained with variants of a language modeling ob- jective, such as BERT (Devlin et al., 2019), have proven their effectiveness at ﬂexibly transferring to a variety of domains and tasks. One design deci- sion that makes them particularly adaptable is their graceful handling of the open vocabulary problem through subword tokenization. Subword tokeniza- tion, popularized in the neural machine translation literature (Sennrich et al., 2016; Vaswani et al., 2017; Wu et al., 2016), produces tokens at multiple levels of granularity, from individual characters to full words. As a result, rare words are broken down into a collection of subword units, bottoming out in characters in the worst case.

As the BPE tokenization is constructed greedily according to frequency, common afﬁxes (and punc- tuation) are frequently absorbed into other tokens.2 We see in Figure 2a that the unigram LM tok- enization tends to have longer subword units than BPE. This is closer to the length distribution of gold-standard English morphs, which have a mean length of approximately 6 characters (Creutz and Linden, 2004).

In this work we show that the choice of input en- coding makes a difference in how well pretrained language models are able to perform end tasks. This indicates that tokenization encodes a surpris- ing amount of inductive bias, and we suggest that unigram LM tokenization may be the better choice for development of future pretrained models.

## Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages (2023) — https://arxiv.org/abs/2305.17179

Multilingual language models have recently gained attention as a promising solution for rep- resenting multiple languages in a single model. In this paper, we propose new criteria to eval- uate the quality of lexical representation and vocabulary overlap observed in sub-word to- kenizers. Our findings show that the overlap of vocabulary across languages can be actu- ally detrimental to certain downstream tasks (POS, dependency tree labeling). In contrast, NER and sentence-level tasks (cross-lingual retrieval, NLI) benefit from sharing vocabu- lary. We also observe that the coverage of the language-specific tokens in the multilin- gual vocabulary significantly impacts the word- level tasks. Our study offers a deeper under- standing of the role of tokenizers in multilin- gual language models and guidelines for future model developers to choose the most suitable tokenizer for their specific application before undertaking costly model pre-training.1

Multilingual language models perform surprisingly well in a variety of NLP tasks for diverse languages (Devlin et al., 2019; Conneau and Lample, 2019; Conneau et al., 2019). It has been observed that the representation of the input sequence has a sig- nificant effect on their effectiveness (Mielke et al., 2021). In the widely used Transformer (Vaswani et al., 2017) models achieving state-of-the-art re- sults through diverse tasks, a large fraction of pa- rameters are allocated in the input encoding layer.2 The popular language-independent approach to rep- resent the input texts is to learn a vocabulary of fre- quently appearing strings that may consist of words or parts of words (Sennrich et al., 2016; Song et al., 2021; Kudo and Richardson, 2018).

In Table 3, we show that the strong relation- ship between vocabulary allocation (avg. rank and CPT) and LM performance (MRR) is statistically supported. The length of token units has a strong positive influence on POS, dependency labeling, and NER results (r > 0.65) and a negative influ- ence on MRR (r < −0.9), while it does not signif- icantly affect NLI results. The correlation between the average rank and MRR, NER scores is weaker but still significant. Moreover, it is significantly correlated with XNLI accuracy with a medium co- efficient r = 0.56, even though the changes in XNLI are low across tokenizers.

To achieve robust, unbiased results, we decided to train first on a smaller number of languages, fix our methodology and then confirm our findings on the full set of languages. This meant that two rounds of pretraining needed to be done and because of that, we scaled our models down for computational efficiency reasons.

## SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing (2018) — https://arxiv.org/abs/1808.06226

This paper describes SentencePiece, a language-independent subword tokenizer and detokenizer designed for Neural-based text processing, including Neural Machine Translation. It provides open-source C++ and Python implementations for subword units. While existing subword segmentation tools assume that the input is pre-tokenized into word sequences, SentencePiece can train subword models directly from raw sentences, which allows us to make a purely end-to-end and language independent system. We perform a validation experiment of NMT on English-Japanese machine translation, and ﬁnd that it is possible to achieve comparable accuracy to direct subword training from raw sentences. We also compare the perfor- mance of subword training and segmentation with various conﬁgurations. SentencePiece is available under the Apache 2 license at https://github.com/google/ sentencepiece.

Deep neural networks are demonstrating a large impact on Natural Language Processing. Neu- ral machine translation (NMT) (Bahdanau et al., 2014; Luong et al., 2015; Wu et al., 2016; Vaswani et al., 2017) has especially gained increasing pop- ularity, as it can leverage neural networks to di- rectly perform translations with a simple end-to- end architecture. NMT has shown remarkable re- sults in several shared tasks (Denkowski and Neu- big, 2017; Nakazawa et al., 2017), and its effective approach has had a strong inﬂuence on other re- lated NLP tasks such as dialog generation (Vinyals and Le, 2015) and automatic summarization (Rush et al., 2015).

larger performance improvements when applying it to raw Japanese data (w/o pre-tok). The seg- mentation speed of SentencePiece is about 380 times faster than that of subword-nmt in this set- ting. This result strongly supports our claim that SentencePiece is fast enough to be applied to raw data and the pre-tokenization is not always neces- sary. Consequently, SentencePiece helps to build a purely data-driven and language-independent sys- tem. The segmentation speed of SentencePiece is around 21k and 74k sentences/sec. in English and Japanese respectively, which is fast enough to be executed on-the-ﬂy.

Note: in the extracted text a table interrupts this paragraph, so the copy starts at its continuation.

In this paper, we introduced SentencePiece, an open-source subword tokenizer and detokenizer designed for Neural-based text processing. Sen- tencePiece not only performs subword tokeniza- tion, but directly converts the text into an id se- quence, which helps to develop a purely end-to- end system without replying on language speciﬁc resources. The model ﬁle of SentencePiece is de- signed to be self-contained to guarantee perfect reproducibility of the normalization and subword segmentation. We hope that SentencePiece will provide a stable and reproducible text processing tool for production use and help the research com- munity to move to more language-agnostic and multilingual architectures.

## Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates (2018) — https://arxiv.org/abs/1804.10959

Subword units are an effective way to alleviate the open vocabulary problems in neural machine translation (NMT). While sentences are usually converted into unique subword sequences, subword seg- mentation is potentially ambiguous and multiple segmentations are possible even with the same vocabulary. The question addressed in this paper is whether it is possible to harness the segmentation am- biguity as a noise to improve the robust- ness of NMT. We present a simple regu- larization method, subword regularization, which trains the model with multiple sub- word segmentations probabilistically sam- pled during training. In addition, for better subword sampling, we propose a new sub- word segmentation algorithm based on a unigram language model. We experiment with multiple corpora and report consis- tent improvements especially on low re- source and out-of-domain settings.

Neural Machine Translation (NMT) models (Bah- danau et al., 2014; Luong et al., 2015; Wu et al., 2016; Vaswani et al., 2017) often operate with ﬁxed word vocabularies, as their training and in- ference depend heavily on the vocabulary size. However, limiting vocabulary size increases the amount of unknown words, which makes the translation inaccurate especially in an open vocab- ulary setting.

Table 4 shows the results. Compared to the gains obtained with the standard in-domain evalu- ations in Table 3, subword regularization achieves signiﬁcantly larger improvements (+2 points) in every domain of corpus. An interesting observa- tion is that we have the same level of improve- ments even on large training data sets (WMT14), which showed marginal or small gains with the in-domain data. This result strongly supports our claim that subword regularization is more useful for open-domain settings.

Promising avenues for future work are to ap- ply subword regularization to other NLP tasks based on encoder-decoder architectures, e.g., di- alog generation (Vinyals and Le, 2015) and auto- matic summarization (Rush et al., 2015). Com- pared to machine translation, these tasks do not have enough training data, and thus there could be a large room for improvement with subword regularization. Additionally, we would like to ex- plore the application of subword regularization for machine learning, including Denoising Auto En- coder (Vincent et al., 2008) and Adversarial Train- ing (Goodfellow et al., 2015).

## Pointer Sentinel Mixture Models (2016) — https://arxiv.org/abs/1609.07843

Recent neural network sequence models with softmax classiﬁers have achieved their best lan- guage modeling performance only with very large hidden states and large vocabularies. Even then they struggle to predict rare or unseen words even if the context makes the prediction un- ambiguous. We introduce the pointer sentinel mixture architecture for neural sequence models which has the ability to either reproduce a word from the recent context or produce a word from a standard softmax classiﬁer. Our pointer sentinel- LSTM model achieves state of the art language modeling performance on the Penn Treebank (70.9 perplexity) while using far fewer parame- ters than a standard softmax LSTM. In order to evaluate how well language models can exploit longer contexts and deal with more realistic vo- cabularies and larger corpora we also introduce the freely available WikiText corpus.1

A major difﬁculty in language modeling is learning when to predict speciﬁc words from the immediate context. For instance, imagine a new person is introduced and two para- graphs later the context would allow one to very accurately predict this person’s name as the next word. For standard neural sequence models to predict this name, they would have to encode the name, store it for many time steps in their hidden state, and then decode it when appropriate. As the hidden state is limited in capacity and the optimization of such models suffer from the vanishing gradient prob- lem, this is a lossy operation when performed over many timesteps. This is especially true for rare words.

Table 2 compares the pointer sentinel-LSTM to a vari- ety of other models on the Penn Treebank dataset. The pointer sentinel-LSTM achieves the lowest perplexity, fol- lowed by the recent Recurrent Highway Networks (Zilly et al., 2016). The medium pointer sentinel-LSTM model also achieves lower perplexity than the large LSTM mod- els. Note that the best performing large variational LSTM model uses computationally intensive Monte Carlo (MC) dropout averaging. Monte Carlo dropout averaging is a general improvement for any sequence model that uses dropout but comes at a greatly increased test time cost. In Gal (2015) it requires rerunning the test model with 1000 different dropout masks. The pointer sentinel-LSTM is able to achieve these results with far fewer parameters than other models with comparable performance, speciﬁ- cally with less than a third the parameters used in the large variational LSTM models.

We introduced the pointer sentinel mixture model and the WikiText language modeling dataset. This model achieves state of the art results in language modeling over the Penn Treebank while using few additional parameters and little additional computational complexity at prediction time. We have also motivated the need to move from Penn Tree- bank to a new language modeling dataset for long range dependencies, providing WikiText-2 and WikiText-103 as potential options. We hope this new dataset can serve as a platform to improve handling of rare words and the usage of long term dependencies in language modeling.

## Section outlines

### Byte Pair Encoding is Suboptimal for Language Model Pretraining

- Abstract
- 1 Introduction
- 2 Algorithms
- 3 Comparison of Segmentations
  - 3.1 Morphology
  - 3.2 Vocabulary Allocation
- 4 Downstream Task Experiments
- 5 Conclusion
- Acknowledgments
- References
- A Hyperparameters
- B Japanese vocabulary comparison

Method is organised by: component, namely the two subword algorithms BPE and unigram LM, each described as a vocabulary construction procedure plus a tokenization procedure (Algorithms 1 and 2).

Results are organised by: research question, first how the two segmentations differ (morphology, then vocabulary allocation) and then whether pretraining with them changes downstream task performance in English and Japanese.

### Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages

- Abstract
- 1 Introduction
- 2 Multilingual Subword Tokenization
  - 2.1 Background: Subword Tokenization
  - 2.2 Combining Monolingual Tokenizers
  - 2.3 Tokenizer and Model Training Setting
- 3 Measuring Tokenizer Properties
  - 3.1 Vocabulary Allocation
  - 3.2 Vocabulary Overlap
- 4 Evaluating Language Modeling and Downstream Tasks
  - 4.1 Language Modeling
  - 4.2 Downstream Evaluation
    - 4.2.1 In-language vs. Cross-lingual Transfer
- 5 Experiments and Results
  - 5.1 Evaluation of Tokenizers’ Properties
  - 5.2 Tokenizer Properties Impact Language Model’s Performance
- 6 Related Work
- 7 Conclusions
- Limitations
- Ethics Statement
- Acknowledgements
- References

Method is organised by: pipeline stage, namely training monolingual Unigram tokenizers, combining them into multilingual vocabularies (NOOVERLAP, TOKMIX), computing the allocation and overlap measures, and probing the trained models.

Results are organised by: research question (Q1 on tokenizer properties, Q2 on language model performance), first on six languages and then on the 20-language replication.

### SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing

- Abstract
- 1 Introduction
- 2 System Overview
- 3 Library Design
  - 3.1 Lossless Tokenization
  - 3.2 Efficient subword training and segmentation
  - 3.3 Vocabulary id management
  - 3.4 Customizable character normalization
  - 3.5 Self-contained models
  - 3.6 Library API for on-the-fly processing
- 4 Experiments
  - 4.1 Comparison of different preprocessing
  - 4.2 Segmentation performance
- 5 Conclusions
- References

Method is organised by: system component (Normalizer, Trainer, Encoder, Decoder) in Section 2, then library design features in Section 3.

Results are organised by: experiment type, first translation quality on English-Japanese KFTT with and without pre-tokenization (4.1), then training and segmentation speed (4.2).

### Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates

- Abstract
- 1 Introduction
- 2 Neural Machine Translation with multiple subword segmentations
  - 2.1 NMT training with on-the-fly subword sampling
  - 2.2 Decoding
- 3 Subword segmentations with language model
  - 3.1 Byte-Pair-Encoding (BPE)
  - 3.2 Unigram language model
  - 3.3 Subword sampling
  - 3.4 BPE vs. Unigram language model
- 4 Related Work
- 5 Experiments
  - 5.1 Setting
  - 5.2 Main Results
  - 5.3 Results with out-of-domain corpus
  - 5.4 Comparison with other segmentation algorithms
  - 5.5 Impact of sampling hyperparameters
  - 5.6 Results with single side regularization
- 6 Conclusions
- References

Method is organised by: component, namely on-the-fly subword sampling during NMT training and n-best decoding (Section 2), together with the unigram language model segmenter and its sampler (Section 3).

Results are organised by: dataset, first main results on the in-domain corpora, then out-of-domain data, then a comparison with other segmenters and ablations of the sampling hyperparameters and single-side regularization.

### Pointer Sentinel Mixture Models

- Abstract
- 1. Introduction
- 2. The Pointer Sentinel for Language Modeling
  - 2.1. The softmax-RNN Component
  - 2.2. The Pointer Network Component
  - 2.3. The Pointer Sentinel Mixture Model
  - 2.4. Details of the Gating Function
  - 2.5. Motivation for the Sentinel as Gating Function
  - 2.6. Pointer Sentinel Loss Function
  - 2.7. Parameters and Computation Time
- 3. Related Work
- 4. WikiText - A Benchmark for Language Modeling
  - 4.1. Penn Treebank
  - 4.2. Reasons for a New Dataset
  - 4.3. Construction and Pre-processing
  - 4.4. Statistics
- 5. Experiments
  - 5.1. Training Details
  - 5.2. Model Details
  - 5.3. Comparison over Penn Treebank
  - 5.4. Comparison over WikiText-2
- 6. Analysis
  - 6.1. Impact on Rare Words
  - 6.2. Qualitative Analysis of Pointer Usage
- 7. Conclusion
- References
- Supplementary material

Method is organised by: component, namely the softmax-RNN, the pointer network, and the sentinel-gated mixture that joins them (Sections 2.1 to 2.4), followed by the loss and compute cost.

Results are organised by: benchmark dataset, first Penn Treebank (5.3), then WikiText-2 (5.4), then analyses of rare words and of qualitative pointer usage (6).
