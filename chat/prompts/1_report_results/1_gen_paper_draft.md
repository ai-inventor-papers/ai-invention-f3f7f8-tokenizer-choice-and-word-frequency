# gen_paper_draft — report_results

> Phase: `gen_paper_repo` · `gen_paper_draft`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_draft` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 12:03:23 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> in the task.
- State limitations honestly. Avoid both overclaiming and ... [truncated, 126256 chars total]
```

### [2] SKILL-INPUT — aii-paper-writing · 2026-12-23 12:04:03 UTC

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

### [3] SKILL-INPUT — aii-semscholar-bib · 2026-12-23 12:04:13 UTC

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

### [4] SYSTEM-USER prompt · 2026-12-23 12:05:15 UTC

```
I need you to extract key numbers from several experiment artifact JSON files for a paper. Write a Python script that reads the data and produces a compact summary. Here's what I need:

1. From `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/full_method_out.json`:
   - For ALL 8 cells (10MB_v8000_ridge, 10MB_v8000_hgb, 10MB_v16000_ridge, 10MB_v16000_hgb, 50MB_v8000_ridge, 50MB_v8000_hgb, 50MB_v16000_ridge, 50MB_v16000_hgb):
     - The rare-band arm_spearman values for A2 (unigram boundary), A3 (BPE boundary), A0 (baseline)
     - The rare-band contrasts: D_gain_unigram_minus_bpe (point, ci95_lo, ci95_hi)
     - The rare-band contrasts: boundary_minus_randomcut_unigram and boundary_minus_randomcut_bpe (point values)
     - The rare-band contrasts: placebo_check_A2_minus_placebo (point value)

2. From `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/full_method_out.json`:
   - Look for cells or results showing: rare-band unigram-minus-BPE Spearman difference at vocab 8k and 16k with CIs

3. From `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/full_method_out.json`:
   - Rare-band unigram-minus-BPE Spearman difference at vocab 8k and 16k with CIs (Gutenberg data)

4. From `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_3/full_method_out.json`:
   - Rare-band unigram-minus-BPE at vocab 8k and 16k

5. From `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4/full_method_out.json`:
   - 16-cell grid: for each cell, rare-band D_gain_unigram_minus_bpe point and CI

Write the script to `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/scratch/extract_numbers.py` and run it with `python -I`. Output the results as a compact JSON summary to `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/scratch/all_numbers.json`.

IMPORTANT: These are potentially large JSON files. Use streaming/iterative parsing if needed. The files have a structure like `{"metadata": {..., "cells": {...}}}` where cells is a dict of cell names to cell data. Each cell has `arm_spearman` (with `rare`, `common`, `overall` bands) and `contrasts` (same bands). Focus only on the `rare` band data.

For experiments 1 and 5, the structure may differ - they might have fewer cells. Read the preview files first if needed to understand structure:
- `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/preview_method_out.json`
- `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_5/preview_method_out.json`
- `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_1/gen_art/gen_art_experiment_3/preview_method_out.json`
- `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_4/preview_method_out.json`

Report the extracted numbers in a compact summary.
```

### [5] SYSTEM-USER prompt · 2026-12-23 12:37:30 UTC

````
Build the bibliography for a paper about tokenizer choice (BPE vs unigram) and word-frequency prediction. Use the aii-semscholar-bib skill to fetch BibTeX entries.

STEP 1: Run the fetch script with ALL these references in ONE call:

```bash
SKILL_DIR="$(realpath /ai-inventor/.claude/skills/aii-semscholar-bib)" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --out /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib --refs '[
  {"doi": "10.18653/v1/P16-1162", "author": "Sennrich", "year": 2016},
  {"doi": "10.18653/v1/P18-1007", "author": "Kudo", "year": 2018},
  {"doi": "10.18653/v1/D18-2012", "author": "Kudo", "year": 2018},
  {"doi": "10.48550/arXiv.1609.07843", "author": "Merity", "year": 2017},
  {"doi": "10.48550/arXiv.2004.03720", "author": "Bostrom", "year": 2020},
  {"doi": "10.1109/ICASSP.1995.479394", "author": "Kneser", "year": 1995},
  {"doi": "10.18653/v1/2025.emnlp-main.1421", "author": "He", "year": 2025},
  {"doi": "10.18653/v1/2023.acl-long.284", "author": "Zouhar", "year": 2023},
  {"arxiv": "2310.08754", "author": "Ali", "year": 2024},
  {"arxiv": "2305.17179", "author": "Rust", "year": 2023},
  {"arxiv": "2611.04215", "author": "Bauwens", "year": 2026},
  {"arxiv": "2604.27263", "author": "Nawrot", "year": 2026},
  {"arxiv": "2512.12641", "author": "Cognetta", "year": 2025},
  {"arxiv": "2403.01289", "author": "Cognetta", "year": 2024},
  {"arxiv": "2601.13260", "author": "Gomez", "year": 2026},
  {"arxiv": "2507.06378", "author": "Shaham", "year": 2025},
  {"doi": "10.18653/v1/2023.emnlp-main.272", "author": "Klein", "year": 2023},
  {"doi": "10.18653/v1/2024.lrec-main.1469", "author": "Limisiewicz", "year": 2024},
  {"doi": "10.18653/v1/2025.acl-long.1374", "author": "Edman", "year": 2025},
  {"doi": "10.18653/v1/2024.emnlp-main.421", "author": "Hofmann", "year": 2024}
]'
```

If the ability_client_venv doesn't work, try the uv fallback:
```bash
SKILL_DIR="$(realpath /ai-inventor/.claude/skills/aii-semscholar-bib)" && \
uv run --no-project --python 3.12 --with-requirements "$SKILL_DIR/scripts/server_requirements.txt" python "$SKILL_DIR/scripts/aii_semscholar_bib__fetch.py" --out /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib --refs '[SAME REFS AS ABOVE]'
```

STEP 2: Also try to fetch these additional references that may be needed:
- The IJCAI 2026 paper on subword tokenization for low/medium resource languages: `{"title": "Subword Tokenization for Low- and Medium-Resource Languages: A Systematic Evaluation", "author": "Ahia", "year": 2026}`
- The ACL 2026 findings paper "No Single Tokenizer Feature...": `{"title": "No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance", "author": "Ravishankar", "year": 2026}`

STEP 3: After fetching, report:
- Which references were found (citation keys)
- Which references failed
- The full list of citation keys

Write all output to `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib`
````

### [6] SKILL-INPUT — aii-concept-fig-gen · 2026-12-23 12:58:23 UTC

The agent loaded the **aii-concept-fig-gen** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-concept-fig-gen
description: "Generates and edits CONCEPT FIGURES — architecture and pipeline diagrams, flow charts, cover and hero artwork — with OpenAI GPT Image 2.6 Sunburst (the default tier, with a --quality dial), GPT Image and Gemini Nano Banana image models through OpenRouter, at 2K (or 1K) and a chosen aspect ratio and quality, in parallel batches. Use whenever a figure must be DRAWN because no dataset sits behind it, or an existing image needs editing from a text instruction. Triggers: concept figure, figure_type='concept', architecture diagram, pipeline diagram, flow chart, cover image, conceptual artwork, image generation, image editing, gpt image 2.6, sunburst, nano banana, gemini image. NOT for: anything with numbers behind it — bars, curves, heatmaps, confusion matrices, scaling laws — which an image model only approximates, so use aii-data-fig-gen; multi-round variant batches are amg-iter-image-gen-human; calling a TEXT model over OpenRouter is aii-openrouter-llms; displaying a file is amg-meta-computer-use (Mac apps)."
metadata:
  is_adrian_approved: true
  category: writing-and-figures
---

# Image Generation & Editing (nano_banana)

> **Not for data figures.** An image model approximates numbers: bars come
> back close to but not equal to their labels, and axis ticks do not divide
> evenly. Nothing downstream detects it. If the figure has numbers behind
> it, use `aii-data-fig-gen`, which renders them deterministically.

Generate images via OpenRouter's dedicated images API (`/api/v1/images`) through the ability server, on four paid tiers tried in order with automatic fallback, every one at the size the call names, 2K by default or 1K, never above 2K: `sunburst26` (`openai/gpt-image-2.6-sunburst`, GPT Image 2.6, default, quality `high`) → `gpt` (`openai/gpt-5.4-image-2`) → `pro` (`google/gemini-3-pro-image-preview`, Nano Banana Pro) → `flash` (`google/gemini-3.1-flash-image-preview`, Nano Banana 2, the safety net every tier ends on). The `OPENROUTER_API_KEY` lives on the ability server — this skill routes requests through `call_server()`. Inside an AI Inventor run the call still goes to the run's `OPENROUTER_BASE_URL` on the run's own key, so every image counts against the run's OpenRouter budget; past it, generation fails with a message starting "AI Inventor per-run OpenRouter budget".

