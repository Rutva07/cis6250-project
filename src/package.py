"""Build self-contained research and LaTeX archives. Only allow listed project files."""

from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib

root = Path(__file__).resolve().parents[1]


def eligible(f):
    return (
        f.is_file()
        and not any(
            part.startswith(".") or part == "__pycache__"
            for part in f.relative_to(root).parts
        )
        and f.suffix not in {".pyc", ".aux", ".log", ".blg", ".out", ".bbl", ".xdv"}
    )


papers = [p for p in (root / "paper").rglob("*") if eligible(p)]
allfiles = [
    root / f
    for f in [
        "config.json",
        "requirements.txt",
        "README.md",
        "HANDOFF.md",
        ".gitignore",
    ]
] + papers
for name in ["src", "tests", "research_notes", "results"]:
    allfiles.extend(p for p in (root / name).rglob("*") if eligible(p))
for name, files, relative in [
    ("Beyond-Total-Delay-research.zip", allfiles, root),
    (
        "Beyond-Total-Delay-LaTeX.zip",
        [p for p in papers if p.name not in {"main.pdf", "pennies.pdf", "wogda.tex"}],
        root / "paper",
    ),
]:
    with ZipFile(
        root / name, "w", compression=ZIP_DEFLATED, compresslevel=7
    ) as archive:
        for item in sorted(files):
            archive.write(item, item.relative_to(relative))
    with ZipFile(root / name) as z:
        assert z.testzip() is None
        print(
            name,
            len(z.namelist()),
            "files",
            hashlib.sha256((root / name).read_bytes()).hexdigest(),
        )
