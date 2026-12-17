"""Exact extension to the roadmap examples and every binary necklace through length 12."""

import csv
import json
import math
import time

import sympy as s

from model import necklaces, rate, step

start = time.perf_counter()


def verify(w, D, a, q, b, local=False, full=False):
    """Use cleared integer matrices, verify their action by substituting each basis history."""
    m = 2 * (D + 2)
    M = []
    for d in range(D + 1):
        x, y = (b + d, b + D - d) if local else (b, b)
        S = s.eye(m)
        S[2:, :] = s.eye(m)[:-2, :]
        for k in [0, 1]:
            S[0, 2 * (d + k) + 1] = -s.Rational(a, q) * [1 + x, -x][k]
            S[1, 2 * (D - d + k)] = s.Rational(a, q) * [1 + y, -y][k]
        M.append(S)
    P = s.eye(m)
    for d in w:
        P = M[int(d)] * P
    # Separate integer recurrence, propagated by columns for short supplemental examples.
    if full:
        for j in range(m):
            z = [int(i == j) for i in range(m)]
            for digit in w:
                d = int(digit)
                e = D - d
                x, y = (b + d, b + e) if local else (b, b)
                z = [
                    q * z[0] - a * (z[2 * d + 1] + x * (z[2 * d + 1] - z[2 * d + 3])),
                    q * z[1] + a * (z[2 * e] + y * (z[2 * e] - z[2 * e + 2])),
                ] + [q * i for i in z[:-2]]
            assert s.Matrix(z) == P[:, j] * q ** len(w)
    c = P.charpoly().all_coeffs()
    scale = s.ilcm(*[s.denom(t) for t in c])
    c = [int(t * scale) for t in c]
    co = c.copy()
    pairs = []
    while len(co) > 1:
        alpha, omega = co[0], co[-1]
        pairs.append([alpha, omega])
        assert abs(alpha) != abs(omega)
        if abs(alpha) < abs(omega):
            break
        co = [alpha * x - omega * y for x, y in zip(co, co[::-1])][:-1]
        g = math.gcd(*co)
        co = [x // g for x in co]
    r = rate(
        w,
        [
            step(i, D, a / q, b + i if local else b, b + D - i if local else b)
            for i in range(D + 1)
        ],
    )
    assert (r < 1) == (len(co) == 1)
    data = dict(
        word=w,
        D=D,
        h=f"{a}/{q}",
        b=b,
        local=local,
        coeff=c,
        schur_pairs=pairs,
        stable=len(co) == 1,
        rate=float(r),
    )
    if full:
        data["matrix"] = [list(map(str, row)) for row in P.tolist()]
    return data


rows = [
    verify(w, 4, 4, 25, 4, full=True)
    for w in ["0", "1", "2", "3", "4", "04", "0044", "00004444", "04404004"]
]
rows += [verify(w, 2, 7, 25, 1, True, True) for w in "012"]
d = {w: verify(w, 1, 1, 3, 2) for p in range(1, 13) for w in necklaces(p)}
for row in csv.DictReader(open("results/raw/necklaces.csv")):
    assert abs(float(row["rate"]) - d[row["word"]]["rate"]) < 1e-10
for name, content in [("roadmap", rows), ("necklaces", d)]:
    json.dump(content, open("results/certificates/" + name + ".json", "w"), indent=1)
print(
    "words",
    len(d),
    "growing",
    sum(not v["stable"] for v in d.values()),
    "time",
    time.perf_counter() - start,
)
print([(r["word"], r["rate"], r["stable"]) for r in rows])