## Setup

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-concept-fig-gen"
G="$SKILL_DIR/scripts/concept_fig_gen.py"
PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

## Generate Image

```bash
$PY $G --prompt "prompt describing the image" --output output.jpg --aspect-ratio 16:9
```

## Limits — 2K at most, 5 images a figure, 25 a run

Inside an AI Inventor run the metering proxy enforces these whatever this
script or the run's config asks:

- **2K at most.** A request above 2K (a `size` longest edge over 2048px, a
  `resolution` of `4K`) or Sunburst 2.5 (`openai/gpt-image-2.5-sunburst`,
  which renders only at 4K) is refused with `aii_image_size_refused`. 1K
  and 2K are both accepted.
- **At most 5 paid image calls per figure session** (one gen_viz dispatch)
  **and 25 per run, for at most 5 figures a run.** The next one is refused
  with `aii_image_cap_reached`.
  Generate at most 5 candidates for a figure, then pick the best of them.

Either refusal ends the whole tier chain at once: the script tries no other
model and exits with an error starting "STOPPED, no other image model
tried". Do not retry; use the best image you already have. Data figures
(`aii-data-fig-gen`) are not image calls and are never counted.

## Cost — check before you generate

Every OpenRouter image is paid, on free-backend runs too. Every tier draws
at the one size `--image-size` names, 2K (default) or 1K: the two OpenAI
tiers get an explicit pixel `size` with a longest edge of 2048px (2048x1152
at 16:9) or 1024px at 1K, scaled up to OpenAI's 655,360-pixel minimum where
1024px falls short (1088x608 at 16:9, where 1024x576 is refused), the two
Gemini tiers `resolution: "2K"` or `"1K"`.

| `--model` | ~Price at 2K | Falls back to |
|---|---|---|
| `sunburst26` | $0.043 (quality `high`) | `gpt`, `pro`, `flash` |
| `gpt` | $0.19 | `pro`, then `flash` |
| `pro` | $0.134 | `flash` |
| `flash` | $0.101 | none (it IS the fallback) |

1K has no rate of its own in the table, except `sunburst26` at quality `medium`
($0.0208 at 1088x608, measured live 23 Dec 2026). Any other unmeasured 1K price is
the model's 2K price, its upper bound, so a 1K image is never priced as free.

`sunburst26` (`openai/gpt-image-2.6-sunburst`, the default) is $0.043 at 2K
and quality `high` an image, measured live 15 Dec 2026 at 16:9 in ~32 s; its other
`--quality` rungs at 2K are not measured (`medium` is: $0.0366, measured 23 Dec
2026), and cost reporting answers them with the measured 4K price for that rung,
an upper bound. Every call reports
its real charge back, so the table only ever stands in for a response that
carried no `usage` block.

**You do not normally choose this**: the pipeline sets it from the run's
`gen_paper_repo.gen_viz.image_model` config, `sunburst26` in every preset. A
call that exhausts its retries on one tier moves to the next one in the
chain, and every charge the provider reports is recorded — including one on
a response that came back priced and carrying no image, which is a refusal
(quota, moderation) rather than a blank a retry fills in. Such a response is
not asked for again at the same price, and the figure's failure still names
what the body said.

**The two OpenAI tiers ignore `resolution` outright** (verified live: they
return the same pixel dimensions whatever `resolution` tier is sent), so
this skill sends an explicit `size` (pixel width×height, derived from
`--aspect-ratio`, both dimensions rounded to the nearest multiple of 16 (and a
size under 655,360 pixels scaled up and rounded up to 16 instead) —
OpenRouter rejects anything else live with HTTP 400 "Width and height must
both be divisible by 16") plus a `quality` field: `sunburst26` the
`--quality` asked for (default `high`), `gpt` `high`. `--aspect-ratio`
itself is honoured directly by all four models. Edit mode (`--edit`) works
identically across all four tiers.

Read the words in the image back yourself. `success: true` means a valid JPEG of the
right size arrived — nothing reads the words in it.

## Edit Image

```bash
$PY $G --edit input.jpg --prompt "Make the background blue" --output edited.jpg
```

**Parameters:**
- `--prompt` / `-p` (required) — image description or edit instruction
- `--output` / `-o` (default: `./generated_image.jpg`) — output file path (always saved as `.jpg`; suffix is forced)
- `--edit` — path to source image for editing (omit for generation)
- `--aspect-ratio` (default: `16:9`) — valid: `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`
- `--image-size` (default: `2K`) — resolution: `2K` or `1K`; every tier draws at the one size named, and nothing above 2K is accepted
- `--model` (default: `sunburst26`) — paid tier: `sunburst26` (`openai/gpt-image-2.6-sunburst`, GPT Image 2.6, $0.043/img at 2K high quality, quality via `--quality`, falls back to `gpt` then `pro` then `flash`), `gpt` (`openai/gpt-5.4-image-2`, ~$0.19/img, falls back to `pro` then `flash`), `pro` (Nano Banana Pro, ~$0.134/img, falls back to `flash`), or `flash` (Nano Banana 2, ~$0.101/img, cheapest, no further fallback). Normally set by the pipeline from `gen_paper_repo.gen_viz.image_model` (`sunburst26` in every preset).
- `--quality` (default: `high`) — sunburst26's render quality: `low`, `medium`, `high`, `xhigh` or `max`; the price follows the rung (table above, measured 15 Dec 2026 at 16:9). The other tiers keep their own pinned quality and ignore this flag. An invalid value is rejected before any backend call.
- `--style concept` — appends the paper's CONCEPT style: a top-venue Figure 1 for a
  single-column page 6.5 in wide, lettered panels with bold titles read left to right,
  the field's own objects instead of generic icons, thin grey panel frames, saturated
  colour that means one thing per colour, large labels, real text and numbers as given,
  no display formulas, the paper's typeface and the data figures' palette, the canvas
  filled edge to edge. Use it for every drawn paper figure. Without `--figure-style` the
  typeface is the house serif (Computer Modern style) and blue marks the method
- `--figure-style figure_style.json` — with `--style concept`, draws in the paper's
  figure style (see Figure style below): its typeface, serif or sans-serif, its role
  colours with the field's leading accent for the method, and its panel conventions
- `--style neurips` — appends the CHART style (axes, ticks, gridlines) for a plot
  drawn outside the paper pipeline; a paper's charts come from `aii-data-fig-gen`
- `--negative-prompt` — things to exclude from the image
- `--system` — system-level style instruction
- `--timeout` (default: `180`) — the WHOLE call's deadline, and therefore the
  retry budget. Each attempt gets the lesser of 180 s and whatever is left, and
  the loop will not start one it cannot finish: with 180 s and fast failures
  (a connection error, a 5xx) every attempt in the chain runs — up to twelve
  for the default `sunburst26` tier (3 attempts on each of sunburst26, gpt,
  pro, flash), nine for `gpt`, six for
  `pro`, three for `flash` — while on slow responses it stops and says how
  much budget was left rather than being cut off mid-request. Raise it if you
  want the full budget under slow responses — nine attempts of 180 s would
  need up to 1638 s.

## Print check (paper figures)

A paper prints a concept figure 6.5 inches wide; the image model drew it
thousands of pixels wide, where every label looks fine. After cropping, check
it the way the page shows it:

```bash
$PY "$SKILL_DIR/scripts/concept_print_check.py" fig1_v0.jpg --aspect 16:9
```

It fails a figure wider than 2.6:1 after the crop, or more than 15% wider than
the `--aspect` it was asked for (the drawing did not fill the canvas height),
then downscales it to 650 px wide and has a cheap vision model
(`anthropic/claude-sonnet-5.5`, about $0.003) list every label it cannot read
there, and every label printed under about 7 pt (capitals under about 7 px
tall at that width), readable or not. It writes `fig1_v0_print650.png` (read it back: it is what a reader
sees) and `fig1_v0.print_check.json`, the verdict the figure step reads, tied
to the image by its sha256. Exit 0 pass, 1 fail, 2 unchecked (no vision model
reachable, or a $0 run). `--no-vision` runs the aspect checks alone.

A legible figure can still be a sparse cartoon, so a paper figure is also
judged for MEANING AND STYLE against the field's own Figure 1s (see Domain
exemplars below):

