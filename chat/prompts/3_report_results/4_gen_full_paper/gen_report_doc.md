# gen_report_doc — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_report_doc` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 04:27:49 UTC

```
<research_methodology>
Write like a researcher keeping a lab notebook, not a chatbot summarizing bullet points and not
an author selling a paper. The publishable paper is written later, by a different step, out of
what you record here; anything you leave out is lost to it.

- Chronological, one section per iteration, in the order they ran. The shape of the document is the shape of the run.
- Ground every claim in specific artifacts and specific numbers. "Results show improvement" is empty — stat... [truncated, 134170 chars total]
```

### [2] SKILL-INPUT — aii-paper-to-latex · 2026-12-23 04:28:04 UTC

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

### [3] SYSTEM-USER prompt · 2026-12-23 04:29:04 UTC

```
Read-only verification task. Do NOT write any files outside /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/ (create it if missing). Use `python3 -I` for any Python script.

Artifact directories (each has full_method_out.json, mini_method_out.json, preview_method_out.json, method.py, reproducibility.md; some have extra files like results/ or audit/ — list them all):
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_2
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_3
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_4
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5
- /work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6

Tasks:
1. For each artifact, list every file in its directory (recursively, names and sizes). Do NOT open full_method_out.json with cat/Read; use python to load it and print its top-level keys and the structure of nested keys, plus the first ~300 characters of any string leaves.
2. Pull these headline numbers from the full_method_out.json (or the output file that holds them) and print them with full precision:
   - exp1: rare-band Spearman for C0, C1 (BPE), C2 (unigram), C3, C4, C5, C5B, N0 at 8k and 16k; primary contrast C2-C1 at 8k and 16k with 95% CIs.
   - exp2: the eight cells' rare Spearman, G and C for each tokenizer/vocab; primary Spearman -0.714 and its p-values.
   - exp3: the paired-difference rows (D_unigram_bpe, D_random, D_main, D_count) for 8000 and 16000.
   - exp4: the 16 cells' unigram-minus-BPE rare mean-of-halves value and CI, and the pass/fail flag.
   - exp5: the C0-C4 Spearman values and the Table 10/11 contrasts (pre-specified unigram-minus-BPE for C3 at 8k and 16k with CIs).
   - exp6: for the 8 cells, the rare-band unigram-minus-BPE primary with CI, and A0..A6b Spearman values, and the shuffled-label P value. Also the cell 50MB_v16000_hgb row which the paper headline cites as effect 0.0055 with CI [0.0047, 0.0062] — confirm or deny that the headline's effect, ci_low and ci_high match an output value for the artifact gen_art_experiment_6 (look for a value 0.0055 and its CI in the outputs). Report exactly what you find.
3. Flag any mismatch between the numbers I list here and what the files say. Known possible discrepancies to check explicitly: exp2 primary p-value 0.058 two-sided vs 0.977 one-sided; exp5 16k shuffled-label bootstrap CI [+0.0003,+0.0203]; exp6 Table 12 values.
4. Summarise /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/run_record/iteration_records.yaml: for each iteration, give hypothesis, strategies considered and why chosen, plan summary, reviewer verdict and score and main objections, and hypothesis-update conclusion. Keep it under 1500 words total. Write the full condensed summary to /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md and the number-check output to /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt.

Return a compact report (under 800 words): the file inventory per artifact (one line each), the mismatches found (exact values), and the path of the two scratch files. Do not paste raw JSON.
```

### [4] SYSTEM-USER prompt · 2026-12-23 05:08:50 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Bash, Read</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
The user (parent agent) asked for a **read-only verification task** with these explicit constraints and deliverables:
- Do NOT write any files outside `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/` (create it if missing). Use `python3 -I` for any Python script.
- Artifact directories (each has full_method_out.json, mini_method_out.json, preview_method_out.json, method.py, reproducibility.md; some have extra files like results/ or audit/ — list them all):
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_2`
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_3`
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_4`
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5`
  - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6`
- Task 1: For each artifact, list every file recursively (names and sizes). Do NOT open full_method_out.json with cat/Read; use python to load it and print top-level keys and structure of nested keys, plus first ~300 chars of string leaves.
- Task 2: Pull headline numbers (full precision) from full_method_out.json (or the output file that holds them):
  - exp1: rare-band Spearman for C0, C1 (BPE), C2 (unigram), C3, C4, C5, C5B, N0 at 8k and 16k; primary contrast C2-C1 at 8k and 16k with 95% CIs.
  - exp2: the eight cells' rare Spearman, G and C for each tokenizer/vocab; primary Spearman -0.714 and its p-values.
  - exp3: the paired-difference rows (D_unigram_bpe, D_random, D_main, D_count) for 8000 and 16000.
  - exp4: the 16 cells' unigram-minus-BPE rare mean-of-halves value and CI, and the pass/fail flag.
  - exp5: the C0-C4 Spearman values and the Table 10/11 contrasts (pre-specified unigram-minus-BPE for C3 at 8k and 16k with CIs).
  - exp6: for the 8 cells, the rare-band unigram-minus-BPE primary with CI, and A0..A6b Spearman values, and the shuffled-label P value. Also the cell 50MB_v16000_hgb row which the paper headline cites as effect 0.0055 with CI [0.0047, 0.0062] — confirm or deny that the headline's effect, ci_low and ci_high match an output value for gen_art_experiment_6 (look for a value 0.0055 and its CI in the outputs). Report exactly what you find.
- Task 3: Flag any mismatch between the numbers listed and what the files say. Known possible discrepancies to check explicitly: exp2 primary p-value 0.058 two-sided vs 0.977 one-sided; exp5 16k shuffled-label bootstrap CI [+0.0003,+0.0203]; exp6 Table 12 values.
- Task 4: Summarise `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/run_record/iteration_records.yaml`: for each iteration, hypothesis, strategies considered and why chosen, plan summary, reviewer verdict and score and main objections, and hypothesis-update conclusion. Under 1500 words total. Write full condensed summary to `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md` and number-check output to `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt`.
- Return a compact report (<800 words): file inventory per artifact (one line each), mismatches found (exact values), and paths of the two scratch files. Do not paste raw JSON.
- No files outside scratch may be written; scripts in scratch (created dump_structure.py, pexp.py, show1.py, exp1.py, exp2.py, exp3.py, exp3b.py, exp3c.py, exp4.py, exp4b.py, exp4c.py, exp5.py, exp5b.py, exp6.py, exp6b.py, exp6c.py, exp6d.py).
- Environment notes: working dir is `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace`, which contains `.aii/` (manifest), `figures/`, `scratch/`, `.repl_agent.ptylog`; read-only `paper/` (only `workspace/domain_corpus` and `domain_vocabulary.json`) and `run_record/iteration_records.yaml`. Note the system's general workspace instructions about `.aii/manifest.yaml` and README.md apply to the module workspace, but the task-specific instruction is read-only verification and only scratch writes; only scratch outputs are required by the parent.
- Attribution reminder for git commits/PRs if any (not applicable here).

2. Key Technical Concepts:
- JSON structure exploration of very large JSON files (72–85 MB `full_method_out.json`; `datasets[].examples[]` holds per-type predictions; headline numbers live in `metadata`).
- Bootstrap CIs (paired bootstrap over types), Spearman rank correlations, exact permutation p-values (40,320 permutations), power-law alignment R², Kneser-Ney character n-gram baseline, SentencePiece BPE vs unigram tokenizers, ridge and HistGradientBoosting learners.
- Cross-fitting/leakage (held-out type occurrences removed from tokenizer text), random-cut controls, shuffled-label placebos.
- `iteration_records.yaml` structure: `- iteration: N`, `strategies` (id/title/objective/rationale/expected_outcome), `plans`, `review` (score, blocking, overall_assessment, strengths, critiques, dimension_scores), `hypothesis_update`.
- `python3 -I` isolated mode.

3. Files and Code Sections:
- Scratch scripts created (all in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/`):
  - `dump_structure.py`: loads JSON, prints top type/keys, recursively summarized tree with string leaves truncated to 300 chars.
  - `pexp.py`: prints top keys and nested structure (dict keys, list lengths, sample elements) up to depth; used for exp1–6 full_method_out.json.
  - `show1.py`, `exp1.py`, `exp2.py`, `exp3.py`, `exp3b.py`, `exp3c.py`, `exp4.py`, `exp4b.py`, `exp4c.py`, `exp5.py`, `exp5b.py`, `exp6.py`, `exp6b.py`, `exp6c.py`, `exp6d.py`: per-experiment number extraction scripts (prints values; outputs were not yet saved to number_check.txt).
- File inventories (relative paths, bytes) obtained:
  - exp1 (`iter_1/gen_art/gen_art_experiment_1`): `.aii/manifest.yaml` 303, `.aii/module_end.json` 144, `.repl_agent.ptylog` 9354385, `.terminal_claude_agent_struct_out.json` 5443, `README.md` 10004, `band_a_diagnostic.py` 1650, `card/card_spec.json` 456, `card/figure.pdf` 12020, `card/figure.png` 55219, `figures/fig_band_b_contrasts.pdf` 14708, `figures/fig_band_b_contrasts.png` 86251, `figures/fig_band_b_contrasts_spec.json` 718, `full_method_out.json` 72148567, `gutenberg_reserve.py` 4523, `logs/diagnostic.log` 1230, `logs/full_run.pid` 5, `logs/full_run_v2.pid` 5, `logs/full_run_v2_stdout.txt` 5185, `logs/full_run_v3.pid` 5, `logs/full_run_v3_stdout.txt` 5185, `logs/full_stdout.txt` 6397, `logs/gutenberg.log` 6271, `logs/gutenberg_stdout.txt` 3414, `logs/recheck.pid` 5, `logs/recheck_stdout.txt` 1144, `logs/run.log` 28155, `logs/smoke.log` 41054, `logs/smoke_restore_stdout.txt` 5748, `logs/smoke_v2_stdout.txt` 4898, `logs/smoke_v3_stdout.txt` 4898, `make_card_figure_spec.py` 1145, `method.py` 36790, `method_out.json` 24604, `mini_method_out.json` 2497, `preview_method_out.json` 2440, `pyproject.toml` 1108, `recheck_headline.py` 3063, `reproducibility.md` 5800, `requirements.txt` 712, `results/band_a_diagnostic.txt` 283, `results/gutenberg_counts.tsv` 5371286, `results/gutenberg_ids.json` 719, `results/recheck_headline.json` 1445, `results/segmentations_bpe_16000.jsonl` 33648120, `results/segmentations_bpe_8000.jsonl` 34198856, `results/segmentations_unigram_16000.jsonl` 33837802, `results/segmentations_unigram_8000.jsonl` 34489382, `results/split.json` 289, `results/split.tsv` 5532103, `results/tok_corpus_rmTEST_stats.json` 155, `results/tok_corpus_rmTRAIN_stats.json` 155, `results/types.tsv` 3891317, `uv.lock` 236866.
  - exp2 (`iter_1/gen_art/gen_art_experiment_2`): `.aii/manifest.yaml` 394, `.aii/module_end.json` 144, `.repl_agent.ptylog` 5240661, `.terminal_claude_agent_struct_out.json` 2044, `README.md` 6000, `full_method_out.json` 84395124, `logs/` (checks.log 506, full_stdout.txt 105068, mini_checks.log 504, mini_run.log 2992, mini_stdout.txt 100814, run.log 2986, 16 worker_boot_* 0-byte logs, 16 worker_cell_* logs ~92–99 bytes), `method.py` 39824, `method_out.json` 84395124, `mini_method_out.json` 32414, `preview_method_out.json` 16383, `pyproject.toml` 879, `reproducibility.md` 6652, `requirements.lock.txt` 421, `restore.sh` 767, `results/audit/rederive.py` 2848, `results/audit/rederive_output.json` 1404, `results/cells/{bpe,unigram}_{4000,8000,16000,32000}.json` ~654–659 bytes each, `results/mini/mini_method_out.json` 20842, `results/notes.md` 2498, `results/raw/baseline_a_test_predictions.npy` 795000, `results/raw/{bpe,unigram}_{4000,8000,16000,32000}.npy` 64128 each, `.npz` 5565774 each, `results/raw/types_with_split.tsv` 5378571, `splits/article_split.json` 254191, `splits/type_split.json` 207, `splits/types.tsv` 5378571, `tokenizers/{bpe,unigram}_{4000,8000,16000,32000}.model/.vocab` (sizes: bpe4000 63168/53790, bpe8000 132400/115022, bpe16000 274881/247499, bpe32000 564067/520684; unigram4000 68912/72192, unigram8000 141791/148508, unigram16000 288582/302448, unigram32000 577992/606521), `tokenizers/train_times.json` 282.
  - exp3 (`iter_1/gen_art/gen_art_experiment_3`): `.aii/manifest.yaml` 332, `.aii/module_end.json` 144, `.repl_agent.ptylog` 6651229, `.terminal_claude_agent_struct_out.json` 5523, `README.md` 6690, `audit_check.py` 3333, `card/figure.png` 116446, `data/tok_corpus.txt` 41416759, `data/wikitext103/test-00000-of-00001.parquet` 732610, `data/wikitext103/validation-00000-of-00001.parquet` 657209, `fetch_gutenberg.py` 1365, `full_method_out.json` 84671163, `make_card_figure.py` 1859, `make_tables.py` 3569, `method.py` 33893, `method_out.json` 84671163, `mini_method_out.json` 239732, `preview_method_out.json` 2520, `pyproject.toml` 1151, `reproducibility.md` 7296, `restore.sh` 813, `results/full_method_out.json` 228785, `results/intro.md` 710, `results/method_out.json` 84671163, `results/method_out_pilot.json` 609012, `results/mini_method_out.json` 99701, `results/pilot.log` 1687, `results/preview_method_out.json` 20121, `results/requirements_freeze.txt` 739, `results/results.md` 8393, `results/run.log` 8999, `results/run.pid` 6, `results/tokenizer_train.log` 722, `results/uv_run_pilot.log` 1851, `tests.py` 2975, `tokenizers/{bpe,unigram}_{8000,16000}.model/.vocab` (bpe8000 367951/110564, bpe16000 506832/239441, unigram8000 377869/144709, unigram16000 525933/299698), `uv.lock` 82569.
  - exp4 (`iter_2/gen_art/gen_art_experiment_4`): `.aii/manifest.yaml` 399, `.aii/module_end.json` 151, `.repl_agent.ptylog` 3360391, `.terminal_claude_agent_struct_out.json` 3656, `README.md` 7685, `audit/rederive.py` 2557, `full_method_out.json` 86485, `logs/full.pid` 5, `logs/full2_stdout.txt` 4048, `logs/full_stdout.txt` 5469, `logs/mini.pid` 4, `logs/mini_stdout.txt` 1402, `logs/run.log` 10923, `logs/run_mini.log` 1402, `method.py` 28326, `method_out.json` 69538, `mini_method_out.json` 79615, `preview_method_out.json` 17813, `pyproject.toml` 530, `reproducibility.md` 4980, `restore.sh` 568, `results/config_and_decision_rule.json` 1164, `results/method_out.json` 69538, `results/mini_check.json` 4526, `results/predictions_{10MB,50MB}_{4000,8000,16000,32000}_h{0,1}.npz` (16 files ~9.76–10.76 MB each: 10MB16000 10318320/9879294; 10MB32000 10189827/9952007; 10MB4000 10431555/10225810; 10MB8000 10438828/10077079; 50MB16000 10258333/9953821; 50MB32000 10233283/9758546; 50MB4000 10755123/10392690; 50MB8000 10643508/10195460).
  - exp5 (`iter_2/gen_art/gen_art_experiment_5`): `.aii/manifest.yaml` 138, `.aii/module_end.json` 144, `.repl_agent.ptylog` 2254386, `.terminal_claude_agent_struct_out.json` 3047, `README.md` 10886, `full_method_out.json` 23598864, `gutenberg_counts.json` 658251, `logs/run.log` 2959, `logs/uv_run_stdout.log` 41265, `method.py` 35304, `method_out.json` 23598864, `mini_method_out.json` 17337, `preview_method_out.json` 16454, `pyproject.toml` 539, `reproducibility.md` 6287, `reserve_ids.json` 1306, `scores_frozen_predictor.csv` 52382169, `uv.lock` 38255, `verification.json` 1306, `verify_headline.py` 3191.
  - exp6 (`iter_2/gen_art/gen_art_experiment_6`): `.aii/manifest.yaml` 482, `.aii/module_end.json` 144, `.repl_agent.ptylog` 5441912, `.terminal_claude_agent_struct_out.json` 4035, `README.md` 5787, `full_method_out.json` 53908189, `logs/full.pid` 5, `logs/full.stdout` 5346, `logs/recheck.pid` 5, `logs/run_results.log` 5346, `logs/run_stage1.log` 5641, `logs/stage1.pid` 5, `logs/stage1.stdout` 1957, `logs/stage1_recheck.stdout` 2414, `method.py` 32872, `mini_method_out.json` 81987, `preview_method_out.json` 81411, `pyproject.toml` 780, `reproducibility.md` 5796, `results/checks.json` 1438, `results/method_out.json` 61596, `results/oof_predictions_{10MB,50MB}_{v8000,v16000}_{hgb,ridge}.npz` (8 files: 10MB v16000 hgb 5044115, ridge 6467741; 10MB v8000 hgb 5171638, ridge 6452212; 50MB v16000 hgb 5057618, ridge 6475565; 50MB v8000 hgb 5159592, ridge 6449938), `results/text_stats.json` 1493, `results/type_table.csv` 9466201.
