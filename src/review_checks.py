"""Post-draft falsification checks independent of the search and symbolic products."""

import json
from itertools import product
from pathlib import Path

import mpmath as mp
import numpy as np
import pandas as pd

from model import step

raw = Path("results/raw")
proc = Path("results/processed")
cert = Path("results/certificates")


def read(f):
    return pd.read_csv(raw / (f + ".csv"), dtype={"word": str})


def tr(A):
    return [list(row) for row in zip(*A)]


def times(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def direct(w, D, q, a, b, local):
    N = 2 * (D + 2)

    def run(j):
        z = [int(i == j) for i in range(N)]
        for l in w:
            d = int(l)
            e = D - d
            X = z[1 + 2 * d]
            Y = z[2 * e]
            v = X + (b + d * local) * (X - z[3 + 2 * d])
            u = Y + (b + e * local) * (Y - z[2 + 2 * e])
            z = [q * z[0] - a * v, q * z[1] + a * u] + [q * j for j in z[:-2]]
        return z

    return tr([run(j) for j in range(N)])


def check(case):
    w = case["word"]
    a, q = map(int, case["h"].split("/"))
    L = q ** len(w)
    A = direct(w, case["D"], q, a, case["b"], case["local"])
    n = len(A)
    pows = A
    trace = []
    cs = [1]
    # Newton identities on integer products in lieu of a charpoly routine.
    for k in range(1, n + 1):
        trace.append(sum(pows[i][i] for i in range(n)))
        c = -sum(x * y for x, y in zip(cs, trace[::-1]))
        assert c % k == 0
        cs.append(c // k)
        pows = times(pows, A)
    pp = case["coeff"]
    assert all(x * pp[0] == y * L**j for j, (x, y) in enumerate(zip(cs, pp)))
    # Schur-Cohn difference of triangular Gram matrices by integer fraction-free elimination.
    B, C = [
        [[r[i - j] if i >= j else 0 for j in range(n)] for i in range(n)]
        for r in [pp, pp[::-1]]
    ]
    M = [
        [x - y for x, y in zip(a, b)] for a, b in zip(times(B, tr(B)), times(C, tr(C)))
    ]
    last = 1
    positive = True
    while M:
        v = M[0][0]
        assert v != 0
        if v < 0:
            positive = False
            break
        M = [
            [(M[i][j] * v - M[i][0] * M[0][j]) // last for j in range(1, len(M))]
            for i in range(1, len(M))
        ]
        last = v
    assert positive == case["stable"]
    return abs(
        max(abs(np.linalg.eigvals(np.array(A, dtype=float) / float(L)))) ** (1 / len(w))
        - case["rate"]
    )


items = json.load(open(cert / "necklaces.json"))
# Derive rotation representatives independently by generating all binary periods.
seen = set()
for p in range(1, 13):
    for w in map("".join, product("01", repeat=p)):
        rot = {w[i:] + w[:i] for i in range(p)}
        if len(rot) == p:
            seen.add(min(rot))
assert set(items) == seen
others = json.load(open(cert / "roadmap.json"))
err = max(check(case) for case in list(items.values()) + others)
assert err < 1e-10
mp.mp.dps = 80
rates = {}
for w in ["0", "1", "000100110111", "000110111001"]:
    co = items[w]["coeff"][:]
    while not co[-1]:
        co.pop()
    rates[w] = str(
        max(map(abs, mp.polyroots(co, maxsteps=500))) ** (mp.mpf(1) / len(w))
    )
    assert abs(float(rates[w]) - items[w]["rate"]) < 1e-12
# Test the proposed threshold with zero weights, equality and asymmetric steps.
rnd = np.random.default_rng(20261215)
cases = 0
for D in range(17):
    for bx, by in [(0, D + 2), (D + 1, 0), (0.25, D + 0.75), (0, 0)] + [
        (rnd.uniform(0, D + 2), rnd.uniform(0, D + 2)) for _ in range(20)
    ]:
        if bx + by > D + 1:
            # Separate phase bisection, using atan2 for endpoint safety.
            lo = 0
            hi = np.pi / 2
            for it in range(65):
                m = (lo + hi) / 2
                val = (D + 2) * m - 0.5 * sum(
                    np.arctan2((1 + 2 * b) * np.sin(m), np.cos(m)) for b in (bx, by)
                )
                if val > 0:
                    hi = m
                else:
                    lo = m
            z = np.exp(2j * m)
            hc = abs(z - 1) / abs(((1 + bx) * z - bx) * ((1 + by) * z - by)) ** 0.5
            checks = [(hc * 0.8, True), (hc * 1.2, False), (hc * 4, False)]
        else:
            checks = [(0.35, False), (1.2, False)]
        for h, stable in checks:
            g = max(
                abs(
                    np.linalg.eigvals(step(int(rnd.integers(D + 1)), D, h, bx, by, 0.7))
                )
            )
            assert (g < 1) == stable, (D, bx, by, h, g)
            cases += 1
z = read("pennies")
assert z.loc[z.groupby("n").rate.idxmin(), "power"].tolist() == [1.95, 1.67]
assert z.loc[z.groupby("n").spectral.idxmin(), "power"].tolist() == [1.95, 1.67]
paths = read("paths")
diag = read("matrix")
W = read("wogda")
M = read("markov")
n = read("necklaces")
G = read("grid")
X = read("constant")
assert len(X) == 1368 and len(n) == 747 and len(M) == 2560 and M.log_rate.max() < 0
assert (n.rate > 1).sum() == 104 and len(diag) == 54
assert len(read("dense")) == 144
P = np.load(raw / "phase.npz")["rates"]
mixed = (
    (P[:, :, 2] < 1 - 1e-9) & (P[:, :, 3] > 1 + 1e-9) & (P[:, :, 0] < 1 - 1e-9)
).sum()
assert mixed == 1352
# Read a packed random path back and replay without the matrix builder.
packed = np.load(raw / "markov.npz")
x = packed["x4"][17].copy()
x /= np.linalg.norm(x)
s = 0
for d in np.unpackbits(packed["b4"], axis=0)[:, 17].astype(int):
    y = x[0] - (3 * x[2 * d + 1] - 2 * x[2 * d + 3]) / 3
    z = x[1] + (3 * x[2 - 2 * d] - 2 * x[4 - 2 * d]) / 3
    x = np.r_[y, z, x[:4]]
    a = np.linalg.norm(x)
    s += np.log(a)
    x /= a
test = M[(M.stay == 0.5) & (M.trial == 17) & (abs(M.h - 1 / 3) < 1e-9)].iloc[0]
assert abs(s / 8192 - test.log_rate) < 1e-12
R = dict(
    rotation_classes=len(items),
    roadmap_products=len(others),
    max_rate_error=err,
    high_precision=rates,
    threshold_checks=cases,
    grid_count=int(mixed),
    grid_spread=G.spread.max(),
    constant_error=X.error.max(),
    markov_max=M.log_rate.max(),
    replicated_error=read("dense").error.max(),
    matrix_error=diag.error.max(),
    trajectory_error=abs(diag.full - diag.empirical).max(),
    peak=paths.groupby("word").operator.max().to_dict(),
    wogda_error=W.error.max(),
    markov_replay_error=abs(s / 8192 - test.log_rate),
)
json.dump(R, open(proc / "review.json", "w"), indent=2)
print(R)
