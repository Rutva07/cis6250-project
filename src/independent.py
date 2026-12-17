"""Second verification path. Only standard-library arithmetic, direct histories and determinants."""

import json
import time
from fractions import Fraction as F
from math import comb

start = time.perf_counter()
data = json.load(open("results/certificates/exact.json"))
cfg = json.load(open("config.json"))
U, V = "000100110111", "000110111001"
assert (U, V) == (cfg["stable"], cfg["unstable"])


def apply(w, x, a, b):
    for d in w:
        X, Y, S, T, L, K = x
        if d == "0":
            x = [X - a * (3 * Y - 2 * T), Y + b * (3 * S - 2 * L), X, Y, S, T]
        else:
            x = [X - a * (3 * T - 2 * K), Y + b * (3 * X - 2 * S), X, Y, S, T]
    return x


def tr(A):
    return list(map(list, zip(*A)))


def mm(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


I = [[int(i == j) for j in range(6)] for i in range(6)]


def matrix(w, a, b):
    return tr([apply(w, x, a, b) for x in I])


def det(M):
    A = [list(map(F, row)) for row in M]
    r = 1
    for k in range(len(A)):
        if not A[k][k]:
            j = next((j for j in range(k + 1, len(A)) if A[j][k]), None)
            if j is None:
                return 0
            A[j], A[k] = A[k], A[j]
            r = -r
        r *= A[k][k]
        for j in range(k + 1, len(A)):
            a = A[j][k] / A[k][k]
            for l in range(k + 1, len(A)):
                A[j][l] -= a * A[k][l]
    return r


def char(A, x):
    return det([[x * e - b for e, b in zip(r, s)] for r, s in zip(I, A)])


def rows(M):
    return [list(map(F, r)) for r in M]


def evalp(c, x):
    y = 0
    for a in c:
        y = y * x + a
    return y


for w in ["0", "1", U, V]:
    A = matrix(w, F(1, 3), F(1, 3))
    assert A == rows(data[w]["matrix"])
    co = data[w]["coeff"]
    assert all(char(A, z) * co[0] == evalp(co, z) for z in range(-3, 4))
    if w == V:
        assert char(A, -2) > 0 > char(A, -1)
    elif w == U:
        assert co[0] > sum(map(abs, co[1:]))
    else:
        # Schur-Cohn Hermitian form, independent of the recursive reduction.
        a, b = [
            [[q[i - j] if i >= j else 0 for j in range(6)] for i in range(6)]
            for q in [co, co[::-1]]
        ]
        x, y = mm(a, tr(a)), mm(b, tr(b))
        assert all(
            det([[x[i][j] - y[i][j] for j in range(k)] for i in range(k)]) > 0
            for k in range(1, 7)
        )
for w in U, V:
    assert all(w != w[i:] + w[:i] for i in range(1, 12))
    assert sum(w[i] != w[i - 1] for i in range(12)) == 6
for k in range(1, 6):
    assert (
        sorted((U * 2)[i : i + k] for i in range(12))
        == sorted((V * 2)[i : i + k] for i in range(12))
    ) == (k <= 4)


def bezier(b, x):
    n = len(b) - 1
    return sum(c * comb(n, j) * x**j * (1 - x) ** (n - j) for j, c in enumerate(b))


# Check all claimed interval inequalities by polynomial identity at > degree many points.
for w in U, V:
    b = rows(data[w]["bernstein"])
    assert max(map(len, b)) <= 73
    if w == U:
        assert sum(max(map(abs, r)) for r in b) < F(3, 4)
    else:
        assert min(b[0]) > F(1, 10)
    for j in range(73):
        t = F(j, 72)
        h = F(8, 25) + F(3, 100) * t
        A = matrix(w, h, h)
        if w == U:
            c = [1] + [bezier(r, t) for r in b] + [0] * 3
            assert all(evalp(c, z) == char(A, z) for z in range(-3, 4))
        else:
            assert -char(A, -1) == bezier(b[0], t)
P = cfg["quadratic"]


def pos(A):
    assert A == tr(A)
    assert all(det([r[:k] for r in A[:k]]) > 0 for k in range(1, 7))


pos(P)
for h in [F(49, 200), F(1, 4)]:
    for w in "01":
        A = matrix(w, h, h)
        Y = mm(tr(A), mm(P, A))
        pos([[F(9801, 10000) * a - b for a, b in zip(x, y)] for x, y in zip(P, Y)])
A, B = [matrix(i, 1, F(1, 8)) for i in "01"]
Q = rows(data["boundary"]["projector"])
assert mm(A, Q) == mm(Q, A) and mm(Q, Q) == Q and sum(Q[i][i] for i in range(6)) == 2
W = mm(Q, mm(B, Q))
assert (
    all(W[i][j] * W[0][0] == W[0][j] * W[i][0] for i in range(6) for j in range(6))
    and W[0][0]
)
assert sum(W[i][i] for i in range(6)) == F(5, 4) and sum(
    mm(A, W)[i][i] for i in range(6)
) == F(3, 8)
for n in range(-3, 4):
    assert 8 * char(A, n) == n * (2 * n * n - 3 * n + 2) * (
        4 * n**3 - 2 * n * n - 3 * n + 2
    )
print(
    "PASS: independent history map, characteristic identities, Schur form, block counts, Bernstein bounds, quadratic forms, critical projection. Seconds",
    time.perf_counter() - start,
)
# Second SDP certificate is reconstructed from its rounded matrix alone.
record = json.load(open("results/certificates/sdp.json"))
P = record["Q"]
pos(P)
for a in [20, 21]:
    for w in "01":
        A = matrix(w, F(a, 100), F(a, 100))
        Y = mm(tr(A), mm(P, A))
        pos([[F(9801, 10000) * x - y for x, y in zip(r, s)] for r, s in zip(P, Y)])
print("PASS: second rounded SDP certificate, including both endpoints.")
