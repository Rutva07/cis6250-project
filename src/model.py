"""Fixed-weight stale-gradient dynamics. State groups both current values, then lags."""

from itertools import product

import numpy as np


def step(d, D, h, b, c=None, ratio=1.0):
    # ratio = square root of eta_x / eta_y, h = sigma sqrt(eta_x eta_y)
    if c is None:
        c = b
    M = np.eye(2 * (D + 2), k=-2)
    M[:2, :2] = np.eye(2)
    for i, lag, k, w in [(0, d, -h * ratio, b), (1, D - d, h / ratio, c)]:
        j = 2 * lag + 1 - i
        M[i, j] += k * (1 + w)
        M[i, j + 2] -= k * w
    return M


def prod(word, mats):
    P = np.eye(len(mats[0]))
    for d in word:
        P = mats[int(d)] @ P
    return P


def rate(word, mats):
    return max(abs(np.linalg.eigvals(prod(word, mats)))) ** (1 / len(word))


def switches(w):
    return sum(a != b for a, b in zip(w, w[1:] + w[:1]))


def primitive(w):
    return w not in (w + w)[1:-1]


def necklaces(p):
    for seq in product("01", repeat=p):
        w = "".join(seq)
        if primitive(w) and w == min(w[i:] + w[:i] for i in range(p)):
            yield w