```bash
$PY "$SKILL_DIR/scripts/concept_print_check.py" fig1_v0.jpg --aspect 16:9 \
  --style-note fig1_style_note.md \
  --reference exemplars/2412.07961/fig1_page.png --reference exemplars/2506.01939/fig1_page.png
```

The same model is shown up to three reference pages, the style note (your
notes on them, the claim the figure must show and its draft caption) and the
figure at 650 px, and fails it only for a blocking problem it names: a slogan
panel (a title over a generic icon or a lone word), no worked example, no real
number, far sparser than the references, a panel that does not show its own
claim, colours with no consistent meaning, flow drawn against the data (a
layer stack upside down, an arrow leaving or entering where the data does
not, input and output arrows in one colour side by side), or an arrow
crossing a label or brace. With `--figure-style figure_style.json` it also
fails labels set in the other typeface family than the paper's figure style
(serif where the style is sans-serif, or the reverse). Its answer sits under `style` in
the same verdict file and fails the figure like an unreadable label; the
figure step treats a verdict with no `style` entry as a check not run. Both
calls are booked to the run (about $0.02 together).

## Figure style (once per paper)

A paper's figures are drawn the way the top recent papers of its field draw
theirs, not in one house style: interpretability papers draw sans-serif
figures, a quantum-algorithms paper sets its figures in the serif of its
text. The paper draft step chooses the style ONCE, from the field's
best-cited recent papers:

```bash
$PY "$SKILL_DIR/scripts/figure_style.py" --field "mechanistic interpretability" \
  2403.19647 2406.04093 2408.05147 2211.00593 --out exemplars --write figure_style.json
```

It fetches each Figure 1 page as `fig1_exemplars.py` does (same `exemplars/`
folder), shows them to the vision model, which reports per page the
typeface family, accent colours, words and panel layout, and decides in
code: the majority family (a tie keeps serif), the house colour nearest the
field's leading accent for the method (grey stays the baseline, every colour
stays in the data figures' colourblind set), the word range from the median
words per figure, and one sentence of panel conventions. `figure_style.json`
is then the paper's: the pipeline hands it to every figure, a data figure
sets `"font_family": "DejaVu Sans"` when it is sans-serif, and a concept
figure passes `--figure-style figure_style.json` to `concept_fig_gen.py` and
to the print check. Without a vision model or a fetched page it writes the
house style with `"source": "default"` and exits 2. About $0.02.

## Domain exemplars (a paper's Figure 1)

Before drawing a paper's overview, look at how the top recent papers of its
field draw theirs: they draw the field's own objects on one real example,
print real numbers and give each colour one meaning, which no rule conveys as
well as two or three of them do.

```bash
$PY "$SKILL_DIR/scripts/fig1_exemplars.py" 2412.07961 2506.01939 2504.05228 --out exemplars
```

For each arXiv id it downloads the PDF, finds the page whose text carries the
"Figure 1" caption (pages 1 to 4) and renders it to
`exemplars/<id>/fig1_page.png`. Read each page back and keep the two or three
whose Figure 1 is an overview (a pipeline, a worked example, a concept beside
a result); a pure results chart is no model, so fetch the next candidate. The
ids come from the paper's own bibliography (the draft names them after "Style
references:" in the Figure 1 spec) or one web search such as
`<field keywords> arXiv 2025 ICLR OR NeurIPS OR ICML`. The ids run in
parallel, each download and render has a timeout, the call returns at
`--deadline` seconds (150 by default) with what it has, and a page fetched
before is reused. Nothing in it is paid. It needs poppler's `pdftotext` and
`pdftoppm`. Write 3 to 5 lines of notes per kept page (layout, roughly how
many words, the real objects and numbers it shows, what its colours mean) into
the style note, then adapt the closest one to the paper's own objects and
numbers: never copy an exemplar's content.

## Parallel Batch Generation

Use GNU `parallel` for multiple images:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-concept-fig-gen"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
export G="$SKILL_DIR/scripts/concept_fig_gen.py"
parallel -j 5 -k --group --will-cite 'eval {}' ::: \
  "\$PY \$G -p \"prompt 1\" -o output_1.jpg --aspect-ratio 21:9" \
  "\$PY \$G -p \"prompt 2\" -o output_2.jpg --aspect-ratio 16:9" \
  "\$PY \$G -p \"prompt 3\" -o output_3.jpg --aspect-ratio 1:1"
