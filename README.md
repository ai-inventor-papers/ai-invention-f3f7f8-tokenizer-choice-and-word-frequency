# BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — In the fully cross-fitted Experiment 6 (eight cells), the unigram-minus-BPE difference is positive in all eight cells, from +0.002 to +0.006 Spearman. Other leak-free designs reverse the sign by 0.01 to 0.02, so the effect is small and its direction depends on the design.

<details>
<summary>Full hypothesis</summary>

At matched vocabulary size, a unigram-LM tokenizer and a BPE tokenizer differ in how much their boundary features improve a character 5-gram Kneser-Ney model's Spearman correlation with log word frequency on held-out rare word types (rank beyond 1,000), by at least 0.02, with a bootstrap 95% CI excluding zero. The test uses tokenizers trained on text that contains no held-out word-type occurrences, at 4k, 8k, 16k and 32k vocabularies, two tokenizer-training sizes and two learners, and reports each boundary gain against a random-cut control matched on piece count. Confirmed only if the unigram-minus-BPE difference is at least +0.02 with a CI above zero at every vocabulary size and training size, with the same sign throughout. A sign that flips across sizes, training sizes or learners is reported as a null about tokenizer choice, not as a finding.

</details>

[![Read the presentation](https://img.shields.io/badge/Read-Presentation-8A2BE2?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/) [![Explore the interactive demo](https://img.shields.io/badge/Explore-Interactive_Demo-D9480F?style=for-the-badge)](https://ai-inventor-papers.github.io/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/interactive.html)

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/paper.pdf) [![Read the full report](https://img.shields.io/badge/Read-Full_Report-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/report.pdf) [![Read the executive summary](https://img.shields.io/badge/Read-Executive_Summary-blue)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/exec_summary.pdf) [![Read the internal report](https://img.shields.io/badge/Read-Internal_Report-green)](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-2/report.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/paper_latex)

**Round reports:** [Round 1](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-1/report.pdf) · [Round 2](https://cdn.jsdelivr.net/gh/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency@main/round-2/report.pdf)

This repository contains all **7 artifacts** produced across **2 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Create Idea

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Tokenizer choice and word-frequency prediction](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/create-idea/literature-review-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1/src) | — |

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[BPE and unigram predict word frequency alike](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1/src) | — |
| **[Tokenizer choice and word-frequency prediction](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-1/experiment-2/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2/src) | — |
| **[Does word splitting change word-frequency guesses?](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-1/experiment-3/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Tokenizer choice and word frequency prediction on WikiText-1…](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-4/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4/src) | — |
| **[Tokenizer choice and word-frequency prediction on public Eng…](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-5/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5/src) | — |
| **[Tokenizer choice and character-level word frequency predicti…](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/blob/main/round-2/experiment-6/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6/src) | — |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── report.pdf                       # Full internal report — every experiment, table and dead end
├── report_latex/                    # LaTeX source of the report
├── exec_summary.pdf                 # Executive summary of the report, at most four pages
├── chat/                            # Every prompt, response and tool call, per module
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/ai-inventor-papers/ai-invention-ffe51d-tokenizer-choice-and-word-frequency
cd ai-invention-ffe51d-tokenizer-choice-and-word-frequency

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
