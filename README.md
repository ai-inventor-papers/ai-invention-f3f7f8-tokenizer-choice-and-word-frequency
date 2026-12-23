# Unigram tokenization does not substantially improve word-frequency prediction over BPE

<div align="center">

<b>All artifacts of the run</b>

<a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

<div align="center">

<b>Only the artifacts in the paper</b>

<a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/workflow-paper.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-paper-dark.svg">
  <img alt="Artifact workflow — how the artifacts in the paper were built" src="workflow-paper.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/workflow-paper.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-specified +0.02 threshold, and all eight cross-fitted cells fall below it. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030; one of sixteen grid cells passes the threshold, so no stable effect is found on this task.

<details>
<summary>Full hypothesis</summary>

At matched vocabulary size, a unigram-LM tokenizer and a BPE tokenizer differ in how much their boundary features improve a character 5-gram Kneser-Ney model's Spearman correlation with log word frequency on held-out rare word types (rank beyond 1,000), by at least 0.02, with a bootstrap 95% CI excluding zero. The test uses tokenizers trained on text that contains no held-out word-type occurrences, at 4k, 8k, 16k and 32k vocabularies, two tokenizer-training sizes and two learners, and reports each boundary gain against a random-cut control matched on piece count. Confirmed only if the unigram-minus-BPE difference is at least +0.02 with a CI above zero at every vocabulary size and training size, with the same sign throughout. A sign that flips across sizes, training sizes or learners is reported as a null about tokenizer choice, not as a finding.

</details>

[![Read the presentation](https://img.shields.io/badge/Read-Presentation-8A2BE2?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/) [![Explore the interactive demo](https://img.shields.io/badge/Explore-Interactive_Demo-D9480F?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/interactive.html)

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/paper.pdf) [![Read the full report](https://img.shields.io/badge/Read-Full_Report-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/report.pdf) [![Read the executive summary](https://img.shields.io/badge/Read-Executive_Summary-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/exec_summary.pdf) [![Read the internal report](https://img.shields.io/badge/Read-Internal_Report-green)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-2/report.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/paper_latex)

**Round reports:** [Round 1](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-1/report.pdf) · [Round 2](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency@main/round-2/report.pdf)

This repository contains all **7 artifacts** produced across **2 rounds** of an autonomous AI research run — grouped by their place in the paper.

## In the paper

| Artifact | Made in | Type | Demo | Source | Builds on |
|----------|---------|------|------|--------|-----------|
| **[BPE and unigram predict word frequency alike](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-1)** | Round 1 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/in-paper/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-1/src) | — |
| **[Does word splitting change word-frequency guesses?](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-3)** | Round 1 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-3) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/in-paper/round-1/experiment-3/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-1/experiment-3/src) | — |
| **[Tokenizer choice and word frequency prediction on WikiText-1…](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-4)** | Round 2 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-4) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/in-paper/round-2/experiment-4/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-4/src) | — |
| **[Tokenizer choice and word-frequency prediction on public Eng…](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-5)** | Round 2 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-5) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/in-paper/round-2/experiment-5/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-5/src) | — |
| **[Tokenizer choice and character-level word frequency predicti…](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-6)** | Round 2 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-6) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/in-paper/round-2/experiment-6/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/in-paper/round-2/experiment-6/src) | — |

## In the appendix

| Artifact | Made in | Type | Demo | Source | Builds on |
|----------|---------|------|------|--------|-----------|
| **[Tokenizer choice and word-frequency prediction](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/appendix/round-1/experiment-2)** | Round 1 | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/appendix/round-1/experiment-2) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/blob/main/appendix/round-1/experiment-2/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/appendix/round-1/experiment-2/src) | — |

## Not published

The paper and its appendix do not show these artifacts. Their source, data and outputs are here, without a demo.

| Artifact | Made in | Type | Demo | Source | Builds on |
|----------|---------|------|------|--------|-----------|
| **[Tokenizer choice and word-frequency prediction](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/not-published/create-idea/literature-review-1)**<br/><sub>mentioned in one sentence in the paper</sub> | Create Idea | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/not-published/create-idea/literature-review-1) | — | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/not-published/create-idea/literature-review-1/src) | — |

## Repository Structure

Artifacts are grouped by their place in the paper, then by the round of invention
that produced them. Each
artifact has its own folder with source code, and a self-contained demo when
the paper or its appendix shows it:

```
.
├── in-paper/                        # The artifacts in the paper
│   ├── round-1/                     # One folder per round of invention
│   │   ├── experiment-1/
│   │   │   ├── README.md            # What this artifact is + dependencies
│   │   │   ├── src/                 # Full workspace from execution
│   │   │   └── demo/                # Self-contained demo
│   │   └── experiment-3/
│   └── round-2/
│       ├── experiment-4/
│       ├── experiment-5/
│       └── experiment-6/
├── appendix/                        # The artifacts in the paper's appendix
│   └── round-1/
│       └── experiment-2/
├── not-published/                   # The artifacts the paper does not show: no demo
│   └── create-idea/                 # The literature reviews made before round 1
│       └── literature-review-1/
├── round-1/
│   └── report.pdf                   # The round's internal report
├── round-2/
│   └── report.pdf
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── report.pdf                       # Full internal report — every experiment, table and dead end
├── report_latex/                    # LaTeX source of the report
├── exec_summary.pdf                 # Executive summary of the report, at most four pages
├── chat/                            # Every prompt, response and tool call, per module
├── workflow.svg                     # Artifact dependency diagram (this page's header)
├── workflow-paper.svg               # The same diagram, only the artifacts in the paper
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency
cd ai-invention-f3f7f8-tokenizer-choice-and-word-frequency

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
