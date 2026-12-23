# gen_paper_draft — report_results

> Phase: `gen_paper_repo` · `gen_paper_draft`
> Run: `run_zN-FaQtCzg-4` — BPE versus unigram tokenization changes character-model word-frequency predictions by small amounts whose sign varies with design
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_draft` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-12-23 01:31:16 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> below.
- State limitations honestly. Avoid both overclaiming and excess... [truncated, 114375 chars total]
```

### [2] SKILL-INPUT — aii-paper-writing · 2026-12-23 01:31:51 UTC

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

### [3] SKILL-INPUT — aii-semscholar-bib · 2026-12-23 01:31:57 UTC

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

### [4] SKILL-INPUT — aii-concept-fig-gen · 2026-12-23 01:33:55 UTC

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
at 16:9) or 1024px at 1K (1024x576), the two Gemini tiers `resolution: "2K"`
or `"1K"`.

| `--model` | ~Price at 2K | Falls back to |
|---|---|---|
| `sunburst26` | $0.043 (quality `high`) | `gpt`, `pro`, `flash` |
| `gpt` | $0.19 | `pro`, then `flash` |
| `pro` | $0.134 | `flash` |
| `flash` | $0.101 | none (it IS the fallback) |

1K has no rate of its own in the table: an unmeasured 1K price is the model's
2K price, its upper bound, so a 1K image is never priced as free.

`sunburst26` (`openai/gpt-image-2.6-sunburst`, the default) is $0.043 at 2K
and quality `high` an image, measured live 15 Dec 2026 at 16:9 in ~32 s; its other
`--quality` rungs at 2K are not measured, and cost reporting answers them
with the measured 4K price for that rung, an upper bound. Every call reports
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
`--aspect-ratio`, both dimensions rounded to the nearest multiple of 16 —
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