- iteration_records.yaml: 719 lines, exactly 2 iterations (`- iteration: 1` line 1, `- iteration: 2` line 336). Read fully. Iter1 review score 4 (blocking false); iter2 review score 5 (blocking false); dimension scores iter1 soundness 2 / presentation 3 / contribution 2; iter2 soundness 2 / presentation 2 / contribution 3. Both hypothesis_update move: deepen, evidence_state lead, confidence_delta decreased, coverage partial, candidates_considered 6. Iter1 strategies: gen_strat_1_idx1 "Screen three mechanisms for tokenizer effects on frequency" with 3 plans/experiments (exp1 "Does tokenizer choice change word-frequency prediction?", exp2 "Tokenizer fit and word-frequency prediction", exp3 "Can token count alone predict word frequency?"). Iter2 strategies: gen_strat_1_idx1 "Leakage-free test of the rare-word tokenizer gap" with 3 plans (exp4 "Tokenizer type and word frequency", exp5 "Gutenberg replication of tokenizer frequency test", exp6 "All word types: tokenizer boundaries and word frequency"). Key review content captured (see next sections).
- Key numbers extracted:
  - exp1 headlines are in `method_out.json` (full_method_out.json only holds per-example predictions: `datasets[2].examples[109385]` with predict_* keys; metadata = method_name/description). Exp1 results_by_vocab:
    - 8000 rare (rho_bandB): C0 0.3081095674922602; C1 0.33341708978139856; C2 0.3203756833694675; C3 0.317752292756052; C4 0.3319569298522675; C5 0.19209877231741715; C5B 0.24934608128115773; N0 -0.0026802557450823555.
    - 16000 rare: C0 0.3081095674922602; C1 0.33311772514626986; C2 0.32264943183752925; C3 0.31899912915016837; C4 0.33101378645889357; C5 0.22294088796400696; C5B 0.2581424035686919; N0 -0.0026802557450823555.
    - primary_C2_minus_C1 band_B: 8000 observed -0.013041406411931078 CI [-0.01571762163276503, -0.010377036035428196]; 16000 observed -0.010468293308740606 CI [-0.013234288361490968, -0.007557519662497047]. Decision P(0.02, lower bound >0) null.
    - recheck_headline.json (separate bootstrap draw, rho_C1/C2 recomputed): 8000 delta -0.013041785894562286 CI [-0.015803333823588755, -0.010409549551764083], rho_C1 0.3334170535610257, rho_C2 0.3203752676664634; 16000 delta -0.010468415794560537 CI [-0.013151760190310094, -0.007566956289100086], rho_C1 0.33311761080666613, rho_C2 0.3226491950121056. placebo 8k delta -0.000632148375783181 CI [-0.0035230621271627365, 0.002194596980508955]; placebo 16k -0.00179952390898687 CI [-0.004707702380067029, 0.0012810809496508152]. Note: paper Table 1 (report.md line 48) cites 8k interval -0.0158 to -0.0104 (recheck-like) while method_out gives -0.01572 to -0.01038; 16k paper -0.0132/-0.0076 matches method_out.
    - sanity: C0_rho_bandA -0.059309332354449726 (failed positive check), N0 overall -0.0025785573940159496. band_a_diagnostic.txt: band A test rho(char_lp_per_char, log count)=-0.2678; band B 0.2334.
  - exp2 (`full_method_out.json` metadata.result): 8 cells (tokenizer, vocab, rho_band_T = rare Spearman, G_rare_gain, C_random_control_gain):
    - bpe 4000: rho_band_T 0.3661528493758513, G 0.018215554655773236, C 0.019528870794538744 (G-C -0.001313316138765508)
    - bpe 8000: rho 0.378371904665446, G 0.030434609945367952, C 0.03113428100243304 (G-C -0.0006996710570650877)
    - bpe 16000: rho 0.40784716853631237, G 0.059909873816234305, C 0.05887893972977709 (G-C 0.0010309340864572136)
    - bpe 32000: rho 0.47159545862259433, G 0.12365816390251627, C 0.12113642692121929 (G-C 0.0025217369812969848)
    - unigram 4000: rho 0.3626376558172111, G 0.014700361097133019, C 0.017453074598520635 (G-C -0.002752713501387616)
    - unigram 8000: rho 0.38201821213494414, G 0.034080917414866074, C 0.03623875055581205 (G-C -0.002157833140945975)
    - unigram 16000: rho 0.42269249455550073, G 0.07475519983542267, C 0.07440915472827364 (G-C 0.0003460451071490289)
    - unigram 32000: rho 0.48389535876294953, G 0.13595806404287147, C 0.13221124939844942 (G-C 0.0037468146444220585)
    - baseline_a rho_overall 0.35391685831839254, rho_band_T 0.34793729472007806. G/C bootstrap CIs available per cell (e.g. bpe4000 G [0.01563568698770218, 0.020605890608317984], C [0.017281694016086015, 0.021710341454490703]).
    - primary: statistic "Spearman across 8 cells between alignment R^2 and rare-word gain G"; rho -0.7142857142857143; p_one_sided_exact_perm 0.9770833333333333; p_two_sided_exact_perm 0.05758928571428571; n_permutations 40320; propagated_95ci [-0.7142857142857143, -0.7142857142857143]; identifiable_by_fallback_rule false; bpe_and_unigram_pooled true.
    - secondary: within bpe rho -1.0 (n=4), unigram -0.4 (n=4); partial_correlation_R2_G_given_log10_vocab 0.40127795230616226; spearman_R2_vs_log10_vocab -0.7807200583588266. sensitivity top500 -0.7142857142857143, top2000 -0.6428571428571429, top1000 -0.7142857142857143. Checks: KN dev ppl 8.740 (order 6, D 0.9), tokenizer_text_words 10000260, n_boot 1000, 5 folds, split sizes: types_count_ge2 198716, test_band_R 500, test_band_T 98859. Runtime 3017.956386566162.
    - Note reviewer said p = 0.058 (two-sided) and 0.977 (one-sided) — output has 0.0575892857... and 0.9770833...; paper report.md line 64 states "exact two-sided permutation p of 0.058 and one-sided p of 0.977 over 40,320 permutations", line 377 "two-sided p-value is 0.058, not below 0.05". Both exist in output; one-sided 0.977 is the complement direction (P(perm rho > observed?) — 0.9770833 = 39396/40320; two-sided 0.0575893 = 2322/40320).
  - exp3 (`full_method_out.json` metadata; full_method_out.json = method_out.json identical 84671163; results/full_method_out.json is a smaller 228785-byte summary; results/results.md is the readable table):
    - statistics_per_split: 70 rows; statistics D_main (20), D_random (20), D_count (20), D_unigram_bpe (10); tokenizers bpe/unigram/unigram_minus_bpe; vocab 8000/16000; splits 0–4. Per-split points+CI in statistics_per_split; pooled means in decisions/ and results.md table.
    - D_unigram_bpe mean over splits 8000: 0.004648592845427513 (split points 0.004389844420280231, 0.005230796364823709, 0.003778016983559951, 0.004046974612745058, 0.005797331845728615; split-0 CI [0.0025294252671876167, 0.006338958333943751]); 16000: 0.009435003678205389 (points 0.009262123375486597, 0.009124003445099838, 0.009554859065070864, 0.009204273814697628, 0.01002975869067202; split-0 CI [0.007442408272430384, 0.011048080647999893]).
    - D_random bpe pooled 8000: 0.0011439113855731375; unigram 8000: 0.002765856005237377; bpe 16000: 0.0008269708794705011; unigram 16000: 0.003052450259703421. Split-0 CIs: bpe8k [0.0006083034018451366, 0.0016397388123404334]; uni8k [0.002233650325398992, 0.0034687583585086396]; bpe16k [0.00030915247644765773, 0.0013449037704396003]; uni16k [0.0027732352125630216, 0.004046592787035731].
    - D_main bpe 8000 pooled mean 0.00117630110171002 (split 0 point; need mean of splits — results.md says +0.0011 ± 0.0002, split-0 CI [0.0005315488104026711, 0.0017876802624903372]); unigram 8000 split0 0.002943473606353053 CI [0.0021897096092095905, 0.003662129133780399]; bpe 16000 split0 0.0008272032787829398 CI [0.00018514081586693543, 0.0014513678299044599]; unigram 16000 split0 0.003533584429720016 CI [0.002809513980641362, 0.004241317780748846]. results.md Table rows: D_main bpe 8000 mean +0.0011 ± 0.0002 CI(split0) [+0.0005, +0.0018]; unigram 8000 +0.0028 ± 0.0001 [+0.0022, +0.0037]; bpe 16000 +0.0008 ± 0.0007 [+0.0002, +0.0015]; unigram 16000 +0.0031 ± 0.0006 [+0.0028, +0.0042].
    - D_count: decisions pooled_mean_D_count: bpe8000 0.10639098112323327, unigram8000 0.12656376457276855, bpe16000 0.08978586817289458, unigram16000 0.10383971972590071; split0 points 0.10895576821310576 ([0.10443876262208183, 0.11354466635852982]), 0.12853482758118595 ([0.12354249118997233, 0.1336628049080023]), 0.09201657421679577 ([0.08805416707964295, 0.095979932682927]), 0.10553020715573636 ([0.10086506281782309, 0.11039141828465368]). results.md rows match (means +0.1064, +0.1266, +0.0898, +0.1038).
    - decisions.main_hypothesis: rule confirmed if |D_unigram_bpe|>=0.02 and D_random(unigram)>=0.02, every split CI excludes zero, same sign; verdict "disconfirmed"; sign_by_vocab 8000: 1.0, 16000: 1.0. direction_3_token_count: D_count bpe/unigram pooled means above, survives false. Deviations list (7 items) includes KN normalization check change, gap vector padded, ~41 MB Gutenberg corpus, grid 2x2, early_stopping disabled, bootstrap within band, same-corpus arm not run. Realised vocab: all 8000/16000 exact. sanity_checks: bootstrap_not_degenerate false, char_minus_length_only_rare 0.2916, tpw_only 0.2673, raw_spearman_ntok_vs_y_rare_B bpe8k -0.2673, bpe16k -0.2947, uni8k -0.2521, uni16k -0.2905, length-only rare 0.0598, raw length -0.058. Results.md tables give full 14-arm Spearman means per vocab.
  - exp4 (`full_method_out.json` metadata): method_name "Cross-fitted test of tokenizer type (BPE vs unigram) against corpus word frequency"; description.config (corpus WikiText-103-raw train, min_len 2, min_count 3, common_rank_max 1000, sizes 10MB/50MB, vocabs 4000/8000/16000/32000, tokenizers bpe/unigram, learners ridge/hgb, ridge grid, hgb grid, bootstrap 2000, random_cut_seeds 5, halves [0,1], kn order 5 discount 0.75, mini_run false); decision_rule CONFIRMED only if all 16 cells mean unigram-minus-BPE >=0.02, CI lower >0, same sign; margin 0.02, pre-written. decision: verdict "NULL (rule not met)", confirmed false, cells_passing 1, sign_pattern ["+","-"], missing_cells []. 16 cells (unigram_minus_bpe_mean, ci95, passes, sign):
    - 10MB 4000 ridge -0.012587662302978558 [-0.01532167516957264, -0.009855213117480948] False '-'
    - 10MB 4000 hgb -0.003749165499844498 [-0.005308771902743252, -0.0021906271257743273] False '-'
    - 10MB 8000 ridge -0.01193109630000036 [-0.014966369753176348, -0.008705136131460565] False '-'
    - 10MB 8000 hgb -0.00933117928542404 [-0.011325096339481141, -0.0074828155446273895] False '-'
    - 10MB 16000 ridge 0.005205043855933955 [0.0018042329671738272, 0.008484359583538622] False '+'
    - 10MB 16000 hgb -0.021842905566195614 [-0.024118759421814705, -0.019573499794520978] False '-'
    - 10MB 32000 ridge 0.012748967731420563 [0.0094718906802993, 0.015957567560073757] False '+' (realised unigram vocab half0 22443, half1 22349; bpe 32000)
    - 10MB 32000 hgb -0.020056812351161468 [-0.02229098392424668, -0.01762104877387765] False '-' (unigram realised 22443/22349)
    - 50MB 4000 ridge -0.013365279605246333 [-0.015812470272143192, -0.010985729702236] False '-'
    - 50MB 4000 hgb -0.002950810461176623 [-0.004355371095815759, -0.0015276223490750158] False '-'
    - 50MB 8000 ridge -0.018528932620398342 [-0.021406146822757714, -0.015500195672617078] False '-'
    - 50MB 8000 hgb -0.004191356486302783 [-0.005894452880556474, -0.002503525381721448] False '-'
    - 50MB 16000 ridge -0.003841494780400301 [-0.0072350906672212145, -0.0004142993443920601] False '-'
    - 50MB 16000 hgb -0.01624523485735649 [-0.01849604514363215, -0.01386661816382177] False '-'
    - 50MB 32000 ridge 0.029651767983747607 [0.025998822951201896, 0.03322149159081959] True '+'
    - 50MB 32000 hgb -0.03047268168677844 [-0.03322258296004411, -0.027473797900932795] False '-'
    (13 negative, 3 positive, 1 passing — matches paper/review).
  - exp5 (`full_method_out.json` metadata.analysis.results; verification.json from verify_headline.py):
    - C0_kn 0.08873775609173457 both vocabs; C1_bpe8000 0.17056084252678355; C2_bpe8000 0.22318303497323996; C3_bpe8000 0.22727112076939468; C4_bpe8000_mean_over_seeds 0.22761283918326716; C1_unigram8000 0.13691983910169045; C2_unigram8000 0.20354002415557204; C3_unigram8000 0.20590848208383195; C4_unigram8000_mean_over_seeds 0.2047670321843067; C1_bpe16000 0.16315803308250876; C2_bpe16000 0.2054677797475612; C3_bpe16000 0.21109151356067352; C4_bpe16000_mean_over_seeds 0.21466757549801657; C1_unigram16000 0.1293884333286473; C2_unigram16000 0.1889341943168196; C3_unigram16000 0.1900087942305669; C4_unigram16000_mean_over_seeds 0.19055296289208395. (n_rare_types 26970, 50 books, tokenizer_text 52428571 bytes.)
    - contrasts 8000: unigram_minus_bpe_C3 point -0.021362638685562735 CI [-0.02977257184840348, -0.012600351291168373]; C4 exploratory -0.022845806998960466 [-0.030977513560008236, -0.014332581533709398]; boundary_gain_bpe8000 0.004088085796154717 [-0.0002658041009048303, 0.0083717201880628]; random_gain_bpe8000 0.0044298042100271995 [0.002581209402005461, 0.006295718892849691]; gain_over_random_bpe8000 -0.0003417184138724827 [-0.003891006402558738, 0.0033168666392013276]; boundary_gain_unigram8000 0.002368457928259904 [-0.002304881740911869, 0.006956288799370743]; random_gain_unigram8000 0.0012270080287346552 [-0.0011666074299164033, 0.0036343890784539864]; gain_over_random_unigram8000 0.0011414498995252487 [-0.002409041203634462, 0.004859433552595636].
    - contrasts 16000: unigram_minus_bpe_C3 -0.02108271933010661 [-0.030473267474335118, -0.011843014438536581]; C4 exploratory -0.024114612605932617 [-0.0336451887894118, -0.014785477921614457]; boundary_gain_bpe16000 0.005623733813112319 [0.001387059756905766, 0.010006578442976503]; random_gain_bpe16000 0.009199795750455375 [0.007408901660875687, 0.01091672021534828]; gain_over_random_bpe16000 -0.0035760619373430558 [-0.007441074070701323, 0.00021890303231192936]; boundary_gain_unigram16000 0.0010745999137473095 [-0.003263882202608273, 0.005576765567323756]; random_gain_unigram16000 0.0016187685752643566 [-0.0009153200500624986, 0.004119879255545202]; gain_over_random_unigram16000 -0.0005441686615170471 [-0.003955513907159031, 0.002951038744767837].
    - Both cells fail decision; confirmed false. verification.json (independent re-derivation) gives 8000 C3 -0.021362443203355064 CI [-0.029772404836418808, -0.012600211017757074], 16000 C3 -0.02108256401275249 CI [-0.030472961968926356, -0.01184286445324332]; placebo permuted labels 8000 point -0.00029039335661012393 CI [-0.008771790607049391, 0.008416859065907736] (excludes zero false); 16000 placebo point 0.01025809935993299 CI [0.0003338100697480479, 0.020270229596636498] → [+0.0003, +0.0203] CONFIRMED, 0.0003338100697480479 prints as +0.0003 and 0.020270229596636498 as +0.0203, ci_excludes_zero true. Placebo permutations: 8000 mean 0.00019641413496460674 sd 0.004800545759288618 q025 -0.009020137540209807 q975 0.00850264145131554; 16000 mean -3.5418700124121416e-05 sd 0.005023801649020288 q025 -0.010708009138516529 q975 0.00820449800583458.
    - analysis sanity_top1000_wikitext_kn spearman -0.25128427209977033 n 1000; overlap W_types_count_ge3 218224, T_rare_band_types 26970, W_intersect_T 24937, P_intersect_T 0; tokenizer_text rare_type_occurrences_in_tokenizer_text 0; tokenizers all exact vocab (8000/16000), hard_vocab_limit true, segmentation mismatches 0.
  - exp6 (`full_method_out.json` metadata.analysis_summary; results/method_out.json has same cells block; 62,596 bytes; results/checks.json = checks_summary; results/text_stats.json):
    - design: 2 folds, sizes [10,50] MB, vocabs [8000,16000], learners [ridge,hgb], 5 random-cut seeds, 3 placebo permutations, bootstrap 2000, n_types 218224, n_common 1000, n_rare 217224, total tokens 80359978; decision contrast is "D_gain_unigram_minus_bpe on the overall (all-type) band"; verdict_1_direction same sign and CI excludes zero every cell (unigram higher); verdict_2_margin_0.02 not met; cells_signs all 1; all_cells_interval_excludes_zero true.
    - Per-cell rare D_gain_unigram_minus_bpe (point [lo,hi]) and rare arms A0, A1u, A1b, A2, A3, A4, A5, A6u, A6b, P:
      - 10MB_v8000_ridge: 0.0035731401457123058 [0.002343369736693396, 0.004755681445673633]; A0 0.3106465767110488, A1u 0.28106323593584176, A1b 0.29917757318039623, A2 0.2842908333895591, A3 0.2988320304884013, A4 0.2848176263487918, A5 0.30287158235068334, A6u 0.21031230657056818, A6b 0.2452692775080204, P -0.05455495423844005. overall D 0.0035340236383228363 [0.002372746362963976, 0.0047737570858684885]; common -0.036267572117218344.
      - 10MB_v8000_hgb: rare 0.00322314341744101 [0.00255792079731173, 0.003890204718366705]; A0 0.34729017452488026, A1u 0.33588998982420537, A1b 0.34888962372924415, A2 0.34002805565879035, A3 0.3498045461463881, A4 0.3365237087972891, A5 0.3492613341890218, A6u 0.2191569751612469, A6b 0.25134949647043103, P -0.0021631595280910926. overall 0.0032784719483627822 [0.002575037725852926, 0.003940105271402631]; common -0.00495307434397918.
      - 10MB_v16000_ridge: rare 0.0021507657226145227 [0.0007037727646894171, 0.0036170933352871453]; A0 0.3106465767110488, A1u 0.2861592721405887, A1b 0.2764404664155581, A2 0.29161112309495874, A3 0.27974155164731357, A4 0.2898462468978852, A5 0.280815272808285, A6u 0.22553845311197857, A6b 0.24332929172830467, P -0.059284304600914405. overall 0.002121052200029616 [0.0006974187875326832, 0.0035338536111557566]; common -0.034376304129495674.
      - 10MB_v16000_hgb: rare 0.003778242668214471 [0.0029471456205329345, 0.004596293279090198]; A0 0.34729017452488026, A1u 0.3170344013377017, A1b 0.3439481258929739, A2 0.3207710184319829, A3 0.34390650031904063, A4 0.31785906645527606, A5 0.3442977659925745, A6u 0.2320235453939373, A6b 0.2515933596753821, P -0.004409393559538084. overall 0.003876144919004343 [0.0030734002773345924, 0.004768449162751481]; common -0.010794444557424454.
      - 50MB_v8000_ridge: rare 0.005178506356037116 [0.00391094137665692, 0.006343662934072519]; A0 0.3106465767110488, A1u 0.2722956110331946, A1b 0.30204879549301655, A2 0.27640686570630685, A3 0.3009815438100917, A4 0.27711213093042536, A5 0.30575957635833606, A6u 0.19417768474979893, A6b 0.24650785120800378, P -0.04411067049999042. overall 0.0051579260401384275 [0.00406334370302885, 0.00635112684843082]; common -0.037830873760248365.
      - 50MB_v8000_hgb: rare 0.0033823634730056895 [0.0026964721777622963, 0.0040517554243015156]; A0 0.34729017452488026, A1u 0.34172730150413694, A1b 0.34843425118401633, A2 0.3459434681451411, A3 0.3492680543520148, A4 0.34218094486547146, A5 0.34857777580898897, A6u 0.2022313310377647, A6b 0.25228559072583134, P -0.005907155330038757. overall 0.003409938838346671 [0.002771723786728633, 0.004062655718827136]; common -0.010350269629930957.
      - 50MB_v16000_ridge: rare 0.003203584073476262 [0.0018161525341719442, 0.004639403982465594]; A0 0.3106465767110488, A1u 0.26696295370493184, A1b 0.2715922798416422, A2 0.2749374498510068, A3 0.2763631919142409, A4 0.2717743056114957, A5 0.2760226632866857, A6u 0.21731969821078947, A6b 0.2427819267300461, P -0.010543240391155204. overall 0.003090708230445327 [0.001743061622996965, 0.00447454008903062]; common -0.03058862014863982.
      - 50MB_v16000_hgb: rare 0.005466088984631301 [0.004651366214025556, 0.0062475335210562975]; A0 0.34729017452488026, A1u 0.3189183109348542, A1b 0.340036981824617, A2 0.32481063515732367, A3 0.3404632170624552, A4 0.3196127393702539, A5 0.34063689695947863, A6u 0.22477931310918892, A6b 0.2506650623492439, P 0.023683325589446618. overall 0.005574172099455543 [0.004749808215173986, 0.006398360658771949]; common -0.014272474330225549.
    - Headline check: 50MB_v16000_hgb rare value rounds to 0.0055, CI [0.0047, 0.0062] — matches (0.005466088984631301; 0.004651366214025556→0.0047; 0.0062475335210562975→0.0062). Note overall D is 0.005574→0.0056 [0.0047, 0.0064], so the headline 0.0055/[0.0047,0.0062] corresponds to the RARE-band value, not overall. Shuffled-label P value for 50MB_v16000_hgb rare is 0.023683325589446618 = +0.0237 (> +0.02 threshold) as reviewer/Table 12 state.
