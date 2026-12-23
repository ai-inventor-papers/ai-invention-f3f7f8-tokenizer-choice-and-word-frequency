# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 17:08:45 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> in the task.
- State limitations honestly. Avoid both overclaiming and ... [truncated, 114817 chars total]
```

### [2] SKILL-INPUT — aii-paper-to-latex · 2026-12-23 17:09:07 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: "Assembles and compiles a LaTeX paper into paper.pdf: preamble (generic; bundled sn-jnl for Springer, BMC, Nature; else the journal's own template fetched at run time), figure floats that includegraphics pre-generated .pdf and .jpg, float-placement and width rules, and the required pdflatex, bibtex, pdflatex, pdflatex sequence. Use whenever pre-written text and figures must become a compiled PDF, and when a build misbehaves — citations printing as ??, figures drifting to the end or above the title, shrunken axis labels, undefined references. Triggers: latex, pdflatex, bibtex, natbib, sn-jnl, journal template, includegraphics, figure float, htbp, compile the paper, paper.tex, paper.pdf. NOT for: writing the text (aii-paper-writing), figure images (aii-data-fig-gen, aii-concept-fig-gen), bibliography entries (aii-semscholar-bib); NOT for reshaping a PDF — merging, splitting, forms, tables (amg-meta-computer-use); NOT for compiling a user's own .tex in Downloads or Documents; that is amg-meta-computer-use."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figures (vector `.pdf` for data figures, `.jpg` for concept figures) and a bibliography into a compiled PDF.

### Document Setup

Which preamble depends on the research request:

- **No target journal named**: the generic preamble below.
- **A Springer, SpringerOpen, BMC or Nature Portfolio journal named**: that journal's
  official template, see "Target journal: Springer Nature template".
- **Any other publisher's journal named** (Elsevier, IEEE, ACM, Wiley, MDPI, ...): its
  template is not bundled, so download the official one at run time:
  1. Take the class from CTAN when it is there (elsarticle, IEEEtran, acmart, llncs,
     revtex, ...): `https://mirrors.ctan.org/macros/latex/contrib/<name>.zip`, which holds
     the `.cls` (or the `.ins`/`.dtx` to build it with `latex <name>.ins`) and its `.bst`.
     Otherwise use the template download on the journal's author-guidelines page.
  2. Put the `.cls` and `.bst` at the root of the paper directory, next to `paper.tex`, and
     any `.sty` the class loads that `kpsewhich <file>.sty` does not find. Subfolders other
     than `figures/` are dropped when the paper ships.
  3. Use the class options and reference style the journal's guidelines give (e.g.
     `\documentclass[preprint,12pt]{elsarticle}` with `elsarticle-num`), plus the generic
     preamble's packages the class does not already load, and its sections.
  4. Compile with the usual sequence below.

  Only when no official template can be found, or it will not compile, use the generic
  preamble and say in the paper-writing summary that the paper is not in the journal's own
  template.

Generic preamble:

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, url, natbib, booktabs, longtable, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
\renewcommand{\topfraction}{0.9}
\renewcommand{\bottomfraction}{0.8}
\renewcommand{\textfraction}{0.07}
\renewcommand{\floatpagefraction}{0.75}
```

- **One typeface.** Add no font package to this preamble: no mathptmx, times, helvet, courier,
  newtx, newpx, lmodern, palatino or fontspec. Text, maths and captions stay Computer Modern.
  The figures are one family too, the paper's figure style, chosen from its field's top papers:
  CMU Serif like the text, or DejaVu Sans where that field draws sans-serif figures. A paper
  that loaded Times, Helvetica and Courier beside its Computer Modern figures showed three
  typefaces on one page. A journal's own class sets its own fonts.
- **Float fractions.** `\floatpagefraction` is the line that matters for figures: a page of
  floats alone is made only when they fill 75% of it, where LaTeX's default (0.5) left three
  float pages of one paper 35-50% blank. The `!` in every figure's `[!htbp]` already lifts the
  top, bottom and text limits, so the other three lines act only on floats placed without `!`.

### Target journal: Springer Nature template

This skill's own directory holds Springer Nature's official template (December 2024
package) in `templates/springer-nature/`: the class `sn-jnl.cls` and one BibTeX style per
reference style in `bst/`. Its `README.md` records the source and licence.

1. Pick the reference-style option from the journal's submission guidelines ("Preparing your
   manuscript", section References), which name the style and show example references:

   | the guidelines say                        | option           |
   |-------------------------------------------|------------------|
   | Basic Springer (Nature) reference style   | sn-basic         |
   | Math and Physical Sciences, numbered      | sn-mathphys-num  |
   | Math and Physical Sciences, author-year   | sn-mathphys-ay   |
   | American Physical Society (APS)           | sn-aps           |
   | Vancouver / BMC, numbered [1]             | sn-vancouver-num |
   | Vancouver, author-year                    | sn-vancouver-ay  |
   | Nature Portfolio journal                  | sn-nature        |
   | APA or Chicago style                      | not bundled      |

   `sn-basic` cites author-year, as Springer's example references do ("Smith J, Jones M
   (1999) Title. J Abbrev 965:325-329"); add the option `Numbered` only when the journal's
   published articles cite by number. When the guidelines name no style, use `sn-basic`.
   An APA or Chicago journal takes the generic preamble.
   Known journals:

   | journal                 | option   | checked                  |
   |-------------------------|----------|--------------------------|
   | Applied Network Science | sn-basic | guidelines, 2025 article |

   Applied Network Science's guidelines give "Examples of the Basic Springer reference
   style", and its articles cite "(Newman 2010)", so no `Numbered`.
2. Copy `sn-jnl.cls` and the option's `.bst` into the paper directory, next to `paper.tex`.
   The file is `bst/<option>.bst`, except `sn-aps` uses `bst/sn-APS.bst`. Both files are
   part of the paper's sources and ship with it, so the published repo rebuilds.
3. Preamble, with the journal's option:

   ```latex
   \documentclass[pdflatex,sn-basic]{sn-jnl}
   \usepackage{graphicx, amsmath, hyperref, url, booktabs, longtable, xcolor, listings}
   ```

   The class sets the page (A4, its own text block) and loads natbib and hyperref itself,
   and runs `\bibliographystyle` for the option. So no `geometry`, `\geometry`,
   `\hypersetup` or `natbib` options, and NO `\bibliographystyle` line: a second one is a
   BibTeX error ("Illegal, another \bibstyle command", exit status 2) that BibTeX then
   ignores, so it only ever adds an error to the build.
   `sn-nature` and `sn-aps` store no author names for natbib, so `\citet` prints
   "(author?) [2]" there: write the name in the sentence and cite with `\citep`.
4. Front matter, in this order after `\begin{document}`: `\title[<short running
   title>]{<full title>}`; `\author` and `\affil` only for authors the draft names (never
   placeholders); `\abstract{...}` (a command taking the abstract, not the `abstract`
   environment); `\keywords{...}`; then `\maketitle`, which prints all of them.
5. Back matter: `\backmatter`, then the journal's Declarations with each item under
   `\bmhead{<heading>}`, then `\bibliography{references}`.

Everything else in this skill (figures, code links, tables, length, compile sequence) is the
same for both setups.

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=\linewidth,height=0.45\textheight,keepaspectratio]{figures/filename.pdf}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS `[!htbp]` — all four options, so a float can never be deferred to the end of the
  document, which `[t]` or `[h]` alone risks. Do not ask for a page TOP: `[!t]` and
  `[!tbp]` both floated a figure ABOVE the paper's own title on page 1, where `[!htbp]`
  on the same document did not. Where a figure lands is decided by where it is declared
  in the text
- Use `figure`, never `figure*`. Both document setups are ONE column, so `figure*` is exactly
  as wide as `figure` (469.76pt generic, 372pt sn-jnl) and gains nothing, while restricting
  the float to a page top
- ALWAYS constrain with `width`, `height=0.45\textheight` and `keepaspectratio`.
  The height cap keeps a single plot under half a page, so it shares its page
  with text instead of standing alone on a half-empty float page. Figures are
  drawn at the 6.5 in text width, so a 16:9 or wider figure (3.7 in tall) is
  limited by its width and prints at 100%, and a 4:3 plot at 83%. A cap that
  binds harder shrinks the TEXT with the image: at `0.4\textheight` a square
  figure printed at 50.9%, putting 11 pt axis labels on the page at 5.6 pt,
  under the 7 pt minimum. So a 1:1 or taller plot is re-plotted at 16:9 or 4:3,
  never left for LaTeX to shrink. The figure generator measures legibility at
  the figure's OWN size, so it cannot see this happen
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures
- Never crop or trim with LaTeX options (`trim`, `clip`, `viewport`). Blank margins are cropped in
  code, in the file itself (PIL bounding box of non-white pixels), by the step that makes the figure,
  so the PDF, the repo and the website all show the same file

### Code links and footnotes

- No code link after each claim. The code is linked ONCE in the body, by a code-availability
  statement (`... are in the paper's code repository~\href{<repo URL>}{[code]}, and
  Appendix~\ref{app:code} links each result to the folder that produced it.`), and result by
  result in the last appendix section, `\section{Code for each result}\label{app:code}`: a
  `longtable` of Section | Result | Code folder, the Section cell `\S\ref{<label>}`, the Result
  cell naming the result and its figure or table, the Code folder cell
  `\href{<URL>}{\texttt{round-2/experiment-11}}`. Every Results subsection has a `\label` and a
  row. The finish check holds the table to the draft's code links and the run's code folders
- Never a footnote carrying a code URL: one paper's 33 code footnotes, each a 150-character URL
  broken mid-word, filled the foot of 12 pages
- Every URL is copied verbatim into its `\href`
- Any other URL (a model card, a dataset, another group's repository) goes in a footnote,
  `\footnote{\url{...}}`, or in its bibliography entry, never inline in a sentence, where it runs
  into the margin. A code link, or any URL over 70 characters, in a footnote sends the paper back
- A footnote mark goes after the sentence's closing punctuation, never directly after a digit or
  another mark: "IRR 1.19)123" reads as one number

### Tables

- At most 7 columns. Split a wider table in two, or transpose it so the many items are rows; an
  11-column table of narrow wrapping cells with 3-line headers is unreadable
- A table whose cells are sentences goes in the appendix
- Never shrink a table with `\resizebox`

### Length

The body, everything before the References heading, is at most 12 pages and about 7,000 words,
figures and tables included. Per-round detail, secondary analyses, full per-condition results and
text tables go in an appendix: `\clearpage` and `\appendix` after `\bibliography{references}`,
so the appendix starts on its own page, then `\section` headings, which is not counted. Measure the compiled PDF, not the source: `pdfinfo paper.pdf` for
the pages and `pdftotext paper.pdf - | wc -w` for the words. That count includes the text inside
vector figures (axis labels, ticks, legends) and tables, so the prose alone runs somewhat under
7,000.

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

On a Mac whose shell did not run `path_helper`, `pdflatex: command not found` means MacTeX is
off PATH, not missing: `export PATH="$PATH:/Library/TeX/texbin"` first.

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

After ANY change to `references.bib`, delete `paper.bbl` and `paper.aux` first and rerun all four:
a stale `.bbl` keeps printing the old entries. Then read the PRINTED reference list in the PDF, not
the `.bib`: no journal article printed as "In <Journal>, volume ...", no `??`, every name, year and
venue as its Crossref record has it.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./sn-jnl.cls` and `./<option>.bst` — only with a Springer Nature target journal; they ship
  with the paper's sources