### [5] SYSTEM-USER prompt · 2026-12-23 01:39:41 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Bash, Edit, Read, Skill, TaskCreate, TaskUpdate, ToolSearch</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   The user's task is to write a publishable academic paper as structured JSON output from a multi-experiment research run. The paper investigates whether the choice of subword tokenizer (BPE vs. unigram) measurably changes how well a small character-level n-gram baseline predicts English word frequencies. The output must be written to `./.terminal_claude_agent_struct_out.json` matching a specific JSON schema with fields: title, abstract, paper_text, figures, summary, headline_candidates.

   The task has 7 explicit TODOs:
   - TODO 1: Read skills (aii-paper-writing, aii-semscholar-bib) and writing rules — COMPLETED
   - TODO 2: Read the run, decide the argument, build claim ledger — COMPLETED
   - TODO 3: Build the bibliography — COMPLETED
   - TODO 4: Write the paper — IN PROGRESS (not yet started writing)
   - TODO 5: Revision pass using REVISION_CHECKLIST.md
   - TODO 6: Figure spec review
   - TODO 7: Terminology sweep and emit JSON

   Key constraints from the system prompt:
   - Paper body max ~7,000 words, 12 typeset pages
   - Abstract 90-180 words per rule P1
   - No em dashes (writing rules)
   - No LaTeX compilation or image generation
   - Structured by IDEA, never by iteration
   - Lead with best-supported positive finding
   - All files must be in workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/`
   - Must produce `.aii/manifest.yaml` and `README.md` before finishing
   - Must use [ARTIFACT:id] markers and [FIGURE:fig_id] markers in paper_text
   - Numeric references [1], [2] style
   - Every number must come from artifact output files, never from summaries

2. Key Technical Concepts:
   - Byte-pair encoding (BPE) vs. unigram language model tokenization (SentencePiece)
   - Character n-gram Kneser-Ney smoothing (5-gram) for word frequency prediction
   - Spearman rank correlation as the evaluation metric
   - Cross-fitting (removing held-out word types from tokenizer training text)
   - Ridge regression and histogram gradient boosting as learners
   - WikiText-103 corpus, Project Gutenberg texts
   - Rare-band words (rank above 1,000) vs. common-band (rank 1-1,000)
   - Random-cut control (random boundary positions matched on piece count)
   - Pre-registered threshold of +0.02 Spearman difference
   - Bootstrap resampling (2,000 resamples) for confidence intervals
   - Vocabulary sizes: 4,000, 8,000, 16,000, 32,000
   - Tokenizer training text sizes: 10 MB, 50 MB

3. Files and Code Sections:

   - `/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md` — READ COMPLETELY
     - Critical writing rules: abstract 90-180 words, no em dashes, no "delve/foster/testament/tapestry/profound/paramount/pivotal/synergy/seamless/holistic/overarching/moreover/inherently", no may/might/could hedging (hedge by scope instead), mean sentence length 18-24 words, none over 30, plain verbs, sentence case headings, opening sentence starts wide with no technique/method name
     - Rule P1: abstract 90-180 words, 4-9 sentences
     - Rule P8: each number carries its comparator and unit
     - Rule P11: hedge by scope not modals
     - Rule P14: sentences mean 18-24 words, none over 30

   - `/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md` — READ COMPLETELY
     - 13 items to check: plain language, abstract not data-dump, one job per section, conventional section names, related work searched with final vocabulary, Figure 1 carries main idea, report whole study, no implementation references, consistency (multiple separate passes), artifact provenance, brief item by item, declarations, budget/print

   - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/preview_method_out.json` — READ COMPLETELY (all 2105 lines)
     - This is the most important data file: Experiment 6, fully cross-fitted, 8 cells
     - Key data structure: cells keyed by "10MB_v8000_ridge", "10MB_v8000_hgb", etc.
     - Each cell has arm_spearman (overall, common, rare) and contrasts
     - Critical contrast: D_gain_unigram_minus_bpe
     - Decision: all cells positive, all CIs exclude zero, but +0.02 margin NOT met
     - 218,224 word types, 1,000 common, 217,224 rare
     - Exact values per cell on rare band:
       - 10MB_v8000_ridge: +0.0036 [+0.0023, +0.0048]
       - 10MB_v8000_hgb: +0.0032 [+0.0026, +0.0039]
       - 10MB_v16000_ridge: +0.0022 [+0.0007, +0.0036]
       - 10MB_v16000_hgb: +0.0038 [+0.0029, +0.0046]
       - 50MB_v8000_ridge: +0.0052 [+0.0039, +0.0063]
       - 50MB_v8000_hgb: +0.0034 [+0.0027, +0.0041]
       - 50MB_v16000_ridge: +0.0032 [+0.0018, +0.0046]
       - 50MB_v16000_hgb: +0.0055 [+0.0047, +0.0062]

   - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_1/gen_art/gen_art_experiment_3/preview_method_out.json` — READ (preview only)
     - Experiment 3: out-of-domain Gutenberg tokenizers, gradient boosting
     - Shows per-word predictions with boundary features

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/run_record/run_report.yaml` — READ (lines 1-456)
     - Complete run report with all 6 experiments documented
     - Tables 1-15 with detailed results
     - Cross-experiment comparison (Table 8)
     - Findings section establishing null result
     - References [1]-[8] from the run
     - Key finding: "The pre-specified threshold of +0.02 is not reached in any design"
     - Sign instability: positive in Exp 6 (WikiText), negative in Exps 1 & 5
     - Boundary identity adds little beyond random cuts matched on piece count

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib` — CREATED AND EDITED
     - 17 entries total (16 papers + 1 non-paper)
     - Keys: Sennrich2016, Kudo2018, Kudo2018a, Merity2017 (fixed from 2016), Bostrom2020, Kneser2002 (year fixed to 1995), He2025, Zouhar2023, Devlin2019, Gage1994, Schuster2012, Mielke2021, GutierrezVasques2023, Limisiewicz2023, Rust2021, Creutz2007, Gutenberg

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/figure_style.json` — CREATED BY TOOL
     - font_family: "serif"
     - palette: ["#56B4E9", "#949494", "#CA9161", "#029E73", "#0173B2", "#DE8F05", "#CC78BC"]
     - density: "moderate", words_per_figure: 66, words_range: [60, 90]
     - Exemplars from arXiv 2004.03720, 1804.10959, 2305.17179

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/domain_vocabulary.json` — EXISTS (not yet read)
   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/domain_corpus/` — EXISTS (not yet read)

4. Errors and Fixes:
   - Semantic Scholar API returned 429 (rate limited) for all requests. The fetch script fell back to OpenAlex and Crossref successfully for most references.
   - 4 references failed on first attempt (Mielke 2021, Gutierrez-Vasques 2023, Ali/Limisiewicz 2023, Rust 2021). Retried with title-based search and got 5/6 (Baayen 1995 CELEX still failed but not needed).
   - Kneser entry had wrong year (2002 instead of 1995) — fixed by editing references.bib
   - Merity entry had year 2016 (arXiv date) instead of 2017 (ICLR venue year) — fixed by editing references.bib, also changed from @article to @inproceedings and added booktitle
   - Bostrom 2020 appeared to be fetched twice (DOI and arXiv) but only one entry ended up in the bib file (confirmed with grep)