- Paper draft found at `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/round_reports/render-2/report.md` (grep of 0.0055/0.0047/0.0062/etc.). Relevant lines: line 48 Table (exp1 primary 8k -0.0130 [-0.0158, -0.0104], 16k -0.0105 [-0.0132, -0.0076]); line 64 exp2 p 0.058 two-sided/0.977 one-sided; lines 66–78 Table 4 exp2 cells; lines 271–284 Table 10/11 exp5 (pre-specified C3 -0.0214 [-0.0298,-0.0126] at 8k, -0.0211 [-0.0305,-0.0118] at 16k; BPE boundaries over random cuts -0.0003 at 8k, -0.0036 at 16k; unigram boundaries over random cuts +0.0011 [-0.0024,+0.0049] at 8k, -0.0005 [-0.0040,+0.0030] at 16k); line 287 shuffled-label 16000 +0.0103 CI [+0.0003, +0.0203]; lines 310–326 Table 12 exp6 arms and contrast rows including line 325 50MB_v16000_hgb primary rare +0.0055 [+0.0047, +0.0062], overall +0.0056 [+0.0047, +0.0064], common -0.0143 [-0.0269, -0.0012]; line 320 10MB_v16000_ridge boundary gain U rare +0.0055; line 312 P 0.0237; line 331 says rare-band difference positive all eight cells +0.0022 to +0.0055; line 434–436 summary. Note: "Table 10 shows the per-condition Spearman rank correlation ..."; "Table 11 shows the contrasts...". Important potential mismatch to check: paper line 291 says "The boundary gain over random cuts is at or below zero for both tokenizers at both vocabulary sizes" but Table 10 has unigram boundary over random cuts +0.0011 at 8k (review flagged this as minor). Also paper Table 12 (and paper line 48) discrepancies vs outputs: line 320 10MB_v16000_ridge boundary gain U rare listed +0.0055 vs output boundary_gain_unigram rare? We have not printed boundary_gain_unigram/bpe rare for 10MB_v16000_ridge from exp6c (only D_gain and arms); need to verify Table 12 boundary gain columns: e.g., 10MB_v16000_ridge boundary_gain_unigram rare (output?) the paper says +0.0055 while from exp6c 10MB_v16000_ridge D_gain_unigram_minus_bpe rare = 0.00215, boundary_gain not printed. Must check all Table 12 columns against outputs (lines 318–325). Paper line 318 10MB_v8000_ridge boundary gain U +0.0032 B -0.0003, U-over-random -0.0005, B-over-random -0.0040 — matches the 10MB_v8000_ridge contrasts from exp6b (rare boundary_gain_unigram 0.003227597453717368, bpe -0.0003455426919949378, boundary_minus_randomcut_unigram -0.0005267929592326914, bpe -0.004039551862282054). Need to verify the rest of Table 12 rows (lines 319–325) from exp6 all-cell contrasts (exp6c only printed D_gain and arms; a script to dump rare boundary_gain_unigram/bpe and boundary_minus_randomcut_unigram/bpe for all 8 cells is needed).
- `./logs/run.log` exp1 exp4 etc. not yet checked for reviewer claims (exp4 line 26 vocab error; exp4 run history). Not required by task but relevant to summary.