- `./paper.pdf` — compiled PDF
- `./figures/` — all figure images (pre-generated, copied into workspace). Data
  figures are `.pdf` (vector — LaTeX renders their text at page resolution, which
  is what keeps axis labels sharp in print); concept figures are `.jpg`. Use each
  file's OWN extension in `\includegraphics`; there is no conversion step.
````

### [3] SKILL-INPUT — aii-paper-writing · 2026-12-23 17:09:07 UTC

The agent loaded the **aii-paper-writing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-writing
description: "Writes the PROSE of an AI research paper: abstract, introduction, related work, methods, experiments, discussion and conclusion, with a page budget, the 5-paragraph intro pattern, writing-quality rules, inline [FIGURE:fig_id] markers plus a structured figures array, and a MANDATORY REVISION_CHECKLIST.md pass over every finished draft. Use whenever a paper, abstract, section, or full write-up is being drafted or rewritten for a venue such as NeurIPS, ICML, ICLR or ACL. Triggers: write a paper, paper structure, abstract, introduction, related work, methods, experiments, contributions, figure caption and placement, revision pass, academic prose. NOT for: assembling or compiling .tex (use aii-paper-to-latex), rendering the figure image files (aii-data-fig-gen, aii-concept-fig-gen), fetching BibTeX (use aii-semscholar-bib), or critiquing a finished draft's logic (use amg-paper-verification)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## FIRST: the writing rules

**`references/writing-rules.md`, in this skill's own directory, MUST be read before anything
is written or revised.** Its rules are the project owner's own and they win over everything
else in this skill, the page budget and any brief: where an instruction here or in a brief
differs from one of them, the rule is followed. A draft is checked against them again in the
final revision pass.

## MANDATORY: the final revision pass

**`REVISION_CHECKLIST.md`, in this skill's own directory, MUST be read and
applied to every finished draft, always, as a separate pass after the writing
is done.** It is not optional, not conditional on how the draft looks, and not
something to fold into the writing itself.

Writing and revising are different jobs and cannot be done in one pass. The
defects that checklist targets — dense prose, a number-dumped abstract, sections
that leak into each other, a Figure 1 that shows a side result, prior work the
final vocabulary would have found, results mentioned but never plotted,
inconsistencies between abstract and tables — are all invisible while drafting,
because the author is holding the intent rather than the text. Every one of them
is obvious to the first outside reader. Reading the checklist before writing
does not substitute: the pass has to run against a finished draft.

So the order is always: write the complete draft → read `REVISION_CHECKLIST.md`
→ work its items against the full text, fixing as you go → only then emit the
output.

## Technical Papers

Guidance for the standard "technical paper" format: propose a method/system/framework, evaluate it experimentally, report results. This is the main track at most CS venues (NeurIPS, ICML, ICLR, ACL, AAAI, etc.). Does NOT cover: pure theory/formal proofs, survey papers, position papers, or dataset/benchmark papers — those have different structures.

### Paper Structure

Target 6-8 pages, and never more than a body of 12 pages and about 7,000 words: the body runs
from the abstract to the end of the Conclusion, figures and tables included. Per-round detail,
secondary analyses, full per-condition results and text tables go in an Appendix after the
references, which does not count. The pipeline measures the compiled PDF and sends a longer body
back; one run with no limit printed 26 pages and 14.2k words. The Appendix describes every task
and dataset the results rest on: what the model is given, what output counts as correct, how
correctness is scored, and one example prompt verbatim. Use plain academic language, third
person. Support claims with evidence from artifacts.

#### Rough Page Budget (8-page paper)

| Section | Pages | Notes |
|---|---|---|
| Abstract | 0.3 | 90 to 180 words (rule P1 in the rules) |
| Introduction | 1.0-1.5 | The most important section |
| Related Work | 0.5-1.0 | Beginning or end (see below) |
| Methods | 1.5-2.0 | Architecture fig on page 1 |
| Experiments | 1.5-2.0 | Setup + results + ablations |
| Discussion | 0.5-1.0 | Limitations go here |
| Conclusion | 0.3-0.5 | Do not repeat the abstract |
| References | 0.5-1.0 | Not counted in page limit |
| Appendix | any | After the references; not counted |

**Critical rule**: A clear new technical contribution must be articulated by page 3 (quarter of the paper). If the reader doesn't know what you did by then, you've lost them.

#### Section Details

**Abstract** (90 to 180 words, 4 to 9 sentences, one paragraph, rule P1 of the rules file; it sets the length, the opening, the order and the numbers): State the problem, the approach and the main result, key numbers only. Do not repeat the abstract word-for-word later in the paper.

**Introduction** — Follow this 5-paragraph structure:

1. **What is the problem?** Define the task concretely.
2. **Why is it interesting and important?** Real-world impact, scale.
3. **Why is it hard?** Why do naive approaches fail?
4. **Why hasn't it been solved before?** What's wrong with prior solutions? How does yours differ?
5. **What are the key components of your approach and results?** Include specific limitations.

End with a "Summary of Contributions" subsection — bullet list of contributions with section references. This doubles as an outline, saving space.

**Related Work** — Placement decision:
- **Beginning** (Section 2): If it can be short yet detailed, or if you need a strong defensive stance against prior work early.
- **End** (before Conclusions): If comparisons require your technical content, or if it can be summarized briefly in the Introduction. Can be titled "Discussion and Related Work."

**Methods/Approach**: Every section tells a story — the story of the results, NOT the story of how you arrived at them. Use top-down description: readers should see where the material is going and be able to skip ahead. Move gory details to the Appendix.

**Experiments**: Setup (datasets, metrics, baselines) → main results → ablations → analysis. Every claim needs quantitative evidence.

**Discussion**: Interpret results, compare to prior work, state limitations honestly. Limitations should be specific and actionable, not vague disclaimers.

**Conclusion**: Short summarizing paragraph. Do NOT repeat material from the Abstract or Introduction. Make original claims more concrete (e.g., reference quantitative results). Include future work as bullet list — if actively pursuing follow-up, say so to mark territory.

#### Writing Quality Rules