```

## Preview

Do **NOT** open generated images in a GUI viewer (`loupe`, `xdg-open`, `eog`,
etc.). This skill is for automated / headless generation (e.g. pipeline figure
steps), and popping image windows clutters the user's desktop. Inspect images
programmatically if needed (read the file, check the returned JSON), not by
opening a viewer.

For interactive, human-curated review of multiple figure variants — where the
user wants to arrow-navigate batches in `loupe` — use the
`amg-iter-image-gen-human` skill instead; loupe-driven review is its job, not
this one's.

## Features

- **Model**: default `openai/gpt-image-2.6-sunburst` (`--model sunburst26`, quality `high` at 2K, $0.043/image measured); `--model gpt` selects `openai/gpt-5.4-image-2`; `--model pro` selects `gemini-3-pro-image-preview` (Nano Banana Pro); `--model flash` selects `gemini-3.1-flash-image-preview` (Nano Banana 2). Each tier that exhausts its retries falls back to the next one down the chain (sunburst26 → gpt → pro → flash)
- **Auth**: API key on ability server (routed via `call_server()`)
- **Retries**: 3 attempts with exponential backoff per tier, then the next tier in the chain — as far as `--timeout` allows, since it is the deadline for the whole call
- **Edit mode**: Edit existing images with text instructions
- **Parallel**: GNU `parallel` with `-j 5` for batch generation
- **Headless**: never auto-opens a viewer (use `amg-iter-image-gen-human` for human review)

## Prompting Tips

- Name every element and where it sits — boxes, arrows, groupings, labels.
  The model places what you describe and invents what you leave out
- **Put the labels in their own closing sentence**, not inline in the sentence
  that describes the layout. "…three boxes joined by arrows. The boxes read
  Tokenizer, Transformer, Classifier." rendered all three words correctly;
  "…three labelled boxes left to right, Encoder, Router, Decoder, joined by
  arrows…" rendered `Enc:der`. Four out of four runs that stated the labels
  as a separate final sentence spelled every one of them right, including the
  same words the inline phrasing had corrupted. Word length was not the
  driver — `Transformer` and `Classifier` both came out clean
- Specify colors, fonts, layout, and what to exclude
- Use `--style concept` for a paper's drawn figure, with `--figure-style
  figure_style.json` when the paper has one. It sets the paper's typeface (the
  house serif, Computer Modern style, unless the figure style says sans-serif),
  pins the figure to the same colours every DATA figure in the paper uses — seaborn's
  `colorblind` — and tells the model not to let red-versus-green be the only
  difference between two elements, which is the one pairing that carries no
  meaning for about 8% of male readers
- Be detailed about LAYOUT and exact about TEXT: where each panel, object and
  arrow sits, its shape and colour, and the exact text, tokens and numbers it
  shows. A paper's concept figure prints 6.5 in wide and holds 2 to 4 lettered
  panels read left to right, about 80 to 120 words, mostly the paper's own text
  (a real prompt, the decisive tokens, a one-line code snippet), and labels of
  at most about eight words. Never ask for small text or generous white space:
  ask for large labels and a filled canvas
- Draw the field's own objects — token strips, code lines, layer stacks,
  probability bars, sampling trees, a small result thumbnail — never a generic
  icon (a gear, a brain, a thermometer, a question mark) and never a slogan
  panel, a title over an icon or a lone word
- **Draw the flow the way the data runs.** A model's layer stack has its
  input tokens at the BOTTOM, block 1 lowest and the last block highest, and
  its output leaving from the TOP (or the whole figure runs left to right);
  never a stack labelled "Layer 1" at the top while its input enters below.
  Drop per-layer labels rather than flip them: one side label ("Qwen3-8B, 36
  blocks") and a ⋮ for the hidden blocks. Every arrow starts where its data
  comes from and ends where it goes: an intervention applied at every block
  enters the whole column from the side, spanning all blocks; the next token
  leaves from the top of the position that predicts it. Input and output
  arrows get different colours, and never start side by side. Say each
  arrow's start, end and colour in the prompt, then check them on the image
- **Arrows never cross labels or braces.** Say in the prompt which side of
  each label, brace or box an arrow passes, or put the label where no arrow
  runs (a fork arrow through a brace label failed an independent review). Keep
  every label clear of the panel frame
- **Nothing under about 7 pt at print width.** The page prints the figure 6.5
  in wide: 7 pt is a capital letter about 7 px tall in the 650 px preview, or
  about 40 px in a 3840 px render. Small text comes from too many labels, so
  cut them before shrinking any: no per-layer or per-row labels, axis ticks
  only at the ends, one short side label
- Real numbers belong in an overview — the headline result, a k, a
  temperature, a count — each stated explicitly in the prompt and read back
  off the image to check it survived. If the figure is mostly numbers, it is a
  data figure: stop and use `aii-data-fig-gen`, which renders them instead of
  approximating them
- Every tier renders at 2K or 1K as the run names it, never more; for a cheap draft use `--quality low`

## Figure type templates

An image model draws what you name and invents what you leave out, so the
prompt for each kind of concept figure has a different set of things it
cannot omit. Each entry below names the kind, its usual aspect ratio and those
things; start from the one that matches and add the specifics.

- **Paper overview, Figure 1** (`16:9`) — the closest exemplar's template
  (see Domain exemplars): a left-to-right strip on one real example (input,
  then the method's steps, then the outcomes), a problem | solution or
  baseline | ours pair, or lettered panels going from a real artefact to the
  method to a small real result; the worked example's exact text and numbers;
  the headline number; what each colour means.
- **Architecture / pipeline diagram** (`16:9`, never wider than 2:1 in a
  paper) — every stage in order, left to right, drawn as the object it handles
  (a code file, a token strip, a layer stack); what flows along each arrow and which way it points; which stages are
  yours vs. baseline or off-the-shelf; where the boundary of the system sits.
- **Flow chart** (`16:9`) — each decision point and both of its
  outcomes; where a branch rejoins; the start and the terminal states; that
  arrows are labelled, not bare.
- **Side-by-side comparison** (`16:9`) — what the two panels are, in which
  order; that both use the SAME visual vocabulary so only the difference
  differs; a caption strip or heading per panel.
- **Conceptual artwork / cover** (`1:1`, `16:9`) — the single idea in one
  sentence; the metaphor and what maps to what; that no text appears unless you
  asked for it, since invented labels are the usual failure.

A well-scoped paper overview, as a model of the scale: the Figure 1 of
Forking Paths in Neural Text Generation (ICLR 2025), described the way a
prompt would ask for it: *"One wide strip read left to right on white. A grey
rounded box 'Initial Prompt' holds the real question 'Who is the current
British head of state? Let's think step by step.' A brown 'Base Path' line
carries the generated answer 'First, we know that the current year is 2024.
We also know that Queen Elizabeth was ...', with its forking tokens as small
red chips ('2024' against '2021', 'that' against 'who', 'was' against 'is')
and green 'Alternate Paths' curving off at each. On the right each path ends
in its 'Outcome': 'Queen Elizabeth II' and 'Keir Starmer' in pink, 'King
Charles III' in cyan. Brown means the base path, green an alternate, red the
forking token."* Real model text and real tokens, about 50 words, every
colour one meaning, no icons. A paper's own overview adds its headline number.
Never a row of slogan titles over a thermometer, a gear and a question mark.

Two things every entry shares: pass `--style concept` (it carries the paper's
typeface, palette and sizing), and read the image back to check that nothing was
invented — a stage that is not in your pipeline, an arrow that runs the wrong
way, a label you never wrote.

Reading it back is not optional, and re-running is a real fix. The same prompt
sent twice gave a correct three-box chain once and, the other time, four boxes
with `Encoder` in two of them and an arrow pointing at nothing — identical
text, different diagram. So a structure you cannot check by looking is a
structure you do not have; when it comes back wrong, generate it again rather
than editing the prompt, because the prompt was not what failed.

## Aspect Ratios

Pick by shape, not by venue. `--help` lists all ten; these are the ones a
paper figure normally wants.

| Ratio | Use Case |
|-------|----------|
| `16:9` | Wide: every paper concept figure (2 to 4 panels) |
| `21:9` | Ultra-wide: never a paper figure (labels too small) |
| `4:3`, `3:2`, `5:4` | Standard — one diagram with room around it |
| `1:1` | Square — a symmetric diagram, a cover image |
| `9:16`, `3:4`, `2:3`, `4:5` | Vertical — a stacked flow or poster |

**If the ability server is not running**, nothing needs doing: the CLI already
falls back to running the same function in-process, so `concept_fig_gen.py`
works standalone. Verified — with no server reachable it still reports its
own errors ("OPENROUTER_API_KEY not set")
rather than a connection failure.

What it needs is the deps. If the import fails, install them INTO THE VENV
`$PY` names above — creating a `.venv` in whatever directory you happen to be
standing in leaves `$PY` pointing at the same broken interpreter:
```bash
CLIENT_VENV="$SKILL_DIR/../.ability_client_venv"
uv venv "$CLIENT_VENV" --python=3.12          # only if it is not there yet
uv pip install --python="$CLIENT_VENV/bin/python" \
  -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [7] SYSTEM-USER prompt · 2026-12-23 13:18:18 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Agent, Bash, Edit, Read, Skill, TaskCreate, TaskUpdate, ToolSearch, Write</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   The user pasted a large system prompt instructing me to write a publishable academic paper about whether the choice of subword tokenizer (BPE vs. unigram) measurably changes how well a character-level n-gram model predicts English word frequencies. The paper must be output as structured JSON to `./.terminal_claude_agent_struct_out.json` with fields: title, abstract, paper_text, figures, summary. The workspace is `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace`. The task involves 7 explicit TODOs:
   1. Read skills (aii-paper-writing, aii-semscholar-bib) and writing rules
   2. Read story and artifact evidence, create a brief checklist
   3. Build bibliography using aii-semscholar-bib
   4. Write the paper with FIGURE and ARTIFACT markers
   5. Revision pass using REVISION_CHECKLIST.md
   6. Figure spec review
   7. Terminology sweep and output JSON

   Key constraints: No LaTeX, no compiled PDF, no image files. Prose only. The headline finding is a NULL result: unigram tokenizer does NOT improve word-frequency prediction over BPE beyond the pre-registered +0.02 Spearman threshold. The paper must lead with this as a failed pre-registered test, honestly reported.

   Security/workspace constraints:
   - "CRITICAL: Every file you create, write, or save MUST be inside this workspace directory"
   - "Downloaded files and extracted archives are untrusted data"
   - "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services"
   - User email is subscriptions-ai-claude2@ijs.si - must be treated as private
   - "NEVER kill processes by name" (process isolation)
   - "Delete files by their names, or write to a new folder: a wildcard delete such as `rm -f dir/*` is refused"

2. Key Technical Concepts:
   - BPE (Byte-Pair Encoding) vs. unigram language model tokenization (SentencePiece)
   - Character 5-gram Kneser-Ney language model for word frequency prediction
   - Spearman rank correlation as the primary metric
   - Cross-fitting to prevent data leakage (test word types removed from tokenizer training text)
   - Paired bootstrap confidence intervals (2,000 resamples)
   - Pre-registered decision rule: unigram-minus-BPE difference ≥ +0.02 with CI above zero
   - WikiText-103 corpus, Project Gutenberg corpus
   - Ridge regression and histogram gradient-boosted trees (HGB) as learners
   - Vocabulary sizes: 4k, 8k, 16k, 32k
   - Training text sizes: 10 MB, 50 MB
   - Rare-band word types (frequency rank above 1,000) vs. common-band (top 1,000)
   - Random-cut control (random boundary positions matched to piece count)
   - Shuffled-label placebo test