4. Errors and fixes:
- Output from `find` and several python prints exceeded 20–48 KB and got persisted to tool-results files; fixed by writing concise print scripts to scratch and limiting fields (e.g., exp4b printed giant per_half/boundary_gains → replaced with exp4c that prints only mean, ci, passes, sign, per_half tuple of (half,diff,bpe_rv,uni_rv), common-band mean).
- `show1.py` didn't recurse deep enough (maxdepth=3) to show exp1 conditions contents → wrote `exp1.py` directly printing `results_by_vocab[v]['conditions']` and `contrasts`.
- No user feedback/corrections yet.

5. Problem Solving:
- Located headline numbers: exp1 in `method_out.json` (not full_method_out.json, which is per-example predictions), exp2/3/4/5/6 in `full_method_out.json` metadata (exp3 also has results/results.md human tables; exp5 verification.json from independent verify_headline.py; exp6 results/method_out.json duplicate of cells block).
- Verified 0.0055/[0.0047,0.0062] matches exp6 50MB_v16000_hgb RARE D_gain (0.005466088984631301, CI [0.004651366214025556, 0.0062475335210562975]); overall is 0.005574 [0.00475,0.00640].
- Verified exp5 16k placebo CI [+0.0003, +0.0203] = verification.json [0.0003338100697480479, 0.020270229596636498] and ci_excludes_zero true; and 0.0236833 = +0.0237 for exp6 50MB_v16000_hgb P arm.
- Verified exp2 p-values both exist: two-sided 0.05758928571428571 (`0.058`), one-sided 0.9770833333333333 (`0.977`); note one-sided is for the opposite direction (would not be a "significant negative" reading) and the paper reports both.
- Found small numeric differences between exp1 method_out.json and recheck_headline.json (different bootstrap draw); recheck intervals match paper Table 1 8k (-0.0158,-0.0104), while method_out is (-0.01572,-0.01038).
- Found exp5 full_method_out vs verification.json tiny differences (e.g. C3 point -0.021362638685562735 vs -0.021362443203355064, 16k -0.02108271933010661 vs -0.02108256401275249) — both round to -0.0214/-0.0211 and CI same to 4 dp.
- Paper line 291 "boundary gain over random cuts at or below zero for both tokenizers at both vocabulary sizes" contradicts exp5 output gain_over_random_unigram8000 +0.0011414498995252487 (CI [-0.0024,+0.0049]) — pre-existing reviewer minor objection.

6. All user messages:
- Only one user message (the task brief): "Read-only verification task. Do NOT write any files outside /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/ (create it if missing). Use `python3 -I` for any Python script. Artifact directories (each has full_method_out.json, mini_method_out.json, preview_method_out.json, method.py, reproducibility.md; some have extra files like results/ or audit/ — list them all): [six dirs listed]. Tasks: 1. For each artifact, list every file in its directory (recursively, names and sizes). Do NOT open full_method_out.json with cat/Read; use python to load it and print its top-level keys and the structure of nested keys, plus the first ~300 characters of any string leaves. 2. Pull these headline numbers from the full_method_out.json (or the output file that holds them) and print them with full precision: [exp1..exp6 specs as above]. 3. Flag any mismatch between the numbers I list here and what the files say. Known possible discrepancies to check explicitly: exp2 primary p-value 0.058 two-sided vs 0.977 one-sided; exp5 16k shuffled-label bootstrap CI [+0.0003,+0.0203]; exp6 Table 12 values. 4. Summarise .../run_record/iteration_records.yaml: for each iteration, give hypothesis, strategies considered and why chosen, plan summary, reviewer verdict and score and main objections, and hypothesis-update conclusion. Keep it under 1500 words total. Write the full condensed summary to .../report_workspace/scratch/iteration_summary.md and the number-check output to .../report_workspace/scratch/number_check.txt. Return a compact report (under 800 words): the file inventory per artifact (one line each), the mismatches found (exact values), and the path of the two scratch files. Do not paste raw JSON."
- Also included environment/system reminders: working dir `report_workspace`, never write outside it, use absolute paths; scratch dir is `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/`; do not write report/summary .md files except the two explicitly requested scratch files; attribution lines for commits/PRs; process isolation rules (PID-based process management, never kill by name) — not needed here.
- Final message: instruction to produce this summary only, text-only, no tools.

7. Pending Tasks:
- Write `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt` with all extracted numbers (full precision) and mismatch findings, using python3 -I or a heredoc→ file.
- Write `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md` with a condensed (<1500 word) summary of iteration_records.yaml (both iterations: hypothesis, strategies considered and why chosen, plan summary, reviewer verdict/score/main objections, hypothesis-update conclusion). Need to draft the content (we have read all 719 lines; must summarise).
- Optionally verify remaining exp6 Table 12 columns (boundary_gain_unigram/bpe rare and boundary_minus_randomcut_* rare for all 8 cells) against paper lines 318–325 to detect Table 12 mismatches; write a script dumping these. Also check exp2 G/C CIs vs paper Table 4 (paper lines 70–77 match output, e.g. bpe 4000 G 0.0182 [0.0156,0.0206], C 0.0195 [0.0173,0.0217]; bpe 16000 G 0.0599 [0.0568,0.0631]; unigram 32000 G 0.1360 [0.1323,0.1394] — output had G 0.135958 [0.132304,0.139426], C 0.132211 [0.128455,0.135743]; rounded match; verify all).
- Produce final compact report (<800 words) text: one-line file inventory per artifact, mismatches with exact values, and the two scratch paths. No raw JSON.

8. Current Work:
- Immediately before summary, had just run `grep -n -C2 "0\.0055\|..." round_reports/render-2/report.md` in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo`, obtaining the paper draft's Tables 1, 4, 10, 11, 12, 13 text and discussion (lines 46–48, 62–85, 159–170, 223–236, 269–333, 375–379, 434–442). It confirmed:
  - Exp2 p-values sentence: "two-sided permutation p of 0.058 and one-sided p of 0.977 over 40,320 permutations" (matches output).
  - Exp5 16k shuffled-label CI: "+0.0103, CI [+0.0003, +0.0203]" (matches verification.json).
  - Exp6 Table 12 includes 50MB_v16000_hgb rare primary "+0.0055 [+0.0047, +0.0062]" and P "0.0237" (matches exp6 rare D_gain 0.005466088984631301 CI [0.004651366214025556, 0.0062475335210562975] and P 0.023683325589446618); overall "+0.0056 [+0.0047, +0.0064]".
  - Potential mismatches to still verify: Table 12 boundary-gain columns for cells other than 10MB_v8000_ridge (e.g., paper line 320 10MB_v16000_ridge boundary gain U rare "+0.0055" — need dump from exp6 to verify; note output D_gain rare for that cell is 0.00215); paper line 291 overstatement about boundary gains "at or below zero" vs exp5 gain_over_random_unigram8000 +0.0011414498995252487; exp1 8k CI in paper Table 1 [-0.0158,-0.0104] matches recheck_headline.json but not method_out.json [-0.01572,-0.01038] (paper's Table 2 vs Table 3 / recheck difference is a known reviewer minor point).

9. Optional Next Step:
- Run a short python3 -I script in scratch to dump exp6 `contrasts['rare']` fields `boundary_gain_unigram`, `boundary_gain_bpe`, `boundary_minus_randomcut_unigram`, `boundary_minus_randomcut_bpe` (and maybe `common`) for all 8 cells, plus exp2 cell CIs, to check paper Table 12 lines 318–325 and Table 4 lines 70–77; then write the two required scratch files (`number_check.txt`, `iteration_summary.md`) and return the compact <800-word report with one-line inventories (already captured above), mismatch list, and both scratch paths. This directly follows the user's tasks 2, 3, 4: "Write the full condensed summary to .../iteration_summary.md and the number-check output to .../number_check.txt." and "Flag any mismatch between the numbers I list here and what the files say... exp6 Table 12 values."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28043/agent/claude/projects/-work-work-run-zN-FaQtCzg-4-4-gen-paper-repo--4-assemble-paper-report-workspace/a6a3b20f-317c-4af6-aeae-4dfb4ce1f896/subagents/agent-a0f111ebd2824d396.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [5] SYSTEM-USER prompt · 2026-12-23 05:58:18 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Bash, Read</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
The user (parent agent) gave one task brief (a read-only verification task):
   - Do NOT write any files outside `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/` (create it if missing). Use `python3 -I` for any Python script.
   - Artifact directories (each has full_method_out.json, mini_method_out.json, preview_method_out.json, method.py, reproducibility.md; some have extra files like results/ or audit/ — list them all):
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_2`
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_3`
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_4`
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_5`
     - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6`
   - Task 1: For each artifact, list every file recursively (names and sizes). Do NOT open full_method_out.json with cat/Read; use python to load it and print top-level keys and structure of nested keys, plus first ~300 chars of string leaves.
   - Task 2: Pull headline numbers (full precision) from full_method_out.json (or the output file that holds them):
     * exp1: rare-band Spearman for C0, C1 (BPE), C2 (unigram), C3, C4, C5, C5B, N0 at 8k and 16k; primary contrast C2-C1 at 8k and 16k with 95% CIs.
     * exp2: eight cells' rare Spearman, G and C per tokenizer/vocab; primary Spearman -0.714 and its p-values.
     * exp3: paired-difference rows (D_unigram_bpe, D_random, D_main, D_count) for 8000 and 16000.
     * exp4: 16 cells' unigram-minus-BPE rare mean-of-halves value and CI, and pass/fail flag.
     * exp5: C0-C4 Spearman values and Table 10/11 contrasts (pre-specified unigram-minus-BPE for C3 at 8k and 16k with CIs).
     * exp6: for the 8 cells, rare-band unigram-minus-BPE primary with CI, A0..A6b Spearman values, shuffled-label P value; and cell 50MB_v16000_hgb row cited as effect 0.0055 with CI [0.0047, 0.0062] — confirm or deny it matches an output value for gen_art_experiment_6 (look for a value 0.0055 and its CI in outputs). Report exactly what is found.
   - Task 3: Flag mismatches between the numbers listed and the files. Known possible discrepancies to check explicitly: exp2 primary p-value 0.058 two-sided vs 0.977 one-sided; exp5 16k shuffled-label bootstrap CI [+0.0003,+0.0203]; exp6 Table 12 values.
   - Task 4: Summarise `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/run_record/iteration_records.yaml`: per iteration, hypothesis, strategies considered and why chosen, plan summary, reviewer verdict and score and main objections, hypothesis-update conclusion. Under 1500 words total. Write the full condensed summary to `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md` and the number-check output to `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt`.
   - Return a compact report (<800 words): file inventory per artifact (one line each), mismatches found (exact values), paths of both scratch files. Do not paste raw JSON.
   - Environment constraints: every write must be inside report_workspace (task-specific: only scratch/); use absolute paths; never kill processes by name (PID-based only); no other agents; do not write report/summary .md files except the two requested scratch files; attribution lines for any git commit/PR if any (none applicable).