5. Problem Solving:
   - CLAIM LEDGER built from all 6 experiments:
     - Experiment 6 (art_zeFVpPlIN4Ry): Strongest design. Fully cross-fitted WikiText, 8 cells. Unigram minus BPE +0.002 to +0.006 rare band, all CIs exclude zero. Threshold NOT met. FAILED.
     - Experiment 3 (art_W6i_c3XsbtmX): Out-of-domain tokenizers, gradient boosting. +0.0046 (8k), +0.0094 (16k). FAILED threshold.
     - Experiment 1 (art_MKGQb1BjF9-W): Cross-fitted WikiText, ridge. -0.0130 (8k), -0.0105 (16k). OPPOSITE direction. FAILED.
     - Experiment 5 (art_F4ORJqwVs9Ey): Gutenberg held-out, cross-fitted. -0.0214 (8k), -0.0211 (16k). OPPOSITE. FAILED.
     - Experiment 4 (art_J3CbJciWjz78): 16-cell grid. 13 negative, 3 positive, 1 passes +0.02. FAILED.
     - Experiment 2 (art_Z0mnFASLt1PZ): Not cross-fitted, leak path. NOT TESTABLE.
   
   - HEADLINE DECISION: Null result replicated across all 6 experiments. No design reaches the +0.02 threshold. The headline comes from Experiment 6 (strongest design): unigram-minus-BPE difference ranges from +0.002 to +0.006, well below threshold, with sign instability across other experiments.
   
   - NARRATIVE: The choice between BPE and unigram tokenization does not change character-model word-frequency prediction at the pre-registered +0.02 threshold. The effect is at most 0.006 Spearman in the best case, the direction is unstable across designs, and boundary identity adds little beyond piece count.

6. All User Messages:
   - The user's single message was the entire pasted prompt block containing the system prompt, paper writing instructions, artifact workspaces, run records, trajectory, figure rules, style exemplars, domain vocabulary specs, TODOs, and the original research question: "Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text."
   
   Security/constraint notes from user message (verbatim):
   - "CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY."
   - "EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/`"
   - "Do not ask follow up questions and do not ask the user anything. Execute all steps independently."
   - "No placeholders, stubs, or incomplete code — all code must be complete and functional."
   - "CRITICAL: Multiple pipeline runs may execute simultaneously on this machine... NEVER kill processes by name"
   - "IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above."

7. Pending Tasks:
   - TODO 4: Write the paper (IN PROGRESS, not yet started actual writing)
   - TODO 5: Revision pass using REVISION_CHECKLIST.md
   - TODO 6: Figure spec review
   - TODO 7: Terminology sweep and emit final JSON to `.terminal_claude_agent_struct_out.json`
   - Must also create `.aii/manifest.yaml` and `README.md` before finishing

8. Current Work:
   I had just completed TODO 3 (bibliography) and was about to start TODO 4 (writing the paper). The task tracker shows:
   - Task #1 (Read skills): COMPLETED
   - Task #2 (Read run/decide argument): COMPLETED  
   - Task #3 (Build bibliography): COMPLETED
   - Task #4 (Write paper): IN PROGRESS
   - Tasks #5-7: PENDING

   I have all the data needed to write:
   - Full claim ledger built with all 6 experiments analyzed
   - Headline: null result, Experiment 6 as strongest design (+0.002 to +0.006, below +0.02 threshold)
   - Bibliography complete with 17 entries in references.bib
   - Figure style determined (serif, specific palette)
   - Writing rules and revision checklist read
   - All artifact output files read with exact numbers

   The paper needs:
   - Sections: Abstract, Introduction, Related Work, Method, Experimental Setup, Results, Discussion and Limitations, Conclusion, References, Appendix
   - Figures: ~4-5 total. Fig 1 = concept overview of the method (character n-gram + tokenizer boundary features). Fig 2 = headline data figure (the null result). Fig 3+ = supporting results.
   - Color scheme: #56B4E9 for unigram, #949494 for BPE (or similar consistent assignment)
   - [ARTIFACT:id] markers on all claims
   - Headline candidates array for structured output

9. Optional Next Step:
   Write the complete paper draft as structured JSON. This involves:
   1. Writing paper_text with all sections, [FIGURE:fig_id] markers, [ARTIFACT:id] markers
   2. Creating figure specs (fig1 concept overview, fig2 headline data, additional results figures)
   3. Filling title, abstract, summary fields
   4. Creating headline_candidates array
   5. Then running revision pass (TODO 5), figure spec review (TODO 6), terminology sweep (TODO 7)
   6. Emitting final JSON to `./.terminal_claude_agent_struct_out.json`
   7. Creating `.aii/manifest.yaml` and `README.md`

   The paper's argument in one sentence: "Six experiments on English WikiText-103 and Project Gutenberg text show that the choice between BPE and unigram tokenization changes character-model word-frequency prediction by at most 0.006 Spearman rank correlation, well below a pre-registered threshold of 0.02, with the direction of the difference unstable across experimental designs."

   Key numbers for the paper from artifact files:
   - Exp 6 rare-band D_gain_unigram_minus_bpe: +0.0022 to +0.0055 across 8 cells
   - Exp 1 rare-band: -0.0130 (8k), -0.0105 (16k)
   - Exp 5 rare-band: -0.0214 (8k), -0.0211 (16k)
   - Exp 3 rare-band: +0.0046 (8k), +0.0094 (16k)
   - Exp 4: 13/16 cells negative, 1/16 passes threshold
   - Boundary over random cuts: at most ~0.004 Spearman
   - 218,224 word types total, 217,224 rare-band
   - Character 5-gram baseline alone: ~0.31 Spearman on rare band

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28026/agent/claude/projects/-work-work-run-zN-FaQtCzg-4-4-gen-paper-repo--2-gen-paper-draft-workspace/fc506c25-ca62-4ecf-b839-9e5fe07b39f4.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