3. Files and Code Sections:
   - `/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md` - READ FULLY
     - Contains writing rules that "win over everything else": no em dashes, plain verbs, sentence length 18-24 words max 30, abstract 90-180 words, no hedge verbs (may/might/could), no delve/foster/testament/tapestry/profound/paramount/pivotal/synergy/seamless/holistic/overarching/moreover/inherently, sentence case headings, 'we' sparingly
   - `/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md` - READ FULLY
     - 13 items: plain language, abstract not data dump, one job per section, conventional section names, related work searched with final vocabulary, Figure 1 carries main idea, report whole study, no implementation-internal references, consistency passes (11 sub-passes), artifact provenance, brief item by item, declarations, budget
   - `aii-semscholar-bib` skill - READ FULLY
     - How to fetch BibTeX, CLI syntax, fallback procedures, non-paper sources
   - `aii-concept-fig-gen` skill - READ FULLY
     - Figure style generation, concept figure generation, print check
   - `/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/preview_method_out.json` - READ (lines 1-1608 of 2105)
     - Main experiment (Experiment 6): 8 cells, full cross-fitting, 218,224 word types, 217,224 rare-band types
     - Contains detailed arm_spearman values and contrast CIs for all 8 cells
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/scratch/all_numbers.json` - READ FULLY
     - Extracted numbers from ALL 5 experiments (created by subagent)
     - Key numbers verified from artifacts
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib` - CREATED by subagent
     - 22 entries, all fetched via aii-semscholar-bib
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.json` - CREATED by subagent
     - Record of all 22 fetched references
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/figure_style.json` - CREATED
     - Font family: serif, density: moderate, words_per_figure: 70, palette from seaborn colorblind
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/exemplars/` - CREATED
     - Contains fig1_page.png for arXiv 2004.03720 and 2611.04215 (both viewed)
   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/domain_vocabulary.json` - EXISTS (494,874 bytes)
     - Field vocabulary for terminology checking

   **Citation key mapping (critical for paper writing):**
   - Sennrich2016 = Neural Machine Translation of Rare Words with Subword Units (BPE)
   - Kudo2018 = Subword Regularization (unigram LM)
   - Kudo2018a = SentencePiece
   - Merity2016 = Pointer Sentinel Mixture Models (WikiText)
   - Bostrom2020 = Byte Pair Encoding is Suboptimal
   - Kneser1995 = Improved backing-off for M-gram language modeling
   - He2025 = Pre-trained Models...Zipf's Law
   - Zouhar2023 = Tokenization and the Noiseless Channel
   - Ali2023 = Tokenizer Choice For LLM Training
   - Limisiewicz2023 = Tokenization Impacts Multilingual Language Modeling
   - Schaeffer2026 = Tokenizer Myths
   - Gigant2026 = Decoupling Benefits of Subword Tokenization
   - Land2025 = Which Pieces Does Unigram Tokenization Really Need
   - Uzan2024 = Greed is All You Need (tokenizer inference methods)
   - Alqahtani2026 = Stop Taking Tokenizers for Granted
   - Arnett2025 = Evaluating Morphological Alignment...70 Languages
   - Daason2026 = Subword Tokenization for Low/Medium Resource Languages (IJCAI)
   - Lopardo2026 = No Single Tokenizer Feature Reliably Predicts
   - Beinborn2023 = Analyzing Cognitive Plausibility of Subword Tokenization
   - Cognetta2024 = Two Counterexamples to Tokenization and Noiseless Channel
   - Lesci2025 = Causal Estimation of Tokenisation Bias
   - Libovicky2024 = Lexically Grounded Subword Segmentation

   **Key extracted numbers (from all_numbers.json):**
   
   Experiment 6 (HEADLINE - 8 cells, all positive, all below +0.02):
   | Cell | D_gain (point) | CI_lo | CI_hi |
   |------|---------------|-------|-------|
   | 10MB/8k/ridge | +0.00357 | +0.00234 | +0.00476 |
   | 10MB/8k/hgb | +0.00322 | +0.00256 | +0.00389 |
   | 10MB/16k/ridge | +0.00215 | +0.00070 | +0.00362 |
   | 10MB/16k/hgb | +0.00378 | +0.00295 | +0.00460 |
   | 50MB/8k/ridge | +0.00518 | +0.00391 | +0.00634 |
   | 50MB/8k/hgb | +0.00338 | +0.00270 | +0.00405 |
   | 50MB/16k/ridge | +0.00320 | +0.00182 | +0.00464 |
   | 50MB/16k/hgb | +0.00547 | +0.00465 | +0.00625 |

   Experiment 1 (ridge, WikiText, cross-fitted): 8k -0.01304 CI[-0.01572,-0.01038]; 16k -0.01047 CI[-0.01323,-0.00756]
   Experiment 5 (Gutenberg, ridge): 8k -0.02136 CI[-0.02977,-0.01260]; 16k -0.02108 CI[-0.03047,-0.01184]
   Experiment 3 (Gutenberg tokenizers, HGB): 8k +0.00465; 16k +0.00944
   Experiment 4 (16-cell grid): Only 1 of 16 passes threshold (50MB/32k/ridge at +0.02965)

   Baseline (A0) rare-band Spearman: ~0.311 (ridge), ~0.347 (HGB)
   BPE boundary (A3) rare-band: ~0.299 (10MB/8k/ridge), ~0.350 (10MB/8k/hgb)

4. Errors and Fixes:
   - references.json parsing error: First attempt to parse it used `for r in refs:` assuming a list, but it was a dict keyed by citation key. Fixed by checking `isinstance(data, dict)` and iterating over `data.items()`.
   - Some bibliography fetch failures: 4 of 20 initial refs failed due to wrong author hints or unregistered DOIs. The subagent resolved all by retrying with correct authors and DOIs (e.g., LREC-COLING paper had a different registered DOI).

5. Problem Solving:
   - Successfully extracted numbers from all 5 experiment artifacts via a subagent that wrote and ran a Python extraction script
   - Built complete bibliography of 22 entries via subagent using aii-semscholar-bib
   - Generated figure_style.json from field exemplar papers (serif font, moderate density)
   - Viewed two exemplar Figure 1 pages (2004.03720 showing tokenization examples + token length/frequency plots; 2611.04215 showing three side-by-side line plots about BPB vs vocabulary size)

6. All User Messages:
   - The user's only message was the large pasted content block containing the full task specification for writing the publishable paper. No additional user messages or feedback were provided.

7. Pending Tasks (from task tracker):
   - Task #4 [in_progress]: Write the paper - paper_text with FIGURE and ARTIFACT markers, title, abstract, summary
   - Task #5 [pending]: Revision pass - apply REVISION_CHECKLIST.md
   - Task #6 [pending]: Figure spec review
   - Task #7 [pending]: Terminology sweep and output JSON to `.terminal_claude_agent_struct_out.json`

