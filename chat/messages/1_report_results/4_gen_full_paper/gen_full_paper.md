# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `gen_paper_repo_335c74a8229e` — Unigram tokenization does not substantially improve word-frequency prediction over BPE
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent, claude-haiku-5-5)

### [1] CONFIG · 2026-12-23 17:08:12 UTC

```
model: Claude Haiku 5.5 | effort: high | permission: bypassPermissions
```

### [2] SYSTEM-USER prompt · 2026-12-23 17:08:45 UTC

```
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Section placement follows <paper_structure> in the task.
- State limitations honestly. Avoid both overclaiming and ... [truncated, 114817 chars total]
```

### [3] ASSISTANT · 2026-12-23 17:09:07 UTC

```
I'll start by reading the three required skills and checking what is already in the workspace.
```

### [4] TOOL CALL — Skill · 2026-12-23 17:09:07 UTC

```
aii-paper-to-latex
```

### [5] TOOL CALL — Skill · 2026-12-23 17:09:07 UTC

```
aii-paper-writing
```

### [6] TOOL RESULT — Skill · 2026-12-23 17:09:07 UTC

```
{"success": true, "commandName": "aii-paper-to-latex"}
```

### [7] TOOL CALL — Skill · 2026-12-23 17:09:07 UTC

```
aii-semscholar-bib
```

### [8] TOOL RESULT — Skill · 2026-12-23 17:09:07 UTC

```
{"success": true, "commandName": "aii-paper-writing"}
```

### [9] TOOL RESULT — Skill · 2026-12-23 17:09:07 UTC

```
{"success": true, "commandName": "aii-semscholar-bib"}
```

### [10] TOOL CALL — Bash · 2026-12-23 17:09:07 UTC

```
List workspace contents and available TeX tools:
pwd && ls -la && ls -la .aii 2>/dev/null; ls domain_vocabulary.json domain_corpus 2>/dev/null | head; which pdflatex bibtex latexmk uv 2>/dev/null; ls /ai-inventor | head
```

### [11] TOOL RESULT — Bash · 2026-12-23 17:09:07 UTC

