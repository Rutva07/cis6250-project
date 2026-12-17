"""Render the paper and report page/figure geometry. Use contact sheets for visual review."""

from pathlib import Path

import pymupdf as fitz
from PIL import Image

out = Path("tmp/pdfs")
out.mkdir(exist_ok=True, parents=True)
doc = fitz.open("paper/main.pdf")
alltext = ""
thumbs = []
for i, page in enumerate(doc):
    text = page.get_text()
    alltext += text
    h = page.get_pixmap(matrix=fitz.Matrix(1.8, 1.8), alpha=False)
    im = Image.frombytes("RGB", (h.width, h.height), h.samples)
    im.save(out / f"page-{i + 1:02}.png")
    im.thumbnail((390, 506))
    thumbs.append(im)
    blocks = [b for b in page.get_text("blocks") if 40 < b[1] < 738 and b[6] == 0]
    print(
        i + 1,
        len(text),
        int(min(b[0] for b in blocks)),
        int(max(b[2] for b in blocks)),
        text.splitlines()[1][:42],
    )
for j in range(0, len(doc), 6):
    sheet = Image.new("RGB", (1200, 1040), "#c6cbd1")
    for k, m in enumerate(thumbs[j : j + 6]):
        sheet.paste(m, (5 + (k % 3) * 400, 6 + (k // 3) * 520))
    sheet.save(out / f"sheet{j // 6}.png")
(out / "body.txt").write_text(alltext)
assert not any(t in alltext for t in ["??", "AUTHORERR", "Title Suppressed", "�"])
assert all(page.rect.width == 612 and page.rect.height == 792 for page in doc)
for p in Path("paper/figures").glob("*.pdf"):
    g = fitz.open(p)
    assert not g[0].get_images() and g[0].get_drawings()
    assert all(g[0].rect.contains(fitz.Rect(*b[:4])) for b in g[0].get_text("words")), p