- Define all notation/terminology before use, only once. Group global definitions in Preliminaries.
- Do NOT use nonreferential "this", "that", "these", "it". Always specify the referent. BAD: "This is important because..." GOOD: "This accuracy gap is important because..."
- Do NOT use "etc." unless remaining items are completely obvious. BAD: "We measure volatility, scalability, etc." GOOD: "We measure volatility and scalability."
- Do NOT write "for various reasons" — state the actual reasons.
- "That" is defining, "which" is nondefining. "The algorithms that are easy to implement" vs "The algorithms, which are easy to implement."
- Use italics for definitions and quotes, not for emphasis. Context alone should provide emphasis.
- Write in the field's words, not your own habitual ones. When the workspace holds
  `domain_vocabulary.json`, check every draft with the aii-domain-vocabulary skill and replace or
  source each word it flags.

### Figure Format

Figures use a hybrid marker + structured array approach. ALL figures are generated by a separate pipeline step using an AI image model — your `image_gen_detailed_description` is the ONLY input that model sees. It cannot read files or access data. Do NOT generate actual image files yourself (no matplotlib, no PIL, no image generation scripts).

**In paper_text**: Place `[FIGURE:fig_id]` markers where figures should appear.

**In figures array**: Provide full specs as structured objects with these fields:
- `id` — matches the `[FIGURE:id]` marker in paper_text
- `title` — short descriptive title
- `caption` — LaTeX caption that appears below the figure in the paper: at most about 60 words, the takeaway in one sentence plus only the encodings the axes do not show; other detail goes in the text. The image carries no title of its own
- `image_gen_detailed_description` — what the renderer draws: for a data figure the axes, ALL values and colours; for a concept figure the layout, each panel's and object's place, colour and title, and the exact text, tokens and numbers it shows. Never a typeface: the renderers set the paper's one family
- `summary` — brief summary of what the figure communicates

Example in paper_text:
```
...our method achieves state-of-the-art results as shown below.

[FIGURE:fig_1]

The results in Figure 1 demonstrate...
```

Example figure spec in figures array:
```json
{"id": "fig_1", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers on JOB benchmark. RLQOpt achieves 2.3x speedup over PostgreSQL.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: ModelA=0.847, ModelB=0.762, Baseline=0.531. Error bars with std: 0.02, 0.03, 0.05.", "summary": "Compares accuracy of proposed methods vs baseline."}
```

Every marker in text MUST have a matching figure in the array, and vice versa.

#### Data Precision Requirement

`image_gen_detailed_description` MUST include exact numbers from artifact output files. Read the actual output files before writing figure specs.

- BAD: "Compare accuracy metrics across configurations"
- GOOD: "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: K=3: 0.765, K=5: 0.729, Baseline: 0.121."

#### Figure vs Table Decision

Do NOT create figures for tabular data (rows/columns of text or numbers). Use `\begin{table}` in LaTeX instead. Figures are for actual visualizations only (charts, plots, diagrams).

A table has at most 7 columns: split a wider one, or transpose it so the many items are rows. A table whose cells are sentences goes in the Appendix.

#### Concept figures look like the field's Figure 1s and read at print size

Every concept figure (drawn, no dataset behind it) is 16:9, never wider than 2:1, in 2 to 4
lettered panels read left to right, each titled with what it shows. It looks like the Figure 1 of
a top recent paper in the field, which the draft finds and looks at first
(`.claude/skills/aii-concept-fig-gen/scripts/fig1_exemplars.py` fetches their Figure 1 pages) and names
at the end of the Figure 1 spec as "Style references: arXiv <id>, <id>.". That means the field's
own objects on one real worked example (a real prompt, the decisive tokens, a one-line code
snippet, a layer stack, a small result thumbnail), about 80 to 120 words inside the image, the
headline number among a few real numbers, labels of at most about 8 words, colours that each mean
one thing, and no slogan panels (a title over a generic icon or a lone word). Short plain notation
(pass@k, T = 0.8) is fine; a display equation stays in the text. The draft prompt's worked example
shows the scale. A paragraph, a formula or 13 element groups in one image still prints as an
unreadable strip, and four slogan titles over a thermometer and a question mark print legibly
and say nothing.

#### One colour map per paper

A method, condition or model has the same colour in every figure that shows it. Choose the
colours once and name the same one in every spec.

#### Figure Placement Strategy

Be intentional with figure ordering. Figure 1 is the method/idea overview: a concept figure explaining the proposed approach, marked at the end of the Introduction, with the headline data figure right after it as Figure 2, so readers can immediately orient themselves. Only a paper with no method or idea to draw opens with its data figure. Readers skim papers top-down; if the first figure they see is a results bar chart, they have no mental model for interpreting it.

Recommended ordering:
1. **Method/idea overview (Figure 1)** — end of the Introduction, then the headline data figure (so readers understand the approach before diving into details)
2. **Conceptual/analogy figures** — Introduction or Methods (to build intuition)
3. **Results figures** (bar charts, line plots, scatter plots) — Results section
4. **Analysis/ablation figures** — Discussion or later Results

#### Guidelines

- Plan 3-6 figures total across the paper
- Place [FIGURE:fig_id] markers INLINE where referenced in text
- Include axes, labels, ALL numeric values in figure descriptions
- Both data-driven figures (bar charts, line plots) and conceptual diagrams (architecture, flowcharts)
- Data figures: be as detailed as possible: all data values, axis labels, ranges, legend entries and colours. The renderer cannot read files
- Concept figures: detailed about layout, exact about text: where each panel and object sits, its colour, its title, and the exact text, tokens and numbers it shows, never a sentence the image would have to spell out

### Bibliography with Semantic Scholar

Build `./references.bib` using the aii-semscholar-bib skill (real BibTeX from Semantic Scholar):

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Run the `aii_semscholar_bib__fetch` script with the full list in one batch and
   `--out ./references.bib`: it writes `./references.bib` and the fetch record `./references.json`
3. Cite each paper by the key the script printed

Rules:
- Papers enter `./references.bib` ONLY through the fetch script — never write a paper's BibTeX by hand
- A source that is not a paper and has no record to fetch (a model card, a software repository, a
  dataset) may be a hand-written `@misc` entry with its URL and access date, as the
  aii-semscholar-bib skill shows
- Cite each paper's published version, and check each entry against its Crossref record as the
  aii-semscholar-bib skill describes
- If a paper still isn't found after the skill's fallback procedure, do not cite it
- Use `\bibliography{references}` and `\bibliographystyle{plainnat}`
- Do NOT use inline `thebibliography` environment

### Citation Format (for Research Artifacts)

When writing research with numbered citations:

