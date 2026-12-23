# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 06:52:23 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> below.
- State limitations honestly. Avoid both overclaiming and excess... [truncated, 117474 chars total]
```

### [2] SYSTEM-USER prompt · 2026-12-23 06:59:17 UTC

```
TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (2): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- unigram-minus-BPE, first used in: "The decision rule, fixed before scoring, required the unigram-minus-BPE Spearman difference on rare words to exceed +0.02."
- shuffled-label, first used in: "Second, a shuffled-label placebo retrains the predictor on permuted word counts, averaged over three permutation seeds, to verify that the predictor does not f…"
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 1 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

29 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- leakage (x3): "Six experiments on WikiText-103 and Project Gutenberg text crossed two tokenizer algorithms, two to four vocabulary sizes, two learners and…"
- registered (x9): "A pre-registered threshold required the Spearman difference on rare words to reach +0.02 above zero."
- strongest (x3): "In the strongest design the difference ranged from +0.002 to +0.006, and the direction reversed in two others."
- sharpens (x1): "Adding the positions where a tokenizer splits the word, as binary boundary features, sharpens the estimate when those positions fall near m…"
- ridge (x15): "On the same corpus with ridge regression alone, BPE predicted better by 0.011 to 0.013."
- margin (x2): "(1) A pre-registered evaluation shows that neither algorithm improves character-model word-frequency prediction by the +0.02 margin across…"
- unstable (x2): "(2) The direction of the difference is unstable across designs, positive in some and negative in others."
- htbp (x11): "[!htbp]"
- bar (x2): "Bar lengths are schematic."
- schematic (x1): "Bar lengths are schematic."
- dot (x1): "Each dot is the unigram-minus-BPE rare-word Spearman difference for one cell (30 cells, five experiments)."
- horizontal (x1): "Horizontal bars are symmetric 95 bootstrap intervals."
- bars (x3): "Horizontal bars are symmetric 95 bootstrap intervals."
- dots (x1): "Experiment 3 dots have no bar."
- removal (x1): "The unigram language model tokenizer starts from a large candidate set and prunes pieces whose removal costs the least likelihood."
- theoretic (x1): "They also showed that pretraining a masked language model with unigram tokenization matches or outperforms BPE on downstream tasks. measure…"
- histogram (x2): "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (le…"
- half's (x2): "For each half, the tokenizer-training text is the corpus with every occurrence of that half's types removed."
- placebo (x4): "Second, a shuffled-label placebo retrains the predictor on permuted word counts, averaged over three permutation seeds, to verify that the…"
- pt (x7): "3pt"
- concentrated (x2): "Adding tokenizer features changes these values to between 0.267 and 0.350, with the gain concentrated in gradient boosting cells and ridge…"
- opposite (x2): "Experiment 1 found the direction opposite to the hypothesis."
- gridline (x1): "The gridline at zero is the reference line."
- contradict (x1): "Our results do not contradict theirs."
- familiarity (x1): "The frequency construct is corpus count, not a human familiarity norm."
- editorial (x1): "A word's frequency in WikiText-103 reflects Wikipedia's editorial choices, not general English."
- availability (x1): "code availability."
- repository (x1): "Code, prompts, raw outputs and the scripts that recompute each number are in the paper's code repository [code] , and Appendix links each r…"
- folder (x2): "Code, prompts, raw outputs and the scripts that recompute each number are in the paper's code repository [code] , and Appendix links each r…"
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [3] SYSTEM-USER prompt · 2026-12-23 07:00:05 UTC

```
DOMAIN VOCABULARY, round 2 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

18 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- leakage (x3): "Six experiments on WikiText-103 and Project Gutenberg text crossed two tokenizer algorithms, two to four vocabulary sizes, two learners and…"
- registered (x9): "A pre-registered threshold required the Spearman difference on rare words to reach +0.02 above zero."
- ridge (x15): "On the same corpus with ridge regression alone, BPE predicted better by 0.011 to 0.013."
- htbp (x11): "[!htbp]"
- bar (x2): "Bar lengths are schematic."
- schematic (x1): "Bar lengths are schematic."
- dot (x1): "Each dot is the unigram-minus-BPE rare-word Spearman difference for one cell (30 cells, five experiments)."
- horizontal (x1): "Horizontal bars are symmetric 95 bootstrap intervals."
- bars (x3): "Horizontal bars are symmetric 95 bootstrap intervals."
- dots (x1): "Experiment 3 dots have no bar."
- theoretic (x1): "They also showed that pretraining a masked language model with unigram tokenization matches or outperforms BPE on downstream tasks. measure…"
- histogram (x2): "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (le…"
- pt (x7): "3pt"
- gridline (x1): "The gridline at zero is the reference line."
- familiarity (x1): "The frequency construct is corpus count, not a human familiarity norm."
- availability (x1): "code availability."
- repository (x1): "Code, prompts, raw outputs and the scripts that recompute each number are in the paper's code repository [code] , and Appendix links each r…"
- folder (x2): "Code, prompts, raw outputs and the scripts that recompute each number are in the paper's code repository [code] , and Appendix links each r…"
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```