2. Key Technical Concepts:
   - Structure/keys exploration of large JSON (exp1 72 MB, exp2 84 MB, exp3 84.7 MB, exp4 86 KB, exp5 23.6 MB, exp6 53.9 MB full_method_out.json); headline results sit in `metadata` for exp2–6; exp1's full_method_out.json holds only per-example predictions, headline numbers live in exp1's `method_out.json` (24,604 bytes).
   - Bootstrap CIs (paired over types), Spearman rank correlations, exact permutation p-values (8! = 40,320), power-law alignment R², Kneser-Ney character n-gram baselines, SentencePiece BPE vs unigram tokenizers, ridge and HistGradientBoosting learners, cross-fitting/leakage, random-cut controls, shuffled-label placebos.
   - Markdown table parsing from paper draft `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/round_reports/render-2/report.md` (464 lines) by header matching; 4-decimal rounded comparison to outputs.
   - `iteration_records.yaml` (719 lines, exactly 2 iterations: line 1 `- iteration: 1`, line 336 `- iteration: 2`) structure: strategies (id/title/objective/rationale/expected_outcome), plans, review (score/blocking/overall_assessment/strengths/critiques/dimension_scores), hypothesis_update (title/move/move_rationale/key_changes/evidence_state/confidence_delta/coverage/candidates_considered/direction_options/direction_plan/request_ledger/untried_candidates).