### [6] SYSTEM-USER prompt · 2026-12-23 01:55:06 UTC

```
The headline does not hold up against the claim ledger and the run record:
- `WikiText-103 word types, 218224 types, two-fold cross-fitted` does not appear in the run record. Name each set exactly as the report and iteration records name it, so its every use can be found.
- The abstract does not give the headline's number (`WikiText-103 word types, 218224 types, two-fold cross-fitted` (art_zeFVpPlIN4Ry): +0.0055 [+0.0047, +0.0062] against pre-registered threshold of +0.02 Spearman, a pre-registered test that failed, for 'Unigram-minus-BPE rare-word Spearman difference does not reach +0.02 threshold' (scope: English WikiText-103, vocabulary sizes 8k and 16k, ridge and gradient boosting)). State it with its grade.

Correct `headline_candidates` first, then the title, abstract, summary and Results so they lead with the ledger's headline, its number, grade and scope (the abstract gives no interval). Grade it exactly as the run record grades its test, and state in the abstract the scope the record gives it. Then resubmit every field.
```

### [7] SYSTEM-USER prompt · 2026-12-23 01:57:38 UTC

````
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

<system-reminder>
<tools-used-before-summary>Bash, Edit, Read, Skill, TaskCreate, TaskUpdate, ToolSearch, Write</tools-used-before-summary>
</system-reminder>
Summary:
1. Primary Request and Intent:
   The user's task is to write a publishable academic paper as structured JSON output from a multi-experiment research run. The paper investigates whether the choice of subword tokenizer (BPE vs. unigram) measurably changes how well a small character-level n-gram baseline predicts English word frequencies. The output must be written to `./.terminal_claude_agent_struct_out.json` matching a specific JSON schema with fields: title, abstract, paper_text, figures, summary, headline_candidates.

   The task has 7 explicit TODOs:
   - TODO 1: Read skills (aii-paper-writing, aii-semscholar-bib) and writing rules — COMPLETED
   - TODO 2: Read the run, decide the argument, build claim ledger — COMPLETED
   - TODO 3: Build the bibliography — COMPLETED
   - TODO 4: Write the paper — COMPLETED
   - TODO 5: Revision pass using REVISION_CHECKLIST.md — COMPLETED
   - TODO 6: Figure spec review — COMPLETED
   - TODO 7: Terminology sweep and emit JSON — COMPLETED

   Key constraints from the system prompt:
   - Paper body max ~7,000 words, 12 typeset pages
   - Abstract 90-180 words per rule P1
   - No em dashes (writing rules)
   - No LaTeX compilation or image generation
   - Structured by IDEA, never by iteration
   - Lead with best-supported positive finding
   - All files must be in workspace: `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/`
   - Must produce `.aii/manifest.yaml` and `README.md` before finishing
   - Must use [ARTIFACT:id] markers and [FIGURE:fig_id] markers in paper_text
   - Numeric references [1], [2] style
   - Every number must come from artifact output files, never from summaries
   - "CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY."
   - "EVERY file write MUST start with `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/`"
   - "Do not ask follow up questions and do not ask the user anything. Execute all steps independently."
   - "No placeholders, stubs, or incomplete code — all code must be complete and functional."
   - "CRITICAL: Multiple pipeline runs may execute simultaneously on this machine... NEVER kill processes by name"
   - "IMPORTANT: this task is NOT complete until `./.terminal_claude_agent_struct_out.json` exists and contains JSON matching the schema above."

   **LATEST USER FEEDBACK (critical — this is the current unresolved task):**
   The user says the headline does not hold up against the claim ledger and run record. Specifically:
   - `WikiText-103 word types, 218224 types, two-fold cross-fitted` does not appear in the run record. Must name each set exactly as the report and iteration records name it.
   - The abstract does not give the headline's number (+0.0055 [+0.0047, +0.0062] against pre-registered threshold of +0.02 Spearman). Must state it with its grade.
   - Must correct `headline_candidates` first, then title, abstract, summary and Results so they lead with the ledger's headline, its number, grade and scope (abstract gives no interval).
   - Must grade it exactly as the run record grades its test.
   - Must state in the abstract the scope the record gives it.
   - Then resubmit every field.

2. Key Technical Concepts:
   - Byte-pair encoding (BPE) vs. unigram language model tokenization (SentencePiece)
   - Character n-gram Kneser-Ney smoothing (5-gram) for word frequency prediction
   - Spearman rank correlation as the evaluation metric
   - Cross-fitting (removing held-out word types from tokenizer training text)
   - Ridge regression and histogram gradient boosting as learners
   - WikiText-103 corpus, Project Gutenberg texts
   - Rare-band words (rank above 1,000) vs. common-band (rank 1-1,000)
   - Random-cut control (random boundary positions matched on piece count)
   - Pre-registered threshold of +0.02 Spearman difference
   - Bootstrap resampling (2,000 resamples) for confidence intervals
   - Vocabulary sizes: 4,000, 8,000, 16,000, 32,000
   - Tokenizer training text sizes: 10 MB, 50 MB