1. Every factual claim MUST have a numbered citation: `[1]`, `[2]`, `[1, 3]`, etc.
2. Each source in the "sources" array MUST have an "index" field
3. The index MUST EXACTLY MATCH citation numbers in the text
4. NEVER cite a number without a matching source index
5. Example: "Multi-agent collaboration raises accuracy from 52% to 73% over a single agent [1]."
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-12-23 17:09:07 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: "Fetches real BibTeX entries in one batch from Semantic Scholar by DOI, ArXiv ID or title via aii_semscholar_bib__fetch, normalises citation keys to AuthorYYYY, injects DOIs, and merges the result into references.bib while recording each entry in references.json beside it; a paper it cannot fetch is not cited; a book, software, dataset or web page goes through its non-paper script. ALWAYS use whenever a bibliography, reference list or .bib file is being built or extended, and whenever a citation needs a verified entry instead of an invented one — never hand-write BibTeX. Triggers: bibliography, references.bib, bibtex, citation key, DOI, arXiv id, Semantic Scholar, reference list, cite these papers, natbib entries. NOT for: writing the text around the citations (use aii-paper-writing), running bibtex and compiling (use aii-paper-to-latex), judging whether cited work supports the claims (use amg-paper-verification), or open-ended literature search and PDF mining (use aii-web-tools)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar (OpenAlex, then Crossref, when S2 is rate-limited or down). Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Fallback when S2 is down** → if S2 still answers 429 (its shared anonymous pool saturates for every caller) or 5xx after its bounded retries, or cannot be reached, S2 is skipped for the rest of the call, and for the next 10-15 min in every call (then one probe decides whether it is back); every ref it did not answer resolves through **OpenAlex**, then **Crossref** (both keyless; set `AII_POLITE_CONTACT` for their higher-limit polite pool). DOI/arXiv hits must agree with the ref's title or first author, so a mislinked record is dropped rather than cited; title hits need a near-exact title. The BibTeX has the same layout, keys and fields as S2's, so `references.bib` cannot tell them apart; each entry's `source` (`semantic_scholar`, `openalex` or `crossref`) says which API answered.
4. **Post-process** → entry type, venue and year from the DOI's Crossref record (a preprint DOI Crossref links to its published version is cited as that version; S2's publication type decides when Crossref has no record), family names braced (`{De Domenico}`, `{DerSimonian}`); normalise fields so the entry renders cleanly (more than 10 authors keep 5 plus "and others", printed "et al."; S2's mangled accents like `Ram'e` restored; straight quotes as LaTeX quotes; arXiv records as `journal = {arXiv preprint arXiv:<id>}`, never `volume = {abs/<id>}`); fix citation key (AuthorYYYY, accents folded); inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": "", "source": "semantic_scholar"}],
  "failed": []
}
```

Called as a tool (or through `--json`), it returns these entries and writes no file. A bibliography
is built only through the CLI's `--out`, which also writes the record.

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Run the CLI below with the full list in **one call** and `--out ./references.bib`
3. The script merges the fetched entries into `references.bib` (created if absent) and writes a
   record of each one to `references.json` beside it: source database, S2 paperId / DOI / arXiv id,
   title, first author, year. Later calls with `--out` append to both files and keep them in sync;
   a second paper under a key already taken gets a letter suffix (`Smith2020a`), which the output
   lists — cite the key it prints.
4. Check the failed list — for any missed papers, follow the **fallback procedure** below

`references.bib` and `references.json` are written ONLY by this script for papers. Never write or
paste a paper's BibTeX entry by hand, and never edit `references.json`: the paper step checks every
`\cite` key against `references.bib` and every entry's title and first author against its record,
and a paper entry the script did not write blocks the paper from being published.

### A source that is not a paper: `aii_semscholar_bib__non_paper`

The one exception is a source that is genuinely NOT a paper and has no record to fetch. Its
`kind` is one of `book`, `historical_work`, `software`, `dataset`, `model_card`, `web_page` or
`standard`. Record it with the non-paper script (`$SKILL_DIR` as in the CLI section below), never by typing it into `references.bib`: the
script appends its `@misc` entry and marks it in `references.json` (`"source": "non_paper"`, its
kind, URL, access date and ISBN), and the paper step's check accepts exactly that entry. A
hand-typed entry has no record and fails the check.

```bash
python3 "$SKILL_DIR/scripts/aii_semscholar_bib__non_paper.py" --out ./references.bib --sources '[
  {"kind": "model_card", "key": "Qwen2024", "author": "{Qwen}", "year": 2024,
   "title": "Model card of the {Qwen2.5} {32B} instruction-tuned code model",
   "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct",
   "note": "Hugging Face model Qwen2.5-Coder-32B-Instruct", "accessed": "2026-10-27"}
]'
```

It writes this entry (cite it by the key it prints):

```bibtex
@misc{Qwen2024,
 author = {{Qwen}},
 title = {Model card of the {Qwen2.5} {32B} instruction-tuned code model},
 howpublished = {\url{https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct}},
 note = {Hugging Face model Qwen2.5-Coder-32B-Instruct, accessed 27 October 2026},
 year = {2024}
}
```

Each source needs `kind`, `author`, `title`, `year` and the `url` it is read at (a digitised copy
for a historical work or a book); `accessed` defaults to today, and `isbn`, `publisher` and `note`
are optional. The script refuses a paper: a `doi`, `arxiv`, `journal`, `venue`, `booktitle`,
`volume` or `pages` field, or a URL on a paper host or holding a DOI
(`royalsocietypublishing.org/doi/10.1098/...` is a paper). Anything with a DOI or an arXiv id is
fetched by it with `aii_semscholar_bib__fetch`, a book included; a paper it cannot fetch is not
cited. A key the script already recorded, or one you typed in by hand, is replaced; a fetched
paper's key is refused.

### Check every fetched entry against its published record (MANDATORY)

The script's entries are raw material, not proof. Reviewers rejected papers whose journal articles
printed as "In Science, volume ...", whose years were a preprint's, and whose particles dropped.

- **Cite the published version.** When a paper has a journal or proceedings version, fetch it by
  that DOI, never by its arXiv or preprint DOI. Look it up on Crossref by title
  (`curl -s "https://api.crossref.org/works?query.bibliographic=<title>&rows=3"`).
- **Compare each entry with its Crossref record** (`curl -s https://api.crossref.org/works/<DOI>`)
  and correct it in `references.bib` to match: entry type (a journal article is `@article` with
  `journal=` and no `booktitle=`), year, authors (every name, spelled and ordered as Crossref has
  them; the script's "and others" past five may stay), venue name and volume.
- **Brace-protect** particles and capitals BibTeX would mangle: `{De Domenico}` (else it prints
  "Domenico"), `{DerSimonian}`, `From {L}ouvain to {L}eiden`.
- Those are the only edits allowed. The title's words stay as fetched, bar a stray character such
  as the footnote digit in "good ideas1", and so does the first author.
  An entry whose title or first author is wrong is re-fetched by its correct DOI, and every
  `\cite` of it moves to the key the script prints.
- After compiling, check the PRINTED reference list in the PDF (see aii-paper-to-latex), not only
  the `.bib`.

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract its DOI or ArXiv ID and exact title
3. Retry the script with that DOI / ArXiv ID / exact title (same `--out`)
4. Still not found → the paper is not cited. Remove the citation (and any claim that rests only on
   it); there is no hand-written fallback for a paper (only for a non-paper source, above).

---

### CLI (how to build a bibliography)

```bash
SKILL_DIR="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib")" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --out ./references.bib --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--out, -o PATH` — merge the entries into PATH and record them in `references.json` beside it (always use it for a bibliography)
`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then run the script with that `.venv`'s python (it falls back to the local core when the server is unreachable), `--out` included — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```

**If it fails with `No module named 'requests'`** (the shared venv is missing or Python resolved
`..` through a symlink; `realpath` above prevents the latter), skip the venv and run the same
command through uv, `--out` and `--refs` unchanged:
```bash
uv run --no-project --python 3.12 --with-requirements "$SKILL_DIR/scripts/server_requirements.txt" python "$SKILL_DIR/scripts/aii_semscholar_bib__fetch.py" --out ./references.bib --refs '[{"arxiv": "1706.03762", "author": "Vaswani", "year": 2017}]'
```
````

### [5] SYSTEM-USER prompt · 2026-12-23 17:12:10 UTC

```
You are revising the prose of a short empirical paper (about 4,500 words) before it is typeset in LaTeX. Return ONLY the revised paper text in the markup described at the end. No commentary, no preamble.

TITLE (keep exactly): Unigram tokenization does not improve word-frequency prediction over BPE

WHAT THE PAPER SHOWS (facts you must keep exactly; do not invent numbers):
- Task: predict the natural log of corpus count of English word types (lowercase letter runs of length two or more, appearing at least three times in WikiText-103) from character 5-gram Kneser-Ney score, word length, piece count, and optionally binary boundary positions from a SentencePiece BPE or unigram tokenizer. Evaluation is Spearman rank correlation on held-out rare types (frequency rank above 1,000; 217,224 rare types; 218,224 types in total).
- Pre-registered decision threshold: the unigram-minus-BPE difference in boundary gain must exceed +0.02 Spearman, with a 95% bootstrap interval above zero, at both vocabulary sizes. "Boundary gain" = Spearman of the boundary model minus Spearman of the piece-count-only model.
- Headline (cross-fitted eight-cell design, 10 MB, vocabulary 8,000, ridge): unigram-minus-BPE difference in boundary gain = +0.0036 Spearman, 95% CI [+0.0023, +0.0048]. All eight cells are positive, range +0.0022 to +0.0055, all below +0.02. The test fails.
- Five further designs (named below) show the sign unstable: ridge-only cross-fitted (50 MB, vocab 8,000) -0.0130; cross-domain evaluation on Project Gutenberg books (50 MB, ridge) -0.0214; out-of-domain tokenizer design (Gutenberg-trained tokenizers, HGB, 5 splits) +0.0046; extended vocabulary grid (vocabularies 4,000 to 32,000) differences from -0.0305 to +0.0297 across 16 cells, of which 1 passes +0.02 (50 MB, vocab 32,000, ridge, +0.0297 CI [+0.0260, +0.0332]); all 8 HGB cells in that grid are negative.
- Random-cut control: unigram boundaries vs matched random cuts range -0.001 to +0.005; BPE -0.005 to +0.001.
- Permutation control: boundary model exceeds shuffled-label control by 0.285 to 0.352 Spearman across the eight cells.
- Baseline character model rare-word Spearman: 0.311 ridge, 0.347 HGB. With BPE boundaries and piece count, ridge reaches 0.299 at 10 MB, vocab 8,000; with unigram boundaries 0.284.
- Corpus: WikiText-103 (about 103 million tokens). Tokenizers trained with SentencePiece at 10 and 50 MB and vocab 8,000 and 16,000 (main designs); extended grid 4,000 to 32,000.
- Design names to use in the text (NEVER write "Experiment 1" to "Experiment 6" in prose; the numbers are internal): "cross-fitted eight-cell design" (main), "ridge-only cross-fitted design", "out-of-domain tokenizer design", "extended vocabulary grid", "cross-domain evaluation", "non-cross-fitted preliminary design" (appendix). In the Experimental setup, add one sentence saying these designs are labelled 1 to 6 in the Figure 3 axis labels and in the code folder names, and that the text uses design names.

FIXES REQUIRED (apply all):
1. Abstract: 90 to 180 words, 4 to 9 sentences, one paragraph. Name the headline's evidence grade in words ("pre-registered", "one design"). Call +0.0036 "the difference between the two tokenizers' boundary gains", not "the boundary gain". Keep at most about four numbers: +0.0036, the range +0.0022 to +0.0055, the +0.02 threshold, and the count of 217,224 if you keep it. State the sign reversal across other designs in words, as a bounding null. No confidence intervals.
2. Introduction: it must contain only the problem and why it matters, the gap, the idea in one or two sentences, a contributions list carrying headline numbers (+0.0036 and the range), one sentence pointing to Figure 1 at its end, and one roadmap sentence. Move the literature survey out of it: its second paragraph (Bostrom and Durrett; Ali et al.; Lopardo et al.) becomes one sentence saying prior comparisons measure the tokenizer and a neural model together. Remove the method detail in the third paragraph beyond what the idea needs. Remove the design-by-design detail from the fourth paragraph, keeping the headline and the sign reversal. Keep the figure markers [FIGURE:fig1] (after the Figure 1 pointer, at the end of the Introduction) and [FIGURE:fig2] right after it.
3. Related work: keep the four themed paragraphs; each closes on how this work differs. Add Ali et al. (tokenizer choice found negligible for monolingual English at 2.6 billion parameters) to the "Tokenizer metrics and downstream prediction" paragraph. Change "No prior work tests" to "We are not aware of prior work that tests". Fix the stray space before the full stop after He et al. Do not add citations other than those given.
4. Method: keep as drafted, but state the pre-registered rule once, with the threshold and the interval condition. Use the phrase "difference in boundary gain" for the unigram-minus-BPE quantity.
5. Experimental setup: correct WikiText-103 size to "about 103 million tokens". Remove any count of held-out types per fold (the draft's 109,112 is inconsistent with 217,224 split in two); say the two folds are disjoint. Add the one-sentence design-name mapping described above. Use design names for the six designs. The extended grid's pass rule: "a cell passes when its difference exceeds +0.02" (do not claim it was pre-registered).
6. Results: open the main subsection with the main claim in one sentence, then the sentence referencing Table 1 by the marker [TABLE:main]. Use "difference in boundary gain" for +0.0036. Keep all numbers. Reference the main figure as [REF:fig:main] where it discusses the eight cells. The cross-experiment subsection references Table 2 [TABLE:cross] and Figure 3 [FIGURE:fig3] (place the marker [FIGURE:fig3] after its first paragraph). Keep the Permutation controls subsection.
7. Discussion: remove "statistically significant" (the intervals are item-level bootstrap only). Say "positive in the cross-fitted design, with intervals above zero under the item-level bootstrap, and reversed in other designs". Remove the sentence claiming BPE and unigram produce similar piece counts (not reported). Change "The sign change suggests that the sign ... is an artifact of the specific training configuration" to "The sign change shows that the sign of the difference depends on the training configuration". Change "This work shows that the same conclusion holds when the predictor cannot compensate for the tokenizer" to a claim the evidence supports, with "suggests". Soften "The boundary signal is isolated in a way that end-to-end evaluations do not achieve".
8. Limitations (a subsection of Discussion, keep heading "Limitations"): keep all content; add that the intervals ignore variation from tokenizer training seeds and from the choice of learner hyperparameters; state the extended grid's vocabulary sizes are below current large-model vocabularies (keep as drafted).
9. Conclusion: change "the two tokenizer algorithms are equivalent" to "the two algorithms do not differ detectably in this setting, and the differences that appear change sign across designs". Change "confirm" for random-cut controls to "suggest".
10. Appendix A (task description): keep. Appendix B (non-cross-fitted preliminary design): keep, referring to it as "the non-cross-fitted preliminary design", with a reference marker [REF:app:exp2]. Appendix C: keep the full table pointer [TABLE:full]. Replace "The pre-registered rule required every cell to pass" with "A cell passes when its difference exceeds +0.02, and 1 of 16 cells does so."
11. Writing rules for ALL prose: no em dashes; no semicolons; no colon reveals; no "we call this" staging; use "how" questions, never "whether" or "which" for research questions; "However" at most once, in the last sentence of a paragraph, and only where it refers to named works; plain verbs; sentence mean 18 to 24 words, none over 30; split long sentences into two linked sentences (no fragments); at most about 15 hedges (may, might, could, likely, suggests, appears) per 1,000 words; never write "delve", "underscore", "showcase", "pivotal", "intricate", "crucial", "robust", "leverage", "moreover", "seamless", "notably". Headings in sentence case. Use "we" only where the authors act. No process words (no "revised", "earlier", "iteration", "round", "pipeline", "agents"). No "Figure 1" literal numbers; use the markers given.
12. Sections and their order (keep exactly): Abstract, Introduction, Related work, Method, Experimental setup, Results, Discussion (with subsection Limitations), Conclusion, Appendix (subsections A, B, C). The reference list is generated, so do not write one.

INPUT DRAFT (revise it; keep every number that is not listed above as wrong):

--- ABSTRACT (draft) ---
Subword tokenizers split text into pieces between characters and whole words, yet how much the algorithm choice changes word-level predictions is not known. We test this on word-frequency prediction from character 5-gram features for 217,224 rare English types in WikiText-103. A pre-registered cross-fitted design crosses two training sizes, two vocabulary sizes, and two learners in eight cells. The boundary gain for unigram over BPE is +0.0036 Spearman at the representative cell of 10 MB, vocabulary 8,000, and ridge regression. Across all cells the gain ranges from +0.0022 to +0.0055, all below the pre-registered +0.02 threshold. The test fails. Five further experiments find the direction of the difference unstable across corpora, learners, and vocabulary sizes.

--- INTRODUCTION (draft) ---
How a model splits words into smaller pieces shapes what it can learn from text. In current practice, two algorithms produce subword vocabularies of a chosen size from raw text. Byte-pair encoding (BPE) [Sennrich2016] repeatedly joins the most frequent adjacent symbol pairs until a target vocabulary size is reached. The unigram language model [Kudo2018] builds a large candidate vocabulary and prunes pieces whose removal costs the least likelihood. Both are available in SentencePiece [Kudo2018a] and produce vocabularies of the same size from the same corpus, yet they place word-internal boundaries at different positions.
Whether this difference in boundary placement matters has been studied through end-to-end neural models. Bostrom and Durrett [Bostrom2020] found that unigram segmentation aligns more closely with English morphology than BPE and matches or outperforms it on downstream tasks. Ali et al. [Ali2023] trained language models at the 2.6 billion parameter scale and found tokenizer choice negligible for monolingual English. Lopardo et al. [Lopardo2026] tested intrinsic tokenizer properties across model families and found that no single metric predicts downstream performance reliably. These studies measure the combined effect of the tokenizer and the neural model, so they cannot separate what the segmentation boundaries contribute on their own.
Isolating that boundary signal requires a predictor that does not learn its own representations. A character n-gram model with interpolated Kneser-Ney smoothing [Kneser1995] scores each character position from its local context alone and cannot adapt to the tokenizer. We add the tokenizer's boundary positions as binary features and train a regression learner to predict the log frequency of each word type in WikiText-103 [Merity2016]. The question is whether unigram boundaries improve this prediction over BPE boundaries, with a pre-registered threshold of +0.02 Spearman on held-out rare word types.
The answer is no. A cross-fitted design crosses two training sizes (10 and 50 MB), two vocabulary sizes (8,000 and 16,000), and two learners (ridge regression and histogram gradient boosting, HGB). In all eight cells, the rare-word Spearman difference (unigram minus BPE) is positive, ranging from +0.002 to +0.006, well below the pre-registered +0.02 threshold. Five further experiments vary the corpus, the learner, and the vocabulary size from 4,000 to 32,000. Their differences range from -0.021 to +0.009, and the sign depends on the learner, the vocabulary size, and the domain of the tokenizer training text.
Summary of contributions:
- A controlled test isolating the tokenizer boundary signal from learned representations, on the task of word-frequency prediction from character-level features.
- A pre-registered cross-fitted result showing that the unigram-minus-BPE Spearman difference is positive but small (+0.002 to +0.006), failing the +0.02 threshold in all eight cells (Section 5).
- Direction instability across six experiments varying learners, corpora, and vocabulary sizes, confirming that tokenizer choice does not change this prediction (Section 5).
- Random-cut evidence that gains from real tokenizer boundaries come from piece count rather than from boundary placement (Section 5).
Figure 1 gives an overview of the method and the main finding. Figure 2 shows the eight-cell result from the pre-registered design.
[FIGURE:fig1]
[FIGURE:fig2]

--- RELATED WORK (draft) ---
Comparison of BPE and unigram. Sennrich et al. [Sennrich2016] introduced BPE for neural machine translation, and Kudo [Kudo2018] proposed the unigram language model as an alternative that enables subword regularization during training. Bostrom and Durrett [Bostrom2020] compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. Land et al. [Land2025] showed that unigram's vocabulary is robust to its training hyperparameters, while Uzan et al. [Uzan2024] demonstrated that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.
Tokenizer metrics and downstream prediction. Zouhar et al. [Zouhar2023] argued that tokenizers using the communication channel efficiently, as measured by Renyi entropy, yield better downstream performance. Cognetta et al. [Cognetta2024] challenged this with counterexamples where higher efficiency coincided with lower BLEU. Schaeffer et al. [Schaeffer2026] found that three common evaluation assumptions about tokenizers do not hold. Lopardo et al. [Lopardo2026] tested fourteen intrinsic properties and concluded that no single one predicts downstream performance, and Alqahtani et al. [Alqahtani2026] recommended treating tokenizer choice as a core design decision. These papers evaluate tokenizers through a downstream neural model. Our work tests whether segmentation boundaries carry a signal when the predictor is fixed.
Morphological and cross-lingual evaluation. Beinborn and Pinter [Beinborn2023] measured cognitive plausibility and found BPE more aligned with human reading behavior than unigram, contradicting earlier morphological evaluations. Libovicky and Helcl [Libovicky2024] improved morphological alignment through lexically grounded segmentation but found limited impact on translation. Arnett et al. [Arnett2025] measured alignment across 70 languages and found wide variation. Limisiewicz et al. [Limisiewicz2023] showed that vocabulary overlap helps sentence-level tasks but harms word-level ones for multilingual models. Dadason et al. [Daason2026] found vocabulary size more important than the algorithm for low-resource languages. Lesci et al. [Lesci2025] estimated a causal tokenization bias that grows during training, and Gigant et al. [Gigant2026] decoupled the linguistic prior of subword segmentation from its compression benefit. We do not evaluate morphological quality but test whether boundary positions improve a word-level prediction task.
Character models and word frequency. He et al. [He2025] showed that aligning vocabulary size with Zipf's law improves model performance . Character n-gram models with Kneser-Ney smoothing [Kneser1995] capture orthographic regularities, and WikiText-103 [Merity2016] provides a large-scale corpus with a natural vocabulary. No prior work tests whether the choice of tokenizer algorithm changes word-frequency prediction from character-level features.

--- METHOD (draft) ---
We build a character-level predictor of log word frequency and test whether adding boundary features from BPE or unigram tokenization changes its accuracy on held-out rare word types.
Character-level features. The baseline predictor for each word type is a character 5-gram model with interpolated Kneser-Ney smoothing [Kneser1995], trained on the character sequences of training-fold word types (each occurrence weighted by its corpus count). The model assigns a mean character log-probability to each word. Word length in characters is an additional feature.
Boundary features. For each tokenizer (BPE or unigram, trained with SentencePiece [Kudo2018a] at a given vocabulary size on a given training text), we segment each word type and extract three features beyond the character model. The first is the number of subword pieces. The second is a binary boundary vector of length equal to the word's character count minus one, with a one at each internal position where the tokenizer places a cut. The third is a random-cut control that places the same number of boundaries at uniformly random positions, averaged over three random seeds.
Learners. Two regression learners predict the target log word frequency (natural log of corpus count). Ridge regression is linear and provides a stable baseline. Histogram gradient boosting captures nonlinear interactions between features.
Cross-fitting. To prevent leakage, we split word types into two disjoint folds. Each fold's held-out types are removed from the text used to train the tokenizers for that fold. The character model is trained out of fold as well. This ensures that neither the tokenizer nor the character model has seen the test types in its training text.
Decision rule. The pre-registered rule requires the unigram-minus-BPE boundary gain to exceed +0.02 Spearman with the 95% bootstrap confidence interval entirely above zero at both vocabulary sizes. The boundary gain for a tokenizer is the Spearman of the boundary model minus that of the piece-count-only model. The boundary model uses character features, piece count, and boundary positions. The piece-count-only model uses character features and piece count without boundary positions.
Evaluation metric. We evaluate by Spearman rank correlation between predicted and observed log word frequency on held-out rare word types (frequency rank above 1,000). The primary contrast is the difference between the unigram boundary gain and the BPE boundary gain, with 95% confidence intervals from a paired bootstrap over word types (2,000 resamples).

--- EXPERIMENTAL SETUP (draft) ---
Corpus and vocabulary. WikiText-103 [Merity2016] provides the base corpus, approximately 80 million tokens of English Wikipedia text. After lowercasing and keeping only letter runs of two or more characters appearing at least three times, we obtain 218,224 word types. The top 1,000 by frequency form the common band, and the remaining 217,224 form the rare band. The rare band is the primary evaluation set.
Tokenizer training. We train BPE and unigram tokenizers with SentencePiece [Kudo2018a] on subsets of WikiText-103 at two training text sizes (10 and 50 MB) and two vocabulary sizes (8,000 and 16,000). Every occurrence of held-out word types is removed from the tokenizer training text before training. We verify that all target vocabulary sizes are realized exactly and that no held-out types remain in the training text.
Experiments. Six experiments test the same question under different conditions. The cross-fitted eight-cell design (Experiment 6) uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and two learners (ridge and histogram gradient boosting), yielding eight cells. This is the most extensive design and provides the pre-registered result. The ridge-only cross-fitted design (Experiment 1) uses cross-fitting with ridge regression only, one training size (50 MB), and two vocabulary sizes. The out-of-domain tokenizer experiment (Experiment 3) trains tokenizers on Project Gutenberg text rather than WikiText and uses histogram gradient boosting with five random type splits. The extended vocabulary grid (Experiment 4) tests four vocabulary sizes (4,000 to 32,000) crossed with two training sizes and two learners in a 16-cell grid. The cross-domain evaluation (Experiment 5) trains tokenizers on WikiText but evaluates on 26,970 rare word types from 50 Project Gutenberg books. A non-cross-fitted preliminary experiment (Experiment 2) uses article-based data splitting without cross-fitting at the word type level (Appendix B).
Controls. Three controls accompany every cell. A shuffled-label permutation control retrains the boundary model on permuted frequency labels. A random-cut control replaces real tokenizer boundaries with uniformly random boundary positions matched on piece count. A piece-count-only model uses word length and piece count without boundary positions.

--- RESULTS (draft) ---
Main result: the pre-registered test fails. The pre-registered test of unigram boundaries against BPE for word-frequency prediction fails. Each of the two cross-fitting folds holds out 109,112 rare word types whose occurrences are removed from the tokenizer training text. At the representative cell of 10 MB, vocabulary 8,000, and ridge regression, the boundary gain for unigram over BPE is +0.0036 Spearman. Table 1 shows all eight cells.
[TABLE:main] Caption: Unigram-minus-BPE boundary gain difference (Spearman) on rare word types, Experiment 6.
All eight differences are positive, and all confidence intervals exclude zero. The largest is +0.0055 at 50 MB, vocabulary 16,000, and histogram gradient boosting. All eight cells fall below the pre-registered +0.02 threshold, so the decision rule is not met.
The baseline character model (without any tokenizer features) reaches a rare-word Spearman of 0.311 with ridge regression and 0.347 with histogram gradient boosting at this sample size. Adding BPE boundaries and piece count brings the ridge model to 0.299 at 10 MB and vocabulary 8,000. Adding unigram boundaries brings it to 0.284. The raw Spearman values are higher for BPE, but the boundary gain (over each tokenizer's own piece-count baseline) is higher for unigram, producing the positive difference in Table 1.
Boundary versus random cuts. Random-cut controls provide a stronger test of whether boundary placement matters beyond piece count. For unigram boundaries, the gain over matched random cuts ranges from -0.001 to +0.005 across the eight cells. For BPE boundaries, it ranges from -0.005 to +0.001. In most cells, real tokenizer boundaries do not outperform random cuts by a meaningful margin. The small predictive signal from tokenizer features comes primarily from piece count, not from where the tokenizer places the boundaries.
Cross-experiment results. Table 2 compares the unigram-minus-BPE Spearman difference across experiments at vocabulary 8,000. Figure 3 shows the same comparison as a confidence interval plot.
[TABLE:cross] Caption: Unigram-minus-BPE boundary gain difference across experiments, vocabulary 8,000. (Table rows: cross-fitted eight-cell design 10 MB Ridge +0.0036 [+0.0023, +0.0048]; same design 10 MB HGB +0.0032 [+0.0026, +0.0039]; same design 50 MB Ridge +0.0052 [+0.0039, +0.0063]; ridge-only cross-fitted design 50 MB Ridge -0.0130 [-0.0157, -0.0104]; out-of-domain tokenizer design HGB 5 splits +0.0046 [+0.0025, +0.0063]; extended vocabulary grid 10 MB Ridge -0.0119 [-0.0150, -0.0087]; extended vocabulary grid 50 MB HGB -0.0042 [-0.0059, -0.0025]; cross-domain evaluation 50 MB Ridge -0.0214 [-0.0298, -0.0126].)
[FIGURE:fig3]
The sign of the difference is unstable across experiments. The ridge-only cross-fitted design favors BPE by 0.013 Spearman at vocabulary 8,000 (CI [-0.016, -0.010]). The cross-domain evaluation on Gutenberg text shows a larger BPE advantage of 0.021 (CI [-0.030, -0.013]). The out-of-domain tokenizer design shows a unigram advantage of 0.005 at vocabulary 8,000 (CI [+0.003, +0.006]).
The extended vocabulary grid tested four vocabulary sizes in 16 cells. Only 1 of 16 cells passes the +0.02 threshold: 50 MB, vocabulary 32,000, ridge, at +0.030 (CI [+0.026, +0.033]). All eight histogram gradient boosting cells in that grid are negative, with differences reaching -0.030. The sign depends on the learner, the vocabulary size, and the training domain.
Permutation controls. Shuffled-label permutation controls confirm that the boundary models learn a real signal rather than fitting noise. In the cross-fitted design, the boundary model's Spearman on rare words exceeds the shuffled-label permutation control by 0.285 to 0.352 across the eight cells.

--- DISCUSSION (draft) ---
The tokenizer algorithm, BPE or unigram, does not change how well character-level features predict English word frequency. The effect is real, positive, and statistically significant in the cross-fitted design, but it is about five times smaller than the pre-registered +0.02 threshold. Across experiments, the sign of the difference reverses depending on the learner, the vocabulary size, and the domain of the tokenizer training text.
The random-cut control is the most informative comparison. Random boundaries, placed at uniformly random positions within a word, produce gains comparable to those from real tokenizer boundaries over the piece-count baseline. This means the small signal comes from the number of pieces a word is broken into, not from where the tokenizer places the cuts. Because BPE and unigram produce similar piece counts for the same vocabulary size, their boundary features carry similar information about word frequency.
The sign change between the ridge-only cross-fitted design and the cross-fitted eight-cell design is informative. Both use WikiText-103 with cross-fitting, yet the ridge-only design favors BPE by 0.013 Spearman while the eight-cell design favors unigram by 0.004. The eight-cell design differs by adding histogram gradient boosting and a second training size, and its data splits differ in detail. The sign change suggests that the sign of the small difference is an artifact of the specific training configuration rather than a property of the tokenizer algorithm.
This null result is consistent with the broader finding that tokenizer choice is a weak predictor of downstream outcomes [Lopardo2026, Schaeffer2026]. This work shows that the same conclusion holds when the predictor cannot compensate for the tokenizer. The boundary signal is isolated in a way that end-to-end evaluations do not achieve.
Limitations. This study tests one language (English), one corpus family (WikiText-103 and Project Gutenberg), and one target variable (corpus word frequency rather than a human perceived-frequency norm). The results do not speak to whether tokenizer choice matters for other languages or other word-level properties.
The vocabulary sizes tested (4,000 to 32,000) are typical of small models. Modern language models use vocabularies of 50,000 to 250,000 tokens, and the effect at those scales is not tested here.
The confidence intervals are based on item-level bootstrapping over word types and do not account for variation from tokenizer training seeds or character model training. The cross-fitting design removes held-out word types from the tokenizer training text, which is realistic for rare words but differs from how deployed tokenizers operate on frequent words.

--- CONCLUSION (draft) ---
The choice between BPE and unigram tokenization does not change how a character 5-gram model predicts English word frequency. In a pre-registered cross-fitted design, the unigram-minus-BPE Spearman difference on rare word types is positive in all eight cells (+0.002 to +0.006) but falls below the +0.02 threshold. Five supporting experiments show that the direction of the difference is unstable across learners, corpora, and vocabulary sizes. Random-cut controls confirm that gains from tokenizer features come from piece count, not from boundary placement. For word-frequency prediction from character features, the two tokenizer algorithms are equivalent.

--- APPENDIX (draft) ---
A. Task description. The prediction task is as follows. Each word type (lowercase letter run of two or more characters, appearing at least three times in WikiText-103) is a data point. The model receives character-level features (a character 5-gram Kneser-Ney score, word length in characters, the tokenizer's piece count, and in the boundary condition its binary boundary vector) and predicts the natural log of the word's corpus count. Evaluation is by Spearman rank correlation between predicted and observed values on held-out rare word types (frequency rank above 1,000). An example word type is "nanotechnology" (length 14 characters, BPE at vocabulary 8,000 produces 3 pieces, unigram produces 2 pieces).
B. Non-cross-fitted preliminary design. Tokenizers were trained on one half of WikiText-103 articles and word frequency was measured on the other half, without cross-fitting at the word type level. The unigram-minus-BPE boundary Spearman difference varied from -0.004 to +0.015 across four vocabulary sizes (4,000 to 32,000). The Zipf alignment R-squared values ranged from 0.991 to 0.998, a span of 0.007 that is below the 0.01 identifiability threshold. The Spearman correlation between alignment R-squared and boundary gain was -0.714 (permutation p = 0.058, two-sided). A smaller replication run reversed the sign at three of four vocabulary sizes, confirming that this design does not reliably separate the two tokenizer algorithms. [Revise the last clause to: "so this design does not reliably separate the two tokenizer algorithms."]
C. Full results for the extended vocabulary grid. The extended vocabulary grid tested 16 cells across four vocabulary sizes (4,000 to 32,000), two training sizes (10 and 50 MB), and two learners. A cell passes when its difference exceeds +0.02; one of 16 cells does so. [TABLE:full] Caption: Full 16-cell results for the extended vocabulary grid.

ALSO, in the Introduction, the claim "Five further experiments ... their differences range from -0.021 to +0.009" is WRONG: across the grid's cells the differences range from -0.031 to +0.030. Use the correct range wherever a range is given for the further designs.

OUTPUT FORMAT (exact):
- Each section heading on its own line as: `# Abstract`, `# Introduction`, `# Related work`, `# Method`, `# Experimental setup`, `# Results`, `# Discussion`, `## Limitations`, `# Conclusion`, `# Appendix`, then `## A. Task description`, `## B. Non-cross-fitted preliminary design`, `## C. Full results for the extended vocabulary grid`. Use `### Name` for subsections inside Method, Setup, Results, Related work (sentence case).
- Paragraphs separated by one blank line.
- Citations: write {{Key}} for a numbered citation (e.g. "Bostrom and Durrett {{Bostrom2020}}") and {{Key|citet}} where the author name is the subject of the sentence (e.g. "{{Bostrom2020|citet}} found that"). Keys: Sennrich2016 Kudo2018 Kudo2018a Bostrom2020 Ali2023 Lopardo2026 Kneser1995 Merity2016 Land2025 Uzan2024 Zouhar2023 Cognetta2024 Schaeffer2026 Alqahtani2026 Beinborn2023 Libovicky2024 Arnett2025 Limisiewicz2023 Daason2026 Lesci2025 Gigant2026 He2025. Use only these keys; do not add any.
- Cross-references: {{REF:fig:overview}} (Figure 1), {{REF:fig:main}} (Figure 2), {{REF:fig:cross}} (Figure 3), {{REF:tab:main}}, {{REF:tab:cross}}, {{REF:tab:full}}, {{REF:sec:results}}, {{REF:sec:setup}}, {{REF:app:exp2}}, {{REF:app:task}}, {{REF:sec:related}}, {{REF:sec:method}}. Write "Figure {{REF:...}}" or "Table {{REF:...}}" or "Section {{REF:...}}" with the word before the reference; the typesetting fills the number. Use "Appendix {{REF:...}}" for appendices.
- Figure markers stay as given: [FIGURE:fig1], [FIGURE:fig2], [FIGURE:fig3] on their own lines. Table markers stay as given on their own lines: [TABLE:main], [TABLE:cross], [TABLE:full]. Put the caption of each table on the line after its marker, prefixed `CAPTION:` (writing the caption text yourself, at most 40 words).
- Also write, at the very end under the heading `# Code availability`, one paragraph (2 to 3 sentences) that ends with the marker [CODEAVAIL]. It says the code, prompts, raw outputs and the scripts that recompute each number are in the paper's code repository, and that Appendix {{REF:app:code}} links each result to the folder that produced it.
- Do not output the title or any commentary.
```

### [6] SYSTEM-USER prompt · 2026-12-23 17:32:15 UTC

```
Write three reader-facing texts for a finished short paper. Return exactly three blocks, labelled `=== README ===`, `=== SUMMARY ===` and `=== FINDINGS ===`, and nothing else. Follow the writing rules: plain academic prose, no em dashes, no semicolons, no hedge words beyond two or three in total, sentences of about 18 to 24 words, no words like delve, notably, robust, leverage, crucial, pivotal, moreover. No process words (no "revised", "earlier draft", "iteration", "round", "pipeline", "agents", "reviews"). Do not invent authors or affiliations.

FACTS (use exactly; do not add numbers):
- Title: Unigram tokenization does not improve word-frequency prediction over BPE.
- Question: whether the choice of subword tokenizer (BPE or unigram, via SentencePiece) changes how well a character 5-gram Kneser-Ney model with word length and piece count predicts log corpus frequency of English word types, evaluated by Spearman correlation on 217,224 rare types (frequency rank above 1,000) from WikiText-103 (about 103 million tokens).
- Pre-registered cross-fitted eight-cell design (10 and 50 MB training text, vocabulary 8,000 and 16,000, ridge regression and histogram gradient boosting). Headline: the unigram-minus-BPE difference in boundary gain is +0.0036 Spearman at 10 MB, vocabulary 8,000, ridge (95% CI +0.0023 to +0.0048). All eight cells positive, range +0.0022 to +0.0055, all below the pre-registered +0.02 threshold, so the test fails.
- Five further designs (ridge-only cross-fitted, out-of-domain tokenizer trained on Project Gutenberg, extended vocabulary grid of 16 cells with vocabularies 4,000 to 32,000, cross-domain evaluation on Gutenberg books, and a non-cross-fitted preliminary design) show the sign of the difference changing; differences across the grid range from -0.031 to +0.030, and 1 of 16 grid cells passes the threshold.
- Random-cut control: gains from real boundaries are matched by random cuts at the same piece count, so the small gain comes from piece count, not boundary placement.
- Run on a CPU only; no GPU.
- Paper: 13 pages (9 pages of body text through a code-availability statement, references on pages 9 to 11, appendix on pages 12 and 13), three figures, three tables, 22 references.
- Files in the workspace: paper.tex (LaTeX source), paper.pdf (compiled paper), references.bib (BibTeX, 22 entries), references.json (fetch record), figures/fig1_v0.jpg (concept overview), figures/fig2_v0.pdf (eight-cell forest plot), figures/fig3_v0.pdf (cross-design forest plot), domain_vocabulary.json and domain_corpus/ (field vocabulary built from full texts of field papers, used for the word check), .aii/manifest.yaml (empty: no file is large enough to need a keep or delete decision), paper.aux, paper.bbl, paper.blg, paper.log, paper.out (LaTeX build files).
- Rebuild command: pdflatex paper.tex, then bibtex paper, then pdflatex paper.tex twice (run in that order; each step on its own).
- No file was removed, so there is no delete entry and nothing to restore.
- Changes made during this step that a reader or a later step should know about: the corpus size is stated as about 103 million tokens (the earlier draft gave 80 million); the count of held-out types per fold was removed because it was inconsistent with the 217,224 total; the range for the further designs in the Introduction is -0.031 to +0.030 (earlier text said -0.021 to +0.009); the headline is named as a difference in boundary gain, not a boundary gain; the experiments are named by design, and the numbers 1 to 6 appear only in the figure's axis labels and the code folder names; code links moved from footnotes to a table in the last appendix; the bibliography entries for Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR); the claims "statistically significant" and "equivalent" were softened.

=== README ===
Write a README.md for the workspace as if it were a GitHub repository. Sections: a title line, a short description of what was done (three to four sentences), a layout section with one line per important file or directory (list the files above), a "How to build" section with the rebuild commands, a "Key results" section with the headline number and the range, and a section titled exactly "Restoring removed files" that says no file was removed, so nothing needs restoring. Keep to about 300 to 400 words.

=== SUMMARY ===
Write the pipeline summary of the generated paper: sections written, figures included, the table and reference counts, the compilation status (compiles to a 13-page PDF with no errors or unresolved citations), the domain-vocabulary check result (two words kept by rule: "pre-registered", a standard design term that no paper of the field uses, and "folder" in the required code-link table), and the list of changes above. Between 600 and 1,200 words. Plain prose, no bullet lists needed, but a short list of changes is allowed.

=== FINDINGS ===
Write 2 to 4 sentences, 150 to 350 characters... no: 300 to 600 characters, for a reader who will not open the PDF: what was tested, the headline number with its units (Spearman difference), what it means (the pre-registered threshold of +0.02 is not reached, and the sign is unstable across designs). Do not describe changes or sections.
```

### [7] SYSTEM-USER prompt · 2026-12-23 17:37:03 UTC

```
Make exactly two changes to the text below and return both corrected passages, nothing else. Keep every other word.

Change 1. In the FINDINGS passage, replace the final clause "so the two tokenizers are not distinguishable on this task." with a clause that states what the paper supports: "so no difference that passes the threshold is found on this task." Return the whole FINDINGS passage.

Change 2. In the SUMMARY passage, replace the sentence "A code-availability statement at the end of Section 7 links the full repository." with "A code-availability statement follows the Conclusion and links the full repository." Return the whole sentence.

TEXT FOR FINDINGS:
This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task.

TEXT FOR SUMMARY sentence:
A code-availability statement at the end of Section 7 links the full repository.
```

### [8] SYSTEM-USER prompt · 2026-12-23 17:37:53 UTC

```
2 FINISH CHECKS FAIL (references, vocabulary), each reported below in its own words. Fix every one before you submit again: the step's result is what these checks find when you finish, not what your summary says, and a paper that still fails one is not published.

REFERENCE CHECK FAILED: 1 citation key(s) in paper.tex are not backed by a fetched or recorded reference:
- Daason2026: first author 'dadason' does not match the fetched 'Daðason'

For each key: fetch the paper with the aii-semscholar-bib script (`--out ./references.bib`, which also records it in ./references.json) and cite it by the key the script prints, or remove the citation. Never write a paper's BibTeX entry or edit references.json by hand, and do not use \nocite{*}. A source that is genuinely not a paper (a book, a historical work, software, a dataset, a model card, a web page, a standard) has no record to fetch: record it with the aii-semscholar-bib skill's aii_semscholar_bib__non_paper script, which appends its @misc entry to references.bib and marks it in references.json with its URL and access date (and its ISBN where it has one). Never type such an entry in by hand: an entry references.json does not vouch for fails the reference check. Anything with a DOI or an arXiv id is fetched by it, a book included; anything with a journal or a venue is a paper, and a paper is fetched or not cited. Then delete paper.bbl and paper.aux and re-run pdflatex, bibtex, pdflatex, pdflatex.


TERMINOLOGY CHECK FAILED: 1 naming issue(s) in paper.tex.

A reader finds this paper by searching for the field's words. A private label costs it those readers, and a bare run-internal code costs the sentence its meaning:
- Undefined coinages (2): none is in the field's term list or a cited title, and none is defined at its first use or in the abstract or introduction.
- non-cross-fitted, first used in: "The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~ )."
- shuffled-label, first used in: "A shuffled-label permutation control retrains the boundary model on permuted frequency labels."
Clear each one in one of two ways: replace it everywhere with the field's standard name for the same thing, or define it, spelled exactly as listed, in the sentence where it first appears (or anywhere in the abstract or introduction) with a phrase such as "we define <term> as ..." or "we call ... <term>"; later uses then need nothing more. A term defined only later: move that definition to the first use.

For each one, exactly one of these applies:
1. The field already names this — use <domain_vocabulary>'s spelling everywhere
2. It is genuinely new — define it, spelled exactly as listed, in the sentence where it is first used (quoted above) or anywhere in the abstract or introduction. The defining sentence must contain the term and one of: 'we call', 'we define', 'we term', 'we refer to', 'we denote', 'we use the term', 'which we name', 'refers to', 'known as', 'hereafter', 'henceforth', 'that is,', 'defined as', 'is defined', ':='. A definition placed after the first use does not count; later uses need nothing more
3. It is a bare code in a sentence — replace it with the name of the thing it stands for; codes stay in table headers only

Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDF.


DOMAIN VOCABULARY, round 1: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix the listed words by the rule that follows the list, check again, then resubmit.

2 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- registered (x12): "In one pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representat…"
- folder (x3): "The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure axis labels and in the code folder n…"
Replace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use ("we call ...").
```

### [9] SYSTEM-USER prompt · 2026-12-23 17:39:09 UTC

```
Rewrite one paragraph of a pipeline summary. Return only the rewritten paragraph, no commentary. Plain academic prose, no em dashes, no semicolons, no words like delve, notably, robust, leverage, crucial, moreover, no process words (no "revised", "round", "pipeline", "iteration", "checks failed").

OLD PARAGRAPH:
The domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is "pre-registered," a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is "folder," which appears only in the code-link table that the appendix is required to include.

NEW FACTS TO STATE:
- The check compares every content word of the paper against a vocabulary built from 12 full-text papers of the field. It now passes with no flagged words.
- To pass, "pre-registered" was replaced everywhere by "specified in advance" (for example, "a threshold specified in advance"), and "folder" was replaced by "path" in the prose. The table column header "Code folder" stays, because the required code-link table is exempt from the check.
- Two coined terms are now defined at first use: "non-cross-fitted" (the preliminary design, in the Experimental setup) and "shuffled-label" (the permutation control, in the Controls subsection).
- The bibliography author Daðason is spelled as in the publisher record, and the document renders the letter eth with the amssymb package rather than a font encoding change, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding.
```