3. Files and Code Sections:
   Scratch dir: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/` contains pre-existing scripts dump_structure.py, pexp.py, show1.py, exp1.py, exp2.py, exp3.py, exp3b.py, exp3c.py, exp4.py, exp4b.py, exp4c.py, exp5.py, exp5b.py, exp6.py, exp6b.py, exp6c.py, exp6d.py, and newly written scripts:
   - `exp6e.py`: prints exp6 analysis_summary keys; cells is a dict of 8, each cell has size_mb, vocab, learner, arm_spearman {overall, common, rare}, contrasts {overall, common, rare}.
   - `exp6g.py`: prints exp6 contrast schema (each contrast is {'point','ci95_lo','ci95_hi'}); rare contrast keys: boundary_gain_unigram, boundary_gain_bpe, D_gain_unigram_minus_bpe, D_boundary_raw_A2_minus_A3, boundary_gain_unigram_vs_length_count, boundary_gain_bpe_vs_length_count, randomcut_gain_unigram, randomcut_gain_bpe, boundary_minus_randomcut_unigram, boundary_minus_randomcut_bpe, D_randomcut_unigram_minus_bpe, placebo_check_A2_minus_placebo.
   - `exp6h.py`: prints the 8 cells' rare/overall/common D, bU, bB, U-rand, B-rand rounded 4 dp (output below).
   - `exp2d.py`: prints exp2 cells (b, d, a, G, C, CIs, G-C), primary, secondary, sensitivity.
   - `exp2cells.py`: schema of exp2 cells.
   - `exp2tails.py`: recomputes 8! permutation distribution; prints counts: obs -0.7142857142857144; P(>=obs)=39396/40320=0.9770833333333333; P(<=obs)=1161/40320=0.028794642857142855; P(<obs)=924/40320=0.022916666666666665; P(|rho|>=|obs|)=2322/40320=0.057589285714285714.
   - `exp4d.py`, `exp4e.py`: exp4 metadata schema/values (16 cells, decision, per-half realised vocab, boundary_gains, aside_common_band_unigram_minus_bpe).
   - `exp3d.py`, `exp3e.py`: exp3 metadata schema + dumped stats to `_exp3e.txt` (115 lines): statistics_per_split (70 rows) by statistic/tokenizer/vocab and decisions.main_hypothesis / direction_3_token_count.
   - `exp1d.py`: exp1 method_out.json structure.
   - `exp5c.py`, `exp5d.py`: exp5 results schema, arms and contrasts.
   - `exp6i.py`: exp6 design/decision/deviations/seeds/realised_vocab/text_stats/checks_summary.
   - `exp6f.py` (failed), `exp6g.py`.
   - `tables.py`: finds all markdown table blocks in report.md; printed headers and line ranges.
   - read-only inspected (not modified): all artifact method.py/README.md/reproducibility.md; exp2 method.py lines 487–503 (perm_stats: p1 = mean(rhos >= obs - 1e-12); p2 = mean(|rhos| >= |obs| - 1e-12)); exp5 verification.json; exp1 results/recheck_headline.json; report.md tables; iteration_records.yaml (read in full via Read: lines 1–336 and 336–719).

   Key exact numbers already gathered (need to go into number_check.txt):
   - exp1 (method_out.json results_by_vocab[..]['conditions'][name]['rho_bandB'], repr):
     8000: C0 0.3081095674922602; C1 0.33341708978139856; C2 0.3203756833694675; C3 0.317752292756052; C4 0.3319569298522675; C5 0.19209877231741715; C5B 0.24934608128115773; N0 -0.0026802557450823555.
     16000: C0 0.3081095674922602; C1 0.33311772514626986; C2 0.32264943183752925; C3 0.31899912915016837; C4 0.33101378645889357; C5 0.22294088796400696; C5B 0.2581424035686919; N0 -0.0026802557450823555.
     primary_C2_minus_C1.band_B: 8000 observed -0.013041406411931078 CI [-0.01571762163276503, -0.010377036035428196], boot_mean -0.013057414100945231, frac_le_0 1.0; 16000 observed -0.010468293308740606 CI [-0.013234288361490968, -0.007557519662497047], boot_mean -0.010468686805254696, frac_le_0 1.0. Decision verdict "null", rule delta>=0.02 both sizes, meets_rule false both.
     sanity: C0_rho_bandA -0.059309332354449726 (positive check false), N0_rho_overall -0.0025785573940159496.
     recheck_headline.json: 8000 headline rho_C1 0.3334170535610257, rho_C2 0.3203752676664634, delta -0.013041785894562286 CI [-0.015803333823588755, -0.010409549551764083]; 8000 placebo delta -0.000632148375783181 CI [-0.0035230621271627365, 0.002194596980508955] frac 0.654; 16000 headline rho_C1 0.33311761080666613, rho_C2 0.3226491950121056, delta -0.010468415794560537 CI [-0.013151760190310094, -0.007566956289100086]; 16000 placebo delta -0.00179952390898687 CI [-0.004707702380067029, 0.0012810809496508152] frac 0.8865; placebo_check passed true.
     exp1 full_method_out.json top keys ['datasets','metadata']; metadata = method_name 'char 5-gram KN + tokenizer-boundary ridge (tokenizer study)' and description string; datasets length 2 (each keys dataset/examples, 109385 examples; first example keys input, output, metadata_band, metadata_rank, predict_C0_16000 ... predict_N0_16000).
   - exp2 (full_method_out.json metadata.result):
     cells list: bpe 4000 rho_band_T.b 0.3661528493758513, d 0.2609309125043805, G 0.018215554655773236, C 0.019528870794538744, G-C -0.001313316138765508, G CI [0.01563568698770218, 0.020605890608317984], C CI [0.017281694016086015, 0.021710341454490703], R2 0.9975332232750633;
     bpe 8000 b 0.378371904665446, d 0.290660?, G 0.030434609945367952, C 0.03113428100243304, G-C -0.0006996710570650877, G CI [0.027653,0.033131], C CI [0.028517,0.033673], R2 0.997097;
     bpe 16000 b 0.40784716853631237, d 0.343764, G 0.059909873816234305, C 0.05887893972977709, G-C 0.0010309340864572136, G CI [0.056837,0.063137], C CI [0.055784,0.061937], R2 0.993201;
     bpe 32000 b 0.47159545862259433, d 0.442320, G 0.12365816390251627, C 0.12113642692121929, G-C 0.0025217369812969848, G CI [0.119969,0.127356], C CI [0.117399,0.124868], R2 0.991041;
     unigram 4000 b 0.3626376558172111, d 0.240673, G 0.014700361097133019, C 0.017453074598520635, G-C -0.002752713501387616, G CI [0.012466,0.016801], C CI [0.015253,0.019575], R2 0.997329;
     unigram 8000 b 0.38201821213494414, d 0.292262, G 0.034080917414866074, C 0.03623875055581205, G-C -0.002157833140945975, G CI [0.031551,0.036626], C CI [0.033611,0.038869], R2 0.993885;
     unigram 16000 b 0.42269249455550073, d 0.365200, G 0.07475519983542267, C 0.07440915472827364, G-C 0.0003460451071490289, G CI [0.071470,0.077854], C CI [0.071015,0.077671], R2 0.993656;
     unigram 32000 b 0.48389535876294953, d 0.464178, G 0.13595806404287147, C 0.13221124939844942, G-C 0.0037468146444220585, G CI [0.132304,0.139426], C CI [0.128455,0.135743], R2 0.994538.
     (exact more decimals for intermediate values in exp2d.py output above: bpe8000 G 0.030435..., CI [0.027653,0.033131]; rerun exp2d.py to get exact repr.)
     primary: statistic 'Spearman across 8 cells between alignment R^2 and rare-word gain G', rho -0.7142857142857143, p_one_sided_exact_perm 0.9770833333333333, p_two_sided_exact_perm 0.05758928571428571, n_permutations 40320, propagated_95ci [-0.7142857142857143, -0.7142857142857143], identifiable_by_fallback_rule false, bpe_and_unigram_pooled true.
     secondary: within_tokenizer_spearman_R2_G bpe rho -1.0 n 4, unigram rho -0.4 n 4; partial_correlation_R2_G_given_log10_vocab 0.40127795230616226; spearman_R2_vs_log10_vocab -0.7807200583588266.
     sensitivity: top500 -0.7142857142857143, top2000 -0.6428571428571429, top1000 -0.7142857142857143.
     baseline_a rho_overall 0.35391685831839254, rho_band_T 0.34793729472007806. KN dev ppl 8.740; n_boot 1000; split sizes types_count_ge2 198716, test_band_R 500, test_band_T 98859; tokenizer_text_words 10000260; runtime 3017.956.
     Paper Table 4/5 verified to match output at 4 dp (all 8 rows; unigram−BPE diffs: 4000 -0.0035, 8000 +0.0036, 16000 +0.0148, 32000 +0.0123; tokens-only diffs -0.0203, +0.0016, +0.0214, +0.0219).
   - exp3 (method_out.json / full_method_out.json identical 84,671,163 bytes; results/results.md readable tables; results/full_method_out.json 228,785 bytes summary):
     D_unigram_bpe pooled mean 8000 0.004648592845427513 (split points 0.004389844420280231, 0.005230796364823709, 0.003778016983559951, 0.004046974612745058, 0.005797331845728615; split0 CI [0.0025294252671876167, 0.006338958333943751]); 16000 0.009435003678205389 (points 0.009262123375486597, 0.009124003445099838, 0.009554859065070864, 0.009204273814697628, 0.01002975869067202; split0 CI [0.007442408272430384, 0.011048080647999893]).
     D_random pooled: bpe8k 0.0011439113855731375, uni8k 0.002765856005237377, bpe16k 0.0008269708794705011, uni16k 0.003052450259703421. split0 CIs: bpe8k [0.0006083034018451366, 0.0016397388123404334]; uni8k [0.002233650325398992, 0.0034687583585086396]; bpe16k [0.00030915247644765773, 0.0013449037704396003]; uni16k [0.0027732352125630216, 0.004046592787035731].
     D_main (no pooled field in JSON; compute mean of split points; results.md gives means ± SD): split0 points/CI: bpe8k point 0.00117630110171002 CI [0.0005315488104026711, 0.0017876802624903372]; uni8k 0.002943473606353053 [0.0021897096092095905, 0.003662129133780399]; bpe16k 0.0008272032787829398 [0.00018514081586693543, 0.0014513678299044599]; uni16k 0.003533584429720016 [0.002809513980641362, 0.004241317780748846]. Other D_main split points in _exp3e.txt (bpe8k: 0.001176301102, 0.001319458494, 0.001004640887, 0.001397954500, 0.000803132831; uni8k: 0.00294347, 0.00264585, 0.00277073, 0.00263603, 0.00291500; bpe16k: 0.00082720, 0.00170673, 0.00112223, 0.00023281, -0.00008913; uni16k: 0.00353358, 0.00303353, 0.00383875, 0.00278579, 0.00246823). results.md means: bpe8k +0.0011±0.0002, uni8k +0.0028±0.0001, bpe16k +0.0008±0.0007, uni16k +0.0031±0.0006.
     D_count pooled: bpe8k 0.10639098112323327, uni8k 0.12656376457276855, bpe16k 0.08978586817289458, uni16k 0.10383971972590071; split0 points/CI: bpe8k 0.10895576821310576 [0.10443876262208183, 0.11354466635852982]; uni8k 0.12853482758118595 [0.12354249118997233, 0.1336628049080023]; bpe16k 0.09201657421679577 [0.08805416707964295, 0.095979932682927]; uni16k 0.10553020715573636 [0.10086506281782309, 0.11039141828465368].
     decisions.main_hypothesis: rule confirmed if |D_unigram_bpe|>=0.02 and D_random(unigram)>=0.02, every split CI excludes zero, same sign; verdict "disconfirmed"; sign_by_vocab 8000 1.0, 16000 1.0. direction_3_token_count survives false.
   - exp4 (full_method_out.json metadata):
     decision {verdict "NULL (rule not met)", confirmed false, cells_passing 1, sign_pattern ["+","-"], missing_cells []}; decision_rule CONFIRMED only if all 16 cells mean unigram-minus-BPE >=0.02, ci95 lower >0, same sign; margin 0.02; note "Written before scoring; not changed after seeing results."
     16 cells (mean, ci95, pass, sign), all 2 halves:
     10MB 4000 ridge -0.012587662302978558 [-0.01532167516957264, -0.009855213117480948] False '-'
     10MB 4000 hgb -0.003749165499844498 [-0.005308771902743252, -0.0021906271257743273] False '-'
     10MB 8000 ridge -0.01193109630000036 [-0.014966369753176348, -0.008705136131460565] False '-'
     10MB 8000 hgb -0.00933117928542404 [-0.011325096339481141, -0.0074828155446273895] False '-'
     10MB 16000 ridge 0.005205043855933955 [0.0018042329671738272, 0.008484359583538622] False '+'
     10MB 16000 hgb -0.021842905566195614 [-0.024118759421814705, -0.019573499794520978] False '-'
     10MB 32000 ridge 0.012748967731420563 [0.0094718906802993, 0.015957567560073757] False '+'
     10MB 32000 hgb -0.020056812351161468 [-0.02229098392424668, -0.01762104877387765] False '-'
     50MB 4000 ridge -0.013365279605246333 [-0.015812470272143192, -0.010985729702236] False '-'
     50MB 4000 hgb -0.002950810461176623 [-0.004355371095815759, -0.0015276223490750158] False '-'
     50MB 8000 ridge -0.018528932620398342 [-0.021406146822757714, -0.015500195672617078] False '-'
     50MB 8000 hgb -0.004191356486302783 [-0.005894452880556474, -0.002503525381721448] False '-'
     50MB 16000 ridge -0.003841494780400301 [-0.0072350906672212145, -0.0004142993443920601] False '-'
     50MB 16000 hgb -0.01624523485735649 [-0.01849604514363215, -0.01386661816382177] False '-'
     50MB 32000 ridge 0.029651767983747607 [0.025998822951201896, 0.03322149159081959] True '+'
     50MB 32000 hgb -0.03047268168677844 [-0.03322258296004411, -0.027473797900932795] False '-'
     NOTE: 10MB 32000 unigram realised vocab 22443 (half0) and 22349 (half1), not 32000 (exp4 README line 56 / logs/run.log line 26); bpe 32000 exact.
     exp4 cells also include per_half rho dicts, boundary_gains {gain_cd_bpe, gain_cd_unigram (boundary-over-random-cut), gain_cb_bpe, gain_cb_unigram (boundary-over-length+piece+KN)}, aside_common_band_unigram_minus_bpe (common-band unigram-minus-BPE mean).
   - exp5 (full_method_out.json metadata.analysis.results):
     arms 8000: C0_kn 0.08873775609173457 [0.07654728738702118, 0.10042633637502983]; C1_bpe8000 0.17056084252678355 [0.15868242116922546, 0.18251996064069156]; C2_bpe8000 0.22318303497323996 [0.21158102683226218, 0.23459960039368066]; C3_bpe8000 0.22727112076939468 [0.21556848278021884, 0.2384975525900947]; C4_bpe8000_mean_over_seeds 0.22761283918326716; C1_unigram8000 0.13691983910169045 [0.12524946413755245, 0.14855874283091836]; C2_unigram8000 0.20354002415557204 [0.19220814144919235, 0.21514193214099]; C3_unigram8000 0.20590848208383195 [0.19441024363149906, 0.21728263821064533]; C4_unigram8000_mean_over_seeds 0.2047670321843067.
     arms 16000: C0_kn 0.08873775609173457 [0.07655907315533653, 0.10067257817147818]; C1_bpe16000 0.16315803308250876 [0.15155824599015108, 0.17398969658761254]; C2_bpe16000 0.2054677797475612 [0.19310871049816733, 0.21655591126479973]; C3_bpe16000 0.21109151356067352 [0.1990679440156208, 0.22199950526199308]; C4_bpe16000_mean_over_seeds 0.21466757549801657; C1_unigram16000 0.1293884333286473 [0.11768169259440397, 0.14111571013429883]; C2_unigram16000 0.1889341943168196 [0.17704327602862616, 0.20083348727795236]; C3_unigram16000 0.1900087942305669 [0.17815253434547343, 0.20114402913290336]; C4_unigram16000_mean_over_seeds 0.19055296289208395.
     contrasts 8000: unigram_minus_bpe_C3 point -0.021362638685562735 ci95 [-0.02977257184840348, -0.012600351291168373]; unigram_minus_bpe_C4_exploratory -0.022845806998960466 [-0.030977513560008236, -0.014332581533709398]; boundary_gain_bpe8000 0.004088085796154717 [-0.0002658041009048303, 0.0083717201880628]; random_gain_bpe8000 0.0044298042100271995 [0.002581209402005461, 0.006295718892849691]; gain_over_random_bpe8000 -0.0003417184138724827 [-0.003891006402558738, 0.0033168666392013276]; boundary_gain_unigram8000 0.002368457928259904 [-0.002304881740911869, 0.006956288799370743]; random_gain_unigram8000 0.0012270080287346552 [-0.0011666074299164033, 0.0036343890784539864]; gain_over_random_unigram8000 0.0011414498995252487 [-0.002409041203634462, 0.004859433552595636].
     contrasts 16000: unigram_minus_bpe_C3 -0.02108271933010661 [-0.030473267474335118, -0.011843014438536581]; C4 exploratory -0.024114612605932617 [-0.0336451887894118, -0.014785477921614457]; boundary_gain_bpe16000 0.005623733813112319 [0.001387059756905766, 0.010006578442976503]; random_gain_bpe16000 0.009199795750455375 [0.007408901660875687, 0.01091672021534828]; gain_over_random_bpe16000 -0.0035760619373430558 [-0.007441074070701323, 0.00021890303231192936]; boundary_gain_unigram16000 0.0010745999137473095 [-0.003263882202608273, 0.005576765567323756]; random_gain_unigram16000 0.0016187685752643566 [-0.0009153200500624986, 0.004119879255545202]; gain_over_random_unigram16000 -0.0005441686615170471 [-0.003955513907159031, 0.002951038744767837].
     decision: cells_pass both false, same_sign true, gain_over_random_positive_both_tokenizers_both_cells false, confirmed false; preregistered rule requires C3 unigram−BPE >= +0.02, CI lower >0 both cells, same sign, gain over random cuts positive for both tokenizers both cells.
     verification.json (independent re-derivation; verify_headline.py): 8000 unigram_minus_bpe_C3 point -0.021362443203355064 ci [-0.029772404836418808, -0.012600211017757074]; 8000 placebo_permuted_labels point -0.00029039335661012393 ci [-0.008771790607049391, 0.008416859065907736] ci_excludes_zero false; 16000 unigram_minus_bpe_C3 point -0.02108256401275249 ci [-0.030472961968926356, -0.01184286445324332]; 16000 placebo_permuted_labels point 0.01025809935993299 ci [0.0003338100697480479, 0.020270229596636498] ci_excludes_zero true; placebo_permutations 8000 mean 0.00019641413496460674 sd 0.004800545759288618 q025 -0.009020137540209807 q975 0.00850264145131554 share_at_or_above_0.02 0.0; 16000 mean -3.5418700124121416e-05 sd 0.005023801649020288 q025 -0.010708009138516529 q975 0.00820449800583458 share 0.0; n_rare_types 26970.
     Note: full_method_out.json analysis metadata has NO placebo/verification fields (json.dumps metadata count of 'placebo'/'shuffl'/'permut'/'verif' = 0); placebo only in verification.json.
   - exp6 (full_method_out.json metadata.analysis_summary; results/method_out.json 61,596 bytes holds same cells block; results/checks.json = checks_summary; results/text_stats.json):
     design: population lowercase [a-z]{2,} count>=3, folds 2, sizes [10,50] MB, vocabs [8000,16000], learners [ridge,hgb], random_cut_seeds [0..4], placebo_permutations [0,1,2], bootstrap 2000, n_types 218224, n_common 1000, n_rare 217224, total_corpus_tokens 80359978, kn_order 5, kn_discount 0.75.
     decision: contrast "D_gain_unigram_minus_bpe on the overall (all-type) band, per (size, vocab, learner) cell"; verdict_1_direction "finding: same sign and 95% interval excludes zero in every cell (unigram higher)"; verdict_2_margin_0.02 "not met"; cells_signs all 1; all_cells_interval_excludes_zero true; rule_fixed_before_results true.
     deviations (6): HGB fixed setting no grid; random-cut/placebo arms averaged across seeds; type-level training; lowercased; per-algorithm piece-count baseline; SentencePiece no random_seed option.
     seeds {split 0, random_cut [0..4], placebo [0,1,2]}; realised_vocab all 16 fold/size/vocab/tokenizer entries exact (8000/16000); text_stats fold0 removed fraction 0.45237198795649247, fold1 0.5436709552110629; checks_summary folds_disjoint_and_cover true, fold_sizes 109112 each, fold_common_sizes 500 each, text_test_type_occurrences all 0, random_cut_boundary_count_ok all true, etc.
     wait: metadata.analysis_summary arm_spearman rare keys A0,A1u,A1b,A2,A3,A4,A5,A6u,A6b,P (10 keys).
     per-cell rare D_gain_unigram_minus_bpe point [lo, hi], rare arm Spearman A0..P, overall D, common D, bU, bB, U-rand, B-rand, placebo_check_A2_minus_placebo (see exp6h and exp6f outputs):
     10MB_v8000_ridge: rare D 0.0035731401457123058 [0.002343369736693396, 0.004755681445673633]; overall 0.003534... [0.002372746362963976, 0.0047737570858684885]; common -0.036267572117218344; A0 0.3106465767110488 A1u 0.28106323593584176 A1b 0.29917757318039623 A2 0.2842908333895591 A3 0.2988320304884013 A4 0.2848176263487918 A5 0.30287158235068334 A6u 0.21031230657056818 A6b 0.2452692775080204 P -0.05455495423844005; bU 0.003227597453717368 [0.0018834784720681245, 0.0045866879225987655]; bB -0.0003455426919949378 [-0.00152587562380158, 0.000834142464664557]; U-rand -0.0005267929592326914 [-0.0017984333075302616, 0.0007100618522623459]; B-rand -0.004039551862282054 [-0.005106075745446329, -0.0029485070394470944]; D_randomcut 6.0381242662943535e-05; placebo_check A2-P 0.33884578762799916.
     10MB_v8000_hgb: rare 0.00322314341744101 [0.00255792079731173, 0.003890204718366705]; overall 0.0032784719483627822 [0.002575037725852926, 0.003940105271402631]; common -0.00495307434397918; A0 0.34729017452488026 A1u 0.33588998982420537 A1b 0.34888962372924415 A2 0.34002805565879035 A3 0.3498045461463881 A4 0.3365237087972891 A5 0.3492613341890218 A6u 0.2191569751612469 A6b 0.25134949647043103 P -0.0021631595280910926.
     10MB_v16000_ridge: rare 0.0021507657226145227 [0.0007037727646894171, 0.0036170933352871453]; overall 0.002121052200029616 [0.0006974187875326832, 0.0035338536111557566]; common -0.034376304129495674; A0 0.3106465767110488 A1u 0.2861592721405887 A1b 0.2764404664155581 A2 0.29161112309495874 A3 0.27974155164731357 A4 0.2898462468978852 A5 0.280815272808285 A6u 0.22553845311197857 A6b 0.24332929172830467 P -0.059284304600914405; bU 0.0055... [0.0040,0.0069] (need exact from exp6h: +0.0055 [+0.0040,+0.0069], raw boundary_gain_unigram point likely 0.0054678 — print exact from JSON); bB +0.0033; U-rand +0.0018; B-rand -0.0011.
     10MB_v16000_hgb: rare 0.003778242668214471 [0.0029471456205329345, 0.004596293279090198]; overall 0.003876144919004343 [0.0030734002773345924, 0.004768449162751481]; common -0.010794444557424454; A0 0.34729017452488026 A1u 0.3170344013377017 A1b 0.3439481258929739 A2 0.3207710184319829 A3 0.34390650031904063 A4 0.31785906645527606 A5 0.3442977659925745 A6u 0.2320235453939373 A6b 0.2515933596753821 P -0.004409393559538084; bB -0.0000 (raw need), etc.
     50MB_v8000_ridge: rare 0.005178506356037116 [0.00391094137665692, 0.006343662934072519]; overall 0.0051579260401384275 [0.00406334370302885, 0.00635112684843082]; common -0.037830873760248365; A0 0.3106465767110488 A1u 0.2722956110331946 A1b 0.30204879549301655 A2 0.27640686570630685 A3 0.3009815438100917 A4 0.27711213093042536 A5 0.30575957635833606 A6u 0.19417768474979893 A6b 0.24650785120800378 P -0.04411067049999042.
     50MB_v8000_hgb: rare 0.0033823634730056895 [0.0026964721777622963, 0.0040517554243015156]; overall 0.003409938838346671 [0.002771723786728633, 0.004062655718827136]; common -0.010350269629930957; A0 0.34729017452488026 A1u 0.34172730150413694 A1b 0.34843425118401633 A2 0.3459434681451411 A3 0.3492680543520148 A4 0.34218094486547146 A5 0.34857777580898897 A6u 0.2022313310377647 A6b 0.25228559072583134 P -0.005907155330038757.
     50MB_v16000_ridge: rare 0.003203584073476262 [0.0018161525341719442, 0.004639403982465594]; overall 0.003090708230445327 [0.001743061622996965, 0.00447454008903062]; common -0.03058862014863982; A0 0.3106465767110488 A1u 0.26696295370493184 A1b 0.2715922798416422 A2 0.2749374498510068 A3 0.2763631919142409 A4 0.2717743056114957 A5 0.2760226632866857 A6u 0.21731969821078947 A6b 0.2427819267300461 P -0.010543240391155204.
     50MB_v16000_hgb: rare 0.005466088984631301 [0.004651366214025556, 0.0062475335210562975]; overall 0.005574172099455543 [0.004749808215173986, 0.006398360658771949]; common -0.014272474330225549; A0 0.34729017452488026 A1u 0.3189183109348542 A1b 0.340036981824617 A2 0.32481063515732367 A3 0.3404632170624552 A4 0.3196127393702539 A5 0.34063689695947863 A6u 0.22477931310918892 A6b 0.2506650623492439 P 0.023683325589446618.
     exp6h printed exact 4dp rows for all 8 cells matching paper Table 12b including 10MB_v16000_ridge bU +0.0055 [+0.0040,+0.0069], bB +0.0033, U-rand +0.0018, B-rand -0.0011; all others match (raw exact values need pull from JSON for the remaining boundary/constrast columns: boundary_gain_*, boundary_minus_randomcut_*, D_randomcut, placebo_check for all cells).
   - Paper report.md (/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/round_reports/render-2/report.md) relevant lines/tables:
     Table 1 lines 23–32, Table 2 lines 36–42, Table 3 46–48, Table 4 68–77, Table 5 81–86, Table 6 106–121, Table 7 125–133, Table 8 186–190, Table 9 220–237, Table 10 259–269, Table 11 273–282, Table 12 arms 303–312, Table 12 contrasts 316–325, Table 14 349–354, Table 15 358–367.
     Table 1/2/3/4/5/10/11/12 verified manually at 4 dp to match outputs (except noted nuances). Values in paper: Table 12 50MB_v16000_hgb rare +0.0055 [+0.0047,+0.0062], overall +0.0056 [+0.0047,+0.0064], common -0.0143 [-0.0269,-0.0012], bU +0.0059, bB +0.0004, U-rand +0.0052, B-rand -0.0002; P arm 0.0237. Table 11 pre-specified C3: 8k -0.0214 [-0.0298,-0.0126], 16k -0.0211 [-0.0305,-0.0118]. Table 10 all values match outputs. Exp2 p sentence: "exact two-sided permutation p of 0.058 and one-sided p of 0.977 over 40,320 permutations". Exp5 16k placebo: "+0.0103, CI [+0.0003, +0.0203]".
     Paper line ~291 says "The boundary gain over random cuts is at or below zero for both tokenizers at both vocabulary sizes" — contradicted by exp5 unigram 8k gain_over_random_unigram8000 +0.0011414498995252487 CI [-0.0024,+0.0049] (reviewer minor objection; still in render-2).
     Paper Table 12 caption calls rare column "(primary)"; exp6 decision block uses overall band as decision contrast; exp6 README says primary contrast D=(boundary gain unigram) minus (boundary gain BPE) (no band); exp6 reproducibility.md says "The primary contrast is contrasts.overall.D_gain_unigram_minus_bpe per cell" — internal docs conflict.

4. Errors and fixes:
   - `exp6f.py` crashed formatting contrast CI (dict keys are ci95_lo/ci95_hi not ci95); fixed by reading the schema with exp6g.py and writing exp6h.py with the right keys.
   - Some earlier scripts produced too long output (persisted to tool-results files); mitigated by concise print scripts and writing outputs to scratch files.
   - No user feedback/corrections received.

5. Problem Solving:
   - All six artifacts' headline numbers located and extracted at full precision (exp1 method_out.json; exp2/exp4/exp5/exp6 full_method_out.json metadata; exp3 metadata identical in method_out.json/full_method_out.json, plus results/results.md).
   - Confirmed exp6 50MB_v16000_hgb headline 0.0055 [0.0047,0.0062] matches RARE-band D_gain_unigram_minus_bpe = 0.005466088984631301, CI [0.004651366214025556, 0.0062475335210562975]; overall band is 0.005574172099455543 [0.004749808215173986, 0.006398360658771949] → 0.0056 [0.0047, 0.0064]. Also 10MB_v16000_ridge boundary gain U rare = +0.0055 but its CI is [0.0040,0.0069], so the match to both 0.0055 and CI [0.0047,0.0062] is unique to the rare-band contrast of 50MB_v16000_hgb.
   - exp2 p-values: both fields exist; two-sided 0.05758928571428571 (=2322/40320), one-sided 0.9770833333333333 (=39396/40320 = P(perm >= obs), the positive-direction upper tail); P(perm <= obs)=1161/40320=0.028794642857142855. Paper's 0.058/0.977 match output fields; note 0.058 is 3-dp rounding of 0.057589 and 0.977 is not the negative-direction tail.
   - exp5 16k shuffled-label bootstrap CI [+0.0003,+0.0203] matches verification.json [0.0003338100697480479, 0.020270229596636498] (point 0.01025809935993299), ci_excludes_zero true; not in main full_method_out.json metadata. 8k placebo CI [-0.0088,+0.0084] crosses zero. The 16k placebo point 0.0103 > 0 coincides with the pre-specified threshold direction.
   - exp6 50MB_v16000_hgb P arm (shuffled-label control) Spearman 0.023683325589446618 > +0.02 threshold (paper Table 12 shows +0.0237; reviewer noted this).
   - exp4: 10MB/32000 unigram realised 22,443/22,349 pieces not 32,000 (artifact README/log), table presents as 32000.
   - exp1: recheck_headline.json uses a different bootstrap draw: 8k CI [-0.0158033,-0.0104095] vs method_out [-0.0157176,-0.0103770]; paper Table 2 uses method_out numbers (-0.0157/-0.0104), Table 3 uses recheck (-0.0158/-0.0104); 16k match to 4 dp.
   - exp5 method_out vs verification differences ~2e-7 in C3 point (both round -0.0214/-0.0211; CIs same to 4 dp).
   - iteration_records.yaml read fully. Summary content available: Iter 1 score 4 (blocking false), dimension scores soundness 2 / presentation 3 / contribution 2; strategy title "Screen three mechanisms for tokenizer effects on frequency"; rationale (only boundary-feature hypothesis in play; handbook says direction not verified open; three candidates can disagree: boundary features, cross-size Zipf-alignment, pure token count; screen on identical evidence); 3 plans/experiments (exp1, exp2, exp3); review overall assessment: careful/mostly traceable, headline numbers reproduce, but mini run absent (exp2 mini flips sign, G 0.0835 BPE vs 0.1248 unigram at 4000; 0.2286 BPE vs 0.1426 unigram at 16000), exp2 tokenizer text leakage (half A overlaps held-out types, no cross-fitting), Table 3 control provenance (recheck_headline.py), missing partial corr +0.40 / collapsed propagated interval, uncited Zipf-alignment paper/lit-review, novelty comparison missing, minor clarity/rigor points; hypothesis_update: title "Tokenizer choice and rare-word frequency", move deepen, evidence_state lead, confidence_delta decreased, coverage partial, candidates_considered 6; key changes: kept claim and 0.02 margin, added sign-stability requirement across vocabs/training sizes, matched random-cut control, cross-fitting (exclude held-out type occurrences from tokenizer text), second learner and 4k–32k vocab range, confidence lowered; direction_options (deepen main targeting exp3 rare-band contrast; cover secondary all word types; widen none; pivot none; fix none); direction_plan 3 slots: 2 deepen + 1 cover.
   - Iter 2 score 5 (blocking false), dimension scores soundness 2 / presentation 2 / contribution 3; strategy title "Leakage-free test of the rare-word tokenizer gap"; rationale: positives small/direction-unstable/leak-exposed; Zipf-alignment not identifiable and token count trails so both closed; one live question rare-band boundary contrast; shift to grid where finding must hold at every cell; keep 0.02 margin; 2 slots deepen + 1 slot cover; 3 plans/experiments (exp4 "Tokenizer type and word frequency", exp5 "Gutenberg replication of tokenizer frequency test", exp6 "All word types: tokenizer boundaries and word frequency"); review overall assessment: careful honest null-to-small-effect study, all headline numbers trace/reproduce; major critiques: (1) exp4 unigram 10MB/32000 realised 22,443 pieces not 32,000 (run.log line 26 trainer error 'Vocabulary size too high (32000)... <= 22443'; README line 56 hard_vocab_limit=False); (2) exp4 run history not recorded (failed first process, second full run, mini_check.json); (3) exp5/exp6 "leak-free" label ignores asymmetric piece-count exposure (scored types removed from tokenizer text, predictor-population types not); (4) placebo overstated: exp6 50MB/16000 P +0.0237 > +0.02 and exp5 16k placebo CI excludes zero; (5) novelty comparison missing; (6) iteration-1 hypothesis line about token count at 32k unmarked contradiction; (7) exp5 overstates boundary-over-random-cut "at or below zero" vs unigram 8k +0.0011; (8) Table 13 referenced but absent; (9) Table 3 vs Table 2 CI 4th decimal; (10) exp2 mini run traceability (top-level mini_method_out.json metadata mini:false); (11) mini/test outputs of exp4–6 not described; (12) exp2 unnamed unused validation split. hypothesis_update: title "Tokenizer choice and rare-word frequency", move deepen, evidence_state lead, confidence_delta decreased, coverage partial, candidates_considered 6; key_changes: keep claim/margin 0.02, symmetric exclusion (exclude every type in predictor and scored populations from tokenizer text), sign stability across WikiText-103 and Gutenberg, keep random-cut and placebo beside every gain, name overall (all word types) band as required output with common band separate, drop Zipf-alignment/tokens-per-word, confidence lowered; direction_options: deepen main (exp6 lead rerun under symmetric exclusion), extend none, cover secondary (all word types), widen none, pivot none, declare none; direction_plan 2 slots deepen + 1 slot cover.
   - Plan for number_check.txt generator script (not yet written): sections inventories; structure summaries (reuse dump_structure logic, maxdepth 4, maxlist e.g. 3, strings truncated to 300 chars); headline numbers per experiment at full precision (repr floats); automated table checks against report.md (parse markdown tables by header lines; compare rounded 4 dp); mismatch section.

6. All user messages:
   - The single task brief (verbatim intent captured in section 1): "Read-only verification task. Do NOT write any files outside /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/ (create it if missing). Use `python3 -I` for any Python script. Artifact directories ... Tasks: 1..4 ... Write the full condensed summary to /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md and the number-check output to /work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt. Return a compact report (under 800 words): the file inventory per artifact (one line each), the mismatches found (exact values), and the path of the two scratch files. Do not paste raw JSON."
   - System/context constraints: workspace `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace`; every write must be inside it (task says only scratch/); absolute paths; process isolation (never kill processes by name, use PID-based management); do not start further agents; do not write report/summary .md files except the two explicitly requested scratch files; attribution lines for commits/PRs (if any); Scratchpad dir notice (use it for temporary files instead of /tmp unless user asks). The current message is the summary instruction (text-only, no tools).

7. Pending Tasks:
   - Write `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/number_check.txt` containing: per-artifact file inventories; full_method_out.json structure summaries (top keys, nested keys, string leaves first 300 chars); all headline numbers at full precision per task item 2 (exp1 through exp6); and mismatch/consistency findings (explicit verdicts on exp2 p-values, exp5 16k placebo CI, exp6 Table 12; plus exp6 primary-band label discrepancy, exp4 realised vocab 22,443, exp5 text overstatement, exp1 CI draw difference).
   - Write `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/iteration_summary.md` — under 1500 words, condensed per-iteration summary from iteration_records.yaml (hypothesis/title, strategies considered and why chosen, plan summary, reviewer verdict/score/main objections, hypothesis-update conclusion).
   - Return final compact report (<800 words): one-line file inventory per artifact, mismatches found with exact values, paths of the two scratch files. No raw JSON.

8. Current Work:
   - Immediately before this summary request, all verification data gathering was essentially complete; the last commands were: (a) inspecting exp1 `results/recheck_headline.json` (full content printed above) and (b) running `tables.py` to list all markdown table blocks in `round_reports/render-2/report.md` with line ranges, then viewing Table 9 (lines 220–237) and Table 12 arms (lines 303–312). For Table 9, confirmed column mappings: "Boundary-over-length+piece+KN gain (BPE / unigram)" = exp4 boundary_gains gain_cb_bpe / gain_cb_unigram; "Boundary-over-random-cut gain (BPE / unigram)" = gain_cd_bpe / gain_cd_unigram; "Common band rho (BPE / unigram, 2-half mean)" = mean over halves of per_half[tok].rho.common_c; `aside_common_band_unigram_minus_bpe` = mean of (unigram common_c − bpe common_c).
   - The next action was to write the number_check.txt generator script that re-extracts all numbers at full precision plus automated 4-dp comparison against report.md tables, then to write both scratch files and produce the final report.
   - Scratch dir currently also has temporary `_exp3e.txt` (115-line exp3 dump) and tables.py etc. (all inside scratch, okay).

9. Optional Next Step:
   - Write and run (with `python3 -I`) a script in `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_4_assemble_paper/report_workspace/scratch/` that assembles `number_check.txt` from the JSONs and report.md (inventories via os.walk; structure dump; full-precision numbers for exp1–exp6; automated 4-dp table comparison for Tables 1,2,4,5,9,10,11,12 arms and contrasts; explicit mismatch verdicts), then write `iteration_summary.md` (<1500 words) from the iteration_records.yaml content already read, verifying both files exist. This directly fulfils the task's explicit deliverables: "Write the full condensed summary to .../iteration_summary.md and the number-check output to .../number_check.txt." and the final "Return a compact report (under 800 words): the file inventory per artifact (one line each), the mismatches found (exact values), and the path of the two scratch files. Do not paste raw JSON."
   - Note: before writing number_check.txt, pull exact raw boundary_gain_* / boundary_minus_randomcut_* / D_randomcut / placebo_check values for all 8 exp6 cells and exact exp2 8-cell repr values (rerun exp2d.py/exp6h.py or dump in the generator) so the file has full precision; verify Table 9 row values match outputs (not yet automated) and Table 12 arms match (manually matched).

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28043/agent/claude/projects/-work-work-run-zN-FaQtCzg-4-4-gen-paper-repo--4-assemble-paper-report-workspace/a6a3b20f-317c-4af6-aeae-4dfb4ce1f896/subagents/agent-a0f111ebd2824d396.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [6] SYSTEM-USER prompt · 2026-12-23 06:30:26 UTC

```
<research_methodology>
Write like a researcher keeping a lab notebook, not a chatbot summarizing bullet points and not
an author selling a paper. The publishable paper is written later, by a different step, out of
what you record here; anything you leave out is lost to it.

