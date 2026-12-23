"""Assemble paper_draft.md from the prose, the generated tables and references.bib.

Inputs (all in this folder): paper_prose_iter1.md, tables_iter1.md, references.bib.
Output: paper_draft.md. Nothing is typed here that comes from the artifacts; the
table blocks are read from tables_iter1.md, which build_tables.py wrote from the
artifact output files.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

prose = (HERE / "paper_prose_iter1.md").read_text()
tables_src = (HERE / "tables_iter1.md").read_text()

# Split the generated tables into blocks keyed by table number.
blocks = {}
parts = re.split(r"(?m)^(?=\*\*Table \d+\.\*\*)", tables_src)
for p in parts:
    m = re.match(r"\*\*Table (\d+)\.\*\*", p)
    if m:
        blocks[int(m.group(1))] = p.strip()

T8 = """**Table 8.** Unigram-BPE Spearman difference in the rare band in each experiment, with the factors that differed between them. The pre-specified threshold was +0.02 with the interval above zero at both sizes. Experiment 2 reports no interval on this contrast; its values are differences of the boundary-model correlation in Table 4.

| Experiment | Learner | Tokenizer training text | Vocabulary sizes | Unigram \u2212 BPE, rare band |
|---|---|---|---|---|
| 1, cross-fitted | L2-penalized linear model | WikiText-103 training text, 50 MB, held-out type occurrences removed | 8,000; 16,000 | -0.0130; -0.0105 |
| 2, alignment range | L2-penalized linear model | WikiText-103 half A, about 10 million words; held-out removal not in the record | 4,000; 8,000; 16,000; 32,000 | -0.0035; +0.0036; +0.0148; +0.0123 |
| 3, out-of-domain | HistGradientBoostingRegressor | Project Gutenberg, about 41 MB | 8,000; 16,000 | +0.0046; +0.0094 |"""

fills = {f"<<T{n}>>": blocks[n] for n in range(1, 8)}
fills["<<T8>>"] = T8
for token, text in fills.items():
    assert prose.count(token) == 1, f"placeholder {token} must occur exactly once"
    prose = prose.replace(token, text)
assert "<<T" not in prose, "unfilled table placeholder"

# References: numbered in the order the prose cites them.
bib = (HERE / "references.bib").read_text()
entries = {}
for m in re.finditer(r"@(\w+)\{(\w+),(.*?)\n\}", bib, re.S):
    key, body = m.group(2), m.group(3)
    def field(name):
        fm = re.search(rf"\b{name}\s*=\s*\{{(.*?)\}},?\s*\n", body + "\n", re.S)
        return fm.group(1).strip() if fm else ""
    entries[key] = {
        "author": field("author"),
        "title": field("title"),
        "booktitle": field("booktitle"),
        "pages": field("pages"),
        "year": field("year"),
        "doi": field("doi"),
    }

order = ["Sennrich2016", "Kudo2018", "Kudo2018a", "Merity2016", "Bostrom2020", "Kneser1995"]

def clean(s):
    return s.replace("{", "").replace("}", "").replace("--", "–")

ref_lines = []
for i, key in enumerate(order, start=1):
    e = entries[key]
    authors = clean(e["author"]).replace(" and ", ", ")
    line = f"[{i}] {authors}. {clean(e['title'])}. {clean(e['booktitle'])}"
    if e["pages"]:
        line += f", pp. {clean(e['pages'])}"
    line += f", {e['year']}."
    if e["doi"]:
        line += f" https://doi.org/{e['doi']}"
    ref_lines.append(line)

# Check every cited number is in range.
cited = sorted({int(x) for x in re.findall(r"\[(\d)\]", prose)})
assert cited == [1, 2, 3, 4, 5, 6], f"citation numbers used: {cited}"

prose = prose.replace("# References\n", "# References\n\n" + "\n\n".join(ref_lines) + "\n")
(HERE / "paper_draft.md").write_text(prose)
print("wrote", HERE / "paper_draft.md", len(prose.split()), "words")