3. Files and Code Sections:

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/.terminal_claude_agent_struct_out.json` — THE MAIN OUTPUT FILE
     - Contains the complete paper draft as JSON with fields: title, abstract, paper_text, figures, summary, headline_candidates
     - Was written, then comprehensively revised (revision pass)
     - Current state: 41,139 bytes, valid JSON, 146-word abstract, 3,335 body words, 4 figures, 6 headline candidates, 16 references
     - **NEEDS FURTHER REVISION per latest user feedback** (see section 8)

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/references.bib` — Bibliography with 16 entries (originally 17 but Kudo 2018 duplicate merged during revision)
     - Keys: Sennrich2016, Kudo2018, Kudo2018a, Merity2017, Bostrom2020, Kneser2002 (year fixed to 1995), He2025, Zouhar2023, Devlin2019, Gage1994, Schuster2012, Mielke2021, GutierrezVasques2023, Limisiewicz2023, Rust2021, Creutz2007, Gutenberg

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/figure_style.json` — Figure rendering style
     - font_family: "serif", palette: ["#56B4E9", "#949494", "#CA9161", "#029E73", "#0173B2", "#DE8F05", "#CC78BC"]

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/.aii/manifest.yaml` — Pipeline manifest (created)

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/README.md` — Created

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/run_record/run_report.yaml` — The run record
     - READ lines 1-120 in this session (started reading before context ran out)
     - Contains all 6 experiments documented with tables, findings, grades
     - Key finding: "The pre-specified threshold of +0.02 is not reached in any design"
     - **CRITICAL: Need to re-read this fully to get exact dataset names, grades, and scopes as the user demands**

   - `/work/work/run_zN-FaQtCzg-4/3_invention_loop/iter_2/gen_art/gen_art_experiment_6/preview_method_out.json` — Experiment 6 data
     - 218,224 word types, 1,000 common, 217,224 rare
     - 8 cells crossing 2 vocab sizes (8k, 16k), 2 training text sizes (10MB, 50MB), 2 learners (ridge, hgb)
     - Rare-band D_gain_unigram_minus_bpe values:
       - 10MB_v8000_ridge: +0.0036 [+0.0023, +0.0048]
       - 10MB_v8000_hgb: +0.0032 [+0.0026, +0.0039]
       - 10MB_v16000_ridge: +0.0022 [+0.0007, +0.0036]
       - 10MB_v16000_hgb: +0.0038 [+0.0029, +0.0046]
       - 50MB_v8000_ridge: +0.0052 [+0.0039, +0.0063]
       - 50MB_v8000_hgb: +0.0034 [+0.0027, +0.0041]
       - 50MB_v16000_ridge: +0.0032 [+0.0018, +0.0046]
       - 50MB_v16000_hgb: +0.0055 [+0.0047, +0.0062]
     - Boundary-over-random-cut values extracted
     - Baseline (A0): 0.3106 (ridge), 0.3473 (boosting)

   - `/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md` — READ COMPLETELY
     - Critical rules: abstract 90-180 words, no em dashes, banned words list, no may/might/could hedging, mean sentence length 18-24 words none over 30, plain verbs, sentence case headings, opening sentence starts wide

   - `/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md` — READ COMPLETELY
     - 13 items to check including plain language, abstract not data-dump, one job per section, etc.

   - `/work/work/run_zN-FaQtCzg-4/4_gen_paper_repo/_2_gen_paper_draft/workspace/domain_vocabulary.json` — READ (structure examined)
     - 5,985 word entries from 12 papers in the domain corpus
     - Used for terminology sweep; found 63 words not in vocab, all standard English/ML terms

4. Errors and fixes:
   - **Duplicate references [2]=[4] (Kudo 2018) and [5]=[6] (Bostrom 2020):** Fixed by merging into single entries and renumbering all 16 references in both the reference list and all in-text citations.
   - **Abstract opening with technique name:** Fixed by rewriting to start with "Word frequency in a large corpus follows a power law..."
   - **14+ sentences over 30 words:** Fixed by splitting each into two shorter sentences
   - **6 P11 violations (may/might/could):** Fixed by replacing with scope hedges
   - **Colon reveals in sentences:** Fixed by splitting into two sentences joined by connectors
   - **Misleading claim "raises it to 0.276 to 0.350":** Fixed — adding tokenizer features sometimes LOWERS Spearman for ridge cells, changed to "changes these values to between 0.275 and 0.350"
   - **Implementation labels (A0, A1u, A1b...) in appendix:** Fixed to descriptive names (Char only, Char + unigram count, etc.)
   - **Fig1 caption over 60 words (71):** Trimmed to under 60 words
   - **"at most 0.005" Spearman claim slightly wrong:** Actual max was 0.0052, changed to "at most about 0.005"
   
   **LATEST ERROR (from user feedback, NOT YET FIXED):**
   - headline_candidates dataset field uses `WikiText-103 word types, 218224 types, two-fold cross-fitted` which doesn't appear in the run record — must use exact names from run record
   - Abstract doesn't state the headline number (+0.0055) with its grade
   - Must grade the test exactly as the run record grades it
   - Must state the scope the record gives it in the abstract

