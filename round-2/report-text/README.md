# Style exemplars, domain terms and field extras for the tokenization papers

## What was done

- **Style exemplars.** Five arXiv papers on subword tokenization and language modelling
  (2004.03720, 2305.17179, 1808.06226, 1804.10959, 1609.07843) are each quoted in four
  verbatim paragraphs: the abstract, the first introduction paragraph, one results
  paragraph that reports numbers, and one discussion or limitations paragraph. Where a
  paper has no limitations section, its conclusion paragraph is used. PDF line breaks are
  collapsed to single spaces. All other characters are kept, including hyphenation left
  by line breaks and typographic ligatures. Section outlines list headings only, with a
  method and a results organisation line under each paper.
- **Domain terms.** 101 terms, each with a one-clause gloss and the title of the paper
  or bibliography entry it came from. Terms come from the abstracts, method and results
  text of the five papers above and from the titles in `references.bib`. Each term was
  checked against its source text. The exception is "Kneser-Ney smoothing", which comes
  from the brief's example list and is attributed to the Kneser (1995) entry; that title
  does not contain the phrase.
- **Field extras.** Six extras that the papers actually report, with the artefact each
  one needs saved during a run.

Corpus files outside the five exemplar papers (1508.07909, 1809.01448, 2112.10508,
2509.22612) were not quoted. The `domain_corpus/extra/` folder is not listed in
`sources.json` and was not used.

## Layout

- `style_exemplars.md`: one-sentence style summary, the verbatim passages per paper, and the section outlines.
- `domain_terms.json`: the term list as a JSON array of `{term, gloss, source_title}` objects.
- `field_extras.json`: the extras as a JSON array of `{extra, claim_kind, seen_in, needs_during_run, delivered_in}` objects.
- `analysis_tables/`: the numbers behind the iteration 2 section. `tab_exp4.md`, `tab_exp5.md`, `tab_exp6.md` and `tab_exp2mini.md` are markdown tables that the section pastes in full. `facts_iter2.md` is the number sheet the writers worked from. `iter2_section.md` and `closing_corrections.md` are the text spliced into `paper_draft.md`. The three of them that came from the scratch folder were moved unchanged.
- `figures/`: `fig4`, `fig5` and `fig6` are this iteration's figures (spec JSON, PNG and PDF). `fig1` to `fig3` are copies of the iteration 1 figures, unchanged.
- `.terminal_claude_agent_struct_out.json`: title, abstract, summary and the six figure entries, with image descriptions generated from the spec files.
- `domain_corpus/`: input full texts (`*.txt`) and `sources.json`. Read-only input.
- `paper_draft.md`: the report. This iteration added the iteration 2 section, rewrote the closing section, applied six marked corrections to iteration 1 text, and added references [7] and [8].
- `references.bib`, `references.json`, `domain_vocabulary.json`: inputs, not edited.
- `.aii/manifest.yaml`: heavy-path decisions. It is empty because nothing here is heavy.

## How to run and check

```
python3 -I -c "import json; json.load(open('domain_terms.json'))"
python3 -I -c "import json; json.load(open('field_extras.json'))"
```

Each exemplar paragraph is a run of consecutive lines from `domain_corpus/<id>.txt`,
joined with single spaces. Each one was confirmed to occur in its source file after
whitespace normalisation.

## Restoring removed files

The `scratch/` folder held only `tab_exp4.md`, `tab_exp5.md` and `tab_exp6.md`, which
were moved into `analysis_tables/`, and the empty folder was then removed. The manifest has no `delete`
entries. Nothing else was deleted.