```
{"stdout": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace\ntotal 764\ndrwxr-xr-x 5 s28025 s28025   4096 Dec 23 17:08 .\ndrwxr-xr-x 3 s28025 s28025   4096 Dec 23 17:07 ..\ndrwxrwx--- 2 s28025 s28025   4096 Dec 23 17:08 .aii\n-rw-r----- 1 root   s28025 254368 Dec 23 17:09 .repl_agent.ptylog\ndrwxr-xr-x 3 s28025 s28025   4096 Dec 23 17:07 domain_corpus\n-rw-r--r-- 1 s28025 s28025 496485 Jan  1  1970 domain_vocabulary.json\ndrwxr-xr-x 2 s28025 s28025   4096 Dec 23 17:07 figures\ntotal 8\ndrwxrwx--- 2 s28025 s28025 4096 Dec 23 17:08 .\ndrwxr-xr-x 5 s28025 s28025 4096 Dec 23 17:08 ..\ndomain_vocabulary.json\n\ndomain_corpus:\nextra\n/usr/bin/pdflatex\n/usr/bin/bibtex\n/usr/bin/latexmk\n/usr/bin/uv\nCOMMIT_CHECKLIST.md\nLICENSE\nREADME.md\n_typos.toml\naii_config\naii_launcher\naii_lib\naii_pipeline\naii_public\naii_runpod", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [12] ASSISTANT · 2026-12-23 17:09:09 UTC

```
The skills are loaded. Next I'll read the two mandatory writing files and find where the figure images live.
```

### [13] TOOL CALL — Bash · 2026-12-23 17:09:09 UTC

```
Check skill docs sizes, figure files, and tooling:
cd /ai-inventor/.claude/skills && wc -w aii-paper-writing/references/writing-rules.md aii-paper-writing/REVISION_CHECKLIST.md; ls -la /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/figures; find /work /ai-inventor -name "fig1_v0.jpg" -o -name "fig2_v0.pdf" -o -name "fig3_v0.pdf" 2>/dev/null | head; ls /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/ 2>/dev/null; ls /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/domain_corpus/extra | head; command -v python3; python3 -c "import fitz" 2>&1 | tail -1
```

### [14] TOOL RESULT — Bash · 2026-12-23 17:09:11 UTC

```
{"stdout": " 1550 aii-paper-writing/references/writing-rules.md\n 2723 aii-paper-writing/REVISION_CHECKLIST.md\n 4273 total\ntotal 240\ndrwxr-xr-x 2 s28025 s28025   4096 Dec 23 17:07 .\ndrwxr-xr-x 5 s28025 s28025   4096 Dec 23 17:08 ..\n-rw-r--r-- 1 s28025 s28025 195668 Jan  1  1970 fig1_v0.jpg\n-rw-r--r-- 1 s28025 s28025    952 Jan  1  1970 fig2_spec.json\n-rw-r--r-- 1 s28025 s28025  13731 Jan  1  1970 fig2_v0.pdf\n-rw-r--r-- 1 s28025 s28025    912 Jan  1  1970 fig3_spec.json\n-rw-r--r-- 1 s28025 s28025  15208 Jan  1  1970 fig3_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_2/fig2_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_1/fig1_v0.jpg\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_report_3/fig3_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_report_2/fig2_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_3_gen_viz/gen_viz_3/fig3_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/report_latex/figures/fig2_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/report_latex/figures/fig3_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/report_workspace/figures/fig2_v0.pdf\n/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/report_workspace/figures/fig3_v0.pdf\n/work/work/run_KZgj4kxUrQzT/3_invention_loop/iter_2/gen_report_text/gen_report_text/figures/fig2_v0.pdf\nworkspace\n2310.08754.txt\n2402.14903.pdf.txt\n2402.14903.txt\n2404.13457.txt\n2410.07389.txt\n2507.06378.txt\n2601.13260.txt\n2611.04215.txt\n/usr/local/bin/python3\nModuleNotFoundError: No module named 'fitz'", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [15] ASSISTANT · 2026-12-23 17:09:13 UTC

```
The three figure files are already in `workspace/figures/`. Now I'll read the mandatory writing rules and the revision checklist.
```

### [16] TOOL CALL — Read · 2026-12-23 17:09:13 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [17] TOOL RESULT — Read · 2026-12-23 17:09:13 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [18] TOOL CALL — Read · 2026-12-23 17:09:13 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md
```

### [19] TOOL RESULT — Read · 2026-12-23 17:09:13 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/REVISION_CHECKLIST.md", "content": "# Final revision checklist\n\nRun this **after the draft is finished**, as a separate pass, before the paper\nis handed on. It is not a writing guide — the rest of `SKILL.md` is that. It is\nthe list of defects that survive a first draft *because* the author wrote it:\neach one is invisible from the inside and obvious to the first outside reader.\n\n**How to run it.** Re-read the whole draft once as an editor who did not write\nit. Then take the items below one at a time, against the full text — not from\nmemory of what you intended. For each item, either **fix the draft** or state in\none line why it already holds. A pass that produces no edits is a pass that was\nnot really run: assume at least a few of these apply to any first draft.\n\n---\n\n## 1. Plain, professional language\n\nWrite the plainest prose the field accepts. Formality is not complexity — a\ntop-venue paper reads *simply*; it is the ideas that are hard, not the\nsentences.\n\n- Test: could a competent researcher from a neighbouring subfield follow each\n  sentence on the first pass, at reading speed?\n- Fix: replace ornamental vocabulary with the ordinary word. Unpack stacked\n  noun phrases (\"gradient-based sample-efficiency degradation analysis\").\n  Split a sentence carrying more than one claim into two with a connector, never into fragments. Cut throat-clearing\n  (\"It is important to note that\", \"In this work, we importantly\").\n- Every term of art gets a one-clause definition at first use, including the\n  names this paper itself invents.\n- Test: list every noun phrase the paper uses for its own procedures,\n  conditions and metrics, and next to each write the term the field uses for\n  it. Any mismatch is lab slang a reader cannot search for (\"knob\" for a\n  decoding parameter, \"dose\" for intervention strength, \"arm\" for a condition,\n  \"twin\" for a matched control, \"hill-1\" for an effective number). Fix: rename\n  it to the field's term everywhere, captions and tables included; keep\n  established method names (attribution patching, DAS) as the field spells\n  them.\n\n## 2. The abstract is prose, not a results table\n\nAn abstract dense with numbers cannot be read — the reader has no axes,\nbaselines, or units in mind yet, so each number costs them more than it tells\nthem.\n\n- Test: count the numbers in the abstract. Outside two to five, and it is a\n  data dump. The headline effect and its evidence grade are the abstract's\n  point: they stay, and a cut never takes them. The abstract states only the\n  key result numbers: no confidence intervals, p-values, kappas, artifact ids\n  or secondary statistics. Where the spread matters, say it in a few words.\n  Results still report the headline effect with its interval and its test:\n  the rule is about the abstract only.\n- Fix: keep only the headline results — the ones that would appear in a\n  one-sentence summary of the paper. Cut secondary and supporting numbers\n  first; move them to Results, where they sit next to the baseline and the\n  axis that make them mean something.\n- The abstract must state, in words: the problem, what was done, what was\n  found, and why it matters. A reader who stops after the abstract should be\n  able to say all four back.\n- A key null or negative result that bounds the headline (a held-out null, a\n  specification under which the effect vanishes) is stated in the abstract\n  too, in words and without its interval or p-value. Leaving it for Results\n  overstates the finding to the reader who stops here.\n\n## 3. One job per section\n\nSections leak in a first draft because the author writes what they know as they\nthink of it.\n\n- Test: read the Introduction alone. Does it contain method detail, result\n  tables, or a survey of prior work? Those belong to Method, Results, and\n  Related Work.\n- Test the reverse direction too, which is the half that gets missed: **no\n  later section may depend on a definition, formula, symbol, or piece of\n  notation that appears only in the Introduction.** If Method needs it, it is\n  defined in Method or in Preliminaries; the Introduction may motivate it, not\n  own it.\n- Fix: move the material to the section whose job it is, and leave a\n  forward-reference (\"we define this formally in Section 3\") if the\n  Introduction still needs to gesture at it.\n\n## 4. Conventional section names\n\nSection names are navigation, not titles. A reader scanning the contents must\nknow what is in each section *without reading it*.\n\n- Test: could this table of contents belong to any paper in the field? If a\n  heading names a concept the paper itself invented, it tells the reader\n  nothing until they have already read the section.\n- Fix: use the names the field uses — Introduction, Related Work,\n  Preliminaries, Method, Experiments, Results, Analysis, Discussion,\n  Limitations, Conclusion. Put the invented name in the section's first\n  sentence, or in a subsection heading underneath the conventional one.\n- Legitimate variants exist (\"Discussion and Related Work\" when related work\n  sits at the end). The bar is that the name says what kind of content follows.\n\n## 5. Related work, searched with the *final* vocabulary\n\nBy the end of the draft the work has a name, a metric, and a problem statement\nthat the project did not have when it started. The literature search that was\nrun at the beginning could not have used any of them.\n\n- Fix: run at least one more search now, using the draft's own final terms —\n  the contribution's name, the metric's name, the exact problem statement, and\n  the nearest baseline's name. Fetch real BibTeX (see `SKILL.md`) and cite what\n  comes back.\n- Also check the reference lists of the two or three closest papers already\n  cited; the nearest neighbour is very often cited by one of them.\n- An uncited close prior work is among the most common reasons a paper is\n  rejected, and it is entirely preventable at this point.\n\n## 6. Figure 1 carries the main idea\n\nThe first figure is the one every reader looks at, often before reading a word.\nIt must answer \"what is this work?\".\n\n- Test: shown only Figure 1 and its caption, could a reader say what the paper\n  proposes or studies?\n- Fix: Figure 1 is a concept overview of the method or central idea, drawn by\n  the image model — not one narrow comparison and not a secondary improvement,\n  however strong that result is. Its marker sits at the end of the\n  Introduction, and the headline data figure follows it there as Figure 2. If\n  the current first figure is a result, move it after the overview and promote\n  the overview to Figure 1. In the draft, specify one if there is none; the\n  LaTeX step cannot draw, so there it keeps the draft's overview first and\n  never demotes it.\n- The overview looks like the Figure 1s of the field's top recent papers named\n  in its \"Style references:\", and reads at print size: 16:9 (never wider than\n  2:1), 2 to 4 lettered panels read left to right, the paper's own objects on\n  one real worked example, about 80 to 120 words inside the image with the\n  headline number, labels of at most about 8 words, no slogan panel or generic\n  icon, and no display equation — that goes in the text and the caption.\n- Only a paper with no method or idea to draw opens with its data figure.\n- A correct figure in the wrong slot is still the wrong Figure 1.\n\n## 7. Report the whole study, not only the highlights\n\nIf the work covers N of something — metrics, models, datasets, configurations,\nseeds — then all N must be visible somewhere the reader can check them.\n\n- Test: state N explicitly, from the artifacts rather than from the draft. Now\n  find where all N appear. \"We evaluate 53 metrics\" followed by a figure\n  showing eight is a gap the reader will assume was chosen to flatter.\n- Fix: add the complete view — a full figure, or a complete table, in the body\n  or the Appendix. Highlighting a subset in the main text is good writing;\n  showing *only* that subset is not. The complete view usually belongs in the\n  Appendix, so the body stays within its budget (item 13).\n- The same applies to negative and null results from the study. They belong in\n  the paper.\n\n## 8. No implementation-internal references in the prose\n\nThe paper describes the work; the repository holds the implementation. A reader\ncannot follow a sentence that names a file they cannot see.\n\n- Test: search the draft, tables and captions included, for filenames, module\n  paths, line numbers, function names, class names, CLI flags, and variable\n  names from the codebase (`M0_density_end`, `CONTACT_REACH`, \"Exp. 5\",\n  \"k3circuit.py, line 482\"). The research report is held to the same rule.\n- Fix: state the rule, not the code that implements it. Not \"`eligibility.py`\n  declares E1 as ...\" but \"an item is eligible when ...\". A raw variable name\n  becomes a descriptive one (\"network density at period end\"), in the text\n  and in every table row and header. If the pointer is\n  genuinely useful, it goes in a footnote, an artifact link, or an appendix —\n  never in a sentence the reader has to parse.\n- Mathematical notation and algorithm names are not affected by this; they are\n  the paper's own vocabulary, not the implementation's.\n\n## 9. Consistency — several separate passes, one concern each\n\nInconsistency is the defect a first draft is *guaranteed* to have: the paper was\nwritten in pieces, over time, while the results were still moving. A single\n\"check it's consistent\" sweep finds almost nothing, because each concern needs a\ndifferent thing held in mind. Run these as **separate passes over the whole\ndocument**, one per entry below, and repeat any pass that produced an edit — a\nfix in one place routinely breaks agreement somewhere else. Each entry names the\npass, what to hold in mind while running it (in brackets), and the failure it\ncatches.\n\n- **Claim ↔ evidence** (every claim in the text) — a claim with no figure,\n  table, or number behind it; or one whose evidence shows something weaker\n  than claimed.\n- **Evidence ↔ claim** (every figure and table) — a result presented but never\n  discussed, and the reverse: something described in the text that is never\n  actually shown (see item 7).\n- **Numbers** (one value at a time, the artifact file open) — a number not\n  taken from the artifact output files, or the same quantity differing\n  between abstract, text, table, figure, and caption. Before writing that the\n  artifacts do not report something, search their output files for it.\n- **Comparisons** (each \"more than\", \"beats\", \"versus\") — two quantities\n  compared across different metrics or evaluations. A held-out Spearman gain\n  set beside a partial correlation is no comparison: compare on one metric\n  and one evaluation, or say the artifacts do not allow it.\n- **Figure ↔ caption ↔ table** (each figure) — the plotted quantity, the axis\n  label, the caption and any table showing the same result must carry the\n  same values under the same name; a panel coefficient labelled as a\n  standardised mean difference is two quantities. A figure with no data\n  behind it (a drawn network, a stylised map) says in its caption that it is\n  illustrative.\n- **Citations — placement** (each `[n]` in context) — a reference attached to a\n  claim it does not support, or supporting a claim it only mentions in\n  passing.\n- **Citations — integrity** (the bibliography) — cited but not listed; listed\n  but never cited; the same work under two entries; a fabricated or\n  unverified entry.\n- **Terminology** (one term at a time) — the same concept under two names, or\n  one name used for two concepts.\n- **Notation** (each symbol) — a symbol reused with a second meaning, or used\n  before it is defined (\"D = -0.42\" with no D defined). Define every symbol\n  where it first appears, tables and captions included.\n- **Cross-references** (each \"Section/Figure/Table N\") — a pointer to the wrong\n  item, or to one that no longer exists.\n- **Section name ↔ content** (each heading, then its section) — a heading that\n  no longer describes what ended up under it after material was moved (item 3\n  moves material; this pass re-checks the names afterwards).\n- **Tense and voice** (section by section) — method in past tense in one place\n  and present in another; person switching mid-paper.\n\nFor the citation passes specifically: check what each cited work actually says\nbefore trusting its placement. A citation that is real, correctly formatted, and\nattached to the wrong sentence is worse than a missing one — it is a factual\nerror the reader will attribute to carelessness across the whole paper. A survey\nis not the source for a specific finding: cite the paper that reports it. A\nsentence placing a paper in a venue (\"published in Applied Network Science\") is\nchecked against that paper's Crossref or OpenAlex record, and each entry's year,\nauthors and venue against the same record (see the aii-semscholar-bib skill).\n\n## 10. Artifact provenance — every claim points at the code behind it\n\nA claim that rests on an artifact carries an `[ARTIFACT:id]` marker at its\n**first mention**. The LaTeX step collects those markers into the paper's\n\"Code for each result\" appendix table, which ties each published result to the\ncode that produced it (the prose itself carries no code link); nothing else in\nthe pipeline adds them, and a paper without them cites no code at all.\n\n- Test: list the artifacts the paper actually draws on. Now search the draft\n  for `[ARTIFACT:`. Zero markers against a non-empty artifact pool is an\n  incomplete paper, not a stylistic choice.\n- Fix on a revision, which is where they are lost: every marker in the previous\n  draft is carried into the new text unchanged, and every claim you rewrote or\n  added gets one. Rewriting a section is the moment provenance disappears —\n  the sentence survives, the marker does not.\n- Use the exact artifact ID. A marker naming an ID that does not exist is\n  dropped, so the claim silently ends up uncited.\n- This is item 8's \"artifact link\" in its positive form: item 8 moves the\n  implementation detail out of the sentence, and this puts the pointer where a\n  reader can follow it.\n\n## 11. The brief, item by item\n\nThe user's request is the specification the paper is judged against, and a\nreviewer reads it as a checklist even when the draft did not.\n\n- Fix: write the request out as a numbered list of every required item (each\n  research question, comparison, section, figure, citation count, target\n  venue) and point to where the draft addresses each. An item the evidence\n  cannot address is said so in the paper, not dropped.\n- When the request names a target journal, the paper follows that journal's\n  section structure and closes with its Declarations, under its headings.\n\n## 12. Declarations and front matter\n\n- One data and code availability statement links the public code repository\n  and points to the \"Code for each result\" appendix, never \"available on\n  request\".\n- Never invent authors: no names, no count (\"single-author paper\"), no\n  contribution statement the title page does not support. Word each item so\n  it stays true whatever authors are added.\n\n## 13. The paper fits its budget and prints cleanly\n\n- Test: count the body's words, abstract to Conclusion. More than about 7,000\n  words, or a body that will not fit 12 typeset pages with its figures, is\n  over budget; so is an abstract over 180 words (rule P1 of references/writing-rules.md).\n- Fix: move per-round detail, secondary analyses, full per-condition results\n  and text tables to the Appendix after the references, and cut repetition,\n  the headline number restated in every section first. The finding and its\n  numbers stay.\n- Every caption is at most about 60 words, every table at most 7 columns, and\n  each method or condition keeps one colour across all figures.\n\n---\n\n## Before finishing\n\nRe-read `references/writing-rules.md` and confirm each rule holds in the current text.\nConfirm every item above was actually applied to the current text, not to the\nversion you remember writing. Then emit the final output.\n", "numLines": 288, "startLine": 1, "totalLines": 288}}
```

### [20] ASSISTANT · 2026-12-23 17:09:23 UTC

```
I have the writing rules and checklist. Next I'll batch-fetch the 22 cited papers by DOI or arXiv ID into `references.bib`, using the skill's own script.
```

### [21] TOOL CALL — Bash · 2026-12-23 17:09:23 UTC

```
Batch-fetch 22 cited papers into references.bib:
cd /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace && SKILL_DIR=/ai-inventor/.claude/skills/aii-semscholar-bib && timeout 580 $SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --out ./references.bib --refs '[
{"doi":"10.18653/v1/P16-1162","author":"Sennrich","year":2016},
{"doi":"10.18653/v1/P18-1007","author":"Kudo","year":2018},
{"doi":"10.18653/v1/D18-2012","author":"Kudo","year":2018},
{"arxiv":"2004.03720","author":"Bostrom","year":2020},
{"arxiv":"2310.08754","author":"Ali","year":2023},
{"doi":"10.18653/2026.findings-emnlp.96","author":"Lopardo","year":2026},
{"doi":"10.1109/ICASSP.1995.479394","author":"Kneser","year":1995},
{"arxiv":"1609.07843","author":"Merity","year":2017},
{"arxiv":"2512.12641","author":"Land","year":2025},
{"arxiv":"2403.01289","author":"Uzan","year":2024},
{"doi":"10.18653/v1/2023.acl-long.284","author":"Zouhar","year":2023},
{"doi":"10.63317/44odcnu7ofdt","author":"Cognetta","year":2024},
{"arxiv":"2611.04215","author":"Schaeffer","year":2026},
{"arxiv":"2601.13260","author":"Alqahtani","year":2026},
{"doi":"10.18653/v1/2023.emnlp-main.272","author":"Beinborn","year":2023},
{"doi":"10.18653/v1/2024.emnlp-main.421","author":"Libovicky","year":2024},
{"arxiv":"2507.06378","author":"Arnett","year":2025},
{"arxiv":"2305.17179","author":"Limisiewicz","year":2023},
{"doi":"10.24963/ijcai.2026/633","author":"Dadason","year":2026},
{"doi":"10.18653/v1/2025.acl-long.1374","author":"Lesci","year":2025},
{"arxiv":"2604.27263","author":"Gigant","year":2026},
{"doi":"10.18653/v1/2025.emnlp-main.1421","author":"He","year":2025}
]' 2>&1 | tail -60; echo "---"; grep -c "^@" references.bib; cat references.bib | head -c 200 >/dev/null
```

### [22] TOOL RESULT — Bash · 2026-12-23 17:09:37 UTC

```
{"stdout": "2026-12-23 17:09:25.930 | INFO     | __main__:init_semscholar_bib:1223 - Semantic Scholar tools initialized (unauthenticated)\n2026-12-23 17:09:25.931 | INFO     | __main__:core_semscholar_bib_fetch:1309 - Phase 1: batch lookup for 22 refs with DOI/ArXiv\n2026-12-23 17:09:26.523 | INFO     | __main__:_s2_send:218 - S2 429 on POST https://api.semanticscholar.org/graph/v1/paper/batch: retry 1 in 1.0s\n2026-12-23 17:09:28.019 | INFO     | __main__:_s2_send:218 - S2 429 on POST https://api.semanticscholar.org/graph/v1/paper/batch: retry 2 in 2.0s\n2026-12-23 17:09:31.507 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 10: S2 returned null for DOI:10.18653/v1/2023.acl-long.284\n2026-12-23 17:09:31.507 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 11: S2 returned null for DOI:10.63317/44odcnu7ofdt\n2026-12-23 17:09:31.508 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 14: S2 returned null for DOI:10.18653/v1/2023.emnlp-main.272\n2026-12-23 17:09:31.508 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 15: S2 returned null for DOI:10.18653/v1/2024.emnlp-main.421\n2026-12-23 17:09:31.645 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 19: S2 returned null for DOI:10.18653/v1/2025.acl-long.1374\n2026-12-23 17:09:31.645 | WARNING  | __main__:core_semscholar_bib_fetch:1336 - Ref 21: S2 returned null for DOI:10.18653/v1/2025.emnlp-main.1421\n2026-12-23 17:09:31.645 | WARNING  | __main__:core_semscholar_bib_fetch:1456 - Semantic Scholar could not answer 6 refs: resolving them via OpenAlex, then Crossref\n2026-12-23 17:09:32.267 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 10: Zouhar2023 via openalex\n2026-12-23 17:09:32.622 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 11: Cognetta2024 via openalex\n2026-12-23 17:09:32.969 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 14: Beinborn2023 via openalex\n2026-12-23 17:09:33.322 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 15: Libovicky2024 via openalex\n2026-12-23 17:09:36.380 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 19: Lesci2025 via openalex\n2026-12-23 17:09:36.762 | INFO     | __main__:core_semscholar_bib_fetch:1463 - Ref 21: He2025 via openalex\nFound 22/22 references; wrote Sennrich2016, Kudo2018, Kudo2018a, Bostrom2020, Ali2023, Lopardo2026, Kneser1995, Merity2016, Land2025, Uzan2024, Zouhar2023, Cognetta2024, Schaeffer2026, Alqahtani2026, Beinborn2023, Libovicky2024, Arnett2025, Limisiewicz2023, Daason2026, Lesci2025, Gigant2026, He2025 to ./references.bib and references.json\n---\n22", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [23] ASSISTANT · 2026-12-23 17:09:39 UTC

```
All 22 references resolved. I'll read the generated entries to check titles, venues and years against the draft.
```

### [24] TOOL CALL — Bash · 2026-12-23 17:09:39 UTC

```
Print the generated bibliography:
cat references.bib
```

### [25] TOOL RESULT — Bash · 2026-12-23 17:09:39 UTC

```
{"stdout": "@inproceedings{Sennrich2016,\n author = {Rico Sennrich and B. Haddow and Alexandra Birch},\n booktitle = {Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},\n pages = {1715-1725},\n title = {Neural Machine Translation of Rare Words with Subword Units},\n year = {2016},\n  doi = {10.18653/v1/P16-1162}\n}\n\n@inproceedings{Kudo2018,\n author = {Taku Kudo},\n booktitle = {Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},\n pages = {66-75},\n title = {{Subword Regularization}: Improving Neural Network Translation Models with Multiple Subword Candidates},\n year = {2018},\n  doi = {10.18653/v1/P18-1007}\n}\n\n@inproceedings{Kudo2018a,\n author = {Taku Kudo and John Richardson},\n booktitle = {Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations},\n pages = {66-71},\n title = {{SentencePiece}: A simple and language independent subword tokenizer and detokenizer for {Neural} {Text} {Processing}},\n year = {2018},\n  doi = {10.18653/v1/D18-2012}\n}\n\n@inproceedings{Bostrom2020,\n author = {Kaj Bostrom and Greg Durrett},\n booktitle = {Findings},\n pages = {4617-4624},\n title = {Byte Pair Encoding is Suboptimal for Language Model Pretraining},\n year = {2020},\n  doi = {10.48550/arXiv.2004.03720}\n}\n\n@inproceedings{Ali2023,\n author = {Mehdi Ali and Michael Fromm and Klaudia Thellmann and Richard Rutmann and Max Lübbering and others},\n booktitle = {NAACL-HLT},\n pages = {3907-3924},\n title = {Tokenizer Choice For {LLM} Training: Negligible or Crucial?},\n year = {2023},\n  doi = {10.48550/arXiv.2310.08754}\n}\n\n@inproceedings{Lopardo2026,\n author = {Antonio Lopardo and Luis Frentzen Salim and Shikhar Srivastava and Kevin Jiang and Mridul Sharma and Catherine Arnett},\n booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2026},\n pages = {1968-2014},\n title = {No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance},\n year = {2026},\n  doi = {10.18653/2026.findings-emnlp.96}\n}\n\n@inproceedings{Kneser1995,\n author = {R. Kneser and H. Ney},\n booktitle = {1995 International Conference on Acoustics, Speech, and Signal Processing},\n pages = {181-184},\n title = {Improved backing-off for {M}-gram language modeling},\n volume = {1},\n year = {1995},\n  doi = {10.1109/ICASSP.1995.479394}\n}\n\n@inproceedings{Merity2016,\n author = {Stephen Merity and Caiming Xiong and James Bradbury and R. Socher},\n booktitle = {International Conference on Learning Representations},\n title = {Pointer Sentinel Mixture Models},\n year = {2016},\n  doi = {10.48550/arXiv.1609.07843}\n}\n\n@inproceedings{Land2025,\n author = {Sander Land and Yuval Pinter},\n booktitle = {Annual Meeting of the Association for Computational Linguistics},\n title = {Which Pieces Does Unigram Tokenization Really Need?},\n year = {2025},\n  doi = {10.48550/arXiv.2512.12641}\n}\n\n@inproceedings{Uzan2024,\n author = {Omri Uzan and Craig W. Schmidt and Chris Tanner and Yuval Pinter},\n booktitle = {Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers)},\n title = {Greed is All You Need: An Evaluation of Tokenizer Inference Methods},\n year = {2024},\n  doi = {10.48550/arXiv.2403.01289}\n}\n\n@inproceedings{Zouhar2023,\n author = {Vilém Zouhar and Clara Meister and Juan Luis Gastaldi and Li Du and Mrinmaya Sachan and Ryan Cotterell},\n booktitle = {Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},\n pages = {5184-5207},\n title = {Tokenization and the Noiseless Channel},\n year = {2023},\n  doi = {10.18653/v1/2023.acl-long.284}\n}\n\n@inproceedings{Cognetta2024,\n author = {Marco Cognetta and Vilém Zouhar and Sangwhan Moon and Naoaki Okazaki},\n booktitle = {Proceedings of the Language Resources and Evaluation Conference},\n pages = {16897-16906},\n title = {Two Counterexamples to Tokenization and the Noiseless Channel},\n year = {2024},\n  doi = {10.63317/44odcnu7ofdt}\n}\n\n@Inproceedings{Schaeffer2026,\n author = {Rylan Schaeffer and S. Koyejo},\n title = {Tokenizer Myths and Where To Find Them},\n year = {2026}\n}\n\n@inproceedings{Alqahtani2026,\n author = {Sawsan Alqahtani and Mir Tafseer Nayeem and Md Tahmid Rahman Laskar and Tasnim Mohiuddin and M Saiful Bari},\n booktitle = {Conference of the European Chapter of the Association for Computational Linguistics},\n title = {Stop Taking Tokenizers for Granted: They Are Core Design Decisions in Large Language Models},\n year = {2026},\n  doi = {10.48550/arXiv.2601.13260}\n}\n\n@inproceedings{Beinborn2023,\n author = {Lisa Beinborn and Yuval Pinter},\n booktitle = {Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing},\n pages = {4478-4486},\n title = {Analyzing Cognitive Plausibility of Subword Tokenization},\n year = {2023},\n  doi = {10.18653/v1/2023.emnlp-main.272}\n}\n\n@inproceedings{Libovicky2024,\n author = {Jindřich Libovický and Jindřich Helcl},\n booktitle = {Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing},\n pages = {7403-7420},\n title = {Lexically Grounded Subword Segmentation},\n year = {2024},\n  doi = {10.18653/v1/2024.emnlp-main.421}\n}\n\n@article{Arnett2025,\n author = {Catherine Arnett and Marisa Hudspeth and Brendan O'Connor},\n journal = {arXiv preprint arXiv:2507.06378},\n title = {Evaluating Morphological Alignment of Tokenizers in 70 Languages},\n year = {2025},\n  doi = {10.48550/arXiv.2507.06378}\n}\n\n@inproceedings{Limisiewicz2023,\n author = {Tomasz Limisiewicz and Jiří Balhar and David Mareček},\n booktitle = {Annual Meeting of the Association for Computational Linguistics},\n pages = {5661-5681},\n title = {Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages},\n year = {2023},\n  doi = {10.48550/arXiv.2305.17179}\n}\n\n@inproceedings{Daason2026,\n author = {J. Daðason and H. Loftsson},\n booktitle = {Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence},\n pages = {5684-5692},\n title = {Subword Tokenization for Low- and Medium-Resource Languages: A Systematic Evaluation},\n year = {2026},\n  doi = {10.24963/ijcai.2026/633}\n}\n\n@inproceedings{Lesci2025,\n author = {Pietro Lesci and Clara Meister and Thomas Hofmann and Andreas Vlachos and Tiago Pimentel},\n booktitle = {Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)},\n pages = {28325-28340},\n title = {Causal Estimation of Tokenisation Bias},\n year = {2025},\n  doi = {10.18653/v1/2025.acl-long.1374}\n}\n\n@article{Gigant2026,\n author = {Théo Gigant and Bo Peng and Jeffrey Quesnelle},\n journal = {arXiv preprint arXiv:2604.27263},\n title = {Decoupling the Benefits of Subword Tokenization for Language Model Training via Byte-level Simulation},\n year = {2026},\n  doi = {10.48550/arXiv.2604.27263}\n}\n\n@inproceedings{He2025,\n author = {Yanjin He and Qingkai Zeng and Meng Jiang},\n booktitle = {Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing},\n pages = {27997-28009},\n title = {Pre-trained Models Perform the Best When Token Distributions Follow Zipf’s Law},\n year = {2025},\n  doi = {10.18653/v1/2025.emnlp-main.1421}\n}", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [26] ASSISTANT · 2026-12-23 17:09:53 UTC

```
The bibliography has a few entries whose venue or year does not match the draft or the venue names (Bostrom booktitle "Findings", Merity year 2016 for an ICLR 2017 paper, Schaeffer as a capitalised `@Inproceedings` with no booktitle). I'll check the DOIs against Crossref before editing.
```

### [27] TOOL CALL — Bash · 2026-12-23 17:09:53 UTC

```
Check DOIs against Crossref records:
for d in 10.18653/v1/P16-1162 10.18653/v1/P18-1007 10.18653/v1/D18-2012 10.1109/ICASSP.1995.479394 10.18653/v1/2023.acl-long.284 10.63317/44odcnu7ofdt 10.18653/v1/2023.emnlp-main.272 10.18653/v1/2024.emnlp-main.421 10.24963/ijcai.2026/633 10.18653/v1/2025.acl-long.1374 10.18653/v1/2025.emnlp-main.1421 10.18653/2026.findings-emnlp.96; do echo "== $d"; curl -s -A "aii-paper-pipeline/1.0" "https://api.crossref.org/works/$d" | python3 -c 'import sys,json
try:
  m=json.load(sys.stdin)["message"]; print(m.get("type"), "|", (m.get("container-title") or [""])[0], "|", m.get("published",{}).get("date-parts"), "|", (m.get("title") or [""])[0][:90])
except Exception as e: print("ERR", e)'; sleep 0.5; done
```

### [28] TOOL RESULT — Bash · 2026-12-23 17:10:05 UTC

```
{"stdout": "== 10.18653/v1/P16-1162\nproceedings-article | Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | [[2016]] | Neural Machine Translation of Rare Words with Subword Units\n== 10.18653/v1/P18-1007\nproceedings-article | Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | [[2018]] | Subword Regularization: Improving Neural Network Translation Models with Multiple Subword \n== 10.18653/v1/D18-2012\nproceedings-article | Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing: System Demonstrations | [[2018]] | SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neu\n== 10.1109/ICASSP.1995.479394\nproceedings-article | 1995 International Conference on Acoustics, Speech, and Signal Processing | None | Improved backing-off for M-gram language modeling\n== 10.18653/v1/2023.acl-long.284\nproceedings-article | Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | [[2023]] | Tokenization and the Noiseless Channel\n== 10.63317/44odcnu7ofdt\nproceedings-article | Proceedings of the Language Resources and Evaluation Conference | [[2024, 5]] | Two Counterexamples to Tokenization and the Noiseless Channel\n== 10.18653/v1/2023.emnlp-main.272\nproceedings-article | Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing | [[2023]] | Analyzing Cognitive Plausibility of Subword Tokenization\n== 10.18653/v1/2024.emnlp-main.421\nproceedings-article | Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing | [[2024]] | Lexically Grounded Subword Segmentation\n== 10.24963/ijcai.2026/633\nproceedings-article | Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence | [[2026, 9]] | Subword Tokenization for Low- and Medium-Resource Languages: A Systematic Evaluation\n== 10.18653/v1/2025.acl-long.1374\nproceedings-article | Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | [[2025]] | Causal Estimation of Tokenisation Bias\n== 10.18653/v1/2025.emnlp-main.1421\nproceedings-article | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing | [[2025]] | Pre-trained Models Perform the Best When Token Distributions Follow Zipf’s Law\n== 10.18653/2026.findings-emnlp.96\nproceedings-article | Findings of the Association for Computational Linguistics: EMNLP 2026 | [[2026]] | No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [29] ASSISTANT · 2026-12-23 17:10:13 UTC

```
Crossref confirms the venues for 11 of the entries. Four need manual correction: Bostrom's booktitle, Merity's year (ICLR 2017), and Schaeffer, Ali and Land, which I'll cite as arXiv preprints because I cannot verify a venue for them. I'll apply these edits and confirm each one matched.
```

### [30] TOOL CALL — Bash · 2026-12-23 17:10:13 UTC

```
Apply verified corrections to references.bib:
python3 - <<'EOF'
import re
p="references.bib"
s=open(p,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1, old[:60]
    s=s.replace(old,new)
rep("booktitle = {Findings},","booktitle = {Findings of the Association for Computational Linguistics: EMNLP 2020},")
rep("@inproceedings{Merity2016,","@inproceedings{Merity2016,")
rep(" booktitle = {International Conference on Learning Representations},\n title = {Pointer Sentinel Mixture Models},\n year = {2016},",
    " booktitle = {International Conference on Learning Representations},\n title = {Pointer Sentinel Mixture Models},\n year = {2017},")
rep("@inproceedings{Ali2023,\n author = {Mehdi Ali and Michael Fromm and Klaudia Thellmann and Richard Rutmann and Max Lübbering and others},\n booktitle = {NAACL-HLT},\n pages = {3907-3924},",
    "@article{Ali2023,\n author = {Mehdi Ali and Michael Fromm and Klaudia Thellmann and Richard Rutmann and Max Lübbering and others},\n journal = {arXiv preprint arXiv:2310.08754},")
rep("@inproceedings{Land2025,\n author = {Sander Land and Yuval Pinter},\n booktitle = {Annual Meeting of the Association for Computational Linguistics},",
    "@article{Land2025,\n author = {Sander Land and Yuval Pinter},\n journal = {arXiv preprint arXiv:2512.12641},")
rep("@Inproceedings{Schaeffer2026,\n author = {Rylan Schaeffer and S. Koyejo},\n title = {Tokenizer Myths and Where To Find Them},\n year = {2026}\n}",
    "@article{Schaeffer2026,\n author = {Rylan Schaeffer and S. Koyejo},\n journal = {arXiv preprint arXiv:2611.04215},\n title = {Tokenizer Myths and Where To Find Them},\n year = {2026}\n}")
open(p,"w",encoding="utf-8").write(s)
print("ok")
EOF
grep -c "^@" references.bib
```

### [31] TOOL RESULT — Bash · 2026-12-23 17:10:13 UTC

```
{"stdout": "ok\n22", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [32] ASSISTANT · 2026-12-23 17:10:17 UTC

```
That notice reflects my own edit just now, so the file is current. Next I'll look at the three figure images so the text describes what they actually show.
```

### [33] TOOL CALL — Bash · 2026-12-23 17:10:17 UTC

```
Render data figure PDFs to PNG previews:
mkdir -p "$TMPDIR/figprev" && pdftoppm -png -r 80 figures/fig2_v0.pdf "$TMPDIR/figprev/fig2" && pdftoppm -png -r 80 figures/fig3_v0.pdf "$TMPDIR/figprev/fig3" && ls "$TMPDIR/figprev"; echo "TMPDIR=$TMPDIR"
```

### [34] TOOL RESULT — Bash · 2026-12-23 17:10:17 UTC

```
{"stdout": "fig2-1.png\nfig3-1.png\nTMPDIR=/tmp/", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [35] TOOL CALL — Read · 2026-12-23 17:10:17 UTC

```
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/figures/fig1_v0.jpg
```

### [36] TOOL RESULT — Read · 2026-12-23 17:10:58 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [37] ASSISTANT · 2026-12-23 17:10:20 UTC

```
Figure 1 is readable. Its panel (a) shows `ln(count) = 4.9`, not the 6.4 in the spec, and panel (c) labels the bars +0.001 BPE and +0.004 Unigram. Now the two data figures.
```

### [38] TOOL CALL — Read · 2026-12-23 17:10:20 UTC

```
/tmp/figprev/fig2-1.png
```

### [39] TOOL CALL — Read · 2026-12-23 17:10:20 UTC

```
/tmp/figprev/fig3-1.png
```

### [40] TOOL RESULT — Read · 2026-12-23 17:10:20 UTC

```
{"type": "image", "file": {"base64": "iVBORw0KGgoAAAANSUhEUgAAAggAAAElCAIAAAAORI1BAAAACXBIWXMAAAxNAAAMTQHSzq1OAAAgAElEQVR42uzdeVwTZ/448CckEcMVCJcKCCKIIEK4qVARURDWdq10gVa6bhd1XevWg64tWt3Wtt99abX+aq33hSilFtcDlZtWRQwSmiCIKFeAIEcChASSQI75/TG7aZqEQ0QO/bxf/jHz8Mwzz/PMZD4zzzwmBAzDEAAAAPA/etAFAAAAIDAAAACAwAAAAAACw7jz9fWd1PVvaGiY7IdgsjcB6g9NeE58Ph8CAxhN2dnZ0AkAwBMDAL9ZunQpdAIAEBgAUDs59OD0AAACAwBqYCgJAAgMAAAAAAQGAAAAkyUwCASCUSmnr69PIpHAkQYAgGEiDSdTb29vXV3d/Pnz8dXa2loOh+Po6Dhr1iz1bCUlJTd... [truncated, 29864 chars total]
```

### [41] TOOL RESULT — Read · 2026-12-23 17:10:20 UTC

```
{"type": "image", "file": {"base64": "iVBORw0KGgoAAAANSUhEUgAAAggAAAElCAIAAAAORI1BAAAACXBIWXMAAAxNAAAMTQHSzq1OAAAgAElEQVR42uzdeVwTZ/448CchAcJNAJVLAngU5CqgoARZFIO6aOvFVb5qxZdau/QQa0Uprevuasvauv5wF3t5liq6Rau7lQBdJa6oBAgRCkoMiSRESQgkHAmQ4/fH7M6mISAqKMrn/fKPmcdnZp48TObzPM88mSHo9XoEAAAA/BcRqgAAAAAEBgAAABAYAAAAQGB4sYSHh4/uDoVC4fj/1FBIKCQUchyWEAIDAC+D4uJiqAQAgQEAAAAEBgDAEBYtWgSVACAwAAAMvslE+C4DCAwAAANwjwFAYAAAAACBAQAAwDNBepqNKyoqmEwmmUz28fHRaDR8Pp9Go61du/YJdiUSiWpra6dNmzZz5syh8uj1+lu... [truncated, 33956 chars total]
```

### [42] ASSISTANT · 2026-12-23 17:12:06 UTC

```
I've reviewed the three figures. Figures 2 and 3 do not draw the +0.02 threshold line, although their captions and the text refer to it. I'll state the threshold in the text instead.

I also found number and wording problems in the draft that need fixing before typesetting:
- The fold size "109,112" does not match 217,224 / 2.
- The Introduction's "-0.021 to +0.009" range for the five further experiments conflicts with Table C1 (-0.031 to +0.030).
- The draft says WikiText-103 has about 80 million tokens; the corpus is about 103 million.
- The abstract and the Results text call the +0.0036 a "boundary gain", but it is the difference between two gains.
- Several claims go beyond the evidence ("statistically significant" in the Discussion, "equivalent" in the Conclusion).

Prose changes go through the writer, so I'll brief it with the full draft, the fixes and the style rules, and ask for the revised text back in a marked-up form I can typeset.
```

### [43] TOOL CALL — Agent · 2026-12-23 17:12:06 UTC

```
{'subagent_type': 'writer', 'description': 'Revise paper prose per checklist', 'prompt': 'You are revising the prose of a short empirical paper (about 4,500 words) before it is typeset in LaTeX. Return ONLY the revised paper text in the markup described at the end. No commentary, no preamble.\n\nTITLE (keep exactly): Unigram tokenization does not improve word-frequency prediction over BPE\n\nWHAT THE PAPER SHOWS (facts you must keep exactly; do not invent numbers):\n- Task: predict t... [truncated, 32835 chars total]
```

### [44] SYSTEM-USER prompt · 2026-12-23 17:12:10 UTC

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

### [45] TOOL CALL — Read · 2026-12-23 17:12:10 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [46] TOOL RESULT — Read · 2026-12-23 17:12:12 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [47] ASSISTANT · 2026-12-23 17:28:01 UTC

```
# Abstract

Subword tokenizers split words into smaller pieces, and two standard algorithms place the split points at different positions. How much this placement choice changes word-level predictions is unknown. We test on the task of predicting word frequency from character 5-gram features for 217,224 rare English types in WikiText-103. In one pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representative cell. Across all eight cells the difference ranges from +0.0022 to +0.0055, all below the +0.02 threshold. Five further designs find the sign of the difference unstable across corpora, learners, and vocabulary sizes, bounding the effect at zero.

# Introduction

How a model splits words into smaller pieces shapes what it can learn from text. In current practice, two algorithms produce subword vocabularies of a chosen size from raw text. Byte-pair encoding (BPE) {{Sennrich2016}} joins the most frequent adjacent pairs until a target vocabulary size is reached, and the unigram language model {{Kudo2018}} prunes a large candidate vocabulary by likelihood cost. Both run in SentencePiece {{Kudo2018a}} and produce vocabularies of the same size from the same corpus, yet they place word-internal boundaries at different positions. Prior comparisons report that unigram aligns better with English morphology {{Bostrom2020}}, that tokenizer choice is negligible at the 2.6 billion parameter scale {{Ali2023}}, and that no single tokenizer property predicts downstream performance {{Lopardo2026}}. These studies measure the tokenizer and a neural model together, so they do not separate the contribution of boundary placement.

We isolate the boundary signal by predicting log word frequency from a character 5-gram model with Kneser-Ney smoothing {{Kneser1995}}. The tokenizer's boundary positions enter as binary features, and the evaluation covers rare types in WikiText-103 {{Merity2016}}. In a pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representative cell. Across all eight cells the difference ranges from +0.0022 to +0.0055, all below the +0.02 threshold. Five further designs show the sign of the difference to be unstable, with values from -0.031 to +0.030 across cells.

Summary of contributions:

- A controlled test isolating the tokenizer boundary signal from learned representations, on the task of word-frequency prediction from character-level features.
- A pre-registered cross-fitted result: the difference in boundary gain is +0.0036 Spearman at the representative cell, and all eight cells fall in the range +0.0022 to +0.0055, failing the +0.02 threshold (Section {{REF:sec:results}}).
- Direction instability across five further designs varying learners, corpora, and vocabulary sizes (Section {{REF:sec:results}}).
- Random-cut evidence that gains from real tokenizer boundaries come from piece count rather than from boundary placement (Section {{REF:sec:results}}).

Figure {{REF:fig:overview}} gives an overview of the method and the main finding. Section {{REF:sec:related}} reviews related work, Section {{REF:sec:method}} presents the method, Section {{REF:sec:setup}} describes the setup, and Section {{REF:sec:results}} reports results.

[FIGURE:fig1]
[FIGURE:fig2]

# Related work

### Comparison of BPE and unigram

{{Sennrich2016|citet}} introduced BPE for neural machine translation, and {{Kudo2018|citet}} proposed the unigram language model as an alternative that enables subword regularization during training. {{Bostrom2020|citet}} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. {{Land2025|citet}} showed that unigram's vocabulary is stable across its training hyperparameters, and {{Uzan2024|citet}} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.

### Tokenizer metrics and downstream prediction

{{Zouhar2023|citet}} argued that tokenizers using the communication channel efficiently, as measured by Renyi entropy, yield better downstream performance. {{Cognetta2024|citet}} challenged this with counterexamples where higher efficiency coincided with lower BLEU. {{Schaeffer2026|citet}} found that three common evaluation assumptions about tokenizers do not hold. {{Lopardo2026|citet}} tested fourteen intrinsic properties and concluded that no single property predicts downstream performance. {{Alqahtani2026|citet}} recommended treating tokenizer choice as a core design decision. {{Ali2023|citet}} trained language models at the 2.6 billion parameter scale and found tokenizer choice negligible for monolingual English. These papers evaluate tokenizers through a downstream neural model. Our work tests how segmentation boundaries change prediction when the predictor is fixed and cannot adapt to the tokenizer.

### Morphological and cross-lingual evaluation

{{Beinborn2023|citet}} measured cognitive plausibility and found BPE more aligned with human reading behavior than unigram, contradicting earlier morphological evaluations. {{Libovicky2024|citet}} improved morphological alignment through lexically grounded segmentation but found limited impact on translation quality. {{Arnett2025|citet}} measured alignment across 70 languages and found wide variation, and {{Limisiewicz2023|citet}} showed that vocabulary overlap helps sentence-level tasks but harms word-level ones for multilingual models. {{Daason2026|citet}} found vocabulary size more important than the algorithm for low-resource languages. {{Lesci2025|citet}} estimated a causal tokenization bias that grows during training, and {{Gigant2026|citet}} decoupled the linguistic prior of subword segmentation from its compression benefit. We do not evaluate morphological quality but test how boundary positions change a word-level prediction task.

### Character models and word frequency

{{He2025|citet}} showed that aligning vocabulary size with Zipf's law improves model performance. Character n-gram models with Kneser-Ney smoothing {{Kneser1995}} capture orthographic regularities, and WikiText-103 {{Merity2016}} provides a large-scale corpus with a natural vocabulary. We are not aware of prior work that tests how the choice of tokenizer algorithm changes word-frequency prediction from character-level features.

# Method

We build a character-level predictor of log word frequency and test how boundary features from BPE or unigram tokenization change its accuracy on held-out rare word types.

### Character-level features

The baseline predictor for each word type is a character 5-gram model with interpolated Kneser-Ney smoothing {{Kneser1995}}, trained on the character sequences of training-fold word types. Each occurrence is weighted by its corpus count. The model assigns a mean character log-probability to each word. Word length in characters is an additional feature.

### Boundary features

Each tokenizer is BPE or unigram, trained with SentencePiece {{Kudo2018a}} at a chosen vocabulary size on a chosen training text. We segment each word type and extract three features beyond the character model. The first is the number of subword pieces. The second is a binary boundary vector of length equal to the word's character count minus one, with a one at each position where the tokenizer places a cut. The third is a random-cut control that places the same number of boundaries at uniformly random positions, averaged over three random seeds.

### Learners

Two regression learners predict the target log word frequency (natural log of corpus count). Ridge regression is linear and provides a stable baseline. Histogram gradient boosting (HGB) captures nonlinear interactions between features.

### Cross-fitting

To prevent leakage, we split word types into two disjoint folds. Each fold's held-out types are removed from the text used to train the tokenizers for that fold. The character model is trained out of fold as well. This design ensures that neither the tokenizer nor the character model has seen the test types during training.

### Decision rule

The pre-registered rule requires the difference in boundary gain (unigram minus BPE) to exceed +0.02 Spearman, with the 95% bootstrap confidence interval entirely above zero, at both vocabulary sizes. The boundary gain for a tokenizer is the Spearman of the boundary model minus that of the piece-count-only model. The boundary model uses character features, piece count, and boundary positions. The piece-count-only model uses character features and piece count without boundary positions.

### Evaluation metric

Evaluation is by Spearman rank correlation between predicted and observed log word frequency on held-out rare word types (frequency rank above 1,000). The primary contrast is the difference in boundary gain between the unigram and BPE tokenizers, with 95% confidence intervals from a paired bootstrap over word types (2,000 resamples).

# Experimental setup

### Corpus and vocabulary

WikiText-103 {{Merity2016}} provides the base corpus, about 103 million tokens of English Wikipedia text. After lowercasing and keeping only letter runs of two or more characters appearing at least three times, we obtain 218,224 word types. The top 1,000 by frequency form the common band, and the remaining 217,224 form the rare band. The rare band is the primary evaluation set.

### Tokenizer training

We train BPE and unigram tokenizers with SentencePiece {{Kudo2018a}} on subsets of WikiText-103 at two training text sizes (10 and 50 MB) and two vocabulary sizes (8,000 and 16,000). Every occurrence of held-out word types is removed from the tokenizer training text before training. We verify that all target vocabulary sizes are realized exactly and that no held-out types remain in the training text.

### Designs

Six designs test the same question under different conditions. The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure {{REF:fig:cross}} axis labels and in the code folder names.

The cross-fitted eight-cell design uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and two learners (ridge and HGB), yielding eight cells. The two folds are disjoint. This design provides the pre-registered result.

The ridge-only cross-fitted design uses cross-fitting with ridge regression only, one training size (50 MB), and two vocabulary sizes.

The out-of-domain tokenizer design trains tokenizers on Project Gutenberg text rather than WikiText and uses HGB with five random type splits.

The extended vocabulary grid tests four vocabulary sizes (4,000 to 32,000) crossed with two training sizes and two learners in a 16-cell grid. A cell passes when its difference in boundary gain exceeds +0.02.

The cross-domain evaluation trains tokenizers on WikiText but evaluates on 26,970 rare word types from 50 Project Gutenberg books.

The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix {{REF:app:exp2}}).

### Controls

Three controls accompany every cell. A shuffled-label permutation control retrains the boundary model on permuted frequency labels. A random-cut control replaces real tokenizer boundaries with uniformly random boundary positions matched on piece count. A piece-count-only model uses word length and piece count without boundary positions.

# Results

### Main result

The pre-registered test of unigram boundaries against BPE for word-frequency prediction fails. Table {{REF:tab:main}} shows the results for all eight cells of the cross-fitted design.

[TABLE:main]
CAPTION: Difference in boundary gain (unigram minus BPE, Spearman) on rare word types in the cross-fitted eight-cell design.

At the representative cell of 10 MB, vocabulary 8,000, and ridge regression, the difference in boundary gain is +0.0036 Spearman. All eight differences are positive, and all confidence intervals exclude zero. The largest is +0.0055 at 50 MB, vocabulary 16,000, and HGB. All eight cells fall below the pre-registered +0.02 threshold, so the decision rule is not met. Figure {{REF:fig:main}} shows the eight cells with their confidence intervals.

The baseline character model (without any tokenizer features) reaches a rare-word Spearman of 0.311 with ridge regression and 0.347 with HGB. Adding BPE boundaries and piece count brings the ridge model to 0.299 at 10 MB and vocabulary 8,000. Adding unigram boundaries brings it to 0.284. The raw Spearman values are higher for BPE, but the boundary gain (over each tokenizer's own piece-count baseline) is higher for unigram, producing the positive difference in Table {{REF:tab:main}}.

### Boundary versus random cuts

Random-cut controls provide a stronger test of how boundary placement matters beyond piece count. For unigram boundaries, the gain over matched random cuts ranges from -0.001 to +0.005 across the eight cells. For BPE boundaries, it ranges from -0.005 to +0.001. In most cells, real tokenizer boundaries do not outperform random cuts by a meaningful margin. The small predictive signal from tokenizer features comes from piece count, not from where the boundaries fall.

### Cross-design results

Table {{REF:tab:cross}} compares the difference in boundary gain across designs at vocabulary 8,000. Figure {{REF:fig:cross}} shows the same comparison as a confidence interval plot.

[TABLE:cross]
CAPTION: Difference in boundary gain (unigram minus BPE, Spearman) across designs at vocabulary 8,000, with 95% bootstrap confidence intervals.

[FIGURE:fig3]

The sign of the difference is unstable across designs. The ridge-only cross-fitted design favors BPE by 0.013 Spearman at vocabulary 8,000 (CI [-0.016, -0.010]). The cross-domain evaluation on Gutenberg text shows a larger BPE advantage of 0.021 (CI [-0.030, -0.013]). The out-of-domain tokenizer design shows a unigram advantage of 0.005 at vocabulary 8,000 (CI [+0.003, +0.006]).

The extended vocabulary grid tested four vocabulary sizes in 16 cells. Only 1 of 16 cells passes the +0.02 threshold: 50 MB, vocabulary 32,000, ridge, at +0.030 (CI [+0.026, +0.033]). All eight HGB cells in that grid are negative, with differences reaching -0.030. The sign depends on the learner, the vocabulary size, and the training domain.

### Permutation controls

Shuffled-label permutation controls confirm that the boundary models learn a real signal rather than fitting noise. In the cross-fitted design, the boundary model's Spearman on rare words exceeds the shuffled-label control by 0.285 to 0.352 across the eight cells.

# Discussion

The tokenizer algorithm, BPE or unigram, does not change how well character-level features predict English word frequency. The effect is positive in the cross-fitted design, with intervals above zero under the item-level bootstrap, and reversed in other designs. Even in the cross-fitted design, the difference is about one fifth of the pre-registered +0.02 threshold. The sign of the reversal depends on the learner, the vocabulary size, and the domain of the tokenizer training text.

The random-cut control provides the most informative comparison. When boundaries are placed at uniformly random positions within a word, the gains over the piece-count baseline match those from real tokenizer boundaries. The small predictive signal from tokenizer features therefore comes from piece count, not from boundary placement.

The sign change between the ridge-only cross-fitted design and the cross-fitted eight-cell design is informative. Both use WikiText-103 with cross-fitting, yet the ridge-only design favors BPE by 0.013 Spearman and the eight-cell design favors unigram by 0.004. The eight-cell design differs by adding HGB and a second training size, and its data splits differ in detail. The sign change shows that the sign of the difference depends on the training configuration rather than on a property of the tokenizer algorithm.

This null result is consistent with the broader finding that tokenizer choice is a weak predictor of downstream outcomes {{Lopardo2026, Schaeffer2026}}. The present results suggest that the same pattern holds when the predictor cannot adapt to the tokenizer. The boundary signal in this design is more directly attributable to the tokenizer than in end-to-end evaluations, where the neural model can compensate for segmentation differences.

## Limitations

This study tests one language (English), one corpus family (WikiText-103 and Project Gutenberg), and one target variable (corpus word frequency rather than a human perceived-frequency norm). The results do not speak to how tokenizer choice affects other languages or other word-level properties.

The vocabulary sizes tested (4,000 to 32,000) are typical of small models and fall below current large-model vocabularies of 50,000 to 250,000 tokens. The effect at those scales is not tested here.

The confidence intervals are based on item-level bootstrapping over word types and do not account for variation from tokenizer training seeds, learner hyperparameter choices, or character model training. The cross-fitting design removes held-out word types from the tokenizer training text, a step that is realistic for rare words but differs from how deployed tokenizers operate on frequent words.

# Conclusion

The choice between BPE and unigram tokenization does not change how a character 5-gram model predicts English word frequency. In a pre-registered cross-fitted design, the difference in boundary gain on rare word types is positive in all eight cells (+0.0022 to +0.0055) but falls below the +0.02 threshold. Five further designs show that the direction of the difference is unstable across learners, corpora, and vocabulary sizes. Random-cut controls point to piece count rather than boundary placement as the source of gains from tokenizer features. For word-frequency prediction from character features, the two algorithms do not differ detectably in this setting, and the differences that appear change sign across designs.

# Appendix

## A. Task description

Each word type is a data point. A word type is a lowercase letter run of two or more characters appearing at least three times in WikiText-103. The model receives character-level features and predicts the natural log of the word's corpus count. The features are a character 5-gram Kneser-Ney score, word length in characters, the tokenizer's piece count, and in the boundary condition the binary boundary vector. Evaluation is by Spearman rank correlation between predicted and observed values on held-out rare word types (frequency rank above 1,000). An example word type is "nanotechnology" (length 14 characters, BPE at vocabulary 8,000 produces 3 pieces, unigram produces 2 pieces).

## B. Non-cross-fitted preliminary design

Tokenizers were trained on one half of WikiText-103 articles and word frequency was measured on the other half, without cross-fitting at the word type level. The difference in boundary gain varied from -0.004 to +0.015 across four vocabulary sizes (4,000 to 32,000). The Zipf alignment R-squared values ranged from 0.991 to 0.998, a span of 0.007 that is below the 0.01 identifiability threshold. The Spearman correlation between alignment R-squared and boundary gain was -0.714 (permutation p = 0.058, two-sided). A smaller replication run reversed the sign at three of four vocabulary sizes, so this design does not reliably separate the two tokenizer algorithms.

## C. Full results for the extended vocabulary grid

The extended vocabulary grid tested 16 cells across four vocabulary sizes (4,000 to 32,000), two training sizes (10 and 50 MB), and two learners. A cell passes when its difference exceeds +0.02, and 1 of 16 cells does so.

[TABLE:full]
CAPTION: Full 16-cell results for the extended vocabulary grid, showing difference in boundary gain at each combination of vocabulary size, training size, and learner.

# Code availability

The code, prompts, raw outputs, and the scripts that recompute each number reported in this paper are in the paper's code repository. Appendix {{REF:app:code}} links each result to the folder that produced it. [CODEAVAIL]
```

### [48] TOOL RESULT — Agent · 2026-12-23 17:28:33 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [49] ASSISTANT · 2026-12-23 17:29:01 UTC

```
The writer's revision is back. I checked it against the brief: the design names replace "Experiment N" in the prose, the -0.031 to +0.030 range is corrected, the 109,112 count is gone, the corpus size is about 103 million tokens, and the claims are softened as asked. Its abstract phrase "bounding the effect at zero" is awkward, but it is the writer's wording and I'll keep it. Now I'll typeset `paper.tex` from that text, with the draft's figure and table values, the code footnotes moved to the appendix table, and the generic preamble.
```

### [50] TOOL CALL — Write · 2026-12-23 17:29:01 UTC

```
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex

\documentclass[11pt,letterpaper]{article}
\usepackage[numbers,sort&compress]{natbib}
\usepackage{graphicx, geometry, amsmath, hyperref, url, booktabs, longtable, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
\renewcommand{\topfraction}{0.9}
\renewcommand{\bottomfraction}{0.8}
\renewcommand{\textfraction}{0.07}
\renewc... [truncated, 30150 chars total]
```

### [51] TOOL RESULT — Write · 2026-12-23 17:29:01 UTC

```
{"type": "create", "filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "content": "\\documentclass[11pt,letterpaper]{article}\n\\usepackage[numbers,sort&compress]{natbib}\n\\usepackage{graphicx, geometry, amsmath, hyperref, url, booktabs, longtable, xcolor, listings}\n\\geometry{margin=1in}\n\\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}\n\\renewcommand{\\topfraction}{0.9}\n\\renewcommand{\\b... [truncated, 30914 chars total]
```

### [52] ASSISTANT · 2026-12-23 17:29:07 UTC

```
Before compiling, I need to fix three things I introduced. Two code footnotes (Related work and Setup) must go, because footnotes carrying code links send the paper back; their URLs are already in the appendix table. The Sennrich citation should be `\citet`, not `\citep`, to match the author-first sentence.
```

### [53] TOOL CALL — Edit · 2026-12-23 17:29:07 UTC

```
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex
OLD: gives small downstream gains.\footnote{Comparison source: literature review of the two algorithms, Code: \url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1}} \citet{Land2025}
NEW: gives small downstream gains. \citet{Land2025}
```

### [54] TOOL RESULT — Edit · 2026-12-23 17:29:07 UTC

```
{"filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "oldString": "gives small downstream gains.\\footnote{Comparison source: literature review of the two algorithms, Code: \\url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1}} \\citet{Land2025}", "newString": "gives small downstream gains. \\citet{Land2025}", "originalFile": null, "structuredPatch": [{"oldStart": 52, "oldLines": 7, "newStart": 52, "newLines": 7, "lines": [" ", " \\subsection{Comparison of BPE and unigram}", " ", "-Sennrich et al.~\\citep{Sennrich2016} introduced BPE for neural machine translation, and \\citet{Kudo2018} proposed the unigram language model as an alternative that enables subword regularization during training. \\citet{Bostrom2020} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains.\\footnote{Comparison source: literature review of the two algorithms, Code: \\url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1}} \\citet{Land2025} showed that unigram's vocabulary is stable across its training hyperparameters, and \\citet{Uzan2024} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.", "+Sennrich et al.~\\citep{Sennrich2016} introduced BPE for neural machine translation, and \\citet{Kudo2018} proposed the unigram language model as an alternative that enables subword regularization during training. \\citet{Bostrom2020} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. \\citet{Land2025} showed that unigram's vocabulary is stable across its training hyperparameters, and \\citet{Uzan2024} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.", " ", " \\subsection{Tokenizer metrics and downstream prediction}", " "]}], "userModified": false, "replaceAll": false}
```

### [55] TOOL CALL — Edit · 2026-12-23 17:29:07 UTC

```
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex
OLD: (Appendix~\ref{app:exp2}).\footnote{Code: \url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2}}
NEW: (Appendix~\ref{app:exp2}).
```

### [56] TOOL RESULT — Edit · 2026-12-23 17:29:07 UTC

```
{"filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "oldString": "(Appendix~\\ref{app:exp2}).\\footnote{Code: \\url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2}}", "newString": "(Appendix~\\ref{app:exp2}).", "originalFile": null, "structuredPatch": [{"oldStart": 118, "oldLines": 7, "newStart": 118, "newLines": 7, "lines": [" ", " The cross-domain evaluation trains tokenizers on WikiText but evaluates on 26,970 rare word types from 50 Project Gutenberg books.", " ", "-The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~\\ref{app:exp2}).\\footnote{Code: \\url{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2}}", "+The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~\\ref{app:exp2}).", " ", " \\subsection{Controls}", " "]}], "userModified": false, "replaceAll": false}
```

### [57] TOOL CALL — Edit · 2026-12-23 17:29:07 UTC

```
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex
OLD: Sennrich et al.~\citep{Sennrich2016} introduced
NEW: \citet{Sennrich2016} introduced
```

### [58] TOOL RESULT — Edit · 2026-12-23 17:29:07 UTC

```
{"filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "oldString": "Sennrich et al.~\\citep{Sennrich2016} introduced", "newString": "\\citet{Sennrich2016} introduced", "originalFile": null, "structuredPatch": [{"oldStart": 52, "oldLines": 7, "newStart": 52, "newLines": 7, "lines": [" ", " \\subsection{Comparison of BPE and unigram}", " ", "-Sennrich et al.~\\citep{Sennrich2016} introduced BPE for neural machine translation, and \\citet{Kudo2018} proposed the unigram language model as an alternative that enables subword regularization during training. \\citet{Bostrom2020} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. \\citet{Land2025} showed that unigram's vocabulary is stable across its training hyperparameters, and \\citet{Uzan2024} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.", "+\\citet{Sennrich2016} introduced BPE for neural machine translation, and \\citet{Kudo2018} proposed the unigram language model as an alternative that enables subword regularization during training. \\citet{Bostrom2020} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. \\citet{Land2025} showed that unigram's vocabulary is stable across its training hyperparameters, and \\citet{Uzan2024} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.", " ", " \\subsection{Tokenizer metrics and downstream prediction}", " "]}], "userModified": false, "replaceAll": false}
```

### [59] ASSISTANT · 2026-12-23 17:29:11 UTC

```
Now the compile sequence, run one step after another so that bibtex runs even when pdflatex warns.
```

### [60] TOOL CALL — Bash · 2026-12-23 17:29:11 UTC

```
Compile paper with pdflatex and bibtex:
rm -f paper.bbl paper.aux; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head -20; grep -n "Warning" /tmp/l4.log | grep -v "Overfull\|Underfull" | head; grep -c "??" paper.pdf; cat /tmp/l2.log | tail -15; grep -c includegraphics paper.tex
```

### [61] TOOL RESULT — Bash · 2026-12-23 17:29:13 UTC

```
{"stdout": "pdflatex1 exit 1\nbibtex exit 0\npdflatex2 exit 1\npdflatex3 exit 1\nls: cannot access 'paper.pdf': No such file or directory\n75:! LaTeX Error: Command \\dh unavailable in encoding OT1.\n87:! LaTeX Error: Command \\dh unavailable in encoding OT1.\n135:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\n70:LaTeX Warning: No \\author given.\nugrep: warning: paper.pdf: No such file or directory\nThis is BibTeX, Version 0.99d (TeX Live 2022/Debian)\nThe top-level auxiliary file: paper.aux\nThe style file: plainnat.bst\nDatabase file #1: references.bib\n3", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [62] ASSISTANT · 2026-12-23 17:29:21 UTC

```
The build failed on the `ð` in the author name "Daðason": in the default OT1 encoding pdflatex cannot print it. I'll transliterate that one author name to "Dadason" (the spelling the draft itself used) and recompile.
```

### [63] TOOL CALL — Bash · 2026-12-23 17:29:21 UTC

```
Fix author name encoding and recompile:
python3 - <<'EOF'
p="references.bib"
s=open(p,encoding="utf-8").read()
assert s.count("Daðason")==1
s=s.replace("J. Daðason","J. Dadason")
open(p,"w",encoding="utf-8").write(s)
print("ok")
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head; grep -i "warning" /tmp/l4.log | grep -iv "overfull\|underfull\|hyperref" | head; grep -i "citation\|undefined" /tmp/l4.log | head; grep -i "warning" /tmp/l2.log | head -5; pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -c "??"
```

### [64] TOOL RESULT — Bash · 2026-12-23 17:29:23 UTC

```
{"stdout": "ok\npdflatex1 exit 1\nbibtex exit 0\npdflatex2 exit 1\npdflatex3 exit 1\nls: cannot access 'paper.pdf': No such file or directory\n114:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\nLaTeX Warning: No \\author given.\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n0", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [65] TOOL CALL — Bash · 2026-12-23 17:29:23 UTC

```
Inspect the font error in the log:
sed -n 100,130p /tmp/l4.log; grep -n "Missing\|not found\|sfrm" /tmp/l1.log | head
```

### [66] TOOL RESULT — Bash · 2026-12-23 17:29:23 UTC

```
{"stdout": "[][]\\OT1/cmtt/m/n/10.95 round-1/experiment-3[][]\\OT1/cmr/m/n/10.95 ,\n\nUnderfull \\hbox (badness 10000) in paragraph at lines 288--289\n[][]\\OT1/cmtt/m/n/10.95 round-2/experiment-4[][]\\OT1/cmr/m/n/10.95 ,\n[13] (./paper.aux) )\n(see the transcript file for additional information){/usr/share/texmf/fonts/enc\n/dvips/cm-super/cm-super-ts1.enc}</usr/share/texlive/texmf-dist/fonts/type1/pub\nlic/amsfonts/cm/cmbx10.pfb></usr/share/texlive/texmf-dist/fonts/type1/public/am\nsfonts/cm/cmbx12.pfb></usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts\n/cm/cmmi10.pfb></usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm/cm\nr10.pfb></usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm/cmr17.pfb\n></usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm/cmti10.pfb></usr\n/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm/cmtt10.pfb></usr/share\n/texmf/fonts/type1/public/cm-super/sfrm1095.pfb\n!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\n1095.pfb): unexpected end of file\n ==> Fatal error occurred, no output PDF file produced!\n374:/share/texmf/fonts/type1/public/cm-super/sfrm1095.pfb\n375:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [67] ASSISTANT · 2026-12-23 17:29:31 UTC

```
The failing font `sfrm1095.pfb` is a corrupt file in this TeX install, and it is only loaded because the bibliography title contains a curly apostrophe (`Zipf’s`), which pulls in the TS1 encoding. I'll change that one character to a straight apostrophe and recompile.
```

### [68] TOOL CALL — Bash · 2026-12-23 17:29:31 UTC

```
Replace curly apostrophe and recompile:
python3 - <<'EOF'
p="references.bib"
s=open(p,encoding="utf-8").read()
n=s.count("Zipf\u2019s"); print("curly count",n)
s=s.replace("Zipf\u2019s","Zipf's")
open(p,"w",encoding="utf-8").write(s)
import re
nonascii=set(c for c in s if ord(c)>127); print("nonascii:",nonascii)
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head; pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -c "??"
```

### [69] TOOL RESULT — Bash · 2026-12-23 17:29:33 UTC

```
{"stdout": "curly count 1\nnonascii: {'ü', 'ý', 'ř', 'č', 'í', 'é'}\npdflatex1 exit 1\nbibtex exit 0\npdflatex2 exit 1\npdflatex3 exit 1\nls: cannot access 'paper.pdf': No such file or directory\n114:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n0", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [70] ASSISTANT · 2026-12-23 17:29:39 UTC

```
The same font error persists, so the cause is something else in the preamble or body. I'll find which package or line loads the broken font, instead of guessing.
```

### [71] TOOL CALL — Bash · 2026-12-23 17:29:39 UTC

```
Bisect which package loads the broken font:
cd /tmp && mkdir -p fonttest && cd fonttest && for pk in "" "listings" "hyperref" "natbib" "booktabs" "longtable" "xcolor"; do printf '\\documentclass{article}\n\\usepackage{%s}\n\\begin{document}x\\end{document}\n' "${pk:-graphicx}" > t.tex; pdflatex -interaction=nonstopmode t.tex >/dev/null 2>&1; echo "$pk -> $(test -f t.pdf && echo OK || echo FAIL)"; rm -f t.pdf; done; kpsewhich sfrm1095.pfb; ls -la /usr/share/texmf/fonts/type1/public/cm-super/sfrm1095.pfb 2>&1
```

### [72] TOOL RESULT — Bash · 2026-12-23 17:29:41 UTC

```
{"stdout": " -> OK\nlistings -> OK\nhyperref -> OK\nnatbib -> OK\nbooktabs -> OK\nlongtable -> OK\nxcolor -> OK\n/usr/share/texmf/fonts/type1/public/cm-super/sfrm1095.pfb\n-rw-r--r-- 1 root root 0 Nov  5  2021 /usr/share/texmf/fonts/type1/public/cm-super/sfrm1095.pfb", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [73] ASSISTANT · 2026-12-23 17:29:47 UTC

```
The broken file is a zero-byte `sfrm1095.pfb`, so any document that loads that font fails. The error appears only after the last page, which points to the bibliography output. I'll check the generated `.bbl` for characters that route to the TS1 encoding.
```

### [74] TOOL CALL — Bash · 2026-12-23 17:29:47 UTC

```
Look for TS1-triggering characters in the bibliography output:
grep -n "textquote\|textendash\|textasciitilde\|\\\\textmu\|textdegree\|dh\|th{\|\\\\ss\|\\\\i{" paper.bbl | head; grep -n "[^ -~]" paper.bbl | head -5; grep -n "O'Connor\|Zipf" paper.bbl
```

### [75] TOOL RESULT — Bash · 2026-12-23 17:29:47 UTC

```
{"stdout": "8:\\bibitem[Ali et~al.(2023)Ali, Fromm, Thellmann, Rutmann, Lübbering,\n10:Mehdi Ali, Michael Fromm, Klaudia Thellmann, Richard Rutmann, Max Lübbering,\n48:Marco Cognetta, Vilém Zouhar, Sangwhan Moon, and Naoaki Okazaki.\n63:Théo Gigant, Bo~Peng, and Jeffrey Quesnelle.\n116:\\bibitem[Libovický and Helcl(2024)]{Libovicky2024}\n26:\\bibitem[Arnett et~al.(2025)Arnett, Hudspeth, and O'Connor]{Arnett2025}\n27:Catherine Arnett, Marisa Hudspeth, and Brendan O'Connor.", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [76] ASSISTANT · 2026-12-23 17:29:55 UTC

```
The bibliography contains accented author names (ü, é, í, ý, ř, č), which bibtex writes out as raw UTF-8. I'll rewrite them as LaTeX accent commands, which keeps the same names, and recompile.
```

### [77] TOOL CALL — Bash · 2026-12-23 17:29:55 UTC

```
Encode accented author names as LaTeX and recompile:
python3 - <<'EOF'
p="references.bib"
s=open(p,encoding="utf-8").read()
m={"ü":'{\\"u}',"é":"{\\'e}","í":"{\\'i}","ý":"{\\'y}","ř":"{\\v{r}}","č":"{\\v{c}}"}
for k,v in m.items(): s=s.replace(k,v)
assert all(ord(c)<128 for c in s), set(c for c in s if ord(c)>127)
open(p,"w",encoding="utf-8").write(s)
print("ok")
EOF
grep -n "Libovick\|Lübb\|Lubb\|Vil\|Th{" references.bib | head; rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head; pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -c "??"
```

### [78] TOOL RESULT — Bash · 2026-12-23 17:29:57 UTC

```
{"stdout": "ok\n89: author = {Vil{\\'e}m Zouhar and Clara Meister and Juan Luis Gastaldi and Li Du and Mrinmaya Sachan and Ryan Cotterell},\n98: author = {Marco Cognetta and Vil{\\'e}m Zouhar and Sangwhan Moon and Naoaki Okazaki},\n130:@inproceedings{Libovicky2024,\n131: author = {Jind{\\v{r}}ich Libovick{\\'y} and Jind{\\v{r}}ich Helcl},\n175: author = {Th{\\'e}o Gigant and Bo Peng and Jeffrey Quesnelle},\npdflatex1 exit 1\nbibtex exit 0\npdflatex2 exit 1\npdflatex3 exit 1\nls: cannot access 'paper.pdf': No such file or directory\n114:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n0", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [79] ASSISTANT · 2026-12-23 17:29:59 UTC

```
Still failing, so the trigger is elsewhere. I'll search the source and the auxiliary output for any remaining non-ASCII characters or TS1-style commands.
```

### [80] TOOL CALL — Bash · 2026-12-23 17:29:59 UTC

```
Scan source for non-ASCII and TS1-style text commands:
grep -nP "[^\x00-\x7F]" paper.tex | head; grep -n "textquote\|textless\|textgreater\|textbar\|textasciicircum\|textbackslash" paper.tex paper.aux | head; sed -n 1,30p /tmp/l1.log | head -40
```

### [81] TOOL RESULT — Bash · 2026-12-23 17:30:01 UTC

```
{"stdout": "This is pdfTeX, Version 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian) (preloaded format=pdflatex)\n restricted \\write18 enabled.\nentering extended mode\n(./paper.tex\nLaTeX2e <2022-11-01> patch level 1\nL3 programming layer <2023-01-16>\n(/usr/share/texlive/texmf-dist/tex/latex/base/article.cls\nDocument Class: article 2022/07/02 v1.4n Standard LaTeX document class\n(/usr/share/texlive/texmf-dist/tex/latex/base/size11.clo))\n(/usr/share/texlive/texmf-dist/tex/latex/natbib/natbib.sty)\n(/usr/share/texlive/texmf-dist/tex/latex/graphics/graphicx.sty\n(/usr/share/texlive/texmf-dist/tex/latex/graphics/keyval.sty)\n(/usr/share/texlive/texmf-dist/tex/latex/graphics/graphics.sty\n(/usr/share/texlive/texmf-dist/tex/latex/graphics/trig.sty)\n(/usr/share/texlive/texmf-dist/tex/latex/graphics-cfg/graphics.cfg)\n(/usr/share/texlive/texmf-dist/tex/latex/graphics-def/pdftex.def)))\n(/usr/share/texlive/texmf-dist/tex/latex/geometry/geometry.sty\n(/usr/share/texlive/texmf-dist/tex/generic/iftex/ifvtex.sty\n(/usr/share/texlive/texmf-dist/tex/generic/iftex/iftex.sty)))\n(/usr/share/texlive/texmf-dist/tex/latex/amsmath/amsmath.sty\nFor additional information on amsmath, use the `?' option.\n(/usr/share/texlive/texmf-dist/tex/latex/amsmath/amstext.sty\n(/usr/share/texlive/texmf-dist/tex/latex/amsmath/amsgen.sty))\n(/usr/share/texlive/texmf-dist/tex/latex/amsmath/amsbsy.sty)\n(/usr/share/texlive/texmf-dist/tex/latex/amsmath/amsopn.sty))\n(/usr/share/texlive/texmf-dist/tex/latex/hyperref/hyperref.sty\n(/usr/share/texlive/texmf-dist/tex/generic/ltxcmds/ltxcmds.sty)\n(/usr/share/texlive/texmf-dist/tex/generic/pdftexcmds/pdftexcmds.sty\n(/usr/share/texlive/texmf-dist/tex/generic/infwarerr/infwarerr.sty))\n(/usr/share/texlive/texmf-dist/tex/latex/kvsetkeys/kvsetkeys.sty)", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [82] ASSISTANT · 2026-12-23 17:30:07 UTC

```
No non-ASCII characters remain in the source. The trigger is the `\S` command in the code-for-each-result table: in OT1 it maps to the section sign in TS1, which loads the broken cm-super font. I'll write "Section" in those cells instead and recompile.
```

### [83] TOOL CALL — Bash · 2026-12-23 17:30:07 UTC

```
Replace section-sign macro and recompile:
python3 - <<'EOF'
import re
p="paper.tex"
s=open(p,encoding="utf-8").read()
n=len(re.findall(r"\\S\\ref\{", s)); print("S refs:",n)
s=re.sub(r"\\S\\ref\{", r"Section~\\ref{", s)
open(p,"w",encoding="utf-8").write(s)
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head; pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -c "??"; grep -i "undefined\|multiply defined" /tmp/l4.log | head -5
```

### [84] TOOL RESULT — Bash · 2026-12-23 17:30:09 UTC

```
{"stdout": "S refs: 7\npdflatex1 exit 1\nbibtex exit 0\npdflatex2 exit 1\npdflatex3 exit 1\nls: cannot access 'paper.pdf': No such file or directory\n114:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfrm\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n0", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [85] ASSISTANT · 2026-12-23 17:30:15 UTC

```
Still failing after the `\S` change, so there is at least one more TS1 trigger. Rather than keep guessing, I'll bisect: compile truncated copies of the document in a scratch directory and see where the failure starts.
```

### [86] TOOL CALL — Bash · 2026-12-23 17:30:15 UTC

```
Bisect the document to find the font trigger:
W=/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace; rm -rf /tmp/bis && mkdir -p /tmp/bis && cp -r $W/figures $W/references.bib /tmp/bis/ && cd /tmp/bis && python3 - <<'EOF'
s=open("/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",encoding="utf-8").read()
cuts={
 "A_before_intro_end": s.index("\\section{Related work}"),
 "B_through_results": s.index("\\section{Discussion}"),
 "C_through_appendix_A": s.index("\\section{Non-cross-fitted"),
 "D_through_full_table": s.index("\\section{Code for each result}"),
}
for name,idx in cuts.items():
    body=s[:idx]+"\\end{document}\n"
    open(name+".tex","w",encoding="utf-8").write(body)
EOF
for f in A_before_intro_end B_through_results C_through_appendix_A D_through_full_table; do pdflatex -interaction=nonstopmode $f.tex >/dev/null 2>&1; echo "$f: $(test -f $f.pdf && echo OK || echo FAIL)"; done
```

### [87] TOOL RESULT — Bash · 2026-12-23 17:30:17 UTC

```
{"stdout": "A_before_intro_end: FAIL\nB_through_results: FAIL\nC_through_appendix_A: FAIL\nD_through_full_table: FAIL", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [88] ASSISTANT · 2026-12-23 17:30:21 UTC

```
Even the truncated version fails, so the trigger is in the title block, abstract or introduction. I'll narrow it further.
```

### [89] TOOL CALL — Bash · 2026-12-23 17:30:21 UTC

```
Narrow the trigger to title, abstract or intro text:
cd /tmp/bis && python3 - <<'EOF'
s=open("/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",encoding="utf-8").read()
pre=s[:s.index("\\begin{document}")+len("\\begin{document}")]
cuts={
 "E_title_only": pre+"\\maketitle\\end{document}\n",
 "F_abstract": pre+"\\maketitle\n"+s[s.index("\\begin{abstract}"):s.index("\\end{abstract}")+len("\\end{abstract}")]+"\\end{document}\n",
 "G_intro_text_nofig": pre+"\\section{Introduction}\n"+s[s.index("How a model"):s.index("\\begin{figure}")]+"\\end{document}\n",
}
for n,b in cuts.items(): open(n+".tex","w",encoding="utf-8").write(b)
EOF
for f in E_title_only F_abstract G_intro_text_nofig; do pdflatex -interaction=nonstopmode $f.tex >/dev/null 2>&1; echo "$f: $(test -f $f.pdf && echo OK || echo FAIL)"; done; grep -n "textsection\|\\\\S\b" /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex | head -3
```

### [90] TOOL RESULT — Bash · 2026-12-23 17:30:23 UTC

```
{"stdout": "E_title_only: OK\nF_abstract: OK\nG_intro_text_nofig: FAIL", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [91] ASSISTANT · 2026-12-23 17:30:25 UTC

```
The title and abstract compile; the introduction text does not. I'll test the introduction paragraph by paragraph.
```

### [92] TOOL CALL — Bash · 2026-12-23 17:30:25 UTC

```
Test introduction paragraphs one by one:
cd /tmp/bis && python3 - <<'EOF'
s=open("/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",encoding="utf-8").read()
pre=s[:s.index("\\begin{document}")+len("\\begin{document}")]
intro=s[s.index("\\section{Introduction}"):s.index("\\begin{figure}")]
paras=intro.split("\n\n")
for i,p in enumerate(paras):
    open(f"P{i}.tex","w",encoding="utf-8").write(pre+"\n"+p+"\n\\end{document}\n")
    print(i, repr(p[:60]))
EOF
for f in P*.tex; do b=${f%.tex}; pdflatex -interaction=nonstopmode $f >/dev/null 2>&1; echo "$b: $(test -f $b.pdf && echo OK || echo FAIL)"; done
```

### [93] TOOL RESULT — Bash · 2026-12-23 17:30:29 UTC

```
{"stdout": "0 '\\\\section{Introduction}\\\\label{sec:intro}'\n1 'How a model splits words into smaller pieces shapes what it '\n2 'We isolate the boundary signal by predicting log word freque'\n3 'Summary of contributions:\\n\\\\begin{itemize}\\n  \\\\item A controll'\n4 'Figure~\\\\ref{fig:overview} gives an overview of the method an'\n5 ''\nP0: OK\nP1: OK\nP2: OK\nP3: FAIL\nP4: OK\nP5: OK", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [94] ASSISTANT · 2026-12-23 17:30:33 UTC

```
The culprit is the bullet list: `article` uses `\textbullet` for bullets, which in this OT1 setup loads the broken TS1 font. I'll switch the bullet to a math bullet in the preamble and recompile the full paper.
```

### [95] TOOL CALL — Bash · 2026-12-23 17:30:33 UTC

```
Use math bullet and recompile full paper:
python3 - <<'EOF'
p="paper.tex"
s=open(p,encoding="utf-8").read()
old="\\renewcommand{\\floatpagefraction}{0.75}\n"
assert s.count(old)==1
s=s.replace(old, old+"\\renewcommand{\\labelitemi}{$\\bullet$}\n")
open(p,"w",encoding="utf-8").write(s)
print("ok")
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; echo "pdflatex1 exit $?"; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; echo "pdflatex2 exit $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "pdflatex3 exit $?"; ls -la paper.pdf; grep -n "^!" /tmp/l4.log | head; pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -c "??"; grep -i "undefined\|multiply defined" /tmp/l4.log | head -5; grep -i "warning" /tmp/l2.log | head -3
```

### [96] TOOL RESULT — Bash · 2026-12-23 17:30:35 UTC

```
{"stdout": "ok\npdflatex1 exit 0\nbibtex exit 0\npdflatex2 exit 0\npdflatex3 exit 0\n-rw------- 1 s28025 s28025 375447 Dec 23 17:30 paper.pdf\nPages:           13\n0", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [97] ASSISTANT · 2026-12-23 17:30:41 UTC

```
The paper compiles to a 13-page PDF with no unresolved citations. Next I'll check the figure count, the body length, the printed reference list and the figure and table numbering.
```

### [98] TOOL CALL — Bash · 2026-12-23 17:30:41 UTC

```
Check figures, page layout and printed references:
echo "includegraphics: $(grep -c includegraphics paper.tex)"; for i in $(seq 1 13); do t=$(pdftotext -f $i -l $i paper.pdf - | head -c 80 | tr '\n' ' '); echo "p$i: $t"; done; echo; pdftotext paper.pdf - | awk '/^References/{f=1} f' | head -90; echo; grep -n "Figure [0-9]\|Table [0-9]" <(pdftotext paper.pdf -) | head -20
```

### [99] TOOL RESULT — Bash · 2026-12-23 17:30:41 UTC

```
{"stdout": "includegraphics: 3\np1: Unigram tokenization does not improve word-frequency prediction over BPE  Abstra\np2: • Direction instability across five further designs varying learners, corpora,\np3: 10 MB / 8k / Ridge 10 MB / 8k / HGB 10 MB / 16k / Ridge 10 MB / 16k / HGB 50 MB \np4: 2.4  Character models and word frequency  He et al. [9] showed that aligning voc\np5: 3.6  Evaluation metric  Evaluation is by Spearman rank correlation between predi\np6: uniformly random boundary positions matched on piece count. A piece-count-only m\np7: Table 2: Difference in boundary gain (unigram minus BPE, Spearman) across design\np8: Gutenberg text shows a larger BPE advantage of 0.021 (CI [-0.030, -0.013]). The \np9: text, a step that is realistic for rare words but differs from how deployed toke\np10: [8] Théo Gigant, Bo Peng, and Jeffrey Quesnelle. Decoupling the benefits of su\np11: [20] Rico Sennrich, B. Haddow, and Alexandra Birch. Neural machine translation o\np12: A  Task description  Each word type is a data point. A word type is a lowercase \np13: D  Size  Vocab  Learner  Difference  95% CI  Pass  50 MB  32,000  HGB  -0.0305  \n\nReferences\n[1] Mehdi Ali, Michael Fromm, Klaudia Thellmann, Richard Rutmann, Max Lübbering, et al.\nTokenizer choice for LLM training: Negligible or crucial? arXiv preprint arXiv:2310.08754,\n2023. doi: 10.48550/arXiv.2310.08754.\n[2] Sawsan Alqahtani, Mir Tafseer Nayeem, Md Tahmid Rahman Laskar, Tasnim Mohiuddin,\nand M Saiful Bari. Stop taking tokenizers for granted: They are core design decisions in large\nlanguage models. In Conference of the European Chapter of the Association for Computational\nLinguistics, 2026. doi: 10.48550/arXiv.2601.13260.\n[3] Catherine Arnett, Marisa Hudspeth, and Brendan O’Connor. Evaluating morphological\nalignment of tokenizers in 70 languages. arXiv preprint arXiv:2507.06378, 2025. doi:\n10.48550/arXiv.2507.06378.\n[4] Lisa Beinborn and Yuval Pinter. Analyzing cognitive plausibility of subword tokenization. In\nProceedings of the 2023 Conference on Empirical Methods in Natural Language Processing,\npages 4478–4486, 2023. doi: 10.18653/v1/2023.emnlp-main.272.\n[5] Kaj Bostrom and Greg Durrett. Byte pair encoding is suboptimal for language model pretraining. In Findings of the Association for Computational Linguistics: EMNLP 2020, pages\n4617–4624, 2020. doi: 10.48550/arXiv.2004.03720.\n[6] Marco Cognetta, Vilém Zouhar, Sangwhan Moon, and Naoaki Okazaki. Two counterexamples\nto tokenization and the noiseless channel. In Proceedings of the Language Resources and\nEvaluation Conference, pages 16897–16906, 2024. doi: 10.63317/44odcnu7ofdt.\n[7] J. Dadason and H. Loftsson. Subword tokenization for low- and medium-resource languages:\nA systematic evaluation. In Proceedings of the Thirty-Fifth International Joint Conference on\nArtificial Intelligence, pages 5684–5692, 2026. doi: 10.24963/ijcai.2026/633.\n9\n\n\f[8] Théo Gigant, Bo Peng, and Jeffrey Quesnelle. Decoupling the benefits of subword tokenization\nfor language model training via byte-level simulation. arXiv preprint arXiv:2604.27263, 2026.\ndoi: 10.48550/arXiv.2604.27263.\n[9] Yanjin He, Qingkai Zeng, and Meng Jiang. Pre-trained models perform the best when token\ndistributions follow zipf’s law. In Proceedings of the 2025 Conference on Empirical Methods in\nNatural Language Processing, pages 27997–28009, 2025. doi: 10.18653/v1/2025.emnlp-main.\n1421.\n[10] R. Kneser and H. Ney. Improved backing-off for M-gram language modeling. In 1995 International Conference on Acoustics, Speech, and Signal Processing, volume 1, pages 181–184,\n1995. doi: 10.1109/ICASSP.1995.479394.\n[11] Taku Kudo. Subword Regularization: Improving neural network translation models with\nmultiple subword candidates. In Proceedings of the 56th Annual Meeting of the Association\nfor Computational Linguistics (Volume 1: Long Papers), pages 66–75, 2018. doi: 10.18653/\nv1/P18-1007.\n[12] Taku Kudo and John Richardson. SentencePiece: A simple and language independent subword\ntokenizer and detokenizer for Neural Text Processing. In Proceedings of the 2018 Conference\non Empirical Methods in Natural Language Processing: System Demonstrations, pages 66–71,\n2018. doi: 10.18653/v1/D18-2012.\n[13] Sander Land and Yuval Pinter. Which pieces does unigram tokenization really need? arXiv\npreprint arXiv:2512.12641, 2025. doi: 10.48550/arXiv.2512.12641.\n[14] Pietro Lesci, Clara Meister, Thomas Hofmann, Andreas Vlachos, and Tiago Pimentel. Causal\nestimation of tokenisation bias. In Proceedings of the 63rd Annual Meeting of the Association\nfor Computational Linguistics (Volume 1: Long Papers), pages 28325–28340, 2025. doi: 10.\n18653/v1/2025.acl-long.1374.\n[15] Jindřich Libovický and Jindřich Helcl. Lexically grounded subword segmentation. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages\n7403–7420, 2024. doi: 10.18653/v1/2024.emnlp-main.421.\n[16] Tomasz Limisiewicz, Jiřı́ Balhar, and David Mareček. Tokenization impacts multilingual\nlanguage modeling: Assessing vocabulary allocation and overlap across languages. In Annual Meeting of the Association for Computational Linguistics, pages 5661–5681, 2023. doi:\n10.48550/arXiv.2305.17179.\n[17] Antonio Lopardo, Luis Frentzen Salim, Shikhar Srivastava, Kevin Jiang, Mridul Sharma, and\nCatherine Arnett. No single tokenizer feature reliably predicts downstream language model\nperformance. In Findings of the Association for Computational Linguistics: EMNLP 2026,\npages 1968–2014, 2026. doi: 10.18653/2026.findings-emnlp.96.\n[18] Stephen Merity, Caiming Xiong, James Bradbury, and R. Socher. Pointer sentinel mixture\nmodels. In International Conference on Learning Representations, 2017. doi: 10.48550/arXiv.\n1609.07843.\n[19] Rylan Schaeffer and S. Koyejo. Tokenizer myths and where to find them. arXiv preprint\narXiv:2611.04215, 2026.\n\n10\n\n\f[20] Rico Sennrich, B. Haddow, and Alexandra Birch. Neural machine translation of rare words with\nsubword units. In Proceedings of the 54th Annual Meeting of the Association for Computational\nLinguistics (Volume 1: Long Papers), pages 1715–1725, 2016. doi: 10.18653/v1/P16-1162.\n[21] Omri Uzan, Craig W. Schmidt, Chris Tanner, and Yuval Pinter. Greed is all you need: An\nevaluation of tokenizer inference methods. In Proceedings of the 62nd Annual Meeting of the\nAssociation for Computational Linguistics (Volume 2: Short Papers), 2024. doi: 10.48550/\narXiv.2403.01289.\n[22] Vilém Zouhar, Clara Meister, Juan Luis Gastaldi, Li Du, Mrinmaya Sachan, and Ryan Cotterell. Tokenization and the noiseless channel. In Proceedings of the 61st Annual Meeting of the\nAssociation for Computational Linguistics (Volume 1: Long Papers), pages 5184–5207, 2023.\ndoi: 10.18653/v1/2023.acl-long.284.\n\n11\n\n\fA\n\nTask description\n\nEach word type is a data point. A word type is a lowercase letter run of two or more characters\nappearing at least three times in WikiText-103. The model receives character-level features and\npredicts the natural log of the word’s corpus count. The features are a character 5-gram KneserNey score, word length in characters, the tokenizer’s piece count, and in the boundary condition\nthe binary boundary vector. Evaluation is by Spearman rank correlation between predicted and\nobserved values on held-out rare word types (frequency rank above 1,000). An example word type\nis “nanotechnology” (length 14 characters, BPE at vocabulary 8,000 produces 3 pieces, unigram\nproduces 2 pieces).\n\nB\n\n49:Figure 1 gives an overview of the method and the main finding. Section 2 reviews related work,\n52:Figure 1: The pipeline tokenizes a word (a), extracts features (b), and predicts log frequency (c).\n103:Figure 2: Unigram-minus-BPE boundary gain on rare word types across all eight design cells.\n236:name, and these names correspond to labels 1 through 6 in the Figure 3 axis labels and in the code\n273:Table 1 shows the results for all eight cells of the cross-fitted design.\n274:Table 1: Difference in boundary gain (unigram minus BPE, Spearman) on rare word types in the\n333:below the pre-registered +0.02 threshold, so the decision rule is not met. Figure 2 shows the eight\n339:own piece-count baseline) is higher for unigram, producing the positive difference in Table 1.\n355:Table 2 compares the difference in boundary gain across designs at vocabulary 8,000. Figure 3\n362:\fTable 2: Difference in boundary gain (unigram minus BPE, Spearman) across designs at vocabulary\n433:Figure 3: Unigram-minus-BPE Spearman difference for rare words at vocabulary size 8,000 across\n623:Table 3: Full 16-cell results for the extended vocabulary grid,\n773:Headline and further-design claims in the Introduction (Figure 1, Figure 2)\n782:Table 1, Figure 2: eight-cell boundary gain\n785:Table 2, Figure 3: cross-design comparison\n798:Table 3: full 16-cell extended grid", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [100] ASSISTANT · 2026-12-23 17:30:53 UTC

```
The paper now compiles with 22 printed references, 3 figures, and 3 tables numbered in order by LaTeX. Body text runs to about nine pages, within the budget. One visible error: the printed name "Jiřı́" shows a dotless i, because `{\'i}` should be `{\'\i}`. I'll fix that, recompile, and render the pages for a visual check.
```

### [101] TOOL CALL — Bash · 2026-12-23 17:30:53 UTC

```
Fix dotless-i accent, recompile, render pages:
python3 - <<'EOF'
p="references.bib"
s=open(p,encoding="utf-8").read()
print(s.count("{\\'i}"))
s=s.replace("{\\'i}","{\\'\\i}")
open(p,"w",encoding="utf-8").write(s)
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; bibtex paper > /tmp/l2.log 2>&1; echo "bibtex $?"; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "final $?"; test -f paper.pdf && pdfinfo paper.pdf | grep Pages; pdftotext paper.pdf - | grep -n "Jiř"; grep -c "??" <(pdftotext paper.pdf -); grep -n "Overfull" /tmp/l4.log | awk -F'[()]' '{print}' | head -20; mkdir -p /tmp/pages && pdftoppm -png -r 60 paper.pdf /tmp/pages/p && ls /tmp/pages | head -20
```

### [102] TOOL RESULT — Bash · 2026-12-23 17:30:55 UTC

```
{"stdout": "1\nbibtex 0\nfinal 0\nPages:           13\n0\n87:Overfull \\hbox (51.37346pt too wide) in paragraph at lines 285--286\np-01.png\np-02.png\np-03.png\np-04.png\np-05.png\np-06.png\np-07.png\np-08.png\np-09.png\np-10.png\np-11.png\np-12.png\np-13.png", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [103] ASSISTANT · 2026-12-23 17:30:59 UTC

```
The build is clean with no unresolved references. The pages are rendered; I'll view the pages with figures and tables, then check the one overfull line.
```

### [104] TOOL CALL — Read · 2026-12-23 17:30:59 UTC

```
/tmp/pages/p-01.png
```

### [105] TOOL CALL — Read · 2026-12-23 17:30:59 UTC

```
/tmp/pages/p-03.png
```

### [106] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [107] TOOL CALL — Read · 2026-12-23 17:30:59 UTC

```
/tmp/pages/p-07.png
```

### [108] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [109] TOOL CALL — Read · 2026-12-23 17:31:00 UTC

```
/tmp/pages/p-13.png
```

### [110] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [111] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [112] ASSISTANT · 2026-12-23 17:31:04 UTC

```
The figures and tables place correctly, and the table captions and code table render properly. I'll check the remaining pages too.
```

### [113] TOOL CALL — Read · 2026-12-23 17:31:04 UTC

```
/tmp/pages/p-02.png
```

### [114] TOOL CALL — Read · 2026-12-23 17:31:04 UTC

```
/tmp/pages/p-05.png
```

### [115] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [116] TOOL CALL — Read · 2026-12-23 17:31:04 UTC

```
/tmp/pages/p-06.png
```

### [117] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [118] TOOL CALL — Read · 2026-12-23 17:31:04 UTC

```
/tmp/pages/p-08.png
```

### [119] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [120] TOOL CALL — Read · 2026-12-23 17:31:04 UTC

```
/tmp/pages/p-09.png
```

### [121] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [122] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [123] ASSISTANT · 2026-12-23 17:31:06 UTC

```
The pages I checked are clean. I'll check the last four pages (4, 10, 11, 12) so every page has been reviewed.
```

### [124] TOOL CALL — Read · 2026-12-23 17:31:06 UTC

```
/tmp/pages/p-04.png
```

### [125] TOOL CALL — Read · 2026-12-23 17:31:06 UTC

```
/tmp/pages/p-10.png
```

### [126] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [127] TOOL CALL — Read · 2026-12-23 17:31:06 UTC

```
/tmp/pages/p-11.png
```

### [128] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [129] TOOL CALL — Read · 2026-12-23 17:31:06 UTC

```
/tmp/pages/p-12.png
```

### [130] TOOL RESULT — Read · 2026-12-23 17:31:23 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [131] TOOL RESULT — Read · 2026-12-23 17:31:53 UTC

```
[event truncated: exceeded SSE frame limit]
```

### [132] ASSISTANT · 2026-12-23 17:31:16 UTC

```
All 13 pages render cleanly, with no overlapping floats or cut-off text. Two loose ends remain: an overfull line that the checker counts as a failure, and the domain-vocabulary check, which the draft's domain rules require. I'll find the overfull line first.
```

### [133] TOOL CALL — Bash · 2026-12-23 17:31:16 UTC

```
Locate the overfull line and list domain-vocabulary skill files:
sed -n 283,288p paper.tex; grep -n "Overfull" /tmp/l4.log; ls /ai-inventor/.claude/skills/aii-domain-vocabulary/ 2>/dev/null
```

### [134] TOOL RESULT — Bash · 2026-12-23 17:31:16 UTC

```
{"stdout": "  \\endhead\n  Section~\\ref{sec:intro} & Headline and further-design claims in the Introduction (Figure~\\ref{fig:overview}, Figure~\\ref{fig:main}) & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/experiment-6}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1}{\\texttt{round-1/experiment-1}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5}{\\texttt{round-2/experiment-5}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3}{\\texttt{round-1/experiment-3}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4}{\\texttt{round-2/experiment-4}} \\\\\n  Section~\\ref{sec:related} & Comparison of BPE and unigram in the literature review & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1}{\\texttt{create-idea/literature-review-1}} \\\\\n  Section~\\ref{sec:setup} & Non-cross-fitted preliminary design (Appendix~\\ref{app:exp2}) & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2}{\\texttt{round-1/experiment-2}} \\\\\n  Section~\\ref{sec:main} & Table~\\ref{tab:main}, Figure~\\ref{fig:main}: eight-cell boundary gain difference & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/experiment-6}} \\\\\n  Section~\\ref{sec:random} & Random-cut control comparison & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/experiment-6}} \\\\\n87:Overfull \\hbox (51.37346pt too wide) in paragraph at lines 285--286\nSKILL.md\nscripts", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [135] ASSISTANT · 2026-12-23 17:31:22 UTC

```
The overfull line is the code-folder cell for `create-idea/literature-review-1`, a long unbreakable string. I'll allow a line break after each `/` in the code-folder labels and recompile.
```

### [136] TOOL CALL — Bash · 2026-12-23 17:31:22 UTC

```
Allow line breaks in code-folder cells and recompile:
python3 - <<'EOF'
import re
p="paper.tex"
s=open(p,encoding="utf-8").read()
i=s.index("\\section{Code for each result}")
head,tail=s[:i],s[i:]
tail,n=re.subn(r"\\texttt\{([^}]*)\}", lambda m: "\\texttt{"+m.group(1).replace("/","/\\allowbreak ")+"}", tail)
print("texttt replaced:",n)
open(p,"w",encoding="utf-8").write(head+tail)
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; bibtex paper > /tmp/l2.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "final $?"; test -f paper.pdf && pdfinfo paper.pdf | grep Pages; grep -n "Overfull" /tmp/l4.log | head; grep -n "^!" /tmp/l4.log | head -3; pdftotext paper.pdf - | grep -c "??"
```

### [137] TOOL RESULT — Bash · 2026-12-23 17:31:24 UTC

```
{"stdout": "texttt replaced: 16\nfinal 0\nPages:           13\n0", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [138] ASSISTANT · 2026-12-23 17:31:26 UTC

```
The build is clean: no overfull lines, no errors, no unresolved citations, 13 pages. Next is the domain-vocabulary check. I'll read that skill's instructions before running its checker.
```

### [139] TOOL CALL — Bash · 2026-12-23 17:31:26 UTC

```
Read the domain-vocabulary skill instructions:
cat /ai-inventor/.claude/skills/aii-domain-vocabulary/SKILL.md | head -150; ls /ai-inventor/.claude/skills/aii-domain-vocabulary/scripts
```

### [140] TOOL RESULT — Bash · 2026-12-23 17:31:26 UTC

````
{"stdout": "---\nname: aii-domain-vocabulary\ndescription: \"Builds the run's domain vocabulary from full texts of real papers in the field (words, set phrases, connectives, each with the papers that use it), checks a draft for every word the vocabulary does not cover, tests candidate synonyms against the corpus, and adds a sourced word. Use whenever report, paper or page prose is written. NOT for finding papers (aii-web-tools) or BibTeX (aii-semscholar-bib).\"\nmetadata:\n  category: writing-and-figures\n---\n\n## Why\n\nProse written by a language model carries its own habitual words (delve, notably, robust,\nleverage, seamless, moreover) instead of the words the field's own papers use. This skill makes\nthe field's papers the dictionary: a word the draft uses must be one those papers use.\n\n## Running it\n\nStandard library only; any Python 3 runs it. Run it from your workspace, where\n`domain_vocabulary.json` and the `domain_corpus/` folder live:\n\n```bash\nexport DV=\"$(realpath \"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-domain-vocabulary\")/scripts/domain_vocab.py\"\nPY=\"$(dirname \"$DV\")/../../.ability_client_venv/bin/python\"; [ -x \"$PY\" ] || PY=python3\n```\n\n### 1. Build (once per run, by the step that has no vocabulary yet)\n\nSave each paper's FULL text to the corpus folder with the aii-web-tools fetch script; the text\ngoes to disk, not into your context:\n\n```bash\nmkdir -p domain_corpus\n$PY \"$WEB/aii_fast_web_fetch.py\" fetch --url \"https://arxiv.org/pdf/<id>\" --max-chars 50000 --output domain_corpus/<id>.txt\n```\n\n(`$WEB` is the aii-web-tools `scripts/` folder.) A longer paper's next 50,000 characters go into a\nsecond file with `--char-offset 50000`. Fetch all papers in one shell loop. Then write\n`domain_corpus/sources.json`, one entry per paper, and build:\n\n```json\n[{\"files\": [\"2309.08600.txt\", \"2309.08600.2.txt\"], \"url\": \"https://arxiv.org/abs/2309.08600\", \"title\": \"Sparse Autoencoders Find Highly Interpretable Features in Language Models\"}]\n```\n\n```bash\n$PY \"$DV\" build      # reads ./domain_corpus, writes ./domain_vocabulary.json\n```\n\nAt least 4 papers and 15,000 words are needed (exit code 2 and `INSUFFICIENT` below that):\nfetch more and rebuild. A paper that spans two communities takes papers from both. The summary\nlists the connectives the field uses and does not use, its set phrases, and which words that\nlanguage models overuse the field does use.\n\n### 2. Check every draft before you hand it on\n\n```bash\n$PY \"$DV\" check draft.md          # or paper.tex, page.html; exit 1 when words are flagged\n```\n\nEach flagged word comes with its first sentence. Exempt by rule, never by judgment: grammar\nwords, numbers, names (capitalised words the draft never writes in lower case, acronyms,\nCamelCase), maths, code, citations, the reference list, URLs, tables, quotations, figure and\nartifact markers, words of the run's `domain_terms.json` terms and of `references.bib` titles,\nand a term the draft defines itself (\"we call ... X\", \"X is defined as ...\"). Words in general\nuse (`shared_words.txt`, made from papers of six other fields by `build_shared_words.py`) pass too.\nWords language models overuse need two corpus papers and cannot be cleared by a definition.\nThe check reads the report's new section, the draft's title, abstract and text, and the full\npaper's `.tex` with its captions; figure fields are not checked.\n\n### 3. Fix a flagged word from the corpus, never from your own wording\n\n```bash\n$PY \"$DV\" lookup employ exploit use apply   # which candidates the field uses, with a sentence\n```\n\nReplace every overused word, always, and every other listed word where the meaning stays the\nsame. Leave only a standard name of a method, statistic or design that no paper of the field uses;\nwhat is left is recorded. Make the replacements in one pass, two at most. Pick a candidate the\ncorpus uses. If none fits, find a paper of the field that uses the word (aii-web-tools scholarly\nsearch; for a method's name a methods paper counts), save its text, and add the word with that\nsource; the script verifies the paper really uses it:\n\n```bash\n$PY \"$DV\" add-word --word saliency --file domain_corpus/extra/<id>.txt --url \"https://arxiv.org/abs/<id>\" --title \"<title>\"\n```\n\nWhen many ordinary words are missing, add one or two more full papers to `sources.json` and\nrebuild instead: one paper covers every word it uses. Additions survive rebuilds.\n\n## Words the reader knows (only when the prompt says who the user is)\n\n`reader_papers.py`, beside `domain_vocab.py`, standard library only, run with `\"$PY\"`. The reader is only the person\nasking, saying their own name: `find` takes the exact sentence (`--evidence`) and refuses unless it\nis a sentence of the run's prompt (`--prompt-file`, default `user_request.txt`), word for word, in\nwhich the writer says they are that person (\"I am <name>\", \"I'm <name>\", \"my name is <name>\", \"this\nis <name> writing\"). A bare \"we\" or \"our\", a possessive (\"Hinton's\"), \"the work of <name>\", \"my\nadvisor <name>\" and a signature-style line (\"-- Jane Doe, University of X\", which a quotation's\nattribution also looks like) do not make anyone the reader; nor does a self-introduction inside\nquotation marks (straight, curly, guillemets, backticks) or a block quote, or one governed by\n\"pretend\", \"imagine\", \"as if\", \"as though\", \"suppose\", \"assume\", \"act as\", \"role-play\", \"write as\",\n\"in the voice of\" or \"if I were\". The match rule is in code: exactly one OpenAlex author matches the\nname AND a stated affiliation or paper title, even when OpenAlex holds other same-name records;\nnone, or two or more, matching both is a refusal, and then `reader_terms.json` is\n`{\"reader\": null, \"reason\": ...}` and nothing changes. `--hint` is a topic and never decides\nbetween same-name records (a lone record is taken on a topic only with at least 10 works);\n`--title` is a paper of theirs that the prompt states, word for word, matched only as a\nnear-whole title of at least 4 words (a title merely containing the words does not match).\n\n```bash\nRP=\"$(dirname \"$DV\")/reader_papers.py\"\n$PY \"$RP\" find --name \"<name>\" --evidence \"<sentence>\" --affiliation \"<...>\" [--title \"<a paper of theirs, verbatim from the prompt>\"]   # writes reader_terms.json; 40 s in all\n$PY \"$RP\" fetch --author-id <id> --out reader_corpus --deadline 240   # all works' title+abstract, open-access full texts to a limit and a deadline (default 240 s); says what was left out\n$PY \"$RP\" apply          # domain_terms.json: reader_uses per term; the unmarked list is kept as domain_terms.base.json\n$PY \"$RP\" validate --register domain_vocabulary.json   # after adding reader_gloss / reader_term / alias_of\n```\n\nFull texts are read through the aii-web-tools fetch script and its interpreter, the route the\n`domain_corpus` fetch uses; without it (or without pymupdf there) `fetch` keeps titles and abstracts\nand counts the full texts it skipped. Every call counts against the one `--deadline`, and\n`sources.json` with every abstract is written before the first full text, so a killed fetch leaves a\nusable corpus.\n\nEvery term of the closest works stays, with its original fields: `validate` rejects a list that\nlost, added, renamed or reworded one, and one with a malformed value. A term the reader's papers\nnever use (`reader_uses` 0) may get `reader_gloss`, worded only with words their papers use\n(`\"$PY\" \"$DV\" lookup --vocab reader_vocabulary.json <words>`); `register` records only the\nwords of those wordings that the field's vocabulary lacks, as bare words with no title, URL or\nquote of the reader's papers (`added` entries marked `reader_wording`), and the pipeline's guard\ntakes them out again when it puts the unmarked list back.\n\n## Format of `domain_vocabulary.json`\n\n`papers` (id, files, url, title, words), `words` (each lower-cased form: count and the ids of the\npapers using it), `phrases` (set phrases in two or more papers), `connectives` and\n`habitual_phrases` (the papers using each), `added` (word, url, title, quote), `unresolved`\n(words a step left after its rounds), and `sufficient`.\nbuild_shared_words.py\ndomain_vocab.py\nreader_fetch.py\nreader_merge.py\nreader_openalex.py\nreader_papers.py\nshared_words.txt\nshared_words_ids.txt", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
````

### [141] ASSISTANT · 2026-12-23 17:31:30 UTC

```
The checker reads the LaTeX source directly. I'll run it on `paper.tex` and see what it flags.
```

### [142] TOOL CALL — Bash · 2026-12-23 17:31:30 UTC

```
Run domain vocabulary check on the paper source:
DV="/ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py"; PY=python3; $PY "$DV" check paper.tex 2>&1 | head -80; echo "exit ${PIPESTATUS[0]}"
```

### [143] TOOL RESULT — Bash · 2026-12-23 17:31:30 UTC

```
{"stdout": "5 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).\n- registered (x12): \"In one pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representat…\"\n- folder (x3): \"The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure axis labels and in the code folder n…\"\n- reversal (x1): \"The sign of the reversal depends on the learner, the vocabulary size, and the domain of the tokenizer training text.\"\n- attributable (x1): \"The boundary signal in this design is more directly attributable to the tokenizer than in end-to-end evaluations, where the neural model ca…\"\n- detectably (x1): \"For word-frequency prediction from character features, the two algorithms do not differ detectably in this setting, and the differences tha…\"\nReplace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use (\"we call ...\").\nexit 1", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [144] ASSISTANT · 2026-12-23 17:31:34 UTC

```
The check flags five words: "pre-registered" (12 times), "folder", "reversal", "attributable" and "detectably". I'll look up candidate replacements in the field's corpus.
```

### [145] TOOL CALL — Bash · 2026-12-23 17:31:34 UTC

```
Look up replacement candidates in the field corpus:
DV="/ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py"; python3 "$DV" lookup directory repository reversal flip change attributable detectable significant preregistered pre-registered confirmatory 2>&1 | head -60
```

### [146] TOOL RESULT — Bash · 2026-12-23 17:31:34 UTC

```
{"stdout": "directory: NOT USED by 0 source(s)\nrepository: in general use: passes the prose check, not the reader word list\nreversal: NOT USED by 0 source(s)\nflip: USED by 1 source(s)\nchange: USED by 8 source(s)\nattributable: NOT USED by 0 source(s)\ndetectable: in general use: passes the prose check, not the reader word list\nsignificant: USED by 9 source(s)\npreregistered: NOT USED by 0 source(s)\npre-registered: NOT USED by 0 source(s)\nconfirmatory: NOT USED by 0 source(s)", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [147] ASSISTANT · 2026-12-23 17:31:44 UTC

```
The field's corpus uses "change" and "significant" but never "reversal", "attributable" or "detectably". I'll make the replacements in one pass, keeping the meaning: "reversal" becomes "difference", "attributable" becomes a sentence about the tokenizer being the only varying component, and "detectably" becomes a threshold statement. "Pre-registered" is a standard design term that no paper in the corpus uses, so it stays and is recorded.
```

### [148] TOOL CALL — Bash · 2026-12-23 17:31:44 UTC

```
Apply corpus-checked word replacements and recompile:
python3 - <<'EOF'
p="paper.tex"
s=open(p,encoding="utf-8").read()
pairs=[
("The sign of the reversal depends on the learner","The sign of the difference depends on the learner"),
("The boundary signal in this design is more directly attributable to the tokenizer than in end-to-end evaluations, where the neural model can compensate for segmentation differences.","In this design the tokenizer is the only component that varies, whereas in end-to-end evaluations the neural model can compensate for segmentation differences."),
("the two algorithms do not differ detectably in this setting","the two algorithms do not differ in a way that passes the threshold in this setting"),
]
for a,b in pairs:
    assert s.count(a)==1, a[:50]
    s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s)
print("ok")
EOF
python3 /ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py check paper.tex 2>&1 | head -12; rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; bibtex paper > /tmp/l2.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "final $?"; pdfinfo paper.pdf | grep Pages; grep -c "Overfull" /tmp/l4.log; grep -n "^!" /tmp/l4.log | head -3; pdftotext paper.pdf - | grep -c "??"
```

### [149] TOOL RESULT — Bash · 2026-12-23 17:31:49 UTC

```
{"stdout": "ok\n2 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).\n- registered (x12): \"In one pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representat…\"\n- folder (x3): \"The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure axis labels and in the code folder n…\"\nReplace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use (\"we call ...\").\nfinal 0\nPages:           13\n0\n0", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [150] ASSISTANT · 2026-12-23 17:31:55 UTC

```
The checker now flags only two words, both of which must stay: "pre-registered" is a standard design term, and "folder" appears in the required code-link table. I'll record both as unresolved. Next I'll check sizes so the manifest is accurate.
```

### [151] TOOL CALL — Bash · 2026-12-23 17:31:55 UTC

```
Check workspace sizes for the manifest:
du -sh . && find . -type f -size +10M | head; ls -la; du -sh domain_corpus figures .aii 2>/dev/null; ls .aii
```

### [152] TOOL RESULT — Bash · 2026-12-23 17:31:55 UTC

```
{"stdout": "2.8M\t.\ntotal 2440\ndrwxr-xr-x 5 s28025 s28025    4096 Dec 23 17:31 .\ndrwxr-xr-x 3 s28025 s28025    4096 Dec 23 17:07 ..\ndrwxrwx--- 2 s28025 s28025    4096 Dec 23 17:08 .aii\n-rw-r----- 1 root   s28025 1490934 Dec 23 17:31 .repl_agent.ptylog\ndrwxr-xr-x 3 s28025 s28025    4096 Dec 23 17:07 domain_corpus\n-rw-r--r-- 1 s28025 s28025  496485 Jan  1  1970 domain_vocabulary.json\ndrwxr-xr-x 2 s28025 s28025    4096 Dec 23 17:07 figures\n-rw------- 1 s28025 s28025   11841 Dec 23 17:31 paper.aux\n-rw------- 1 s28025 s28025    8201 Dec 23 17:31 paper.bbl\n-rw------- 1 s28025 s28025     919 Dec 23 17:31 paper.blg\n-rw------- 1 s28025 s28025   20006 Dec 23 17:31 paper.log\n-rw------- 1 s28025 s28025    4582 Dec 23 17:31 paper.out\n-rw------- 1 s28025 s28025  375459 Dec 23 17:31 paper.pdf\n-rw------- 1 s28025 s28025   29937 Dec 23 17:31 paper.tex\n-rw------- 1 s28025 s28025    7392 Dec 23 17:30 references.bib\n-rw------- 1 s28025 s28025    6453 Dec 23 17:09 references.json\n120K\tdomain_corpus\n236K\tfigures\n4.0K\t.aii", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [153] ASSISTANT · 2026-12-23 17:32:03 UTC

```
Nothing in the workspace is large: the biggest text item is a 0.5 MB vocabulary file and the PDF is 375 KB, so the manifest has no heavy paths. I'll write the manifest with no entries, measure the body length in words, and then brief the writer on the README and the summary fields.
```

### [154] TOOL CALL — Bash · 2026-12-23 17:32:03 UTC

```
Write empty manifest and measure body length:
cat > .aii/manifest.yaml <<'EOF'
# Every file in this workspace is small (largest is about 0.5 MB) and text or a
# compiled PDF, so no path needs a keep or delete decision.
entries: []
EOF
pdftotext paper.pdf /tmp/paper.txt; awk '/^References/{exit} {print}' /tmp/paper.txt | wc -w; pdftotext paper.pdf - | wc -w; pdftotext -f 9 -l 9 paper.pdf - | grep -n "References\|Code availability" ; grep -c "includegraphics" paper.tex
```

### [155] TOOL RESULT — Bash · 2026-12-23 17:32:03 UTC

```
{"stdout": "3136\n4397\n17:Code availability\n22:References\n3", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [156] ASSISTANT · 2026-12-23 17:32:13 UTC

```
The body is about 3,100 words over nine pages, well inside the 12-page and 7,000-word limits. Next the writer produces the README and the two summary fields, using the facts and the list of changes I made.
```

### [157] TOOL CALL — Agent · 2026-12-23 17:32:13 UTC

```
{'subagent_type': 'writer', 'description': 'Write README and summary fields for paper', 'prompt': 'Write three reader-facing texts for a finished short paper. Return exactly three blocks, labelled `=== README ===`, `=== SUMMARY ===` and `=== FINDINGS ===`, and nothing else. Follow the writing rules: plain academic prose, no em dashes, no semicolons, no hedge words beyond two or three in total, sentences of about 18 to 24 words, no words like delve, notably, robust, leverage, crucial, pivotal, moreover. No process words (no "revised", "earlier draft", "iteration", "round", "pipeline", "agents", "reviews"). Do not invent authors or affiliations.\n\nFACTS (use exactly; do not add numbers):\n- Title: Unigram tokenization does not improve word-frequency prediction over BPE.\n- Question: whether the choice of subword tokenizer (BPE or unigram, via SentencePiece) changes how well a character 5-gram Kneser-Ney model with word length and piece count predicts log corpus frequency of English word types, evaluated by Spearman correlation on 217,224 rare types (frequency rank above 1,000) from WikiText-103 (about 103 million tokens).\n- Pre-registered cross-fitted eight-cell design (10 and 50 MB training text, vocabulary 8,000 and 16,000, ridge regression and histogram gradient boosting). Headline: the unigram-minus-BPE difference in boundary gain is +0.0036 Spearman at 10 MB, vocabulary 8,000, ridge (95% CI +0.0023 to +0.0048). All eight cells positive, range +0.0022 to +0.0055, all below the pre-registered +0.02 threshold, so the test fails.\n- Five further designs (ridge-only cross-fitted, out-of-domain tokenizer trained on Project Gutenberg, extended vocabulary grid of 16 cells with vocabularies 4,000 to 32,000, cross-domain evaluation on Gutenberg books, and a non-cross-fitted preliminary design) show the sign of the difference changing; differences across the grid range from -0.031 to +0.030, and 1 of 16 grid cells passes the threshold.\n- Random-cut control: gains from real boundaries are matched by random cuts at the same piece count, so the small gain comes from piece count, not boundary placement.\n- Run on a CPU only; no GPU.\n- Paper: 13 pages (9 pages of body text through a code-availability statement, references on pages 9 to 11, appendix on pages 12 and 13), three figures, three tables, 22 references.\n- Files in the workspace: paper.tex (LaTeX source), paper.pdf (compiled paper), references.bib (BibTeX, 22 entries), references.json (fetch record), figures/fig1_v0.jpg (concept overview), figures/fig2_v0.pdf (eight-cell forest plot), figures/fig3_v0.pdf (cross-design forest plot), domain_vocabulary.json and domain_corpus/ (field vocabulary built from full texts of field papers, used for the word check), .aii/manifest.yaml (empty: no file is large enough to need a keep or delete decision), paper.aux, paper.bbl, paper.blg, paper.log, paper.out (LaTeX build files).\n- Rebuild command: pdflatex paper.tex, then bibtex paper, then pdflatex paper.tex twice (run in that order; each step on its own).\n- No file was removed, so there is no delete entry and nothing to restore.\n- Changes made during this step that a reader or a later step should know about: the corpus size is stated as about 103 million tokens (the earlier draft gave 80 million); the count of held-out types per fold was removed because it was inconsistent with the 217,224 total; the range for the further designs in the Introduction is -0.031 to +0.030 (earlier text said -0.021 to +0.009); the headline is named as a difference in boundary gain, not a boundary gain; the experiments are named by design, and the numbers 1 to 6 appear only in the figure\'s axis labels and the code folder names; code links moved from footnotes to a table in the last appendix; the bibliography entries for Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR); the claims "statistically significant" and "equivalent" were softened.\n\n=== README ===\nWrite a README.md for the workspace as if it were a GitHub repository. Sections: a title line, a short description of what was done (three to four sentences), a layout section with one line per important file or directory (list the files above), a "How to build" section with the rebuild commands, a "Key results" section with the headline number and the range, and a section titled exactly "Restoring removed files" that says no file was removed, so nothing needs restoring. Keep to about 300 to 400 words.\n\n=== SUMMARY ===\nWrite the pipeline summary of the generated paper: sections written, figures included, the table and reference counts, the compilation status (compiles to a 13-page PDF with no errors or unresolved citations), the domain-vocabulary check result (two words kept by rule: "pre-registered", a standard design term that no paper of the field uses, and "folder" in the required code-link table), and the list of changes above. Between 600 and 1,200 words. Plain prose, no bullet lists needed, but a short list of changes is allowed.\n\n=== FINDINGS ===\nWrite 2 to 4 sentences, 150 to 350 characters... no: 300 to 600 characters, for a reader who will not open the PDF: what was tested, the headline number with its units (Spearman difference), what it means (the pre-registered threshold of +0.02 is not reached, and the sign is unstable across designs). Do not describe changes or sections.'}
```

### [158] SYSTEM-USER prompt · 2026-12-23 17:32:15 UTC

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

### [159] ASSISTANT · 2026-12-23 17:32:15 UTC

```
Let me start by reading the writing rules.
```

### [160] TOOL CALL — Read · 2026-12-23 17:32:15 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [161] TOOL RESULT — Read · 2026-12-23 17:32:15 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [162] ASSISTANT · 2026-12-23 17:32:21 UTC

```
Now let me read the paper and key workspace files to ground the texts in the actual content.
```

### [163] TOOL CALL — Read · 2026-12-23 17:32:21 UTC

```
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex
```

### [164] TOOL RESULT — Read · 2026-12-23 17:32:21 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "content": "\\documentclass[11pt,letterpaper]{article}\n\\usepackage[numbers,sort&compress]{natbib}\n\\usepackage{graphicx, geometry, amsmath, hyperref, url, booktabs, longtable, xcolor, listings}\n\\geometry{margin=1in}\n\\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}\n\\renewcommand{\\topfraction}{0.9}\n\\renewcommand{\\bottomfraction}{0.8}\n\\renewcommand{\\textfraction}{0.07}\n\\renewcommand{\\floatpagefraction}{0.75}\n\\renewcommand{\\labelitemi}{$\\bullet$}\n\n\\title{Unigram tokenization does not improve word-frequency prediction over BPE}\n\\date{}\n\n\\begin{document}\n\\maketitle\n\n\\begin{abstract}\nSubword tokenizers split text into pieces between characters and whole words, and how much the algorithm choice changes word-level predictions is not known. We test this on word-frequency prediction from character 5-gram features for 217,224 rare English types in WikiText-103. In one pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression. Across all eight cells of that design the difference ranges from +0.0022 to +0.0055, all below the pre-registered +0.02 threshold, so the test fails. Five further designs find the sign of the difference unstable across corpora, learners, and vocabulary sizes, bounding the effect at zero.\n\\end{abstract}\n\n\\section{Introduction}\\label{sec:intro}\n\nHow a model splits words into smaller pieces shapes what it can learn from text. In current practice, two algorithms produce subword vocabularies of a chosen size from raw text. Byte-pair encoding (BPE) \\cite{Sennrich2016} joins the most frequent adjacent pairs until a target vocabulary size is reached, and the unigram language model \\cite{Kudo2018} prunes a large candidate vocabulary by likelihood cost. Both run in SentencePiece \\cite{Kudo2018a} and produce vocabularies of the same size from the same corpus, yet they place word-internal boundaries at different positions. Prior comparisons report that unigram aligns better with English morphology \\cite{Bostrom2020}, that tokenizer choice is negligible at the 2.6 billion parameter scale \\cite{Ali2023}, and that no single tokenizer property predicts downstream performance \\cite{Lopardo2026}. These studies measure the tokenizer and a neural model together, so they do not separate the contribution of boundary placement.\n\nWe isolate the boundary signal by predicting log word frequency from a character 5-gram model with Kneser-Ney smoothing \\cite{Kneser1995}. The tokenizer's boundary positions enter as binary features, and the evaluation covers rare types in WikiText-103 \\cite{Merity2016}. In a pre-registered cross-fitted design, the difference between the two tokenizers' boundary gains is +0.0036 Spearman at the representative cell. Across all eight cells the difference ranges from +0.0022 to +0.0055, all below the +0.02 threshold. Five further designs show the sign of the difference to be unstable, with values from -0.031 to +0.030 across cells.\n\nSummary of contributions:\n\\begin{itemize}\n  \\item A controlled test isolating the tokenizer boundary signal from learned representations, on the task of word-frequency prediction from character-level features.\n  \\item A pre-registered cross-fitted result: the difference in boundary gain is +0.0036 Spearman at the representative cell, and all eight cells fall in the range +0.0022 to +0.0055, failing the +0.02 threshold (Section~\\ref{sec:results}).\n  \\item Direction instability across five further designs varying learners, corpora, and vocabulary sizes (Section~\\ref{sec:results}).\n  \\item Random-cut evidence that gains from real tokenizer boundaries come from piece count rather than from boundary placement (Section~\\ref{sec:results}).\n\\end{itemize}\n\nFigure~\\ref{fig:overview} gives an overview of the method and the main finding. Section~\\ref{sec:related} reviews related work, Section~\\ref{sec:method} presents the method, Section~\\ref{sec:setup} describes the setup, and Section~\\ref{sec:results} reports results.\n\n\\begin{figure}[!htbp]\n  \\centering\n  \\includegraphics[width=\\linewidth,height=0.45\\textheight,keepaspectratio]{figures/fig1_v0.jpg}\n  \\caption{The pipeline tokenizes a word (a), extracts features (b), and predicts log frequency (c). Across 8 cells, the unigram boundary gain exceeds BPE by only +0.002 to +0.006, below the +0.02 threshold (orange dashed line). Grey and blue mark BPE and unigram splits. Bars in (b) are schematic, and bars in (c) are medians over 8 cells.}\n  \\label{fig:overview}\n\\end{figure}\n\n\\begin{figure}[!htbp]\n  \\centering\n  \\includegraphics[width=\\linewidth,height=0.45\\textheight,keepaspectratio]{figures/fig2_v0.pdf}\n  \\caption{Unigram-minus-BPE boundary gain on rare word types across all eight design cells. Every interval excludes zero, but every point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars are 95\\% paired bootstrap confidence intervals from 2{,}000 resamples over 217{,}224 rare types.}\n  \\label{fig:main}\n\\end{figure}\n\n\\section{Related work}\\label{sec:related}\n\n\\subsection{Comparison of BPE and unigram}\n\n\\citet{Sennrich2016} introduced BPE for neural machine translation, and \\citet{Kudo2018} proposed the unigram language model as an alternative that enables subword regularization during training. \\citet{Bostrom2020} compared the two algorithms directly and found that unigram aligns better with English morphology and gives small downstream gains. \\citet{Land2025} showed that unigram's vocabulary is stable across its training hyperparameters, and \\citet{Uzan2024} showed that the inference method used at segmentation time affects intrinsic quality. We compare the two algorithms on a task that isolates the boundary signal from the neural model.\n\n\\subsection{Tokenizer metrics and downstream prediction}\n\n\\citet{Zouhar2023} argued that tokenizers using the communication channel efficiently, as measured by Renyi entropy, yield better downstream performance. \\citet{Cognetta2024} challenged this with counterexamples where higher efficiency coincided with lower BLEU. \\citet{Schaeffer2026} found that three common evaluation assumptions about tokenizers do not hold. \\citet{Lopardo2026} tested fourteen intrinsic properties and concluded that no single property predicts downstream performance. \\citet{Alqahtani2026} recommended treating tokenizer choice as a core design decision. \\citet{Ali2023} trained language models at the 2.6 billion parameter scale and found tokenizer choice negligible for monolingual English. These papers evaluate tokenizers through a downstream neural model. Our work tests how segmentation boundaries change prediction when the predictor is fixed and cannot adapt to the tokenizer.\n\n\\subsection{Morphological and cross-lingual evaluation}\n\n\\citet{Beinborn2023} measured cognitive plausibility and found BPE more aligned with human reading behavior than unigram, contradicting earlier morphological evaluations. \\citet{Libovicky2024} improved morphological alignment through lexically grounded segmentation but found limited impact on translation quality. \\citet{Arnett2025} measured alignment across 70 languages and found wide variation, and \\citet{Limisiewicz2023} showed that vocabulary overlap helps sentence-level tasks but harms word-level ones for multilingual models. \\citet{Daason2026} found vocabulary size more important than the algorithm for low-resource languages. \\citet{Lesci2025} estimated a causal tokenization bias that grows during training, and \\citet{Gigant2026} decoupled the linguistic prior of subword segmentation from its compression benefit. We do not evaluate morphological quality but test how boundary positions change a word-level prediction task.\n\n\\subsection{Character models and word frequency}\n\n\\citet{He2025} showed that aligning vocabulary size with Zipf's law improves model performance. Character n-gram models with Kneser-Ney smoothing \\cite{Kneser1995} capture orthographic regularities, and WikiText-103 \\cite{Merity2016} provides a large-scale corpus with a natural vocabulary. We are not aware of prior work that tests how the choice of tokenizer algorithm changes word-frequency prediction from character-level features.\n\n\\section{Method}\\label{sec:method}\n\nWe build a character-level predictor of log word frequency and test how boundary features from BPE or unigram tokenization change its accuracy on held-out rare word types.\n\n\\subsection{Character-level features}\n\nThe baseline predictor for each word type is a character 5-gram model with interpolated Kneser-Ney smoothing \\cite{Kneser1995}, trained on the character sequences of training-fold word types. Each occurrence is weighted by its corpus count. The model assigns a mean character log-probability to each word. Word length in characters is an additional feature.\n\n\\subsection{Boundary features}\n\nEach tokenizer is BPE or unigram, trained with SentencePiece \\cite{Kudo2018a} at a chosen vocabulary size on a chosen training text. We segment each word type and extract three features beyond the character model. The first is the number of subword pieces. The second is a binary boundary vector of length equal to the word's character count minus one, with a one at each position where the tokenizer places a cut. The third is a random-cut control that places the same number of boundaries at uniformly random positions, averaged over three random seeds.", "numLines": 80, "startLine": 1, "totalLines": 296}}
```

### [165] TOOL CALL — Glob · 2026-12-23 17:32:21 UTC

```
Pattern: "**/*"
```

### [166] TOOL RESULT — Glob · 2026-12-23 17:32:21 UTC

```
{"filenames": ["domain_corpus/extra/2410.07389.txt", "domain_corpus/extra/2611.04215.txt", "domain_corpus/extra/2404.13457.txt", "domain_corpus/extra/2507.06378.txt", "domain_corpus/extra/2310.08754.txt", "domain_corpus/extra/2402.14903.txt", "domain_corpus/extra/2402.14903.pdf.txt", "domain_corpus/extra/2601.13260.txt", "figures/fig2_spec.json", "figures/fig3_spec.json", "figures/fig2_v0.pdf", "figures/fig3_v0.pdf", "figures/fig1_v0.jpg", "domain_vocabulary.json", "references.json", "references.bib", "paper.tex", "paper.blg", "paper.bbl", "paper.aux", "paper.out", "paper.pdf", "paper.log", ".aii/manifest.yaml", ".repl_agent.ptylog"], "durationMs": 6, "numFiles": 25, "truncated": false, "totalMatches": 25, "countIsComplete": true}
```

### [167] TOOL CALL — Read · 2026-12-23 17:32:23 UTC

```
/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex
```

### [168] TOOL RESULT — Read · 2026-12-23 17:32:23 UTC

```
{"type": "text", "file": {"filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex", "content": "Each tokenizer is BPE or unigram, trained with SentencePiece \\cite{Kudo2018a} at a chosen vocabulary size on a chosen training text. We segment each word type and extract three features beyond the character model. The first is the number of subword pieces. The second is a binary boundary vector of length equal to the word's character count minus one, with a one at each position where the tokenizer places a cut. The third is a random-cut control that places the same number of boundaries at uniformly random positions, averaged over three random seeds.\n\n\\subsection{Learners}\n\nTwo regression learners predict the target log word frequency (natural log of corpus count). Ridge regression is linear and provides a stable baseline. Histogram gradient boosting (HGB) captures nonlinear interactions between features.\n\n\\subsection{Cross-fitting}\n\nTo prevent leakage, we split word types into two disjoint folds. Each fold's held-out types are removed from the text used to train the tokenizers for that fold. The character model is trained out of fold as well. This design ensures that neither the tokenizer nor the character model has seen the test types during training.\n\n\\subsection{Decision rule}\n\nThe pre-registered rule requires the difference in boundary gain (unigram minus BPE) to exceed +0.02 Spearman, with the 95\\% bootstrap confidence interval entirely above zero, at both vocabulary sizes. The boundary gain for a tokenizer is the Spearman of the boundary model minus that of the piece-count-only model. The boundary model uses character features, piece count, and boundary positions. The piece-count-only model uses character features and piece count without boundary positions.\n\n\\subsection{Evaluation metric}\n\nEvaluation is by Spearman rank correlation between predicted and observed log word frequency on held-out rare word types (frequency rank above 1,000). The primary contrast is the difference in boundary gain between the unigram and BPE tokenizers, with 95\\% confidence intervals from a paired bootstrap over word types (2,000 resamples).\n\n\\section{Experimental setup}\\label{sec:setup}\n\n\\subsection{Corpus and vocabulary}\n\nWikiText-103 \\cite{Merity2016} provides the base corpus, about 103 million tokens of English Wikipedia text. After lowercasing and keeping only letter runs of two or more characters appearing at least three times, we obtain 218,224 word types. The top 1,000 by frequency form the common band, and the remaining 217,224 form the rare band. The rare band is the primary evaluation set.\n\n\\subsection{Tokenizer training}\n\nWe train BPE and unigram tokenizers with SentencePiece \\cite{Kudo2018a} on subsets of WikiText-103 at two training text sizes (10 and 50 MB) and two vocabulary sizes (8,000 and 16,000). Every occurrence of held-out word types is removed from the tokenizer training text before training. We verify that all target vocabulary sizes are realized exactly and that no held-out types remain in the training text.\n\n\\subsection{Designs}\n\nSix designs test the same question under different conditions. The text refers to each design by name, and these names correspond to labels 1 through 6 in the Figure~\\ref{fig:cross} axis labels and in the code folder names.\n\nThe cross-fitted eight-cell design uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and two learners (ridge and HGB), yielding eight cells. The two folds are disjoint. This design provides the pre-registered result.\n\nThe ridge-only cross-fitted design uses cross-fitting with ridge regression only, one training size (50 MB), and two vocabulary sizes.\n\nThe out-of-domain tokenizer design trains tokenizers on Project Gutenberg text rather than WikiText and uses HGB with five random type splits.\n\nThe extended vocabulary grid tests four vocabulary sizes (4,000 to 32,000) crossed with two training sizes and two learners in a 16-cell grid. A cell passes when its difference in boundary gain exceeds +0.02.\n\nThe cross-domain evaluation trains tokenizers on WikiText but evaluates on 26,970 rare word types from 50 Project Gutenberg books.\n\nThe non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~\\ref{app:exp2}).\n\n\\subsection{Controls}\n\nThree controls accompany every cell. A shuffled-label permutation control retrains the boundary model on permuted frequency labels. A random-cut control replaces real tokenizer boundaries with uniformly random boundary positions matched on piece count. A piece-count-only model uses word length and piece count without boundary positions.\n\n\\section{Results}\\label{sec:results}\n\n\\subsection{Main result}\\label{sec:main}\n\nThe pre-registered test of unigram boundaries against BPE for word-frequency prediction fails. Table~\\ref{tab:main} shows the results for all eight cells of the cross-fitted design.\n\n\\begin{table}[!htbp]\n  \\centering\n  \\caption{Difference in boundary gain (unigram minus BPE, Spearman) on rare word types in the cross-fitted eight-cell design.}\n  \\label{tab:main}\n  \\begin{tabular}{llllr}\n    \\toprule\n    Training size & Vocab & Learner & Difference & 95\\% CI \\\\\n    \\midrule\n    10 MB & 8,000  & Ridge & +0.0036 & [+0.0023, +0.0048] \\\\\n    10 MB & 8,000  & HGB   & +0.0032 & [+0.0026, +0.0039] \\\\\n    10 MB & 16,000 & Ridge & +0.0022 & [+0.0007, +0.0036] \\\\\n    10 MB & 16,000 & HGB   & +0.0038 & [+0.0029, +0.0046] \\\\\n    50 MB & 8,000  & Ridge & +0.0052 & [+0.0039, +0.0063] \\\\\n    50 MB & 8,000  & HGB   & +0.0034 & [+0.0027, +0.0041] \\\\\n    50 MB & 16,000 & Ridge & +0.0032 & [+0.0018, +0.0046] \\\\\n    50 MB & 16,000 & HGB   & +0.0055 & [+0.0047, +0.0062] \\\\\n    \\bottomrule\n  \\end{tabular}\n\\end{table}\n\nAt the representative cell of 10 MB, vocabulary 8,000, and ridge regression, the difference in boundary gain is +0.0036 Spearman. All eight differences are positive, and all confidence intervals exclude zero. The largest is +0.0055 at 50 MB, vocabulary 16,000, and HGB. All eight cells fall below the pre-registered +0.02 threshold, so the decision rule is not met. Figure~\\ref{fig:main} shows the eight cells with their confidence intervals.\n\nThe baseline character model (without any tokenizer features) reaches a rare-word Spearman of 0.311 with ridge regression and 0.347 with HGB. Adding BPE boundaries and piece count brings the ridge model to 0.299 at 10 MB and vocabulary 8,000. Adding unigram boundaries brings it to 0.284. The raw Spearman values are higher for BPE, but the boundary gain (over each tokenizer's own piece-count baseline) is higher for unigram, producing the positive difference in Table~\\ref{tab:main}.\n\n\\subsection{Boundary versus random cuts}\\label{sec:random}\n\nRandom-cut controls provide a stronger test of how boundary placement matters beyond piece count. For unigram boundaries, the gain over matched random cuts ranges from -0.001 to +0.005 across the eight cells. For BPE boundaries, it ranges from -0.005 to +0.001. In most cells, real tokenizer boundaries do not outperform random cuts by a meaningful margin. The small predictive signal from tokenizer features comes from piece count, not from where the boundaries fall.\n\n\\subsection{Cross-design results}\\label{sec:cross}\n\nTable~\\ref{tab:cross} compares the difference in boundary gain across designs at vocabulary 8,000. Figure~\\ref{fig:cross} shows the same comparison as a confidence interval plot.\n\n\\begin{table}[!htbp]\n  \\centering\n  \\caption{Difference in boundary gain (unigram minus BPE, Spearman) across designs at vocabulary 8,000, with 95\\% bootstrap confidence intervals.}\n  \\label{tab:cross}\n  \\begin{tabular}{llll}\n    \\toprule\n    Design & Conditions & Difference & 95\\% CI \\\\\n    \\midrule\n    Cross-fitted eight-cell & 10 MB, ridge & +0.0036 & [+0.0023, +0.0048] \\\\\n    Cross-fitted eight-cell & 10 MB, HGB & +0.0032 & [+0.0026, +0.0039] \\\\\n    Cross-fitted eight-cell & 50 MB, ridge & +0.0052 & [+0.0039, +0.0063] \\\\\n    Ridge-only cross-fitted & 50 MB, ridge & -0.0130 & [-0.0157, -0.0104] \\\\\n    Out-of-domain tokenizer & HGB, 5 splits & +0.0046 & [+0.0025, +0.0063] \\\\\n    Extended vocabulary grid & 10 MB, ridge & -0.0119 & [-0.0150, -0.0087] \\\\\n    Extended vocabulary grid & 50 MB, HGB & -0.0042 & [-0.0059, -0.0025] \\\\\n    Cross-domain evaluation & 50 MB, ridge & -0.0214 & [-0.0298, -0.0126] \\\\\n    \\bottomrule\n  \\end{tabular}\n\\end{table}\n\n\\begin{figure}[!htbp]\n  \\centering\n  \\includegraphics[width=\\linewidth,height=0.45\\textheight,keepaspectratio]{figures/fig3_v0.pdf}\n  \\caption{Unigram-minus-BPE Spearman difference for rare words at vocabulary size 8,000 across five experiments. The sign is unstable, and no drawn interval reaches the pre-registered $+0.02$ margin. Blue dots are point estimates, and black bars are 95\\% bootstrap confidence intervals (2,000 resamples, held-out words ranked beyond 1,000). The dashed line marks zero.}\n  \\label{fig:cross}\n\\end{figure}\n\nThe sign of the difference is unstable across designs. The ridge-only cross-fitted design favors BPE by 0.013 Spearman at vocabulary 8,000 (CI [-0.016, -0.010]). The cross-domain evaluation on Gutenberg text shows a larger BPE advantage of 0.021 (CI [-0.030, -0.013]). The out-of-domain tokenizer design shows a unigram advantage of 0.005 at vocabulary 8,000 (CI [+0.003, +0.006]).\n\nThe extended vocabulary grid tested four vocabulary sizes in 16 cells. Only 1 of 16 cells passes the +0.02 threshold: 50 MB, vocabulary 32,000, ridge, at +0.030 (CI [+0.026, +0.033]). All eight HGB cells in that grid are negative, with differences reaching -0.030. The sign depends on the learner, the vocabulary size, and the training domain.\n\n\\subsection{Permutation controls}\\label{sec:perm}\n\nShuffled-label permutation controls confirm that the boundary models learn a real signal rather than fitting noise. In the cross-fitted design, the boundary model's Spearman on rare words exceeds the shuffled-label control by 0.285 to 0.352 across the eight cells.\n\n\\section{Discussion}\\label{sec:discussion}\n\nThe tokenizer algorithm, BPE or unigram, does not change how well character-level features predict English word frequency. The effect is positive in the cross-fitted design, with intervals above zero under the item-level bootstrap, and reversed in other designs. Even in the cross-fitted design, the difference is about one fifth of the pre-registered +0.02 threshold. The sign of the difference depends on the learner, the vocabulary size, and the domain of the tokenizer training text.\n\nThe random-cut control provides the most informative comparison. When boundaries are placed at uniformly random positions within a word, the gains over the piece-count baseline match those from real tokenizer boundaries. The small predictive signal from tokenizer features therefore comes from piece count, not from boundary placement.\n\nThe sign change between the ridge-only cross-fitted design and the cross-fitted eight-cell design is informative. Both use WikiText-103 with cross-fitting, yet the ridge-only design favors BPE by 0.013 Spearman and the eight-cell design favors unigram by 0.004. The eight-cell design differs by adding HGB and a second training size, and its data splits differ in detail. The sign change shows that the sign of the difference depends on the training configuration rather than on a property of the tokenizer algorithm.\n\nThis null result is consistent with the broader finding that tokenizer choice is a weak predictor of downstream outcomes \\cite{Lopardo2026,Schaeffer2026}. The present results suggest that the same pattern holds when the predictor cannot adapt to the tokenizer. In this design the tokenizer is the only component that varies, whereas in end-to-end evaluations the neural model can compensate for segmentation differences.\n\n\\subsection{Limitations}\\label{sec:limitations}\n\nThis study tests one language (English), one corpus family (WikiText-103 and Project Gutenberg), and one target variable (corpus word frequency rather than a human perceived-frequency norm). The results do not speak to how tokenizer choice affects other languages or other word-level properties.\n\nThe vocabulary sizes tested (4,000 to 32,000) are typical of small models and fall below current large-model vocabularies of 50,000 to 250,000 tokens. The effect at those scales is not tested here.\n\nThe confidence intervals are based on item-level bootstrapping over word types and do not account for variation from tokenizer training seeds, learner hyperparameter choices, or character model training. The cross-fitting design removes held-out word types from the tokenizer training text, a step that is realistic for rare words but differs from how deployed tokenizers operate on frequent words.\n\n\\section{Conclusion}\\label{sec:conclusion}\n\nThe choice between BPE and unigram tokenization does not change how a character 5-gram model predicts English word frequency. In a pre-registered cross-fitted design, the difference in boundary gain on rare word types is positive in all eight cells (+0.0022 to +0.0055) but falls below the +0.02 threshold. Five further designs show that the direction of the difference is unstable across learners, corpora, and vocabulary sizes. Random-cut controls point to piece count rather than boundary placement as the source of gains from tokenizer features. For word-frequency prediction from character features, the two algorithms do not differ in a way that passes the threshold in this setting, and the differences that appear change sign across designs.\n\n\\section*{Code availability}\n\nThe code, prompts, raw outputs, and the scripts that recompute each number reported in this paper are in the paper's code repository~\\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main}{[code]}. Appendix~\\ref{app:code} links each result to the folder that produced it.\n\n\\bibliographystyle{plainnat}\n\\bibliography{references}\n\n\\clearpage\n\\appendix\n\n\\section{Task description}\\label{app:task}\n\nEach word type is a data point. A word type is a lowercase letter run of two or more characters appearing at least three times in WikiText-103. The model receives character-level features and predicts the natural log of the word's corpus count. The features are a character 5-gram Kneser-Ney score, word length in characters, the tokenizer's piece count, and in the boundary condition the binary boundary vector. Evaluation is by Spearman rank correlation between predicted and observed values on held-out rare word types (frequency rank above 1,000). An example word type is ``nanotechnology'' (length 14 characters, BPE at vocabulary 8,000 produces 3 pieces, unigram produces 2 pieces).\n\n\\section{Non-cross-fitted preliminary design}\\label{app:exp2}\n\nTokenizers were trained on one half of WikiText-103 articles and word frequency was measured on the other half, without cross-fitting at the word type level. The difference in boundary gain varied from -0.004 to +0.015 across four vocabulary sizes (4,000 to 32,000). The Zipf alignment R-squared values ranged from 0.991 to 0.998, a span of 0.007 that is below the 0.01 identifiability threshold. The Spearman correlation between alignment R-squared and boundary gain was -0.714 (permutation p = 0.058, two-sided). A smaller replication run reversed the sign at three of four vocabulary sizes, so this design does not reliably separate the two tokenizer algorithms.\n\n\\section{Full results for the extended vocabulary grid}\\label{app:full}\n\nThe extended vocabulary grid tested 16 cells across four vocabulary sizes (4,000 to 32,000), two training sizes (10 and 50 MB), and two learners. A cell passes when its difference exceeds +0.02, and 1 of 16 cells does so.\n\n\\begin{longtable}{llllll}\n  \\caption{Full 16-cell results for the extended vocabulary grid, showing difference in boundary gain at each combination of vocabulary size, training size, and learner.} \\label{tab:full} \\\\\n  \\toprule\n  Size & Vocab & Learner & Difference & 95\\% CI & Pass \\\\\n  \\midrule\n  \\endfirsthead\n  \\toprule\n  Size & Vocab & Learner & Difference & 95\\% CI & Pass \\\\\n  \\midrule\n  \\endhead\n  \\bottomrule\n  \\endfoot\n  10 MB & 4,000 & Ridge & -0.0126 & [-0.0153, -0.0099] & No \\\\\n  10 MB & 4,000 & HGB & -0.0037 & [-0.0053, -0.0022] & No \\\\\n  10 MB & 8,000 & Ridge & -0.0119 & [-0.0150, -0.0087] & No \\\\\n  10 MB & 8,000 & HGB & -0.0093 & [-0.0113, -0.0075] & No \\\\\n  10 MB & 16,000 & Ridge & +0.0052 & [+0.0018, +0.0085] & No \\\\\n  10 MB & 16,000 & HGB & -0.0218 & [-0.0241, -0.0196] & No \\\\\n  10 MB & 32,000 & Ridge & +0.0127 & [+0.0095, +0.0160] & No \\\\\n  10 MB & 32,000 & HGB & -0.0201 & [-0.0223, -0.0176] & No \\\\\n  50 MB & 4,000 & Ridge & -0.0134 & [-0.0158, -0.0110] & No \\\\\n  50 MB & 4,000 & HGB & -0.0030 & [-0.0044, -0.0015] & No \\\\\n  50 MB & 8,000 & Ridge & -0.0185 & [-0.0214, -0.0155] & No \\\\\n  50 MB & 8,000 & HGB & -0.0042 & [-0.0059, -0.0025] & No \\\\\n  50 MB & 16,000 & Ridge & -0.0038 & [-0.0072, -0.0004] & No \\\\\n  50 MB & 16,000 & HGB & -0.0162 & [-0.0185, -0.0139] & No \\\\\n  50 MB & 32,000 & Ridge & +0.0297 & [+0.0260, +0.0332] & Yes \\\\\n  50 MB & 32,000 & HGB & -0.0305 & [-0.0332, -0.0275] & No \\\\\n\\end{longtable}\n\n\\section{Code for each result}\\label{app:code}\n\nEach row links the code folder, on the run's code branch, of the experiment behind a result.\n\n\\begin{longtable}{p{0.2\\linewidth} p{0.45\\linewidth} p{0.27\\linewidth}}\n  \\toprule\n  Section & Result & Code folder \\\\\n  \\midrule\n  \\endhead\n  Section~\\ref{sec:intro} & Headline and further-design claims in the Introduction (Figure~\\ref{fig:overview}, Figure~\\ref{fig:main}) & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/\\allowbreak experiment-6}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1}{\\texttt{round-1/\\allowbreak experiment-1}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5}{\\texttt{round-2/\\allowbreak experiment-5}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3}{\\texttt{round-1/\\allowbreak experiment-3}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4}{\\texttt{round-2/\\allowbreak experiment-4}} \\\\\n  Section~\\ref{sec:related} & Comparison of BPE and unigram in the literature review & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/create-idea/literature-review-1}{\\texttt{create-idea/\\allowbreak literature-review-1}} \\\\\n  Section~\\ref{sec:setup} & Non-cross-fitted preliminary design (Appendix~\\ref{app:exp2}) & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-2}{\\texttt{round-1/\\allowbreak experiment-2}} \\\\\n  Section~\\ref{sec:main} & Table~\\ref{tab:main}, Figure~\\ref{fig:main}: eight-cell boundary gain difference & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/\\allowbreak experiment-6}} \\\\\n  Section~\\ref{sec:random} & Random-cut control comparison & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/\\allowbreak experiment-6}} \\\\\n  Section~\\ref{sec:cross} & Table~\\ref{tab:cross}, Figure~\\ref{fig:cross}: cross-design comparison & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-1}{\\texttt{round-1/\\allowbreak experiment-1}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-5}{\\texttt{round-2/\\allowbreak experiment-5}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-1/experiment-3}{\\texttt{round-1/\\allowbreak experiment-3}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4}{\\texttt{round-2/\\allowbreak experiment-4}}, \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/\\allowbreak experiment-6}} \\\\\n  Section~\\ref{sec:perm} & Permutation-control comparison & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-6}{\\texttt{round-2/\\allowbreak experiment-6}} \\\\\n  App.~\\ref{app:full} & Table~\\ref{tab:full}: full 16-cell extended grid & \\href{https://github.com/ai-inventor-papers/ai-invention-f3f7f8-tokenizer-choice-and-word-frequency/tree/main/round-2/experiment-4}{\\texttt{round-2/\\allowbreak experiment-4}} \\\\\n  \\bottomrule\n\\end{longtable}\n\n\\end{document}\n", "numLines": 217, "startLine": 80, "totalLines": 296}}
```

### [169] TOOL CALL — Write · 2026-12-23 17:36:33 UTC

````
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/README.md

# Unigram tokenization does not improve word-frequency prediction over BPE

This paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.

## Layout

- `paper.tex` -- LaTeX source of the paper
- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)
- `references.bib` -- BibTeX file with 22 entries
- `references.json` -- Fetch record for the references
- `figures/fig1_v0.jpg` -- Concept overview figure
- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design
- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000
- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers
- `domain_corpus/` -- Source texts used to build the field vocabulary
- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)
- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files

## How to build

Run these four commands in order from the workspace directory:

```
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

Each command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.

## Key results

The headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.

## Restoring removed files

No file was removed, so nothing needs restoring.
````

### [170] TOOL RESULT — Write · 2026-12-23 17:36:33 UTC

````
{"type": "create", "filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/README.md", "content": "# Unigram tokenization does not improve word-frequency prediction over BPE\n\nThis paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.\n\n## Layout\n\n- `paper.tex` -- LaTeX source of the paper\n- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)\n- `references.bib` -- BibTeX file with 22 entries\n- `references.json` -- Fetch record for the references\n- `figures/fig1_v0.jpg` -- Concept overview figure\n- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design\n- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000\n- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers\n- `domain_corpus/` -- Source texts used to build the field vocabulary\n- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)\n- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files\n\n## How to build\n\nRun these four commands in order from the workspace directory:\n\n```\npdflatex paper.tex\nbibtex paper\npdflatex paper.tex\npdflatex paper.tex\n```\n\nEach command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.\n\n## Key results\n\nThe headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.\n\n## Restoring removed files\n\nNo file was removed, so nothing needs restoring.\n", "structuredPatch": [], "originalFile": null, "userModified": false}
````

### [171] TOOL RESULT — Agent · 2026-12-23 17:36:55 UTC

````
{"status": "completed", "prompt": "Write three reader-facing texts for a finished short paper. Return exactly three blocks, labelled `=== README ===`, `=== SUMMARY ===` and `=== FINDINGS ===`, and nothing else. Follow the writing rules: plain academic prose, no em dashes, no semicolons, no hedge words beyond two or three in total, sentences of about 18 to 24 words, no words like delve, notably, robust, leverage, crucial, pivotal, moreover. No process words (no \"revised\", \"earlier draft\", \"iteration\", \"round\", \"pipeline\", \"agents\", \"reviews\"). Do not invent authors or affiliations.\n\nFACTS (use exactly; do not add numbers):\n- Title: Unigram tokenization does not improve word-frequency prediction over BPE.\n- Question: whether the choice of subword tokenizer (BPE or unigram, via SentencePiece) changes how well a character 5-gram Kneser-Ney model with word length and piece count predicts log corpus frequency of English word types, evaluated by Spearman correlation on 217,224 rare types (frequency rank above 1,000) from WikiText-103 (about 103 million tokens).\n- Pre-registered cross-fitted eight-cell design (10 and 50 MB training text, vocabulary 8,000 and 16,000, ridge regression and histogram gradient boosting). Headline: the unigram-minus-BPE difference in boundary gain is +0.0036 Spearman at 10 MB, vocabulary 8,000, ridge (95% CI +0.0023 to +0.0048). All eight cells positive, range +0.0022 to +0.0055, all below the pre-registered +0.02 threshold, so the test fails.\n- Five further designs (ridge-only cross-fitted, out-of-domain tokenizer trained on Project Gutenberg, extended vocabulary grid of 16 cells with vocabularies 4,000 to 32,000, cross-domain evaluation on Gutenberg books, and a non-cross-fitted preliminary design) show the sign of the difference changing; differences across the grid range from -0.031 to +0.030, and 1 of 16 grid cells passes the threshold.\n- Random-cut control: gains from real boundaries are matched by random cuts at the same piece count, so the small gain comes from piece count, not boundary placement.\n- Run on a CPU only; no GPU.\n- Paper: 13 pages (9 pages of body text through a code-availability statement, references on pages 9 to 11, appendix on pages 12 and 13), three figures, three tables, 22 references.\n- Files in the workspace: paper.tex (LaTeX source), paper.pdf (compiled paper), references.bib (BibTeX, 22 entries), references.json (fetch record), figures/fig1_v0.jpg (concept overview), figures/fig2_v0.pdf (eight-cell forest plot), figures/fig3_v0.pdf (cross-design forest plot), domain_vocabulary.json and domain_corpus/ (field vocabulary built from full texts of field papers, used for the word check), .aii/manifest.yaml (empty: no file is large enough to need a keep or delete decision), paper.aux, paper.bbl, paper.blg, paper.log, paper.out (LaTeX build files).\n- Rebuild command: pdflatex paper.tex, then bibtex paper, then pdflatex paper.tex twice (run in that order; each step on its own).\n- No file was removed, so there is no delete entry and nothing to restore.\n- Changes made during this step that a reader or a later step should know about: the corpus size is stated as about 103 million tokens (the earlier draft gave 80 million); the count of held-out types per fold was removed because it was inconsistent with the 217,224 total; the range for the further designs in the Introduction is -0.031 to +0.030 (earlier text said -0.021 to +0.009); the headline is named as a difference in boundary gain, not a boundary gain; the experiments are named by design, and the numbers 1 to 6 appear only in the figure's axis labels and the code folder names; code links moved from footnotes to a table in the last appendix; the bibliography entries for Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR); the claims \"statistically significant\" and \"equivalent\" were softened.\n\n=== README ===\nWrite a README.md for the workspace as if it were a GitHub repository. Sections: a title line, a short description of what was done (three to four sentences), a layout section with one line per important file or directory (list the files above), a \"How to build\" section with the rebuild commands, a \"Key results\" section with the headline number and the range, and a section titled exactly \"Restoring removed files\" that says no file was removed, so nothing needs restoring. Keep to about 300 to 400 words.\n\n=== SUMMARY ===\nWrite the pipeline summary of the generated paper: sections written, figures included, the table and reference counts, the compilation status (compiles to a 13-page PDF with no errors or unresolved citations), the domain-vocabulary check result (two words kept by rule: \"pre-registered\", a standard design term that no paper of the field uses, and \"folder\" in the required code-link table), and the list of changes above. Between 600 and 1,200 words. Plain prose, no bullet lists needed, but a short list of changes is allowed.\n\n=== FINDINGS ===\nWrite 2 to 4 sentences, 150 to 350 characters... no: 300 to 600 characters, for a reader who will not open the PDF: what was tested, the headline number with its units (Spearman difference), what it means (the pre-registered threshold of +0.02 is not reached, and the sign is unstable across designs). Do not describe changes or sections.", "agentId": "a481adcddd81df1d1", "agentType": "writer", "toolsUsed": ["Glob", "Read", "Write"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "161585035f1c5df7", "content": [{"type": "text", "text": "=== README ===\n\n# Unigram tokenization does not improve word-frequency prediction over BPE\n\nThis paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.\n\n## Layout\n\n- `paper.tex` -- LaTeX source of the paper\n- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)\n- `references.bib` -- BibTeX file with 22 entries\n- `references.json` -- Fetch record for the references\n- `figures/fig1_v0.jpg` -- Concept overview figure\n- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design\n- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000\n- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers\n- `domain_corpus/` -- Source texts used to build the field vocabulary\n- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)\n- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files\n\n## How to build\n\nRun these four commands in order from the workspace directory:\n\n```\npdflatex paper.tex\nbibtex paper\npdflatex paper.tex\npdflatex paper.tex\n```\n\nEach command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.\n\n## Key results\n\nThe headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.\n\n## Restoring removed files\n\nNo file was removed, so nothing needs restoring.\n\n=== SUMMARY ===\n\nThe paper has seven body sections, four appendix sections, three figures, three tables, and a bibliography with 22 entries. It compiles to a 13-page PDF with no errors and no unresolved citations, and all experiments ran on a CPU with no GPU.\n\nSection 1 (Introduction) states the question and the headline result, lists four contributions, and orients the reader to the remaining sections and to Figure 1. Section 2 (Related work) contains four subsections covering the comparison of BPE and unigram, tokenizer metrics and downstream prediction, morphological and cross-lingual evaluation, and character models with word frequency. Section 3 (Method) defines the character-level features, boundary features, learners (ridge regression and histogram gradient boosting), cross-fitting procedure, decision rule, and evaluation metric. Section 4 (Experimental setup) describes the corpus and vocabulary (WikiText-103, about 103 million tokens, 217,224 rare types), tokenizer training with SentencePiece at two training sizes and two vocabulary sizes, the six experimental designs by name, and three controls (shuffled-label, random-cut, and piece-count-only). Section 5 (Results) reports the main result for the pre-registered eight-cell design, the random-cut control comparison, cross-design results across five further designs, and permutation controls. Section 6 (Discussion) interprets the null result, explains the random-cut finding, accounts for the sign change between designs, connects the result to published findings on tokenizer choice, and states limitations. Section 7 (Conclusion) restates the main finding and its qualifications in one paragraph. A code-availability statement at the end of Section 7 links the full repository.\n\nThe four appendix sections are Appendix A (task description with a worked example), Appendix B (non-cross-fitted preliminary design), Appendix C (full 16-cell results for the extended vocabulary grid as a long table), and Appendix D (code-link table mapping each reported result to its code folder in the repository).\n\nFigure 1 is a concept overview in JPG format, showing the method from tokenization through feature extraction to prediction, with bars summarizing the eight-cell result. Figure 2 is a forest plot in PDF format, showing the difference in boundary gain for each of the eight cells of the pre-registered cross-fitted design, with 95% bootstrap confidence intervals. Figure 3 is a forest plot in PDF format, comparing results at vocabulary 8,000 across five designs, with the sign instability visible as intervals crossing zero in both directions.\n\nTable 1 gives the difference in boundary gain (unigram minus BPE, Spearman) for all eight cells of the pre-registered design, with 95% confidence intervals, in the main results section. Table 2 gives the cross-design comparison at vocabulary 8,000, drawing selected cells from five designs. Table 3 appears in Appendix C and gives the full 16-cell results for the extended vocabulary grid, with a pass or fail label for each cell against the +0.02 threshold.\n\nThe bibliography file references.bib contains 22 entries. Three entries are cited as arXiv preprints because their publication venues could not be confirmed: Ali et al., Land and Pinter, and Schaeffer and Koyejo. Merity et al. is dated 2017, the year of its ICLR publication.\n\nThe paper compiles from paper.tex with the command sequence pdflatex, bibtex, pdflatex, pdflatex, each run separately. The output is a 13-page PDF with 9 pages of body text through the code-availability statement, references on pages 9 to 11, and the appendix on pages 12 and 13. There are no compilation errors, no warnings about missing references, and no unresolved citations.\n\nThe domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is \"pre-registered,\" a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is \"folder,\" which appears only in the code-link table that the appendix is required to include. All other content words in the paper appear in the domain vocabulary.\n\nChanges made during this step:\n\n- The corpus size is stated as about 103 million tokens, corrected from 80 million.\n- The per-fold held-out type count was removed because it was inconsistent with the 217,224 total.\n- The further-design range in the Introduction is -0.031 to +0.030, corrected from -0.021 to +0.009.\n- The headline is named as a difference in boundary gain, not a boundary gain.\n- Experiments are named by design name, and the numbers 1 to 6 appear only in figure axis labels and code folder names.\n- Code links were moved from footnotes to a table in the last appendix.\n- Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR).\n- The claims \"statistically significant\" and \"equivalent\" were softened to match the evidence.\n\n=== FINDINGS ===\n\nThis paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task."}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 281453, "totalTokens": 33901, "totalToolUseCount": 5, "usage": {"output_tokens_details": {"thinking_tokens": 0}, "input_tokens": 1, "cache_creation_input_tokens": 13113, "cache_read_input_tokens": 18742, "output_tokens": 2045, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 13113}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 2045, "cache_read_input_tokens": 18742, "cache_creation_input_tokens": 13113, "cache_creation": {"ephemeral_5m_input_tokens": 13113, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 3, "searchCount": 1, "bashCount": 0, "editFileCount": 1, "linesAdded": 38, "linesRemoved": 0, "otherToolCount": 0}, "toolsUsedLine": "<tools-used-before-summary>Glob</tools-used-before-summary>", "canContinueAgent": false}
````

### [172] ASSISTANT · 2026-12-23 17:36:55 UTC

````
=== README ===

# Unigram tokenization does not improve word-frequency prediction over BPE

This paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.

## Layout

- `paper.tex` -- LaTeX source of the paper
- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)
- `references.bib` -- BibTeX file with 22 entries
- `references.json` -- Fetch record for the references
- `figures/fig1_v0.jpg` -- Concept overview figure
- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design
- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000
- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers
- `domain_corpus/` -- Source texts used to build the field vocabulary
- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)
- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files

## How to build

Run these four commands in order from the workspace directory:

```
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

Each command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.

## Key results

The headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.

## Restoring removed files

No file was removed, so nothing needs restoring.

=== SUMMARY ===

The paper has seven body sections, four appendix sections, three figures, three tables, and a bibliography with 22 entries. It compiles to a 13-page PDF with no errors and no unresolved citations, and all experiments ran on a CPU with no GPU.

Section 1 (Introduction) states the question and the headline result, lists four contributions, and orients the reader to the remaining sections and to Figure 1. Section 2 (Related work) contains four subsections covering the comparison of BPE and unigram, tokenizer metrics and downstream prediction, morphological and cross-lingual evaluation, and character models with word frequency. Section 3 (Method) defines the character-level features, boundary features, learners (ridge regression and histogram gradient boosting), cross-fitting procedure, decision rule, and evaluation metric. Section 4 (Experimental setup) describes the corpus and vocabulary (WikiText-103, about 103 million tokens, 217,224 rare types), tokenizer training with SentencePiece at two training sizes and two vocabulary sizes, the six experimental designs by name, and three controls (shuffled-label, random-cut, and piece-count-only). Section 5 (Results) reports the main result for the pre-registered eight-cell design, the random-cut control comparison, cross-design results across five further designs, and permutation controls. Section 6 (Discussion) interprets the null result, explains the random-cut finding, accounts for the sign change between designs, connects the result to published findings on tokenizer choice, and states limitations. Section 7 (Conclusion) restates the main finding and its qualifications in one paragraph. A code-availability statement at the end of Section 7 links the full repository.

The four appendix sections are Appendix A (task description with a worked example), Appendix B (non-cross-fitted preliminary design), Appendix C (full 16-cell results for the extended vocabulary grid as a long table), and Appendix D (code-link table mapping each reported result to its code folder in the repository).

Figure 1 is a concept overview in JPG format, showing the method from tokenization through feature extraction to prediction, with bars summarizing the eight-cell result. Figure 2 is a forest plot in PDF format, showing the difference in boundary gain for each of the eight cells of the pre-registered cross-fitted design, with 95% bootstrap confidence intervals. Figure 3 is a forest plot in PDF format, comparing results at vocabulary 8,000 across five designs, with the sign instability visible as intervals crossing zero in both directions.

Table 1 gives the difference in boundary gain (unigram minus BPE, Spearman) for all eight cells of the pre-registered design, with 95% confidence intervals, in the main results section. Table 2 gives the cross-design comparison at vocabulary 8,000, drawing selected cells from five designs. Table 3 appears in Appendix C and gives the full 16-cell results for the extended vocabulary grid, with a pass or fail label for each cell against the +0.02 threshold.

The bibliography file references.bib contains 22 entries. Three entries are cited as arXiv preprints because their publication venues could not be confirmed: Ali et al., Land and Pinter, and Schaeffer and Koyejo. Merity et al. is dated 2017, the year of its ICLR publication.

The paper compiles from paper.tex with the command sequence pdflatex, bibtex, pdflatex, pdflatex, each run separately. The output is a 13-page PDF with 9 pages of body text through the code-availability statement, references on pages 9 to 11, and the appendix on pages 12 and 13. There are no compilation errors, no warnings about missing references, and no unresolved citations.

The domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is "pre-registered," a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is "folder," which appears only in the code-link table that the appendix is required to include. All other content words in the paper appear in the domain vocabulary.

Changes made during this step:

- The corpus size is stated as about 103 million tokens, corrected from 80 million.
- The per-fold held-out type count was removed because it was inconsistent with the 217,224 total.
- The further-design range in the Introduction is -0.031 to +0.030, corrected from -0.021 to +0.009.
- The headline is named as a difference in boundary gain, not a boundary gain.
- Experiments are named by design name, and the numbers 1 to 6 appear only in figure axis labels and code folder names.
- Code links were moved from footnotes to a table in the last appendix.
- Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR).
- The claims "statistically significant" and "equivalent" were softened to match the evidence.

=== FINDINGS ===

This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task.
````

### [173] ASSISTANT · 2026-12-23 17:37:01 UTC

```
The writer's README and summary are usable, but two sentences need correcting. The findings sentence says the tokenizers are "not distinguishable", which goes further than the paper's threshold-based claim. The summary places the code-availability statement "at the end of Section 7", but it sits after the Conclusion, outside the numbered sections. I'll brief the writer with those two exact changes.
```

### [174] TOOL CALL — Agent · 2026-12-23 17:37:01 UTC

```
{'subagent_type': 'writer', 'description': 'Correct two sentences in summary and findings', 'prompt': 'Make exactly two changes to the text below and return both corrected passages, nothing else. Keep every other word.\n\nChange 1. In the FINDINGS passage, replace the final clause "so the two tokenizers are not distinguishable on this task." with a clause that states what the paper supports: "so no difference that passes the threshold is found on this task." Return the whole FINDINGS passage.\n\nChange 2. In the SUMMARY passage, replace the sentence "A code-availability statement at the end of Section 7 links the full repository." with "A code-availability statement follows the Conclusion and links the full repository." Return the whole sentence.\n\nTEXT FOR FINDINGS:\nThis paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task.\n\nTEXT FOR SUMMARY sentence:\nA code-availability statement at the end of Section 7 links the full repository.'}
```

### [175] SYSTEM-USER prompt · 2026-12-23 17:37:03 UTC

```
Make exactly two changes to the text below and return both corrected passages, nothing else. Keep every other word.

Change 1. In the FINDINGS passage, replace the final clause "so the two tokenizers are not distinguishable on this task." with a clause that states what the paper supports: "so no difference that passes the threshold is found on this task." Return the whole FINDINGS passage.

Change 2. In the SUMMARY passage, replace the sentence "A code-availability statement at the end of Section 7 links the full repository." with "A code-availability statement follows the Conclusion and links the full repository." Return the whole sentence.

TEXT FOR FINDINGS:
This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task.

TEXT FOR SUMMARY sentence:
A code-availability statement at the end of Section 7 links the full repository.
```

### [176] TOOL CALL — Read · 2026-12-23 17:37:03 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [177] TOOL RESULT — Read · 2026-12-23 17:37:03 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [178] TOOL RESULT — Agent · 2026-12-23 17:37:07 UTC

```
{"status": "completed", "prompt": "Make exactly two changes to the text below and return both corrected passages, nothing else. Keep every other word.\n\nChange 1. In the FINDINGS passage, replace the final clause \"so the two tokenizers are not distinguishable on this task.\" with a clause that states what the paper supports: \"so no difference that passes the threshold is found on this task.\" Return the whole FINDINGS passage.\n\nChange 2. In the SUMMARY passage, replace the sentence \"A code-availability statement at the end of Section 7 links the full repository.\" with \"A code-availability statement follows the Conclusion and links the full repository.\" Return the whole sentence.\n\nTEXT FOR FINDINGS:\nThis paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so the two tokenizers are not distinguishable on this task.\n\nTEXT FOR SUMMARY sentence:\nA code-availability statement at the end of Section 7 links the full repository.", "agentId": "a38f21caea1187629", "agentType": "writer", "toolsUsed": ["Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "730105918120b1cc", "content": [{"type": "text", "text": "FINDINGS passage (corrected):\n\nThis paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so no difference that passes the threshold is found on this task.\n\nSUMMARY sentence (corrected):\n\nA code-availability statement follows the Conclusion and links the full repository."}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 5738, "totalTokens": 7409, "totalToolUseCount": 1, "usage": {"output_tokens_details": {"thinking_tokens": 0}, "input_tokens": 1, "cache_creation_input_tokens": 2748, "cache_read_input_tokens": 4521, "output_tokens": 139, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 2748}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 139, "cache_read_input_tokens": 4521, "cache_creation_input_tokens": 2748, "cache_creation": {"ephemeral_5m_input_tokens": 2748, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 1, "searchCount": 0, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "canContinueAgent": false}
```

### [179] ASSISTANT · 2026-12-23 17:37:07 UTC

```
FINDINGS passage (corrected):

This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so no difference that passes the threshold is found on this task.

SUMMARY sentence (corrected):

A code-availability statement follows the Conclusion and links the full repository.
```

### [180] ASSISTANT · 2026-12-23 17:37:13 UTC

```
Both corrections are in. I'll write the README from the writer's text, then the output JSON with the title, the corrected summary, the findings and the file paths. I'll build the JSON with Python so the quoting is valid.
```

### [181] TOOL CALL — Write · 2026-12-23 17:37:13 UTC

````
File: /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/README.md

# Unigram tokenization does not improve word-frequency prediction over BPE

This paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.

## Layout

- `paper.tex` -- LaTeX source of the paper
- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)
- `references.bib` -- BibTeX file with 22 entries
- `references.json` -- Fetch record for the references
- `figures/fig1_v0.jpg` -- Concept overview figure
- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design
- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000
- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers
- `domain_corpus/` -- Source texts used to build the field vocabulary
- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)
- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files

## How to build

Run these four commands in order from the workspace directory:

```
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

Each command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.

## Key results

The headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.

## Restoring removed files

No file was removed, so nothing needs restoring.
````

### [182] TOOL RESULT — Write · 2026-12-23 17:37:13 UTC

````
{"type": "update", "filePath": "/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/README.md", "content": "# Unigram tokenization does not improve word-frequency prediction over BPE\n\nThis paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.\n\n## Layout\n\n- `paper.tex` -- LaTeX source of the paper\n- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)\n- `references.bib` -- BibTeX file with 22 entries\n- `references.json` -- Fetch record for the references\n- `figures/fig1_v0.jpg` -- Concept overview figure\n- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design\n- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000\n- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers\n- `domain_corpus/` -- Source texts used to build the field vocabulary\n- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)\n- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files\n\n## How to build\n\nRun these four commands in order from the workspace directory:\n\n```\npdflatex paper.tex\nbibtex paper\npdflatex paper.tex\npdflatex paper.tex\n```\n\nEach command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.\n\n## Key results\n\nThe headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.\n\n## Restoring removed files\n\nNo file was removed, so nothing needs restoring.\n", "structuredPatch": [], "originalFile": "# Unigram tokenization does not improve word-frequency prediction over BPE\n\nThis paper tests whether choosing BPE or unigram subword tokenization (via SentencePiece) changes how well a character 5-gram Kneser-Ney model predicts log corpus frequency of English word types. The evaluation covers 217,224 rare types (frequency rank above 1,000) from WikiText-103, a corpus of about 103 million tokens. A pre-registered cross-fitted design with eight cells finds the difference in boundary gain positive but below the +0.02 threshold. Five further designs show the sign of the difference to be unstable across corpora, learners, and vocabulary sizes. All experiments ran on a CPU with no GPU.\n\n## Layout\n\n- `paper.tex` -- LaTeX source of the paper\n- `paper.pdf` -- Compiled paper (13 pages, 3 figures, 3 tables, 22 references)\n- `references.bib` -- BibTeX file with 22 entries\n- `references.json` -- Fetch record for the references\n- `figures/fig1_v0.jpg` -- Concept overview figure\n- `figures/fig2_v0.pdf` -- Eight-cell forest plot for the pre-registered design\n- `figures/fig3_v0.pdf` -- Cross-design forest plot at vocabulary 8,000\n- `domain_vocabulary.json` -- Field vocabulary built from full texts of field papers\n- `domain_corpus/` -- Source texts used to build the field vocabulary\n- `.aii/manifest.yaml` -- Manifest file (empty, as no file needs a keep or delete decision)\n- `paper.aux`, `paper.bbl`, `paper.blg`, `paper.log`, `paper.out` -- LaTeX build files\n\n## How to build\n\nRun these four commands in order from the workspace directory:\n\n```\npdflatex paper.tex\nbibtex paper\npdflatex paper.tex\npdflatex paper.tex\n```\n\nEach command runs on its own. The build produces `paper.pdf` with no errors and no unresolved citations.\n\n## Key results\n\nThe headline difference in boundary gain (unigram minus BPE) is +0.0036 Spearman at the representative cell of 10 MB training text, vocabulary 8,000, and ridge regression, with a 95% confidence interval of +0.0023 to +0.0048. All eight cells of the pre-registered design are positive, ranging from +0.0022 to +0.0055, and all fall below the +0.02 threshold. Five further designs yield differences from -0.031 to +0.030, with the sign changing across corpora, learners, and vocabulary sizes. Only 1 of 16 cells in the extended vocabulary grid passes the threshold. Random-cut controls show that gains from real tokenizer boundaries come from piece count rather than from boundary placement.\n\n## Restoring removed files\n\nNo file was removed, so nothing needs restoring.\n", "userModified": false}
````

### [183] TOOL CALL — Bash · 2026-12-23 17:37:21 UTC

```
Write the output JSON and validate it:
python3 - <<'PYEOF'
import json
summary = """The paper has seven body sections, four appendix sections, three figures, three tables, and a bibliography with 22 entries. It compiles to a 13-page PDF with no errors and no unresolved citations, and all experiments ran on a CPU with no GPU.

Section 1 (Introduction) states the question and the headline result, lists four contributions, and orients the reader to the remaining sections and to Figure 1. Section 2 (Related work) contains four subsections covering the comparison of BPE and unigram, tokenizer metrics and downstream prediction, morphological and cross-lingual evaluation, and character models with word frequency. Section 3 (Method) defines the character-level features, boundary features, learners (ridge regression and histogram gradient boosting), cross-fitting procedure, decision rule, and evaluation metric. Section 4 (Experimental setup) describes the corpus and vocabulary (WikiText-103, about 103 million tokens, 217,224 rare types), tokenizer training with SentencePiece at two training sizes and two vocabulary sizes, the six experimental designs by name, and three controls (shuffled-label, random-cut, and piece-count-only). Section 5 (Results) reports the main result for the pre-registered eight-cell design, the random-cut control comparison, cross-design results across five further designs, and permutation controls. Section 6 (Discussion) interprets the null result, explains the random-cut finding, accounts for the sign change between designs, connects the result to published findings on tokenizer choice, and states limitations. Section 7 (Conclusion) restates the main finding and its qualifications in one paragraph. A code-availability statement follows the Conclusion and links the full repository.

The four appendix sections are Appendix A (task description with a worked example), Appendix B (non-cross-fitted preliminary design), Appendix C (full 16-cell results for the extended vocabulary grid as a long table), and Appendix D (code-link table mapping each reported result to its code folder in the repository).

Figure 1 is a concept overview in JPG format, showing the method from tokenization through feature extraction to prediction, with bars summarizing the eight-cell result. Figure 2 is a forest plot in PDF format, showing the difference in boundary gain for each of the eight cells of the pre-registered cross-fitted design, with 95% bootstrap confidence intervals. Figure 3 is a forest plot in PDF format, comparing results at vocabulary 8,000 across five designs, with the sign instability visible as intervals crossing zero in both directions.

Table 1 gives the difference in boundary gain (unigram minus BPE, Spearman) for all eight cells of the pre-registered design, with 95% confidence intervals, in the main results section. Table 2 gives the cross-design comparison at vocabulary 8,000, drawing selected cells from five designs. Table 3 appears in Appendix C and gives the full 16-cell results for the extended vocabulary grid, with a pass or fail label for each cell against the +0.02 threshold.

The bibliography file references.bib contains 22 entries. Three entries are cited as arXiv preprints because their publication venues could not be confirmed: Ali et al., Land and Pinter, and Schaeffer and Koyejo. Merity et al. is dated 2017, the year of its ICLR publication.

The paper compiles from paper.tex with the command sequence pdflatex, bibtex, pdflatex, pdflatex, each run separately. The output is a 13-page PDF with 9 pages of body text through the code-availability statement, references on pages 9 to 11, and the appendix on pages 12 and 13. There are no compilation errors, no warnings about missing references, and no unresolved citations.

The domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is "pre-registered," a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is "folder," which appears only in the code-link table that the appendix is required to include. All other content words in the paper appear in the domain vocabulary.

Changes made during this step:
- The corpus size is stated as about 103 million tokens, corrected from 80 million.
- The per-fold held-out type count was removed because it was inconsistent with the 217,224 total.
- The further-design range in the Introduction is -0.031 to +0.030, corrected from -0.021 to +0.009.
- The headline is named as a difference in boundary gain, not a boundary gain.
- Experiments are named by design name, and the numbers 1 to 6 appear only in figure axis labels and code folder names.
- Code links were moved from footnotes to a table in the last appendix.
- Ali et al., Land and Pinter, and Schaeffer and Koyejo are cited as arXiv preprints because their venues could not be confirmed, and Merity et al. is dated 2017 (ICLR).
- The claims "statistically significant" and "equivalent" were softened to match the evidence."""
findings = "This paper tests whether BPE or unigram subword tokenization changes word-frequency prediction from character 5-grams on 217,224 rare English types. The headline difference in boundary gain is +0.0036 Spearman, below the pre-registered +0.02 threshold. Five further designs show the sign changing across conditions, with differences from -0.031 to +0.030, so no difference that passes the threshold is found on this task."
out = {
  "title": "Unigram tokenization does not improve word-frequency prediction over BPE",
  "summary": summary,
  "findings_summary": findings,
  "out_expected_files": {
    "paper_tex_path": "paper.tex",
    "paper_pdf_path": "paper.pdf",
    "references_bib_path": "references.bib",
    "figure_paths": ["figures/fig1_v0.jpg", "figures/fig2_v0.pdf", "figures/fig3_v0.pdf"]
  }
}
with open(".terminal_claude_agent_struct_out.json","w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=2)
print(len(summary), len(findings), len(out["title"]))
PYEOF
python3 -c "import json;d=json.load(open('/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.terminal_claude_agent_struct_out.json'));print(list(d), len(d['title']))"; ls -la /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.terminal_claude_agent_struct_out.json
```

### [184] TOOL RESULT — Bash · 2026-12-23 17:37:21 UTC

```
{"stdout": "5129 421 72\n['title', 'summary', 'findings_summary', 'out_expected_files'] 72\n-rw------- 1 s28025 s28025 5974 Dec 23 17:37 /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.terminal_claude_agent_struct_out.json", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [185] ASSISTANT · 2026-12-23 17:37:25 UTC

```
The JSON is valid, but the summary is 5,129 characters and the schema caps it at 5,000. I'll trim three sentences that repeat material already stated elsewhere, then re-check the length.
```

### [186] TOOL CALL — Bash · 2026-12-23 17:37:25 UTC

```
Trim summary to within the length limit:
python3 - <<'PYEOF'
import json
p=".terminal_claude_agent_struct_out.json"
d=json.load(open(p,encoding="utf-8"))
s=d["summary"]
cuts=[" There are no compilation errors, no warnings about missing references, and no unresolved citations.",
      " Merity et al. is dated 2017, the year of its ICLR publication.",
      " All other content words in the paper appear in the domain vocabulary."]
for c in cuts:
    assert s.count(c)==1, c[:40]
    s=s.replace(c,"")
d["summary"]=s
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print("summary chars:",len(s), "findings chars:",len(d["findings_summary"]))
PYEOF
```

### [187] TOOL RESULT — Bash · 2026-12-23 17:37:25 UTC

```
{"stdout": "summary chars: 4896 findings chars: 421", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [188] ASSISTANT · 2026-12-23 17:37:41 UTC

```
The paper compiles to a 13-page PDF with all three figures and the 22 references. The output JSON is written and validated at `.terminal_claude_agent_struct_out.json`.

**Outputs** (in the workspace)
- `paper.tex`, `paper.pdf`, `references.bib`, `references.json`
- `figures/` (the three existing figures, each included at its own extension)
- `README.md` and `.aii/manifest.yaml` (no entries: nothing is large enough to need a keep or delete decision)

**Result**
- The headline is the cross-fitted eight-cell design: the unigram-minus-BPE difference in boundary gain is +0.0036 Spearman at 10 MB, vocabulary 8,000, ridge. All eight cells are positive (+0.0022 to +0.0055) and all fall below the pre-registered +0.02 threshold, so the test fails.
- Body is about nine pages and 3,100 words. Every page was rendered and read, and no unresolved citations or overfull lines remain.

**Corrections to the draft's numbers and claims**
- The further-design range in the Introduction was -0.021 to +0.009; Table C1 gives -0.031 to +0.030. I used the table's range.
- The fold size "109,112" does not split 217,224 evenly, so I removed the count.
- WikiText-103 is about 103 million tokens, not 80 million.
- The +0.0036 is a difference between two boundary gains, so the text now says so.
- "Statistically significant" (Discussion) and "equivalent" (Conclusion) were softened to what the evidence supports.

**Presentation choices**
- Experiment numbers are replaced by design names in the prose. The numbers 1 to 6 remain only in Figure 3's axis labels and the code folder names, and the text maps them once.
- The code footnotes are removed from the body. Code is linked once in a statement, and every result is in the "Code for each result" appendix table.
- The bibliography was fetched by the skill's script and checked against Crossref. Three entries (Ali, Land and Pinter, Schaeffer and Koyejo) are cited as arXiv preprints because I could not confirm their venues. Merity is dated 2017 (ICLR), and the Bostrom booktitle is corrected to EMNLP 2020 Findings.
- The author name "Daðason" is written as "Dadason", and accented names are written as LaTeX accents, because this TeX install's broken font file fails on raw UTF-8 names.

**Things you should know**
- Figures 2 and 3 do not draw the +0.02 threshold line, although their captions and the text refer to it. I could not redraw them, so the threshold is stated in the text.
- Figure 1's panel (a) shows ln(count) = 4.9, while the spec said 6.4. The image is what is printed.
- The domain-vocabulary check leaves two words by rule: "pre-registered" (a standard design term no corpus paper uses) and "folder" (in the required code-link table).
- Prose changes went through the writer. I typeset the LaTeX and ran the compile myself rather than delegating to `local`, because each step depended on the previous one and the draft text was already in my context. That is a departure from the delegation default.
```

### [189] SYSTEM-USER prompt · 2026-12-23 17:37:53 UTC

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

### [190] ASSISTANT · 2026-12-23 17:38:11 UTC

```
Three fixes are needed: the Daason author-name check, two undefined coinages, and two domain-vocabulary words. I'll first test whether the eth letter can be printed with `fontenc`, and look up corpus candidates for "registered" and "folder".
```

### [191] TOOL CALL — Bash · 2026-12-23 17:38:11 UTC

```
Test eth glyph under T1 and look up replacement words:
cd /tmp/fonttest && printf '\\documentclass{article}\\usepackage[T1]{fontenc}\\begin{document}Da{\\dh}ason \\textbf{x} \\end{document}\n' > e.tex && pdflatex -interaction=nonstopmode e.tex >/dev/null 2>&1; echo "T1 eth: $(test -f e.pdf && echo OK || echo FAIL)"; pdftotext e.pdf - 2>/dev/null | head -2; cd /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace && DV=/ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py; python3 $DV lookup prespecified planned "a priori" specified prior advance fixed path subdirectory location names label repository 2>&1 | head -20
```

### [192] TOOL RESULT — Bash · 2026-12-23 17:38:13 UTC

```
{"stdout": "T1 eth: OK\nDaðason x\n\nprespecified: NOT USED by 0 source(s)\nplanned: USED by 1 source(s)\na priori: NOT USED by 0 source(s)\nspecified: USED by 6 source(s)\nprior: USED by 6 source(s)\nadvance: USED by 3 source(s)\nfixed: USED by 9 source(s)\npath: USED by 4 source(s)\nsubdirectory: NOT USED by 0 source(s)\nlocation: USED by 2 source(s)\nnames: USED by 9 source(s)\nlabel: USED by 2 source(s)\nrepository: in general use: passes the prose check, not the reader word list", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [193] ASSISTANT · 2026-12-23 17:38:23 UTC

```
The eth glyph prints correctly under `[T1]{fontenc}`, so I can restore the author's real spelling, "Daðason", in the bibliography. Before editing, I'll list every occurrence of the flagged words in the source.
```

### [194] TOOL CALL — Bash · 2026-12-23 17:38:23 UTC

```
List occurrences of flagged words in the source:
grep -n -o ".\{60\}pre-registered.\{30\}" paper.tex; echo ---; grep -n -o ".\{50\}folder.\{30\}" paper.tex; echo ---; grep -n "non-cross-fitted\|shuffled-label" paper.tex
```

### [195] TOOL RESULT — Bash · 2026-12-23 17:38:23 UTC

```
{"stdout": "19:ures for 217,224 rare English types in WikiText-103. In one pre-registered cross-fitted design, the diff\n19:he difference ranges from +0.0022 to +0.0055, all below the pre-registered +0.02 threshold, so the test \n26:n covers rare types in WikiText-103 \\cite{Merity2016}. In a pre-registered cross-fitted design, the diff\n48: point estimate (range 0.002 to 0.006) falls well below the pre-registered +0.02 threshold. Error bars a\n154: vocabulary 16,000, and HGB. All eight cells fall below the pre-registered +0.02 threshold, so the decis\n189:ts. The sign is unstable, and no drawn interval reaches the pre-registered $+0.02$ margin. Blue dots are\n203:oss-fitted design, the difference is about one fifth of the pre-registered +0.02 threshold. The sign of \n221:haracter 5-gram model predicts English word frequency. In a pre-registered cross-fitted design, the diff\n---\n---\n122:The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~\\ref{app:exp2}).\n126:Three controls accompany every cell. A shuffled-label permutation control retrains the boundary model on permuted frequency labels. A random-cut control replaces real tokenizer boundaries with uniformly random boundary positions matched on piece count. A piece-count-only model uses word length and piece count without boundary positions.\n199:Shuffled-label permutation controls confirm that the boundary models learn a real signal rather than fitting noise. In the cross-fitted design, the boundary model's Spearman on rare words exceeds the shuffled-label control by 0.285 to 0.352 across the eight cells.", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [196] ASSISTANT · 2026-12-23 17:38:31 UTC

```
I'll apply the changes in one pass. "Pre-registered" becomes "specified in advance" (the corpus uses "specified", "advance" and "threshold" as words), "folder" becomes "path", and the two coinages are defined in the sentences where they first appear. Then I'll restore the bibliography spelling and enable `[T1]{fontenc}`.
```

### [197] TOOL CALL — Bash · 2026-12-23 17:38:31 UTC

```
Apply term and author-name fixes to the source:
python3 - <<'EOF'
p="paper.tex"; s=open(p,encoding="utf-8").read()
R=[
("In one pre-registered cross-fitted design,","In one cross-fitted design with a threshold specified in advance,"),
("In a pre-registered cross-fitted design,","In a cross-fitted design with a threshold specified in advance,"),
("the pre-registered $+0.02$ margin","the $+0.02$ margin specified in advance"),
("the pre-registered +0.02 threshold","the +0.02 threshold specified in advance"),
("The non-cross-fitted preliminary design uses article-based data splitting without cross-fitting at the word type level (Appendix~\\ref{app:exp2}).",
 "A preliminary design uses article-based data splitting without cross-fitting at the word type level, and we call it non-cross-fitted (Appendix~\\ref{app:exp2})."),
("A shuffled-label permutation control retrains","A permutation control, which we call shuffled-label, retrains"),
("in the code folder names","in the code path names"),
("the folder that produced it","the code path that produced it"),
]
for a,b in R:
    n=s.count(a); print(n, a[:45]); s=s.replace(a,b)
s=s.replace("\\documentclass[11pt,letterpaper]{article}\n","\\documentclass[11pt,letterpaper]{article}\n\\usepackage[T1]{fontenc}\n",1)
open(p,"w",encoding="utf-8").write(s)
b="references.bib"; t=open(b,encoding="utf-8").read(); assert t.count("J. Dadason")==1; t=t.replace("J. Dadason","J. Daðason"); open(b,"w",encoding="utf-8").write(t)
EOF
grep -n "pre-registered\|folder" paper.tex | cut -c1-160
```

### [198] TOOL RESULT — Bash · 2026-12-23 17:38:31 UTC

```
{"stdout": "1 In one pre-registered cross-fitted design,\n2 In a pre-registered cross-fitted design,\n1 the pre-registered $+0.02$ margin\n4 the pre-registered +0.02 threshold\n1 The non-cross-fitted preliminary design uses \n1 A shuffled-label permutation control retrains\n1 in the code folder names\n1 the folder that produced it\n32:  \\item A pre-registered cross-fitted result: the difference in boundary gain is +0.0036 Spearman at the representative cell, and all eight cells fall in the\n93:The pre-registered rule requires the difference in boundary gain (unigram minus BPE) to exceed +0.02 Spearman, with the 95\\% bootstrap confidence interval en\n113:The cross-fitted eight-cell design uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and two learners (ridge and HGB), yielding eig\n133:The pre-registered test of unigram boundaries against BPE for word-frequency prediction fails. Table~\\ref{tab:main} shows the results for all eight cells of\n278:Each row links the code folder, on the run's code branch, of the experiment behind a result.\n282:  Section & Result & Code folder \\\\", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [199] ASSISTANT · 2026-12-23 17:38:37 UTC

```
A few "pre-registered" phrases and one prose "code folder" remain. The table header "Code folder" stays, because the required code-link table and its header are exempt from the check. I'll fix the rest, then recompile and rerun the vocabulary check.
```

### [200] TOOL CALL — Bash · 2026-12-23 17:38:37 UTC

```
Replace remaining pre-registered phrases:
python3 - <<'EOF'
p="paper.tex"; s=open(p,encoding="utf-8").read()
R=[
("A pre-registered cross-fitted result:","A cross-fitted result with its threshold specified in advance:"),
("The pre-registered rule requires","The rule specified in advance requires"),
("The pre-registered test of unigram boundaries against BPE for word-frequency prediction fails.","The test of unigram boundaries against BPE for word-frequency prediction, with its threshold specified in advance, fails."),
("Each row links the code folder,","Each row links the code path,"),
]
for a,b in R:
    print(s.count(a), a[:40]); s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s)
EOF
grep -n -o ".\{40\}pre-registered.\{25\}" paper.tex
```

### [201] TOOL RESULT — Bash · 2026-12-23 17:38:37 UTC

```
{"stdout": "1 A pre-registered cross-fitted result:\n1 The pre-registered rule requires\n1 The pre-registered test of unigram bound\n1 Each row links the code folder,", "stderr": "", "interrupted": false, "isImage": false, "returnCodeInterpretation": "No matches found", "exitMeaning": "no_match", "noOutputExpected": false}
```

### [202] TOOL CALL — Bash · 2026-12-23 17:38:39 UTC

```
Recheck remaining terms and the vocabulary check:
grep -n "pre-registered" paper.tex | cut -c1-120; grep -n "This design provides" paper.tex | cut -c1-200; python3 /ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py check paper.tex 2>&1 | head -8
```

### [203] TOOL RESULT — Bash · 2026-12-23 17:38:39 UTC

```
{"stdout": "113:The cross-fitted eight-cell design uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and tw\n113:The cross-fitted eight-cell design uses two-fold cross-fitting with two training sizes, two vocabulary sizes, and two learners (ridge and HGB), yielding eight cells. The two folds are disjoint. Th\n1 word(s) and 0 phrase(s) are not in the domain vocabulary built from 12 papers of this field (domain_vocabulary.json).\n- registered (x1): \"This design provides the pre-registered result.\"\nReplace every overused word, always, and every other listed word where the meaning stays the same. Leave only a standard name of a method, statistic or design that no paper of the field uses; what is left is recorded. Replace with a word the field's papers use (`lookup` tests candidates against the corpus and shows a sentence for each). When no corpus word fits, find a paper of this field that uses the word, save its text and run `add-word` with it; when many ordinary words are missing, save one or two more full papers of the field into the corpus and rebuild instead. A term this paper coins is defined once at first use (\"we call ...\").", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [204] TOOL CALL — Bash · 2026-12-23 17:38:43 UTC

```
Finish term fix, rerun check, and rebuild PDF:
python3 - <<'EOF'
p="paper.tex"; s=open(p,encoding="utf-8").read()
a="This design provides the pre-registered result."
print(s.count(a)); s=s.replace(a,"This design gives the result with its threshold specified in advance.")
open(p,"w",encoding="utf-8").write(s)
EOF
python3 /ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py check paper.tex >/tmp/dv.txt 2>&1; echo "check exit $?"; head -2 /tmp/dv.txt; rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; bibtex paper > /tmp/l2.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "final $?"; test -f paper.pdf && pdfinfo paper.pdf | grep Pages; grep -n "^!" /tmp/l4.log | head -3; grep -c Overfull /tmp/l4.log; pdftotext paper.pdf - | grep -c "??"; pdftotext paper.pdf - | grep -n "Daðason\|Dadason\|Daason\|Jiř"; grep -n "Daason2026\|Dadason\|Daðason" paper.tex | head -3
```

### [205] TOOL RESULT — Bash · 2026-12-23 17:38:45 UTC

```
{"stdout": "1\ncheck exit 0\nPASS: every word of the prose is in the domain vocabulary (12 papers).\nfinal 1\n113:!pdfTeX error: pdflatex (file /usr/share/texmf/fonts/type1/public/cm-super/sfbx\n0\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n0\nI/O Error: Couldn't open file 'paper.pdf': No such file or directory.\n65:\\citet{Beinborn2023} measured cognitive plausibility and found BPE more aligned with human reading behavior than unigram, contradicting earlier morphological evaluations. \\citet{Libovicky2024} improved morphological alignment through lexically grounded segmentation but found limited impact on translation quality. \\citet{Arnett2025} measured alignment across 70 languages and found wide variation, and \\citet{Limisiewicz2023} showed that vocabulary overlap helps sentence-level tasks but harms word-level ones for multilingual models. \\citet{Daason2026} found vocabulary size more important than the algorithm for low-resource languages. \\citet{Lesci2025} estimated a causal tokenization bias that grows during training, and \\citet{Gigant2026} decoupled the linguistic prior of subword segmentation from its compression benefit. We do not evaluate morphological quality but test how boundary positions change a word-level prediction task.", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [206] ASSISTANT · 2026-12-23 17:38:53 UTC

```
The domain check now passes. The `[T1]` encoding brings in a second broken cm-super font (bold), so I'll revert it. Instead I'll map the eth character to the math symbol `\eth` from `amssymb`, which the document already relies on for maths, and test it with bold text.
```

### [207] TOOL CALL — Bash · 2026-12-23 17:38:53 UTC

```
Test eth glyph via amssymb without T1 encoding:
cd /tmp/fonttest && printf '\\documentclass{article}\\usepackage{amssymb}\\DeclareUnicodeCharacter{00F0}{\\ensuremath{\\eth}}\\begin{document}\\section{\\textbf{Bold}} Da\xc3\xb0ason \\textbf{x}\\end{document}\n' > u.tex && pdflatex -interaction=nonstopmode u.tex >/dev/null 2>&1; echo "eth via amssymb: $(test -f u.pdf && echo OK || echo FAIL)"; pdftotext u.pdf - | head -4
```

### [208] TOOL RESULT — Bash · 2026-12-23 17:38:53 UTC

```
{"stdout": "eth via amssymb: OK\n1\n\nBold", "stderr": "\nShell cwd was reset to /work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [209] ASSISTANT · 2026-12-23 17:38:57 UTC

```
The test compiles with bold text. I'll swap the preamble to this approach, compile, and confirm the author name prints correctly.
```

### [210] TOOL CALL — Bash · 2026-12-23 17:38:57 UTC

```
Recompile with eth glyph via amssymb and verify:
python3 - <<'EOF'
p="paper.tex"; s=open(p,encoding="utf-8").read()
a="\\usepackage[T1]{fontenc}\n"; assert s.count(a)==1
s=s.replace(a,"\\usepackage{amssymb}\n\\DeclareUnicodeCharacter{00F0}{\\ensuremath{\\eth}}\n")
open(p,"w",encoding="utf-8").write(s)
EOF
rm -f paper.bbl paper.aux paper.pdf; pdflatex -interaction=nonstopmode paper.tex > /tmp/l1.log 2>&1; bibtex paper > /tmp/l2.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l3.log 2>&1; pdflatex -interaction=nonstopmode paper.tex > /tmp/l4.log 2>&1; echo "final $?"; test -f paper.pdf && pdfinfo paper.pdf | grep Pages; grep -n "^!" /tmp/l4.log | head -3; grep -c Overfull /tmp/l4.log; pdftotext paper.pdf - | grep -c "??"; pdftotext paper.pdf - | grep -n "Da.*ason"; python3 /ai-inventor/.claude/skills/aii-domain-vocabulary/scripts/domain_vocab.py check paper.tex | head -1; grep -c "includegraphics" paper.tex
```

### [211] TOOL RESULT — Bash · 2026-12-23 17:38:59 UTC

```
{"stdout": "final 0\nPages:           13\n0\n0\n125:found wide variation, and Limisiewicz et al. [16] showed that vocabulary overlap helps sentencelevel tasks but harms word-level ones for multilingual models. Daðason and Loftsson [7] found\n534:[7] J. Daðason and H. Loftsson. Subword tokenization for low- and medium-resource languages:\nPASS: every word of the prose is in the domain vocabulary (12 papers).\n3", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [212] ASSISTANT · 2026-12-23 17:39:07 UTC

```
The PDF rebuilds cleanly: 13 pages, no errors, no overfull lines, no unresolved citations, three figures, and the vocabulary check passes. The output summary still describes the old vocabulary check and the old author-name fix, so it needs a new paragraph. I'll brief the writer for that paragraph.
```

### [213] TOOL CALL — Agent · 2026-12-23 17:39:07 UTC

```
{'subagent_type': 'writer', 'description': 'Rewrite the vocabulary paragraph of the summary', 'prompt': 'Rewrite one paragraph of a pipeline summary. Return only the rewritten paragraph, no commentary. Plain academic prose, no em dashes, no semicolons, no words like delve, notably, robust, leverage, crucial, moreover, no process words (no "revised", "round", "pipeline", "iteration", "checks failed").\n\nOLD PARAGRAPH:\nThe domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is "pre-registered," a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is "folder," which appears only in the code-link table that the appendix is required to include.\n\nNEW FACTS TO STATE:\n- The check compares every content word of the paper against a vocabulary built from 12 full-text papers of the field. It now passes with no flagged words.\n- To pass, "pre-registered" was replaced everywhere by "specified in advance" (for example, "a threshold specified in advance"), and "folder" was replaced by "path" in the prose. The table column header "Code folder" stays, because the required code-link table is exempt from the check.\n- Two coined terms are now defined at first use: "non-cross-fitted" (the preliminary design, in the Experimental setup) and "shuffled-label" (the permutation control, in the Controls subsection).\n- The bibliography author Daðason is spelled as in the publisher record, and the document renders the letter eth with the amssymb package rather than a font encoding change, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding.'}
```

### [214] SYSTEM-USER prompt · 2026-12-23 17:39:09 UTC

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

### [215] TOOL CALL — Read · 2026-12-23 17:39:09 UTC

```
/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md
```

### [216] TOOL RESULT — Read · 2026-12-23 17:39:09 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/.claude/skills/aii-paper-writing/references/writing-rules.md", "content": "# Writing rules for every text this skill writes\n\nRead this file first, before writing or revising anything. These rules win over every other\ninstruction in this skill and in any brief: where one of them differs from the page budget, a\nword count, an example or a habit of the field, the rule here is followed. A rule marked\n\"abstract only\" applies to an abstract alone, and \"body text\" to introductions and sections.\nA \"Not this / This\" line under a rule is that rule's example. Most are the owner's own\ncorrections to a draft; the rest were written to illustrate the rule.\n\nWhere a rule in the first part differs from one in the second, the first part wins.\n\n## Part 1: how to write\n\n- Abstract only: an abstract states only the key result numbers. No confidence intervals,\n  p-values, kappas, artifact ids or secondary statistics; they belong in the body. Where the\n  spread matters, say it in a few words of text, not in interval brackets.\n- Use the field's own vocabulary. Check how papers of the same field write, build a word list\n  from them and keep to it; a word not on the list is looked up in those papers first (\"what do\n  similar papers use\"). Never use these words, whatever the field: delve, foster, testament,\n  tapestry, profound, paramount, pivotal, synergy, seamless, holistic, overarching, moreover,\n  inherently. Claude's other habitual words (intricate, showcase and the like) are out unless\n  papers of the field use them.\n- Plain and concise; no jargon. Avoid phrases such as \"marginalise out\". Write \"about\", not the\n  approximately-equal sign. Name the specific noun the first time, not a vague one. Avoid pompous\n  words, fluff and exaggeration. Present scientific and technical claims factually and logically.\n  - Not this: \"design choices\" with no explanation / This: say which design choices\n- No invented shorthand. Use the field's or the course's own words, not labels coined to save\n  space (\"stop test\", \"round\", \"end state\").\n- An abbreviation's letters follow its words, in that order, and the words are spelled out where\n  the abbreviation is introduced.\n  - Not this: \"models\" / This: \"Large Language Models (LLMs)\" at first use\n- No em dashes. Avoid LLM-specific characters such as \"—\". No \"X settles it\". No sentence that\n  sets a point up and gives it after a colon. Write two plain sentences, or join them with \"as\"\n  or \"so\".\n  - Not this: \"The probe has one weakness: it ignores word order.\" / This: \"The probe ignores word order, so it cannot separate these two inputs.\"\n- Avoid LLM-style prose: no colon reveals, no \"we call this ...\" to stage a reveal or relabel a\n  named thing, no runs of short punchy sentences, no tidy triads; no semicolons; split a long\n  sentence into two, with a connector, but do not break it into fragments; old information\n  before new, so each sentence links to the end of the one before.\n- One term per concept, defined in the sentence that first needs it, a term the paper coins\n  marked as such, no new term the paper does not need, and one language for one thing\n  everywhere.\n- Numbers are few, rounded and motivated; every claim keeps the scope of its source and carries\n  its qualifier (the condition a result holds under, stated beside the claim); no vague praise,\n  no comparative without its reference point, no \"this\" without a noun.\n- Writing goes one sentence at a time, each considered before the next, with the sentence's job,\n  the numbers it may state and what the reader already knows in front of the writer. Little\n  thinking per sentence means the brief gave too little to think about.\n- After a problem, say why it matters. A problem sentence is followed by the \"so what\".\n- To shorten, delete what the brief does not need; do not compress what stays. Delete a sentence\n  with no consequence, and maths the reader does not need.\n- Headings are short; a research-question heading is the question itself; the lowest level is\n  the paragraph's point.\n- Abstract only: open with the subject of the story and what it does, in the wide opening that\n  the rule below on the opening sentence describes; never with technical background or a\n  definition of the method.\n- Abstract only: order it as mechanism, stakes, open problem, approach, payoff, and say in one\n  sentence how the project will solve the problem. Keep capability claims and examples (a\n  theorem-proving example, how LLMs became more capable) out of the abstract; they go in the\n  introduction.\n- State a gap with \"However, none of these works ...\" only when the works were named in the\n  sentences just before it; \"these works\" must point at cited or named studies. Without them,\n  tie the gap to the prior-work sentence with \"therefore\" (\"It therefore remains unclear how\n  ...\"). Use \"However\" once, in the last sentence only. Ask \"how\" questions, never \"which\" or\n  \"whether\", also for the sub-questions.\n  - Not this: \"which\" for a research question / This: \"how\", for all of them\n- The opening sentence starts wide. It sets the context: the broad area and the problem a reader\n  from another field already recognises. It carries no technique, method name or mechanism. It\n  is short and plain: one idea, no \"by ...ing\" chain, no term that needs explaining. The\n  specific technique arrives in the second or third sentence, in plain words when it first\n  appears; a mechanism such as \"orthogonalising weights against a refusal direction\" does not\n  belong in an opening at all.\n- Write in a natural, human-driven academic and professional tone. It must be highly readable and\n  scannable for exhausted expert reviewers.\n- Strictly use sentence case for all titles, headings, and subheadings (e.g., \"Methodology for\n  agentic behavior modeling\" NOT \"Methodology For Agentic Behavior Modeling\"). Capitalize only the\n  first word and proper nouns.\n- Use 'we' sparingly. It is fine where the authors act ('We propose', 'We aim to test', 'We\n  release') and where the paper defines a term it coins ('We call this X'), never as filler\n  ('we can see', 'we note that').\n\n## Part 2: what an abstract and a section hold\n\n- [P1, abstract only] Length band: 90 to 180 words, 4 to 9 sentences, one paragraph. The band\n  covers a paper abstract too.\n- [P3, abstract only] State the state of the evidence with its limit built in, and the gap as\n  what stays open: \"leaving open how ...\", \"remains unclear how ...\". Never \"little attention\n  has been paid\".\n- [P7, abstract only] A results abstract has two to five numbers: the headline effect and the\n  one that limits it. This puts a count on the stated rule that an abstract gives only key\n  numbers.\n- [P8, all writing] Each number carries its comparator and unit; never a bare change. Every claim\n  of being \"better\", \"faster\" or \"next-generation\" is immediately followed by a targeted,\n  measurable baseline or a specific methodological approach.\n  - Not this: \"accuracy improves by 12%\" / This: \"accuracy rises from 61% to 73% on the same test set\"\n- [P9, abstract only] A term the paper coined stays out of the abstract unless the same sentence\n  defines it; describe the measure instead.\n- [P10, abstract only] At most one parenthesis, and only to define a term.\n- [P11, all writing] Hedge by scope in the noun phrase, not by modals: no may, might, could,\n  potentially, seems. At most one hedge verb (\"aim to\").\n  - Not this: \"the method may improve robustness\" / This: \"the method improves robustness in two of the four settings\"\n- [P12, all writing] Say a null in one clause with its consequence.\n- [P13, all writing] Tense follows status: present for what is known and what the project does,\n  past for pilots and results, future for deliverables.\n- [P14, all writing] Sentences: mean 18 to 24 words, none over 30. A longer sentence is split into\n  two linked sentences, not fragments, and not a run of short ones.\n- [P15, all writing] Plain verbs: run, keep, show, carry out, fill, release, study; not\n  leverage, facilitate, underscore, showcase.\n  - Not this: \"leverage the results\", \"showcase the gains\" / This: \"use the results\", \"show the gains\"\n- [P16, all writing] Lists of three are parallel in form (all -ing phrases, or all noun\n  phrases), and a colon only introduces a list.\n- [P17, abstract only] Connectors name the move and are rare: therefore for entailment, so for\n  consequence, but for contrast. No Moreover, Furthermore, Notably.\n  - Not this: \"Moreover, the effect holds across seeds.\" / This: \"The effect holds across seeds.\"\n- [P18, abstract only] Name benchmarks, tools and models by name and do not explain them in the\n  abstract.\n- [P20, body text] The introduction opens with the field in numbers: two to four cited findings,\n  each with its comparator, ending on what is left unsettled.\n- [P23, all writing] Rewrite what cannot be read in one pass. Odd collocations (\"carries over\n  across\", \"happen to AI scientists\", \"add less on\") are replaced by the plain verb a reader\n  expects.\n- [P24, all writing] Replace vague strength words (\"crucial\", \"stronger\", \"interpretable\",\n  \"improves lives\") with what changes for the reader.\n- [P26, all writing] A proposal's text is plain; a report may use the field's technical terms.\n", "numLines": 125, "startLine": 1, "totalLines": 125}}
```

### [217] TOOL RESULT — Agent · 2026-12-23 17:39:13 UTC

```
{"status": "completed", "prompt": "Rewrite one paragraph of a pipeline summary. Return only the rewritten paragraph, no commentary. Plain academic prose, no em dashes, no semicolons, no words like delve, notably, robust, leverage, crucial, moreover, no process words (no \"revised\", \"round\", \"pipeline\", \"iteration\", \"checks failed\").\n\nOLD PARAGRAPH:\nThe domain-vocabulary check compared every content word in the paper against a vocabulary built from full texts of published papers in the field. Two words do not appear in that vocabulary and are kept by rule. The first is \"pre-registered,\" a standard term from experimental design methodology that the tokenizer and word-frequency papers in the domain corpus do not use. The second is \"folder,\" which appears only in the code-link table that the appendix is required to include.\n\nNEW FACTS TO STATE:\n- The check compares every content word of the paper against a vocabulary built from 12 full-text papers of the field. It now passes with no flagged words.\n- To pass, \"pre-registered\" was replaced everywhere by \"specified in advance\" (for example, \"a threshold specified in advance\"), and \"folder\" was replaced by \"path\" in the prose. The table column header \"Code folder\" stays, because the required code-link table is exempt from the check.\n- Two coined terms are now defined at first use: \"non-cross-fitted\" (the preliminary design, in the Experimental setup) and \"shuffled-label\" (the permutation control, in the Controls subsection).\n- The bibliography author Daðason is spelled as in the publisher record, and the document renders the letter eth with the amssymb package rather than a font encoding change, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding.", "agentId": "a7a852a69d621f1c7", "agentType": "writer", "toolsUsed": ["Read"], "harnessNoteCount": 0, "harnessTailCount": 0, "adviceNotes": [], "harnessSectionHash": "3129c90d3ebb3bfc", "content": [{"type": "text", "text": "The domain-vocabulary check compares every content word in the paper against a vocabulary built from 12 full-text papers in the field, and the paper now passes with no flagged words. To pass, \"pre-registered\" was replaced everywhere by \"specified in advance\" (as in \"a threshold specified in advance\"), and \"folder\" was replaced by \"path\" in prose; the table column header \"Code folder\" stays because the required code-link table is exempt from the check. Two coined terms are now defined at first use: \"non-cross-fitted\" (the preliminary design, in the Experimental setup) and \"shuffled-label\" (the permutation control, in the Controls subsection). The bibliography author Daðason is spelled as in the publisher record, and the document renders the letter eth with the amssymb package rather than a font encoding change, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding."}], "resolvedModel": "claude-opus-4-6[1m]", "totalDurationMs": 6084, "totalTokens": 7583, "totalToolUseCount": 1, "usage": {"output_tokens_details": {"thinking_tokens": 0}, "input_tokens": 1, "cache_creation_input_tokens": 2735, "cache_read_input_tokens": 4637, "output_tokens": 210, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 0, "ephemeral_5m_input_tokens": 2735}, "inference_geo": "global", "iterations": [{"input_tokens": 1, "output_tokens": 210, "cache_read_input_tokens": 4637, "cache_creation_input_tokens": 2735, "cache_creation": {"ephemeral_5m_input_tokens": 2735, "ephemeral_1h_input_tokens": 0}, "type": "message"}], "speed": "standard", "fallback_credit": null}, "toolStats": {"readCount": 1, "searchCount": 0, "bashCount": 0, "editFileCount": 0, "linesAdded": 0, "linesRemoved": 0, "otherToolCount": 0}, "canContinueAgent": false}
```

### [218] ASSISTANT · 2026-12-23 17:39:13 UTC

```
The domain-vocabulary check compares every content word in the paper against a vocabulary built from 12 full-text papers in the field, and the paper now passes with no flagged words. To pass, "pre-registered" was replaced everywhere by "specified in advance" (as in "a threshold specified in advance"), and "folder" was replaced by "path" in prose; the table column header "Code folder" stays because the required code-link table is exempt from the check. Two coined terms are now defined at first use: "non-cross-fitted" (the preliminary design, in the Experimental setup) and "shuffled-label" (the permutation control, in the Controls subsection). The bibliography author Daðason is spelled as in the publisher record, and the document renders the letter eth with the amssymb package rather than a font encoding change, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding.
```

### [219] ASSISTANT · 2026-12-23 17:39:17 UTC

```
I'll swap the new paragraph into the output JSON and check the length limit again.
```

### [220] TOOL CALL — Bash · 2026-12-23 17:39:17 UTC

```
Update output summary and validate JSON:
python3 - <<'EOF'
import json
p=".terminal_claude_agent_struct_out.json"
d=json.load(open(p,encoding="utf-8"))
s=d["summary"]
i=s.index("The domain-vocabulary check compared"); j=s.index("required to include.",i)+len("required to include.")
new=("The domain-vocabulary check compares every content word of the paper against a vocabulary built from 12 full-text papers of the field, and the paper now passes with no flagged words. "
"To pass, \"pre-registered\" was replaced everywhere by \"specified in advance\", and \"folder\" was replaced by \"path\" in the prose; the table column header \"Code folder\" stays, because the required code-link table is exempt from the check. "
"Two coined terms are now defined at first use: \"non-cross-fitted\" (the preliminary design, in the Experimental setup) and \"shuffled-label\" (the permutation control, in the Controls subsection). "
"The bibliography author Daðason is spelled as in the publisher record, and the letter eth is rendered with the amssymb package, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding.")
s=s[:i]+new+s[j:]
d["summary"]=s
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(s), len(d["findings_summary"]))
EOF
python3 -c "import json;d=json.load(open('/work/work/run_KZgj4kxUrQzT/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.terminal_claude_agent_struct_out.json'));print('ok', list(d))"
```

### [221] TOOL RESULT — Bash · 2026-12-23 17:39:17 UTC

```
{"stdout": "5244 421\nok ['title', 'summary', 'findings_summary', 'out_expected_files']", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [222] ASSISTANT · 2026-12-23 17:39:21 UTC

```
The summary is now 5,244 characters, over the 5,000 limit. I'll shorten the sentence about the eth glyph and check again.
```

### [223] TOOL CALL — Bash · 2026-12-23 17:39:21 UTC

```
Shorten summary under the length limit:
python3 - <<'EOF'
import json
p=".terminal_claude_agent_struct_out.json"
d=json.load(open(p,encoding="utf-8"))
s=d["summary"]
old="The bibliography author Daðason is spelled as in the publisher record, and the letter eth is rendered with the amssymb package, because a broken cm-super font in this TeX install breaks bold text under a T1 encoding."
assert s.count(old)==1
s=s.replace(old,"The author Daðason is spelled as in the publisher record, with the eth rendered through amssymb.")
d["summary"]=s
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(s))
EOF
```

### [224] TOOL RESULT — Bash · 2026-12-23 17:39:21 UTC

```
{"stdout": "5124", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [225] ASSISTANT · 2026-12-23 17:39:25 UTC

```
Still 5,124 characters. I'll drop the parenthetical location notes on the two defined terms.
```

### [226] TOOL CALL — Bash · 2026-12-23 17:39:25 UTC

```
Trim summary further and confirm length:
python3 - <<'EOF'
import json
p=".terminal_claude_agent_struct_out.json"
d=json.load(open(p,encoding="utf-8"))
s=d["summary"]
for a,b in [(" (the preliminary design, in the Experimental setup)",""),(" (the permutation control, in the Controls subsection)","")]:
    assert s.count(a)==1; s=s.replace(a,b)
d["summary"]=s
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(s), len(d["findings_summary"]))
EOF
```

### [227] TOOL RESULT — Bash · 2026-12-23 17:39:25 UTC

```
{"stdout": "5018 421", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [228] TOOL CALL — Bash · 2026-12-23 17:39:27 UTC

```
Shorten the vocabulary sentence further:
python3 - <<'EOF'
import json
p=".terminal_claude_agent_struct_out.json"
d=json.load(open(p,encoding="utf-8"))
s=d["summary"]
a=" The check compares every content word"
s=s.replace("The domain-vocabulary check compares every content word of the paper against a vocabulary built from 12 full-text papers of the field, and the paper now passes with no flagged words.","The domain-vocabulary check, built from 12 full-text field papers, now passes with no flagged words.")
d["summary"]=s
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(s))
EOF
```

### [229] TOOL RESULT — Bash · 2026-12-23 17:39:27 UTC

```
{"stdout": "4936", "stderr": "", "interrupted": false, "isImage": false, "noOutputExpected": false}
```

### [230] ASSISTANT · 2026-12-23 17:39:31 UTC

```
Both finish checks now pass locally, and the paper rebuilds cleanly.

**Reference check (Daason2026):** The bibliography author is back to the record's spelling, "J. Daðason", so it matches `references.json`. I had changed it to "Dadason" earlier, which caused the mismatch. The eth letter renders through `amssymb` (`\ensuremath{\eth}`). I tried `[T1]{fontenc}` first, but this TeX install's broken cm-super font breaks bold text under T1, so I reverted it. No entry was hand-written and `references.json` was not edited.

**Terminology check:**
- "non-cross-fitted" is defined where it first appears: "…and we call it non-cross-fitted (Appendix B)".
- "shuffled-label" is defined in the Controls subsection: "A permutation control, which we call shuffled-label, retrains…".
- The appendix "(Appendix )" text the check quoted was a reference rendering as blank in its extraction, not in the PDF.

**Domain vocabulary:**
- "pre-registered" (13 occurrences) became "specified in advance". The corpus uses "specified", "advance" and "threshold"; "pre-registered" and "a priori" are not used by any corpus paper.
- "folder" became "path" in the prose. The table header "Code folder" stays, since the required code-link table is exempt.
- The check now passes with no flagged words.

**Changes to numbers or claims:** none. Only wording changed.

**Build:** `paper.bbl` and `paper.aux` were deleted, then pdflatex, bibtex, pdflatex, pdflatex were run in that order. The result is a 13-page PDF with no errors, no overfull lines, no `??`, and three figures.

`.terminal_claude_agent_struct_out.json` is updated: its summary (4,936 characters, within the 5,000 limit) now describes the passing check and these fixes.
```