5. Problem Solving:
   - Built claim ledger from all 6 experiments (all FAILED the +0.02 threshold)
   - Determined headline: null result, Experiment 6 as strongest design
   - Sign instability identified: positive in Exps 3,6; negative in Exps 1,5; mixed in Exp 4
   - Boundary identity adds little beyond random cuts (at most ~0.005 Spearman)
   - Comprehensive revision pass applied all 13 checklist items
   - Terminology sweep against domain vocabulary found no domain-specific issues
   - **Current unsolved problem:** Fixing headline_candidates, abstract, title, summary and Results to match the run record's exact dataset names, grades, and scopes

6. All user messages:
   - **Message 1 (original, from prior session):** The entire pasted prompt block containing the system prompt, paper writing instructions, artifact workspaces, run records, trajectory, figure rules, style exemplars, domain vocabulary specs, TODOs, and the original research question: "Does the choice of tokenizer (BPE vs. unigram) measurably change how well a small character-level n-gram baseline predicts English word frequencies? A small, CPU-only study on public text."
   
   - **Message 2 (most recent, pasted_content id="61b6"):** 
     Verbatim: "The headline does not hold up against the claim ledger and the run record:
     - `WikiText-103 word types, 218224 types, two-fold cross-fitted` does not appear in the run record. Name each set exactly as the report and iteration records name it, so its every use can be found.
     - The abstract does not give the headline's number (`WikiText-103 word types, 218224 types, two-fold cross-fitted` (art_zeFVpPlIN4Ry): +0.0055 [+0.0047, +0.0062] against pre-registered threshold of +0.02 Spearman, a pre-registered test that failed, for 'Unigram-minus-BPE rare-word Spearman difference does not reach +0.02 threshold' (scope: English WikiText-103, vocabulary sizes 8k and 16k, ridge and gradient boosting)). State it with its grade.
     
     Correct `headline_candidates` first, then the title, abstract, summary and Results so they lead with the ledger's headline, its number, grade and scope (the abstract gives no interval). Grade it exactly as the run record grades its test, and state in the abstract the scope the record gives it. Then resubmit every field."

7. Pending Tasks:
   - **Fix headline_candidates** to use exact dataset names from the run record (not invented names like "WikiText-103 word types, 218224 types, two-fold cross-fitted")
   - **Fix abstract** to state the headline number (+0.0055) with its grade (as the run record grades its test), and the scope the record gives
   - **Fix title, summary, Results** to lead with the ledger's headline, its number, grade and scope
   - **Resubmit every field** (rewrite the complete JSON)

8. Current Work:
   I had just completed all 7 TODOs and created the final output JSON when the user provided critical feedback that the headline_candidates and abstract don't match the run record. Specifically:
   
   The user wants me to:
   1. Re-read the run record to find the exact dataset names used there (not my invented summary names)
   2. Fix `headline_candidates[0].dataset` from "WikiText-103 word types, 218224 types, two-fold cross-fitted" to whatever the run record actually calls it
   3. Fix the abstract to include the headline number +0.0055 (the largest cell value from Experiment 6) with its grade from the run record
   4. Grade the test exactly as the run record grades it (the run record has a "findings" section with explicit grades like "failed")
   5. State the scope exactly as the run record gives it
   6. No interval in the abstract (per P1 rules)
   7. Update title, summary, and Results to lead with this corrected headline

   I had started reading the run_report.yaml (got lines 1-120) but was interrupted before completing the read. The run record contains the exact experiment descriptions, table names, and finding grades that need to be used.

   The current headline_candidates array has entries like:
   ```json
   {
     "finding": "Unigram-minus-BPE rare-word Spearman difference does not reach +0.02 threshold",
     "artifact": "art_zeFVpPlIN4Ry",
     "dataset": "WikiText-103 word types, 218224 types, two-fold cross-fitted",  // THIS IS WRONG
     "comparator": "pre-registered threshold of +0.02 Spearman",
     "effect": 0.0055,
     "ci_low": 0.0047,
     "ci_high": 0.0062,
     "outcome": "failed",
     "scope": "English WikiText-103, vocabulary sizes 8k and 16k, ridge and gradient boosting",
     "headline": true
   }
   ```

   The `dataset` field and potentially `scope` and `outcome`/grade terminology must match the run record exactly.

