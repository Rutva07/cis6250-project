"""Read numeric matrices directly from the typeset sources, treating integer data as exact."""

import json
import re
from collections import Counter
from pathlib import Path

import mpmath as mp
import pymupdf
import sympy as s

P = Path("paper")
tex = (P / "appendix/counterexample_certificates.tex").read_text()


# These checks target the matrix order and pagination of the reviewed edition.
def matstrings(tex):
    return re.findall(r"\\begin{pmatrix}(.*?)\\end{pmatrix}", tex, re.DOTALL)


def integer_matrix(t):
    return s.Matrix(
        [[int(x) for x in row.split("&")] for row in t.strip().split("\\\\")]
    )


def printed_update(rows, step):
    """Fill in the common shift rows below the two printed update rows."""

    def entry(token):
        token = token.strip()
        if token.endswith("h"):
            return int(token[:-1]) * step
        return s.Integer(token)

    top = s.Matrix([[entry(x) for x in row.split("&")] for row in rows.split("\\\\")])
    assert top.shape == (2, 6)
    return top.col_join(s.eye(6)[:4, :])


top0, top1, *witnesses = matstrings(tex)
assert r"[I_4\ \ 0_{4\times2}]" in tex
M, N = [3 * printed_update(block, s.Rational(1, 3)) for block in (top0, top1)]
Q, U, V, C, Z = map(integer_matrix, witnesses)
c = json.loads(Path("results/certificates/exact.json").read_text())
for i, A in enumerate([M, N]):
    assert A / 3 == s.Matrix(c[str(i)]["matrix"])
assert Q / 8 == s.Matrix(c["boundary"]["projector"])
assert U * V / 16 == s.Matrix(c["boundary"]["compression"])
assert C == s.Matrix(json.loads(Path("config.json").read_text())["quadratic"])
assert Z == s.Matrix(json.loads(Path("results/certificates/sdp.json").read_text())["Q"])


def rowstep(d, h, k):
    x, y, x1, y1, x2, y2 = s.eye(6).tolist()
    x, y, x1, y1, x2, y2 = [s.Matrix([v]) for v in (x, y, x1, y1, x2, y2)]
    xx = x - h * ((3 * y - 2 * y1) if not d else (3 * y1 - 2 * y2))
    yy = y + k * ((3 * x1 - 2 * x2) if not d else (3 * x - 2 * x1))
    return s.Matrix.vstack(xx, yy, x, y, x1, y1)


h_symbol = s.Symbol("h")
for d, block in enumerate((top0, top1)):
    assert printed_update(block, h_symbol) == rowstep(d, h_symbol, h_symbol)
critical = rowstep(0, 1, s.Rational(1, 8))
pulse = rowstep(1, 1, s.Rational(1, 8))
projector = Q / 8
assert projector**2 == projector and projector.rank() == 2
assert critical * projector == projector * critical
assert (critical**2 - s.Rational(3, 2) * critical + s.eye(6)) * projector == s.zeros(6)
compressed = projector * pulse * projector
assert compressed == U * V / 16 and compressed.rank() == 1
assert compressed.trace() == s.Rational(5, 4)
assert (critical * compressed).trace() == s.Rational(3, 8)

for A, h1, h2 in [
    (C, s.Rational(49, 200), s.Rational(1, 4)),
    (Z, s.Rational(1, 5), s.Rational(21, 100)),
]:
    assert A.is_positive_definite
    for d in (0, 1):
        for h in (h1, h2):
            B = rowstep(d, h, h)
            assert (s.Rational(9801, 10000) * A - B.T * A * B).is_positive_definite
print(
    "Both printed common norms, 8 endpoint inequalities and the critical projection match."
)
for key, word in [("U", "000100110111"), ("V", "000110111001")]:
    t = (P / f"tables/product{key}.tex").read_text()
    B = integer_matrix(matstrings(t)[0]) / int(re.search(r"\\frac\{1\}\{(\d+)\}", t)[1])
    A = s.eye(6)
    for bit in word:
        A = (N if bit == "1" else M) * A / 3
    assert B == A == s.Matrix(c[word]["matrix"])
    coef = c[word]["coeff"]
    assert A.charpoly().all_coeffs() == [s.Rational(x, coef[0]) for x in coef]
    assert all(str(abs(x)) in tex for x in coef if x)
    assert all(i in tex for i in c[word]["bound"].split("/"))
    print(key, coef)
mp.mp.dps = 80
for h, expected in [
    (1 / mp.sqrt(8), [1.285714, 0.035714]),
    (1 / mp.sqrt(8) - mp.mpf("0.00001"), [1.258809, 0.034867]),
]:

    def transition(B, step=h):
        A = mp.matrix(B.tolist()) / 3
        A[0, :] = A[0, :] * (3 * step)
        A[1, :] = A[1, :] * (3 * step)
        A[0, 0] = 1
        A[1, 1] = 1
        return A

    A, B = map(transition, [M, N])
    vals = []
    for j in (1, 2):
        F = B * A ** (373 + j) * B * A ** (373 - j)
        radius = max(abs(x) for x in mp.eig(F, left=False, right=False))
        vals.append(round(float(radius), 6))
    assert vals == expected
    print("80-digit check of 748-step radii, displayed to six places", vals)
pdf = pymupdf.open(P / "main.pdf")
dests = pdf.resolve_names()
links = [link for p in pdf for link in p.get_links() if link["kind"] in [1, 4]]
assert all(0 <= link["page"] < len(pdf) for link in links)
keys = set(re.findall(r"@\w+\{(\w+),", (P / "references.bib").read_text()))
assert {
    link["nameddest"][5:]
    for link in links
    if link["nameddest"].startswith("cite.") and link["page"] == 8
} == keys
print("Valid internal PDF links:", len(links), "unique reference links:", len(keys))
# The guide links both the letter and the page number for each appendix.
# Other references on this page can link to supplemental figures and equations.
guide_links = Counter(
    (link["nameddest"], link["page"] + 1)
    for link in pdf[7].get_links()
    if link.get("nameddest", "").startswith("appendix.")
)
toc = pdf.get_toc()
assert toc[0] == [1, "Appendix", 10] and len(toc) == 8
for letter, (level, title, page) in zip("ABCDEFG", toc[1:], strict=True):
    assert level == 2 and title.startswith(f"{letter}. ")
    assert title in pdf[page - 1].get_text().replace("ﬁ", "fi").splitlines()
assert guide_links == {
    (f"appendix.{letter}", page): 2
    for letter, page in zip("ABCDEFG", [10, 13, 15, 16, 17, 18, 19], strict=True)
}, guide_links
print(Counter(d.split(".")[0] for d in dests))
for p in pdf:
    assert "??" not in p.get_text()
print("OK")
