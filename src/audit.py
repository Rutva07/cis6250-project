"""Fail if the assembled manuscript, references or saved experiment inventory disagree."""

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import pandas as pd
import pymupdf as fitz

paper = Path("paper")
tex = "\n".join(p.read_text() for p in paper.rglob("*.tex"))
refs = set(re.findall(r"@\w+\{(\w+),", (paper / "references.bib").read_text()))
cited = {
    k.strip()
    for match in re.findall(r"\\cite[pt](?:\[.*?\])?\{([^}]+)\}", tex)
    for k in match.split(",")
}
src = (
    Path("research_notes/citation_audit.md")
    .read_text()
    .split("## Additional sources reviewed")[0]
)
checked = set(re.findall(r"^\| (\w+) \| \[\d{4} source\]", src, re.MULTILINE))
assert refs == cited == checked and len(refs) == 23, (refs ^ cited, refs ^ checked)
assert src.count("| Verified |") == len(refs)
log = (paper / "main.log").read_text()
assert not re.search(
    r"Overfull|undefined|Missing character|^!|multiply defined|Rerun to get",
    log,
    re.MULTILINE,
)
assert not re.search("Warning|error", (paper / "main.blg").read_text(), re.IGNORECASE)
assert (paper / "main.bbl").read_text().count("\\bibitem") == len(refs)
doc = fitz.open(paper / "main.pdf")


def page_of(heading):
    return next(i for i, pg in enumerate(doc) if heading in pg.get_text().splitlines())


main_pages = page_of("References")
appendix_start = page_of("A. Proofs of the Stability Results")
assert 1 <= main_pages <= 10, main_pages
assert page_of("12. Conclusion") == main_pages - 1
assert main_pages < appendix_start < len(doc)
assert all(len(pg.get_text()) > 250 for pg in doc)
records = json.loads(Path("results/certificates/necklaces.json").read_text())
for w, good, factor in [
    ("00101", True, 0.8549),
    ("00011", False, 1.1335),
    ("000100110111", True, 0.9431),
    ("000110111001", False, 1.0569),
]:
    assert records[w]["stable"] is good and round(records[w]["rate"], 4) == factor


def counts(w, k):
    return Counter((w + w)[j : j + k] for j in range(len(w)))


u, v = "000100110111", "000110111001"
assert all(counts(u, k) == counts(v, k) for k in range(1, 5))
assert counts(u, 5)["00010"] == 1 and counts(v, 5)["00010"] == 0
a, b = ["0" * (373 - j) + "1" + "0" * (373 + j) + "1" for j in (1, 2)]
assert len(a) == len(b) == 748
assert all(counts(a, k) == counts(b, k) for k in range(1, 372))
assert all("??" not in p.get_text() for p in doc)
plots = set(re.findall(r"\\singlefig\{(\w+)\}", tex)) | set(
    re.findall(r"\{figures/(\w+)\.pdf\}", tex)
)
available = {p.stem for p in (paper / "figures").glob("*.pdf")}
# The research bundle retains the Matching Pennies plot for the replication record.
assert len(plots) == 12 and available == plots | {"pennies"} and "pennies" not in plots
assert "Appendix" in doc[appendix_start].get_text().splitlines()
g = pd.read_csv("results/processed/groups.csv")
assert g.query("period==12 and k==4").iloc[0]["split"] == 9
assert g.query("period==12 and k==5").iloc[0]["groups"] == 40
assert g.query("k==5")["split"].sum() == 0
r = pd.read_csv("results/raw/long_words.csv").query("n==373").sort_values("h")
assert list(r.near.round(6)) == [1.258809, 1.285714] and list(r.far.round(6)) == [
    0.034867,
    0.035714,
]
t = pd.read_csv("results/raw/long_paths.csv", dtype={"word": str}).query(
    "t==6000 and D==1"
)
assert abs(t[t.word == "000100110111"].iloc[0].log_error + 354.56) < 0.005
assert abs(t[t.word == "000110111001"].iloc[0].log_error - 330.97) < 0.005
m = pd.read_csv("results/processed/markov.csv")
assert m.positive.sum() == 0
assert len(pd.read_csv("results/raw/grid.csv")) == 3888
report = {
    "references": len(refs),
    "figures": sorted(plots),
    "pages": len(doc),
    "main_pages": main_pages,
    "reference_pages": appendix_start - main_pages,
    "appendix_pages": len(doc) - appendix_start,
    "bibtex": "pass",
    "overfull_boxes": 0,
    "unresolved_references": 0,
    "pdf_sha256": hashlib.sha256((paper / "main.pdf").read_bytes()).hexdigest(),
    "underfull_messages": log.count("Underfull"),
}
print(report)
Path("results/processed/build_audit.json").write_text(json.dumps(report, indent=2))