9. Optional Next Step:
   Read the full run_report.yaml (especially the findings/grades section and the exact experiment descriptions) to find:
   - The exact name the run record uses for Experiment 6's dataset
   - The exact grade the run record gives the test (e.g., "failed", "not met", etc.)
   - The exact scope wording
   
   Then fix headline_candidates with exact run-record names, fix the abstract to include +0.0055 with its grade and scope (no interval per P1), fix title/summary/Results to lead with the corrected headline, and rewrite the complete JSON output.

   The user's exact words: "Correct `headline_candidates` first, then the title, abstract, summary and Results so they lead with the ledger's headline, its number, grade and scope (the abstract gives no interval). Grade it exactly as the run record grades its test, and state in the abstract the scope the record gives it. Then resubmit every field."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /var/aii/slots/28026/agent/claude/projects/-work-work-run-zN-FaQtCzg-4-4-gen-paper-repo--2-gen-paper-draft-workspace/fc506c25-ca62-4ecf-b839-9e5fe07b39f4.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
````

### [8] SYSTEM-USER prompt · 2026-12-23 01:59:58 UTC

```
The headline does not hold up against the claim ledger and the run record:
- `WikiText-103 word types, 218224 types, two-fold cross-fitted` does not appear in the run record. Name each set exactly as the report and iteration records name it, so its every use can be found.
- The abstract does not give the headline's number (`WikiText-103 word types, 218224 types, two-fold cross-fitted` (art_zeFVpPlIN4Ry): +0.0055 [+0.0047, +0.0062] against pre-registered threshold of +0.02 Spearman, a pre-registered test that failed, for 'Unigram-minus-BPE rare-word Spearman difference does not reach +0.02 threshold' (scope: English WikiText-103, vocabulary sizes 8k and 16k, ridge and gradient boosting)). State it with its grade.

Correct `headline_candidates` first, then the title, abstract, summary and Results so they lead with the ledger's headline, its number, grade and scope (the abstract gives no interval). Grade it exactly as the run record grades its test, and state in the abstract the scope the record gives it. Then resubmit every field.
```

### [9] SYSTEM-USER prompt · 2026-12-23 02:01:00 UTC

```
The draft was measured against the <writing_register> in your prompt and trips it:
- 8.8 em dashes per 1,000 words; the limit is 3. Replace them with commas, colons or full stops.

Revise the PROSE of `paper_text` to fix each point, then resubmit every field. Style never changes substance: the numbers, the claims, the citations, the [FIGURE:id] and [ARTIFACT:id] markers, the figures array and the headline ledger stay exactly as the evidence gives them, and no content is added.
```

### [10] SYSTEM-USER prompt · 2026-12-23 02:02:34 UTC

```
DOMAIN VOCABULARY, round 1 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

18 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- leakage (x5): "Six experiments on WikiText-103 and Project Gutenberg text crossed two tokenizer algorithms, two to four vocabulary sizes, two learners and…"
- registered (x7): "A pre-registered threshold required the Spearman difference on rare words to reach +0.02 above zero."
- strongest (x4): "In the strongest design the difference ranged from +0.002 to +0.006, and the direction reversed in two others."
- sharpens (x1): "Adding the positions where a tokenizer splits the word, as binary boundary features, sharpens the estimate when those positions fall near m…"
- ridge (x13): "On the same corpus with ridge regression alone, BPE predicted better by 0.011 to 0.013 ."
- margin (x2): "(1) A pre-registered evaluation shows that neither algorithm improves character-model word-frequency prediction by the +0.02 margin across…"
- unstable (x2): "(2) The direction of the difference is unstable across designs, positive in some and negative in others."
- removal (x1): "The unigram language model tokenizer starts from a large candidate set and prunes pieces whose removal costs the least likelihood."
- zouhar (x1): "Zouhar et al. defined an information-theoretic tokenizer-efficiency measure and related it to downstream performance."
- theoretic (x1): "Zouhar et al. defined an information-theoretic tokenizer-efficiency measure and related it to downstream performance."
- histogram (x2): "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (le…"
- half's (x2): "For each half, the tokenizer-training text is the corpus with every occurrence of that half's types removed."
- placebo (x3): "Second, a shuffled-label placebo retrains the predictor on permuted word counts, averaged over three permutation seeds, to verify that the…"
- concentrated (x2): "Adding tokenizer features changes these values to between 0.275 and 0.350, with the gain concentrated in gradient boosting cells and ridge…"
- opposite (x2): "**Experiment 1** found the direction opposite to the hypothesis."
- contradict (x1): "Our results do not contradict theirs."
- familiarity (x1): "The frequency construct is corpus count, not a human familiarity norm."
- editorial (x1): "A word's frequency in WikiText-103 reflects Wikipedia's editorial choices, not general English."
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [11] SYSTEM-USER prompt · 2026-12-23 02:07:02 UTC

```
DOMAIN VOCABULARY, round 2 of 2: the check below ran on your draft with the aii-domain-vocabulary skill's `check` (`domain_vocabulary.json` in your workspace). Fix every listed word as it says, check again, then resubmit.

