"""Symbolic products, coefficient bounds in Bernstein form, and quadratic certificates."""

import json
import math
import time
from collections import Counter
from pathlib import Path

import sympy as s

from model import primitive, switches

start = time.perf_counter()
cfg = json.load(open("config.json"))
R = s.Rational
z, h, t = s.symbols("z h t")
out = Path("results/certificates")
u, v = cfg["stable"], cfg["unstable"]


def mat(d, a, b):
    X = s.eye(6)
    X[0, 2 * d + 1] = -3 * a
    X[0, 2 * d + 3] = 2 * a
    X[1, 2 - 2 * d] = 3 * b
    X[1, 4 - 2 * d] = -2 * b
    X[2:, :] = s.eye(6)[:4, :]
    return X


def product(w, a, b):
    P = s.eye(6)
    for d in w:
        P = (mat(int(d), a, b) * P).expand()
    return P


def normpoly(poly):
    co = s.Poly(poly, z).clear_denoms(convert=True)[1].primitive()[1].all_coeffs()
    return [int(c) for c in co]


def schur(co):
    log = []
    while len(co) > 1:
        a, b = co[0], co[-1]
        assert abs(a) > abs(b)
        log.append(co)
        co = [a * c - b * d for c, d in zip(co, co[::-1])][:-1]
        g = math.gcd(*co)
        co = [c // g for c in co]
    return log


def matlist(A):
    return [list(map(str, row)) for row in A.tolist()]


def minors(A):
    r = [A[:i, :i].det() for i in range(1, 7)]
    assert all(x > 0 for x in r)
    return list(map(str, r))


def grams(w, k):
    return Counter((w + w)[i : i + k] for i in range(len(w)))


assert all(primitive(w) and switches(w) == 6 for w in (u, v))
assert all(grams(u, k) == grams(v, k) for k in range(1, 5))
assert grams(u, 5) != grams(v, 5)
res = {"4grams": sorted(grams(u, 4).elements())}
for w in ["0", "1", u, v]:
    P = product(w, R(1, 3), R(1, 3))
    f = P.charpoly(z).as_expr()
    co = normpoly(f)
    res[w] = dict(matrix=matlist(P), coeff=co)
    if w != v:
        res[w]["schur"] = schur(co)
    else:
        assert f.subs(z, -1) < 0 and f.subs(z, -2) > 0
    print(w, co)
    if len(w) > 1:
        # Closed interval [8/25,7/20]. Bound every cubic coefficient or signed evaluation.
        M = product(w, h, h)
        c = M.charpoly(z).all_coeffs()
        assert c[4:] == [0, 0, 0] and c[0] == 1
        assert [x.subs(h, R(1, 3)) for x in c] == s.Poly(f, z).all_coeffs()
        F = c[1:4] if w == u else [-1 + c[1] - c[2] + c[3]]

        def bern(poly):
            L = s.Poly(poly.subs(h, R(8, 25) + R(3, 100) * t), t)
            n = L.degree()
            return [
                sum(
                    L.nth(i) * s.binomial(j, i) / s.binomial(n, i) for i in range(j + 1)
                )
                for j in range(n + 1)
            ]

        B = [bern(p) for p in F]
        res[w]["bernstein"] = [list(map(str, x)) for x in B]
        res[w]["symbolic_cubic"] = list(map(str, c[:4]))
        bound = sum(max(map(abs, x)) for x in B) if w == u else min(B[0])
        if w == u:
            assert bound < 1
        else:
            assert bound > 0
        print("bound", bound, float(bound))
        res[w]["bound"] = str(bound)
P = s.Matrix(cfg["quadratic"])
res["quadratic"] = {"P": minors(P)}
for a in [R(49, 200), R(1, 4)]:
    for i in [0, 1]:
        M = mat(i, a, a)
        X = R(99, 100) ** 2 * P - M.T * P * M
        res["quadratic"][str((i, a))] = minors(X)
A, B = [mat(d, 1, R(1, 8)) for d in (0, 1)]
g = z * z - R(3, 2) * z + 1
r = z**4 - z**3 / 2 - 3 * z * z / 4 + z / 2
assert s.expand(g * r - A.charpoly(z).as_expr()) == 0
p = s.rem(s.invert(r, g, z) * r, g * r, z)
Q = sum((a * A**i for (i,), a in s.Poly(p, z).terms()), s.zeros(6))
assert Q * Q == Q and Q.rank() == 2 and A * Q == Q * A
assert (A**2 - R(3, 2) * A + s.eye(6)) * Q == s.zeros(6)
assert (
    (Q * B * Q).rank() == 1
    and (Q * B).trace() == R(5, 4)
    and (Q * A * B).trace() == R(3, 8)
)
res["boundary"] = dict(
    projector=matlist(Q),
    compression=matlist(Q * B * Q),
    p=str(p),
    schur=schur(normpoly(r)),
)
print("projection", p, "minors", res["quadratic"])
json.dump(res, open(out / "exact.json", "w"), indent=2)
print("certify seconds", time.perf_counter() - start)