- Chronological, one section per iteration, in the order they ran. The shape of the document is the shape of the run.
- Ground every claim in specific artifacts and specific numbers. "Results show improvement" is empty — stat... [truncated, 134624 chars total]
```

### [7] SYSTEM-USER prompt · 2026-12-23 06:36:31 UTC

```
Write the reader-facing text of a 4-page-maximum executive summary for an internal research record. Return ONLY the text (no LaTeX preamble, no commentary), in this exact section structure, using these headings as plain lines starting with "## ":

## Headline
## Goal
## What was tried
## Key results
## What failed
## Open questions

Under "What was tried" write one short paragraph per round, in order: first "Iteration 1" (experiments 1, 2 and 3), then "Iteration 2" (experiments 4, 5 and 6). Mention each experiment by its artifact name (gen_art_experiment_1 ... gen_art_experiment_6). Do not use any internal IDs (no strings like art_xxx or run_xxx, no commit hashes, no clock times).

Under "Key results" write one compact table as lines of pipe-separated cells, first line the header, second line a dashes row, then one row per result. Columns: Result | Value | Source (artifact and round) | Grade in the round record. Do not round numbers; copy exactly as given below.

Under "Headline" write 3 to 5 sentences. Start from this headline, which must lead: the unigram-minus-BPE rare-word Spearman difference does not reach the pre-registered +0.02 threshold. Its number: +0.0055, 95% bootstrap interval +0.0047 to +0.0062, the largest of eight cells in gen_art_experiment_6 (iteration 2), 50 MB tokenizer text, vocabulary 16,000, gradient boosting learner, 218,224 WikiText-103 word types, two-fold cross-fitting. Outcome: failed. Scope: English WikiText-103, vocabulary sizes 8,000 and 16,000, ridge regression and gradient boosting. Then add ONE conflict sentence, exactly in substance: the paper's title says the tokenizer choice "does not change" the prediction, but the record grades this result as a lead, not a null: unigram minus BPE is positive in all eight cells of gen_art_experiment_6 (+0.0022 to +0.0055) with intervals excluding zero, below the threshold, and reverses sign in gen_art_experiment_5 (-0.021); so "does not change" overstates what the record supports. Write the headline sentence so that it leads with the threshold result.