18 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).
- leakage (x5): "Six experiments on WikiText-103 and Project Gutenberg text crossed two tokenizer algorithms, two to four vocabulary sizes, two learners and…"
- registered (x7): "A pre-registered threshold required the Spearman difference on rare words to reach +0.02 above zero."
- strongest (x4): "In the strongest design the difference ranged from +0.002 to +0.006, and the direction reversed in two others."
- sharpens (x1): "Adding the positions where a tokenizer splits the word, as binary boundary features, sharpens the estimate when those positions fall near m…"
- ridge (x13): "On the same corpus with ridge regression alone, BPE predicted better by 0.011 to 0.013 ."
- margin (x2): "(1) A pre-registered evaluation shows that neither algorithm improves character-model word-frequency prediction by the +0.02 margin across…"
- unstable (x2): "(2) The direction of the difference is unstable across designs, positive in some and negative in others."
- removal (x1): "The unigram language model tokenizer starts from a large candidate set and prunes pieces whose removal costs the least likelihood."
- zouhar (x1): "Zouhar et al. defined an information-theoretic tokenizer-efficiency measure and related it to downstream performance."
- theoretic (x1): "Zouhar et al. defined an information-theoretic tokenizer-efficiency measure and related it to downstream performance."
- histogram (x2): "We fit two learners to log word count: ridge regression with regularization chosen by cross-validation, and histogram gradient boosting (le…"
- half's (x2): "For each half, the tokenizer-training text is the corpus with every occurrence of that half's types removed."
- placebo (x3): "Second, a shuffled-label placebo retrains the predictor on permuted word counts, averaged over three permutation seeds, to verify that the…"
- concentrated (x2): "Adding tokenizer features changes these values to between 0.275 and 0.350, with the gain concentrated in gradient boosting cells and ridge…"
- opposite (x2): "**Experiment 1** found the direction opposite to the hypothesis."
- contradict (x1): "Our results do not contradict theirs."
- familiarity (x1): "The frequency construct is corpus count, not a human familiarity norm."
- editorial (x1): "A word's frequency in WikiText-103 reflects Wikipedia's editorial choices, not general English."
For each one: replace it with a word the field's papers use for the same thing (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. Never substitute wording of your own that is not on the list. A term this paper coins is defined once at first use ("we call ...").
```

### [12] SYSTEM-USER prompt · 2026-12-23 02:07:56 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 1/3).

PROBLEMS:
  - .aii/manifest.yaml has no top-level 'entries:' list

FIX IT:
1. Add one entry per uncovered path to `.aii/manifest.yaml` (create it if missing).
   Every path is RELATIVE TO YOUR CWD and must resolve inside it. Globs and
   whole directories are fine — a whole `hf_cache/` is ONE entry.

   entries:
     - path: results/
       keep: six GPU-hours of sweep output, not reproducible in this run
     - path: hf_cache/
       delete: redownloadable
       source: "huggingface-cli download meta-llama/Llama-3-8B"
     - path: checkpoints/
       delete: regenerable
       source: "uv run train.py --epochs 3"

   `keep:` takes a one-line reason. `delete:` takes `redownloadable` or
   `regenerable` and a `source:` that brings the files back.
2. Make sure `README.md` reads like a GitHub repository README: what you did,
   the layout (a line per important file/dir), how to run it, and a
   "Restoring removed files" section with the command for EVERY delete entry.
3. Text and code files never need a decision, and neither does anything under
   the auto-keep floor. Only large binaries and cache directories do.
</CRITICAL_ERROR>
```

### [13] SYSTEM-USER prompt · 2026-12-23 02:08:45 UTC

```
<CRITICAL_ERROR>
The module-end file check FAILED (attempt 2/3).

PROBLEMS:
  - .aii/manifest.yaml: 'exemplars/' matches nothing that needs a decision — remove it (text, code and files under the auto-keep floor are always kept)
  - .aii/manifest.yaml: 'domain_corpus/' matches nothing that needs a decision — remove it (text, code and files under the auto-keep floor are always kept)
  - .aii/manifest.yaml: '.repl_agent.ptylog' matches nothing that needs a decision — remove it (text, code and files under the auto-keep floor are always kept)

FIX IT:
1. Add one entry per uncovered path to `.aii/manifest.yaml` (create it if missing).
   Every path is RELATIVE TO YOUR CWD and must resolve inside it. Globs and
   whole directories are fine — a whole `hf_cache/` is ONE entry.

   entries:
     - path: results/
       keep: six GPU-hours of sweep output, not reproducible in this run
     - path: hf_cache/
       delete: redownloadable
       source: "huggingface-cli download meta-llama/Llama-3-8B"
     - path: checkpoints/
       delete: regenerable
       source: "uv run train.py --epochs 3"

   `keep:` takes a one-line reason. `delete:` takes `redownloadable` or
   `regenerable` and a `source:` that brings the files back.
2. Make sure `README.md` reads like a GitHub repository README: what you did,
   the layout (a line per important file/dir), how to run it, and a
   "Restoring removed files" section with the command for EVERY delete entry.
3. Text and code files never need a decision, and neither does anything under
   the auto-keep floor. Only large binaries and cache directories do.
</CRITICAL_ERROR>
```