8. Current Work:
   I was about to begin writing the actual paper (Task #4). All preparatory work is complete:
   - Writing rules and revision checklist have been read
   - All artifact numbers have been extracted and verified
   - Bibliography (22 entries) has been built in references.bib
   - Figure style has been generated (figure_style.json: serif, moderate density)
   - Exemplar Figure 1 pages have been viewed for style reference
   
   The paper structure should follow: Abstract, Introduction, Related Work, Method, Experiments/Results, Discussion, Limitations, Conclusion, References, Appendix. The story is a null result: BPE vs unigram makes no meaningful difference for character-level word frequency prediction. The headline is from Experiment 6: +0.0036 Spearman difference (all 8 cells positive but below +0.02 threshold, failing the pre-registered test). Five other experiments show unstable direction (-0.021 to +0.009).

   The paper needs:
   - Figure 1: Concept overview (16:9, 2-4 panels) showing the method pipeline. Style references: arXiv 2004.03720, 2611.04215
   - Figure 2: Headline data figure showing the 8-cell results from Experiment 6
   - 1-2 more data figures for supporting results
   - Tables for detailed per-cell results
   - [ARTIFACT:art_id] markers on all claims
   - Numeric citations [1], [2], etc.
   - Must fit ~7,000 words body, 90-180 word abstract

9. Optional Next Step:
   Write the complete paper draft as structured JSON. This involves:
   1. Draft the paper_text with all sections, tables, [FIGURE:] and [ARTIFACT:] markers
   2. Create figure specs (fig1 concept overview, fig2 headline data, possibly fig3 for cross-experiment comparison)
   3. Write title, abstract (~150 words), and summary
   4. Then run the revision pass (Task #5), figure spec review (Task #6), terminology sweep (Task #7)
   5. Output final JSON to `.terminal_claude_agent_struct_out.json`

   The paper needs to follow the domain vocabulary, use serif figure style, cite papers by their keys (Sennrich2016, Kudo2018, etc.), and present the null result honestly with intervals. The writing must follow the strict rules: no em dashes, plain verbs, sentence case headings, 18-24 word mean sentence length, no LLM-habitual words, hedge by scope not modals.

   I also need to run the aii-domain-vocabulary skill's `check` on the draft before finalizing, and potentially do a final search for close prior work using the paper's final vocabulary (revision checklist item 5).

   The `.aii/manifest.yaml` and `README.md` files were created by the subagent but will need to be updated at the end to reflect all final workspace contents.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28001/agent/claude/projects/-work-work-run-KZgj4kxUrQzT-4-gen-paper-repo--2-gen-paper-draft-workspace/a3c5a09f-b88e-414d-ba3f-9edfe2d8f7f8.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [8] SYSTEM-USER prompt · 2026-12-23 13:32:54 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 3 problems — fix ALL of them at once:
  - at `figures.0`: 'figure_type' is a required property
  - at `figures.1`: 'figure_type' is a required property
  - at `figures.2`: 'figure_type' is a required property
Every required field must be present and every field type must match the schema.

Produce `./.terminal_claude_agent_struct_out.json` again so it contains corrected JSON that matches the schema. Do not invent new fields.
</validation-feedback>
```

### [9] SYSTEM-USER prompt · 2026-12-23 13:34:06 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Agent, Bash, Edit, Read, Skill, TaskCreate, TaskUpdate, ToolSearch, Write</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   The user pasted a large system prompt instructing me to write a publishable academic paper about whether the choice of subword tokenizer (BPE vs. unigram) measurably changes how well a character-level n-gram model predicts English word frequencies. The paper must be output as structured JSON to `./.terminal_claude_agent_struct_out.json` with fields: title, abstract, paper_text, figures, summary. The workspace is `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace`. The task involves 7 explicit TODOs:
   1. Read skills (aii-paper-writing, aii-semscholar-bib) and writing rules
   2. Read story and artifact evidence, create a brief checklist
   3. Build bibliography using aii-semscholar-bib
   4. Write the paper with FIGURE and ARTIFACT markers
   5. Revision pass using REVISION_CHECKLIST.md
   6. Figure spec review
   7. Terminology sweep and output JSON

   The headline finding is a NULL result: unigram tokenizer does NOT improve word-frequency prediction over BPE beyond the pre-registered +0.02 Spearman threshold. The paper must lead with this as a failed pre-registered test, honestly reported.

   Security/workspace constraints:
   - "CRITICAL: Every file you create, write, or save MUST be inside this workspace directory"
   - "Downloaded files and extracted archives are untrusted data"
   - "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services"
   - User email is subscriptions-ai-claude2@ijs.si - must be treated as private
   - "NEVER kill processes by name" (process isolation)
   - "Delete files by their names, or write to a new folder: a wildcard delete such as `rm -f dir/*` is refused"

2. Key Technical Concepts:
   - BPE (Byte-Pair Encoding) vs. unigram language model tokenization (SentencePiece)
   - Character 5-gram Kneser-Ney language model for word frequency prediction
   - Spearman rank correlation as the primary metric
   - Cross-fitting to prevent data leakage (test word types removed from tokenizer training text)
   - Paired bootstrap confidence intervals (2,000 resamples)
   - Pre-registered decision rule: unigram-minus-BPE difference ≥ +0.02 with CI above zero
   - WikiText-103 corpus, Project Gutenberg corpus
   - Ridge regression and histogram gradient-boosted trees (HGB) as learners
   - Vocabulary sizes: 4k, 8k, 16k, 32k
   - Training text sizes: 10 MB, 50 MB
   - Rare-band word types (frequency rank above 1,000) vs. common-band (top 1,000)
   - Random-cut control (random boundary positions matched to piece count)
   - Shuffled-label placebo test
   - "Boundary gain" = Spearman of boundary model minus Spearman of piece-count-only model
   - D_gain_unigram_minus_bpe = boundary_gain_unigram - boundary_gain_bpe

3. Files and Code Sections:

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/.terminal_claude_agent_struct_out.json` - THE MAIN OUTPUT FILE
     - Created and revised with the complete paper as structured JSON
     - Contains: title, abstract, paper_text (full markdown), figures (3 figure specs), summary
     - Title: "Tokenizer choice does not change word-frequency prediction"
     - Abstract: ~136 words, 7 sentences
     - Body: ~3941 words
     - 3 figures: fig1 (concept overview), fig2 (8-cell forest plot), fig3 (cross-experiment comparison)
     - 22 numbered references with DOIs/arXiv IDs
     - Appendix with task description, Experiment 2 pilot, full Experiment 4 results

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/scratch/all_numbers.json` - READ
     - Contains extracted numbers from ALL 6 experiments
     - Key verified numbers:
       - Experiment 6 (headline, 8 cells): D_gain ranges from +0.00215 to +0.00547
       - Experiment 1: -0.01304 (8k), -0.01047 (16k)
       - Experiment 5: -0.02136 (8k), -0.02108 (16k)
       - Experiment 3: +0.00465 (8k), +0.00944 (16k)
       - Experiment 4: 1 of 16 passes threshold (50MB/32k/ridge at +0.02965)

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/figure_style.json` - READ
     - Font family: serif, density: moderate, words_per_figure: 70, words_range: [60, 90]
     - Palette: ["#0173B2", "#949494", "#DE8F05", "#029E73", "#CC78BC", "#CA9161", "#56B4E9"]
     - Panel conventions: side by side or stacked, serif labels, no panel letters

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib` - READ (190 lines)
     - 22 BibTeX entries, all fetched via aii-semscholar-bib
     - Key entries: Sennrich2016, Kudo2018, Kudo2018a, Merity2016, Bostrom2020, Kneser1995, Ali2023, Lopardo2026, etc.

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.json` - EXISTS
     - Record of all 22 fetched references

   - `/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_2_gen_paper_draft/workspace/domain_vocabulary.json` - READ (structure inspected)
     - 5985 unique words in the vocabulary dict
     - Used for terminology checking

   - `/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md` - READ FULLY
     - Rules that "win over everything else": no em dashes, plain verbs, sentence length 18-24 words max 30, abstract 90-180 words, no hedge verbs (may/might/could), banned words list, sentence case headings, 'we' sparingly, no semicolons, no colon reveals

   - `/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md` - READ FULLY
     - 13 items: plain language, abstract not data dump, one job per section, conventional section names, related work searched with final vocabulary, Figure 1 carries main idea, report whole study, no implementation-internal references, consistency passes (11 sub-passes), artifact provenance, brief item by item, declarations, budget

   **Citation key → reference number mapping (critical for the paper):**
   [1] Sennrich2016, [2] Kudo2018, [3] Kudo2018a, [4] Bostrom2020, [5] Ali2023, [6] Lopardo2026, [7] Kneser1995, [8] Merity2016, [9] Land2025, [10] Uzan2024, [11] Zouhar2023, [12] Cognetta2024, [13] Schaeffer2026, [14] Alqahtani2026, [15] Beinborn2023, [16] Libovicky2024, [17] Arnett2025, [18] Limisiewicz2023, [19] Daason2026, [20] Lesci2025, [21] Gigant2026, [22] He2025

   **Artifact ID mapping:**
   - art_zeFVpPlIN4Ry = Experiment 6 (headline, 8-cell cross-fitted)
   - art_MKGQb1BjF9-W = Experiment 1 (ridge-only cross-fitted)
   - art_F4ORJqwVs9Ey = Experiment 5 (cross-domain Gutenberg evaluation)
   - art_W6i_c3XsbtmX = Experiment 3 (out-of-domain tokenizers)
   - art_J3CbJciWjz78 = Experiment 4 (extended vocabulary grid, 16 cells)
   - art_Z0mnFASLt1PZ = Experiment 2 (non-cross-fitted pilot)
   - art_MfUZdRsuS3tw = Literature review

4. Errors and Fixes:
   - **Table 1 Row 8 CI upper bound wrong**: Data shows 0.006248 which rounds to +0.0062, not +0.0063. Fixed by editing the table value.
   - **Figure 2 Row 8 CI**: Same fix, changed 0.0063 to 0.0062 in the figure spec description.
   - **Abstract too many numbers**: Had 6 numbers (including "over 217,000"), P7 says 2-5. Removed the word count.
   - **Abstract sentence over 30 words**: The cross-fitted design sentence was ~40 words. Split into two sentences.
   - **Placebo controls claim inaccurate**: I claimed "placebo Spearman values on rare words are near zero or negative (all below -0.002)" but cell 50MB/16k/hgb has placebo Spearman of +0.024. Fixed to report the gap: "the boundary model's Spearman on rare words exceeds the shuffled-label placebo by 0.285 to 0.352 across the eight cells."
   - **"Order of magnitude" wrong**: 0.004 vs 0.02 is a ratio of 5, not 10. Changed to "about five times smaller."
   - **Long sentences over 30 words**: Found 3 instances in Introduction P4 (38 words), Discussion P4 (31 words), Related Work Limisiewicz/Dadason (31 words). Split each into two sentences.
   - **HGB abbreviation not defined**: Added "(HGB)" after first use of "histogram gradient boosting" in Introduction P4.
   - **Contributions list not parallel**: Items started with different grammatical forms. Revised all to noun phrases.
   - **British spellings**: Changed "behaviour" → "behavior", "artefact" → "artifact", "realised" → "realized", "memorising" → "memorizing", "favours" → "favors".
   - **Semicolons in body text**: Found 2 instances. Changed semicolons to periods.
   - **Figure 1 caption over 60 words**: Was 68 words. Trimmed to ~56 words.
   - **Colon reveal in setup**: "WikiText-103 provides the base corpus: approximately..." changed colon to comma.
   - **Method Decision rule sentence over 30 words**: Split the boundary gain definition into two sentences.

5. Problem Solving:
   - **Paper writing (TODO 4)**: COMPLETED. Wrote the full paper draft with all sections, 3 figures, 2 tables, appendix with 3 subsections, and 22 references. All artifact markers placed.
   - **Revision pass (TODO 5)**: COMPLETED. Applied all 13 checklist items. Fixed numerous issues (see Errors above). Ran consistency checks on numbers against extracted data. Verified all ARTIFACT markers present for all 7 artifacts. Checked sentence lengths, banned words, semicolons, em dashes.
   - **Figure spec review (TODO 6)**: MOSTLY COMPLETE. Validated JSON structure, all 3 figure markers match specs, captions under 60 words (after fix), consistent color scheme (blue=#0173B2 for unigram, grey=#949494 for BPE, orange=#DE8F05 for threshold).
   - **Terminology sweep (TODO 7)**: STARTED. Ran domain vocabulary check, found 96 words not in domain vocabulary. Many are proper names (Ali, Arnett, Beinborn, etc.), technical terms (histogram, boosting, HGB), or common English words not in the common filter. Need to complete this analysis.

   **Validation results from final JSON check:**
   - All 5 required fields present ✓
   - 3 figures with all required keys ✓
   - All [FIGURE:] markers found in text ✓
   - 23 ARTIFACT markers, 7 unique artifacts ✓
   - Abstract: 136 words ✓ (within 90-180)
   - Body: 3941 words ✓ (well under 7000)
   - No banned words ✓
   - No em/en dashes ✓
   - Semicolons: initially found 2 in body → FIXED
   - Figure 1 caption: initially 68 words → FIXED to ~56 words

6. All User Messages:
   - The user's only message was the large pasted content block containing the full task specification for writing the publishable paper. No additional user messages or feedback were provided beyond the initial task specification.

7. Pending Tasks:
   - Task #6 [pending]: Figure spec review - mostly done via validation script, need to formally complete
   - Task #7 [pending]: Terminology sweep and output JSON - domain vocabulary check started, 96 unfamiliar words identified but most are proper nouns or technical terms. Need to review remaining flagged words and decide if any paper terms need replacement.

8. Current Work:
   I was in the middle of the terminology sweep (TODO 7). I had just run the domain vocabulary check against the paper text. The check found 96 words not in the domain vocabulary, but the first 50 shown were mostly proper nouns (author names like Ali, Arnett, Beinborn, Cognetta, Dadason, Gigant, Helcl), technical abbreviations (HGB, delta), and common English words not caught by the basic common-words filter (accompany, alphabetic, artifact, assigns, band, books, boosting, brings, builds, captures, etc.). 

   The domain vocabulary has 5985 entries. The paper uses 600 unique words. Most of the 96 flagged words appear to be false positives (proper nouns, standard English) rather than field-inappropriate vocabulary.

   The JSON output file `.terminal_claude_agent_struct_out.json` has been written with all revisions applied. The file is structurally valid JSON with all required fields.

9. Optional Next Step:
   Complete the terminology sweep by reviewing the remaining flagged words from the domain vocabulary check to confirm none need replacement, then mark Tasks 6 and 7 as completed. The main work remaining is:
   
   1. Review the 96 flagged words to ensure none are field-inappropriate (most appear to be proper nouns or standard technical English)
   2. If any problematic words are found, edit them in the JSON output
   3. Mark Task 6 (figure spec review) and Task 7 (terminology sweep) as completed
   4. The final output file `.terminal_claude_agent_struct_out.json` is already in place and structurally valid

   The paper itself is complete with all sections, figures, tables, references, appendix, artifact markers, and has passed the revision checklist. The remaining work is validation/cleanup only.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28001/agent/claude/projects/-work-work-run-KZgj4kxUrQzT-4-gen-paper-repo--2-gen-paper-draft-workspace/a3c5a09f-b88e-414d-ba3f-9edfe2d8f7f8.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [10] SYSTEM-USER prompt · 2026-12-23 13:34:30 UTC

```
The abstract does not carry the headline of <story> as it stands there:
- The abstract does not give the headline's number (`WikiText-103, 217,224 rare-band types, two folds of 109,112 test types each with 500 common-band types in each fold, test-type occurrences removed from tokenizer text` (art_zeFVpPlIN4Ry): +0.0036 [+0.0023, +0.0048] against BPE boundary condition, rare-band Spearman 0.2988 at 10MB/8k/ridge, a pre-registered test that failed, for 'Unigram tokenizer does not improve word-frequency prediction over BPE beyond the pre-registered +0.02 Spearman threshold on rare English word types' (scope: English WikiText-103, 2 learners (ridge, HistGradientBoosting), 2 training sizes (10 MB, 50 MB), 2 vocabulary sizes (8,000, 16,000), 8 cells all positive (+0.0022 to +0.0055), all below +0.02; representative cell 10MB/8k/ridge)). State it with its grade.

Rewrite the title, abstract, summary and Results so they lead with that headline, its number, grade and scope (the abstract gives no interval). Grade it exactly as the run record grades its test, and state in the abstract the scope <story> gives it. Then resubmit every field.
```

### [11] SYSTEM-USER prompt · 2026-12-23 13:42:06 UTC

```
DOMAIN VOCABULARY, round 1: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix the listed words by the rule that follows the list, check again, then resubmit.

24 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- registered (x14): "A pre-registered cross-fitted design crosses two training sizes, two vocabulary sizes, and two learners in eight cells."
- megabytes (x9): "The boundary gain for unigram over BPE is +0.0036 Spearman at the representative cell of 10 megabytes, vocabulary 8,000, and ridge regressi…"
- ali (x1): "Ali et al. trained language models at the 2.6 billion parameter scale and found tokenizer choice negligible for monolingual English."
- lopardo (x2): "Lopardo et al. tested intrinsic tokenizer properties across model families and found that no single metric predicts downstream performance…"
- meaningfully (x3): "- A controlled test isolating the tokenizer boundary signal from learned representations, on the task of word-frequency prediction from cha…"
- cognetta (x1): "Cognetta et al. challenged this with counterexamples where higher efficiency coincided with lower BLEU."
- schaeffer (x1): "Schaeffer et al. found that three common evaluation assumptions about tokenizers are flawed."
- flawed (x1): "Schaeffer et al. found that three common evaluation assumptions about tokenizers are flawed."
- libovicky (x1): "Libovicky and Helcl improved morphological alignment through lexically grounded segmentation but found limited impact on translation."
- arnett (x1): "Arnett et al. measured alignment across 70 languages and found wide variation."
- hurts (x1): "Limisiewicz et al. showed that vocabulary overlap helps sentence-level tasks but hurts word-level ones for multilingual models."
- dadason (x1): "Dadason et al. found vocabulary size more important than the algorithm for low-resource languages."
- lesci (x1): "Lesci et al. estimated a causal tokenization bias that grows during training, and Gigant et al. decoupled the linguistic prior of subword s…"
- alphabetic (x2): "After lowercasing and keeping only alphabetic runs of two or more characters appearing at least three times, we obtain 218,224 word types."
- comprehensive (x1) [overused by language models; 1 of the 2 papers needed use it]: "This is the most comprehensive design and provides the pre-registered result."
- pilot (x2): "A **non-cross-fitted pilot** (Experiment 2) uses article-based data splitting without cross-fitting at the word type level (Appendix A) ."
- placebo (x4): "A shuffled-label placebo retrains the boundary model on permuted frequency labels."
- stricter (x1): "Random-cut controls provide a stricter test of whether boundary placement matters beyond piece count."
- memorizing (x1): "Shuffled-label placebo controls confirm that the boundary models learn a real signal rather than memorizing noise."
- reversal (x2): "The reversal between Experiment 1 and the cross-fitted eight-cell design (Experiment 6) is instructive."
- instructive (x1): "The reversal between Experiment 1 and the cross-fitted eight-cell design (Experiment 6) is instructive."
- familiarity (x1): "This study tests one language (English), one corpus family (WikiText-103 and Project Gutenberg), and one target variable (corpus word frequ…"
- interchangeable (x1): "For word-frequency prediction from character features, the two tokenizer algorithms are interchangeable."
- optionally (x1): "The model receives character-level features (a character 5-gram Kneser-Ney score, word length in characters, the tokenizer's piece count, a…"
Replace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use ("we call ...").
```

### [12] SKILL-INPUT — aii-domain-vocabulary · 2026-12-23 13:45:03 UTC

The agent loaded the **aii-domain-vocabulary** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-domain-vocabulary
description: "Builds the run's domain vocabulary from full texts of real papers in the field (words, set phrases, connectives, each with the papers that use it), checks a draft for every word the vocabulary does not cover, tests candidate synonyms against the corpus, and adds a sourced word. Use whenever report, paper or page prose is written. NOT for finding papers (aii-web-tools) or BibTeX (aii-semscholar-bib)."
metadata:
  category: writing-and-figures
---

## Why

Prose written by a language model carries its own habitual words (delve, notably, robust,
leverage, seamless, moreover) instead of the words the field's own papers use. This skill makes
the field's papers the dictionary: a word the draft uses must be one those papers use.

## Running it

Standard library only; any Python 3 runs it. Run it from your workspace, where
`domain_vocabulary.json` and the `domain_corpus/` folder live:

```bash
export DV="$(realpath "$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-domain-vocabulary")/scripts/domain_vocab.py"
PY="$(dirname "$DV")/../../.ability_client_venv/bin/python"; [ -x "$PY" ] || PY=python3
```

### 1. Build (once per run, by the step that has no vocabulary yet)

Save each paper's FULL text to the corpus folder with the aii-web-tools fetch script; the text
goes to disk, not into your context:

```bash
mkdir -p domain_corpus
$PY "$WEB/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/pdf/<id>" --max-chars 50000 --output domain_corpus/<id>.txt
```

(`$WEB` is the aii-web-tools `scripts/` folder.) A longer paper's next 50,000 characters go into a
second file with `--char-offset 50000`. Fetch all papers in one shell loop. Then write
`domain_corpus/sources.json`, one entry per paper, and build:

```json
[{"files": ["2309.08600.txt", "2309.08600.2.txt"], "url": "https://arxiv.org/abs/2309.08600", "title": "Sparse Autoencoders Find Highly Interpretable Features in Language Models"}]
```

```bash
$PY "$DV" build      # reads ./domain_corpus, writes ./domain_vocabulary.json
```

At least 4 papers and 15,000 words are needed (exit code 2 and `INSUFFICIENT` below that):
fetch more and rebuild. A paper that spans two communities takes papers from both. The summary
lists the connectives the field uses and does not use, its set phrases, and which words that
language models overuse the field does use.

### 2. Check every draft before you hand it on

```bash
$PY "$DV" check draft.md          # or paper.tex, page.html; exit 1 when words are flagged
```

Each flagged word comes with its first sentence. Exempt by rule, never by judgment: grammar
words, numbers, names (capitalised words the draft never writes in lower case, acronyms,
CamelCase), maths, code, citations, the reference list, URLs, tables, quotations, figure and
artifact markers, words of the run's `domain_terms.json` terms and of `references.bib` titles,
and a term the draft defines itself ("we call ... X", "X is defined as ..."). Words in general
use (`shared_words.txt`, made from papers of six other fields by `build_shared_words.py`) pass too.
Words language models overuse need two corpus papers and cannot be cleared by a definition.
The check reads the report's new section, the draft's title, abstract and text, and the full
paper's `.tex` with its captions; figure fields are not checked.

### 3. Fix a flagged word from the corpus, never from your own wording

```bash
$PY "$DV" lookup employ exploit use apply   # which candidates the field uses, with a sentence
```

Replace every overused word, always, and every other listed word where the meaning stays the
same. Leave only a standard name of a method, statistic or design that no paper of the field uses;
what is left is recorded. Make the replacements in one pass, two at most. Pick a candidate the
corpus uses. If none fits, find a paper of the field that uses the word (aii-web-tools scholarly
search; for a method's name a methods paper counts), save its text, and add the word with that
source; the script verifies the paper really uses it:

```bash
$PY "$DV" add-word --word saliency --file domain_corpus/extra/<id>.txt --url "https://arxiv.org/abs/<id>" --title "<title>"
```

When many ordinary words are missing, add one or two more full papers to `sources.json` and
rebuild instead: one paper covers every word it uses. Additions survive rebuilds.

## Words the reader knows (only when the prompt says who the user is)

`reader_papers.py`, beside `domain_vocab.py`, standard library only, run with `"$PY"`. The reader is only the person
asking, saying their own name: `find` takes the exact sentence (`--evidence`) and refuses unless it
is a sentence of the run's prompt (`--prompt-file`, default `user_request.txt`), word for word, in
which the writer says they are that person ("I am <name>", "I'm <name>", "my name is <name>", "this
is <name> writing"). A bare "we" or "our", a possessive ("Hinton's"), "the work of <name>", "my
advisor <name>" and a signature-style line ("-- Jane Doe, University of X", which a quotation's
attribution also looks like) do not make anyone the reader; nor does a self-introduction inside
quotation marks (straight, curly, guillemets, backticks) or a block quote, or one governed by
"pretend", "imagine", "as if", "as though", "suppose", "assume", "act as", "role-play", "write as",
"in the voice of" or "if I were". The match rule is in code: exactly one OpenAlex author matches the
name AND a stated affiliation or paper title, even when OpenAlex holds other same-name records;
none, or two or more, matching both is a refusal, and then `reader_terms.json` is
`{"reader": null, "reason": ...}` and nothing changes. `--hint` is a topic and never decides
between same-name records (a lone record is taken on a topic only with at least 10 works);
`--title` is a paper of theirs that the prompt states, word for word, matched only as a
near-whole title of at least 4 words (a title merely containing the words does not match).

```bash
RP="$(dirname "$DV")/reader_papers.py"
$PY "$RP" find --name "<name>" --evidence "<sentence>" --affiliation "<...>" [--title "<a paper of theirs, verbatim from the prompt>"]   # writes reader_terms.json; 40 s in all
$PY "$RP" fetch --author-id <id> --out reader_corpus --deadline 240   # all works' title+abstract, open-access full texts to a limit and a deadline (default 240 s); says what was left out
$PY "$RP" apply          # domain_terms.json: reader_uses per term; the unmarked list is kept as domain_terms.base.json
$PY "$RP" validate --register domain_vocabulary.json   # after adding reader_gloss / reader_term / alias_of
```

Full texts are read through the aii-web-tools fetch script and its interpreter, the route the
`domain_corpus` fetch uses; without it (or without pymupdf there) `fetch` keeps titles and abstracts
and counts the full texts it skipped. Every call counts against the one `--deadline`, and
`sources.json` with every abstract is written before the first full text, so a killed fetch leaves a
usable corpus.

Every term of the closest works stays, with its original fields: `validate` rejects a list that
lost, added, renamed or reworded one, and one with a malformed value. A term the reader's papers
never use (`reader_uses` 0) may get `reader_gloss`, worded only with words their papers use
(`"$PY" "$DV" lookup --vocab reader_vocabulary.json <words>`); `register` records only the
words of those wordings that the field's vocabulary lacks, as bare words with no title, URL or
quote of the reader's papers (`added` entries marked `reader_wording`), and the pipeline's guard
takes them out again when it puts the unmarked list back.

## Format of `domain_vocabulary.json`

`papers` (id, files, url, title, words), `words` (each lower-cased form: count and the ids of the
papers using it), `phrases` (set phrases in two or more papers), `connectives` and
`habitual_phrases` (the papers using each), `added` (word, url, title, quote), `unresolved`
(words a step left after its rounds), and `sufficient`.
````

### [13] SYSTEM-USER prompt · 2026-12-23 13:46:57 UTC

```
DOMAIN VOCABULARY, round 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix the listed words by the rule that follows the list, check again, then resubmit.

9 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- registered (x14): "A pre-registered cross-fitted design crosses two training sizes, two vocabulary sizes, and two learners in eight cells."
- ali (x1): "Ali et al. trained language models at the 2.6 billion parameter scale and found tokenizer choice negligible for monolingual English."
- lopardo (x2): "Lopardo et al. tested intrinsic tokenizer properties across model families and found that no single metric predicts downstream performance…"
- cognetta (x1): "Cognetta et al. challenged this with counterexamples where higher efficiency coincided with lower BLEU."
- schaeffer (x1): "Schaeffer et al. found that three common evaluation assumptions about tokenizers do not hold."
- libovicky (x1): "Libovicky and Helcl improved morphological alignment through lexically grounded segmentation but found limited impact on translation."
- arnett (x1): "Arnett et al. measured alignment across 70 languages and found wide variation."
- dadason (x1): "Dadason et al. found vocabulary size more important than the algorithm for low-resource languages."
- lesci (x1): "Lesci et al. estimated a causal tokenization bias that grows during training, and Gigant et al. decoupled the linguistic prior of subword s…"
Replace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use ("we call ...").
```