Facts to use (copy the numbers exactly):

Goal: whether the choice between BPE and unigram (SentencePiece) tokenizers changes how well a character 5-gram Kneser-Ney model predicts English word frequency, measured as Spearman rank correlation on rare words (rank above 1,000), against a pre-registered +0.02 threshold with a bootstrap interval above zero and the same sign at both sizes.

Iteration 1 (review score 4, move: deepen, evidence state lead):
- gen_art_experiment_1: cross-fitted tokenizers, ridge. Unigram minus BPE rare: -0.0130 at 8,000 (interval -0.0158 to -0.0104), -0.0105 at 16,000 (interval -0.0132 to -0.0076). Opposite sign to the hypothesis. Grade: null.
- gen_art_experiment_2: four vocabulary sizes (4,000 to 32,000), WikiText half-split, tokenizer text NOT cross-fitted. Pre-specified alignment statistic -0.714 (two-sided permutation p 0.058); R-squared varied by only 0.0065 so the statistic is not identifiable. Random-cut control matches boundary gain within 0.004 at every size. Grade: null; dead end for the alignment statistic.
- gen_art_experiment_3: Project Gutenberg tokenizers (out of domain), gradient boosting. Unigram minus BPE rare: +0.0046 at 8,000, +0.0094 at 16,000; both below +0.02. Grade: lead.

Iteration 2 (review score 5, move: deepen, confidence lowered):
- gen_art_experiment_4: 16 cells (10 MB and 50 MB tokenizer text x vocabulary 4,000/8,000/16,000/32,000 x ridge and gradient boosting). 13 of 16 cells negative; 3 positive, all ridge. One cell passes the +0.02 bar alone (50 MB, 32,000, ridge, +0.0297, interval +0.0260 to +0.0332), but the rule needs all 16 to pass. Grade: null. The design only partly removes held-out types from tokenizer text.
- gen_art_experiment_5: Project Gutenberg, 26,970 rare types, WikiText tokenizers with rare-band types removed; ridge. Unigram minus BPE on boundary condition: -0.0214 at 8,000 (interval -0.0298 to -0.0126), -0.0211 at 16,000 (interval -0.0305 to -0.0118). Boundary gain over random cuts about zero. Grade: null; opposite sign.
- gen_art_experiment_6: all 218,224 WikiText types, two-fold, held-out type occurrences removed from tokenizer text (not symmetric: predictor types stay in the tokenizer text). Unigram minus BPE rare, all eight cells positive, +0.0022 to +0.0055, all intervals exclude zero; the +0.02 bar is not met in any cell; the random-cut control matches real boundaries in several cells. Grade: lead.

Bookkeeping: ledger spend (excludes compute rental) USD 0.0130434 after iteration 1 and 0.0219066 cumulative after iteration 2.

Failed or dead-end lines (for "What failed", each with its reason):
- Common-band comparison: the character model scored -0.0593 on the top 1,000 words in gen_art_experiment_1, so the sanity check failed; the common-band values in gen_art_experiment_4 are exposed to leakage and are not used.
- Zipf alignment statistic (gen_art_experiment_2): not identifiable; the full run's interval collapsed to a single point.
- Token-count alternative: rejected by gen_art_experiment_3 (boundary model exceeds token-count condition by 0.09 to 0.13 Spearman).
- Boundary identity over random cuts: small. In gen_art_experiment_6 the BPE boundary gain over random cuts is at or below zero in three of four ridge cells.
- The gen_art_experiment_2 mini run (1,000,000 tokenizer words) reversed the sign at three of four vocabulary sizes relative to the full run.

Open questions (each with a reason):
- Why do the two designs with the same removal rule differ in sign (gen_art_experiment_6 positive on WikiText, gen_art_experiment_5 negative on Gutenberg)? Corpus, predictor population and learner set are confounded.
- Why does adding piece count lower rare-band Spearman in gen_art_experiment_6 (0.311 to 0.281 at 10 MB, 8,000, ridge)?
- Shuffled-label control: +0.0237 in gen_art_experiment_6 (50 MB, 16,000, gradient boosting) exceeds +0.02, and gen_art_experiment_5's 16,000 placebo interval excludes zero, so the scoring population is not neutral in every cell.
- Symmetric exclusion (removing predictor types from tokenizer text too) was planned for the next iteration and was not run.

Rules: plain, complete sentences; compare rather than decimal-dump in prose, but every number that appears must be copied exactly from the facts above. Keep the whole text under 1,400 words including the table. Do not mention the number of pages of the report or of the summary. Do not write any number that is not in the facts above.
```

### [8] SYSTEM-USER prompt · 2026-12-23 06:45:00 UTC

```
Edit only two table rows of an executive summary. Return ONLY these two corrected rows, in the same pipe-separated format, nothing else.

Current rows (both in the "Key results" table):
Unigram - BPE rare, vocab 8,000, Gutenberg, gradient boosting | +0.0046 | gen_art_experiment_3, iteration 1 | lead
Unigram - BPE rare, vocab 16,000, Gutenberg, gradient boosting | +0.0094 | gen_art_experiment_3, iteration 1 | lead

Change: in the first column, replace "Gutenberg, gradient boosting" with "Gutenberg tokenizers, gradient boosting". Keep every other cell exactly as it is. Do not change any number. Output the two rows, one per line, and nothing else.
```

### [9] SYSTEM-USER prompt · 2026-12-23 06:45:58 UTC

```
REPORT COVERAGE FAILED: 6 artifact(s) from <artifact_workspaces> are not mentioned anywhere in report.tex.

This document is the run's complete record, and an artifact missing from it is a result the run produced and then lost:
- gen_art_experiment_1
- gen_art_experiment_2
- gen_art_experiment_3
- gen_art_experiment_4
- gen_art_experiment_5
- gen_art_experiment_6

You MUST:
1. Open each artifact's workspace directory and read the output files it declared
2. Add it to the section for the iteration it belongs to: what it was for, what it produced, and EVERY result table in its output files, typeset as a real `tabular`
3. If it genuinely produced nothing, say so in one sentence in that section and name it — an artifact that failed is part of the record too
4. Leave everything else as it is, then recompile the PDF
```

### [10] SYSTEM-USER prompt · 2026-12-23 06:46:21 UTC

```
NAMING CHECK FAILED in report.tex:
- Lab slang for the work's own procedures, conditions or metrics: "arm" (1x). A reader cannot search for these words and they read as amateur. Use the field's term (decoding parameter, intervention strength, condition, random-direction steering, length-matched control prompt, effective number of classes); established method names (attribution patching, DAS, activation steering) stay as the field spells them.

Rename each of these to the field's term for the procedure, condition or metric it stands for (<domain_vocabulary>'s naming rules), the same way in every sentence, table and caption of both the report and the executive summary. Change nothing else: numbers, claims, citations and figures stay as they are. Then recompile the PDFs.
```
