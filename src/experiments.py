"""Rebuild deterministic sweeps, recurrence checks and seeded Monte Carlo records."""

import csv
import json
import platform
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import matplotlib
import numpy as np
import scipy
import scipy.linalg as la
import sympy
from scipy.optimize import brentq

from model import necklaces, prod, rate, step, switches

start = time.perf_counter()
cfg = json.load(open("config.json"))
H = float(Fraction(cfg["h"]))
b = cfg["beta"]
u, v = cfg["stable"], cfg["unstable"]
rng = np.random.default_rng(cfg["seed"])
raw = Path("results/raw")
proc = Path("results/processed")


def table(name, rows, folder=raw):
    rows = list(rows)
    with (folder / (name + ".csv")).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    return rows


def rho(A):
    return np.max(abs(np.linalg.eigvals(A)))


def family(h, b):
    return [step(i, 1, h, b) for i in range(2)]


def threshold(D, b, c):
    if b + c <= D + 1:
        return 0.0
    k, l = 1 + 2 * b, 1 + 2 * c

    def phase(u):
        return (D + 2) * u - 0.5 * (np.arctan(k * np.tan(u)) + np.arctan(l * np.tan(u)))

    x = np.sin(brentq(phase, 1e-8, np.pi / 2))
    return 2 * x / ((1 + (k * k - 1) * x * x) * (1 + (l * l - 1) * x * x)) ** 0.25


def grams(w, k):
    return tuple(sorted((w + w)[i : i + k] for i in range(len(w))))


mats = family(H, b)
cases = ["0", "1", "01", u, v]
summary = table(
    "witness",
    [
        dict(
            word=w,
            period=len(w),
            switches=switches(w),
            rho=rho(prod(w, mats)),
            rate=rate(w, mats),
            margin=1 - rate(w, mats),
        )
        for w in cases
    ],
    proc,
)
records = []
agg = []
for p in range(1, cfg["max_period"] + 1):
    words = list(necklaces(p))
    rates = {w: rate(w, mats) for w in words}
    for w in words:
        records.append(
            dict(
                word=w,
                p=p,
                ones=w.count("1"),
                switches=switches(w),
                rate=rates[w],
                margin=1 - rates[w],
            )
        )
    for k in range(1, min(p, 5) + 1):
        buckets = defaultdict(list)
        for w in words:
            buckets[grams(w, k)].append(w)
        groups = [a for a in buckets.values() if len(a) > 1]
        split = [
            a
            for a in groups
            if min(rates[w] for w in a) < 1 - 1e-9
            and max(rates[w] for w in a) > 1 + 1e-9
        ]
        agg.append(
            dict(
                period=p,
                k=k,
                words=len(words),
                stable=sum(r < 1 - 1e-9 for r in rates.values()),
                unstable=sum(r > 1 + 1e-9 for r in rates.values()),
                groups=len(groups),
                split=len(split),
                closest=min(abs(1 - r) for r in rates.values()),
            )
        )
table("necklaces", records)
table("groups", agg, proc)
# Constant allocations and thresholds. Test unequal weights and fixed rate products.
rows = []
for D in range(7):
    for bx, by in [(2, 2), (1.25, 2.75), (D + 1, D + 2), (0.5, 0.5)]:
        hc = threshold(D, bx, by)
        for h in [0.08, 0.2, 0.32] + ([hc * 0.999, hc, hc * 1.001] if hc else []):
            poly = np.polymul([1, -2, 1], [1] + [0] * (D + 2)).astype(float)
            poly[-3:] += h * h * np.polymul([1 + bx, -bx], [1 + by, -by])
            ref = max(abs(np.roots(poly)))
            for r in [0.5, 1.0, 3.0]:
                for d in range(D + 1):
                    g = rho(step(d, D, h, bx, by, r))
                    rows.append(
                        dict(
                            D=D,
                            dx=d,
                            bx=bx,
                            by=by,
                            h=h,
                            ratio=r,
                            critical=hc,
                            rate=g,
                            ref=ref,
                            error=abs(ref - g),
                        )
                    )
                    assert abs(g - ref) < 1e-8
                    if hc and h != hc:
                        assert (g < 1) == (h < hc)
                    if not hc:
                        assert g >= 1 - 1e-10
table("constant", rows)
table(
    "adaptive",
    [
        dict(
            D=D,
            dx=d,
            n=n,
            h=h,
            rate=rho(step(d, D, h, n + d, n + D - d)),
            critical=threshold(D, n + d, n + D - d),
        )
        for D in [2, 4, 6]
        for d in range(D + 1)
        for n in [1, 2]
        for h in [0.08, 0.15, 0.2, 0.25, 0.28, 0.3, 0.32]
    ],
)
table(
    "baseline",
    [
        dict(
            h=h,
            GDA=rho(np.array([[1, -h], [h, 1]])),
            EG=rho(np.array([[1 - h * h, -h], [h, 1 - h * h]])),
            OGDA=rho(step(0, 0, h, 1)),
            weighted=rho(step(0, 0, h, 2)),
        )
        for h in np.linspace(0, 1.1, 221)
    ],
)
# Original symmetric WOGDA: z_j=0 for j<0, z_0=(1,-1); hat_j=z0 for j<0,
# for j>=0 hat_j=hat_(j-1)+h J z_j. For t=m, hat_0 must include h J z_0.
J = np.array([[0.0, -1.0], [1.0, 0.0]])


def wogda(m, n, h, N=600):
    z0 = np.array([1.0, -1.0])
    z = np.zeros((N + 1, 2))
    z[0] = z0
    aux = z.copy()
    cumulative = z0.copy()
    for t in range(N):
        j = t - m
        last = z[j] if j >= 0 else np.zeros(2)
        older = z[j - 1] if j >= 1 else np.zeros(2)
        z[t + 1] = z[t] + h * J @ ((1 + m + n) * last - (m + n) * older)
        if j >= 0:
            reward = J @ aux[j]
            cumulative += h * reward
            aux[t + 1] = cumulative + (n + m) * h * reward
        else:
            aux[t + 1] = cumulative
    return z, aux


W = []
paths = {}
for m in (0, 1, 2, 4, 8):
    for n in sorted({1, 1 + m / 2}):
        for rule, h in [("shared", 0.04), ("tuned", None)] + (
            [("thm4.1", 1 / (56 * (m + 1) ** 2))] if n == 1 else []
        ):
            crit = threshold(2 * m, m + n, m + n)
            if h is None:
                h = 0.8 * crit
            z, aux = wogda(m, n, h)
            err = np.max(abs(z - aux))
            assert err < 1e-9
            paths[f"m{m}_n{n}_{rule}"] = np.stack([z, aux])
            W.append(
                dict(
                    m=m,
                    n=n,
                    h=h,
                    rule=rule,
                    critical=crit,
                    rate=rho(step(m, 2 * m, h, n + m)),
                    error=err,
                    relative_norm=np.linalg.norm(z[-1]) / np.linalg.norm(z[0]),
                )
            )
table("wogda", W)
np.savez_compressed(raw / "wogda.npz", **paths)
T = []
for w in cases:
    x = np.tile([1.0, -1.0], 3)
    P = np.eye(6)
    for i in range(241):
        T.append(
            dict(
                word=w, t=i, x=x[0], y=x[1], norm=la.norm(x[:2]), operator=la.norm(P, 2)
            )
        )
        M = mats[int(w[i % len(w)])]
        x = M @ x
        P = M @ P
table("paths", T)
table(
    "robustness",
    [
        dict(
            h=h,
            constant=rate("0", M),
            alt=rate("01", M),
            U=rate(u, M),
            V=rate(v, M),
            quad=max(
                la.eigvalsh(X.T @ cfg["quadratic"] @ X, cfg["quadratic"])[-1] ** 0.5
                for X in M
            ),
        )
        for h in np.linspace(0.1, 0.4, 301)
        for M in [family(h, b)]
    ],
)
ph = cfg["phase"]
hs = np.linspace(*ph["step"])
bs = np.linspace(*ph["weight"])
R = np.empty((len(bs), len(hs), 4))
for i, B in enumerate(bs):
    for j, h in enumerate(hs):
        M = family(h, B)
        R[i, j] = [rate(w, M) for w in ["0", "01", u, v]]
np.savez_compressed(raw / "phase.npz", h=hs, b=bs, rates=R)


# Full dense lift, independently constructed with block arrays.
def dense(A, d, h):
    m, n = A.shape
    r = m + n
    M = np.eye(3 * r, k=-r)
    M[:r, :r] = np.eye(r)
    for lag, coef in [(0, 3), (1, -2)]:
        j = (d + lag) * r + m
        k = (1 - d + lag) * r
        M[:m, j : j + n] -= h * coef * A
        M[m:r, k : k + m] += h * coef * A.T
    return M


DENSE = []
matrices = {}
for dim in [2, 4, 8, 16]:
    for cond in [1, 2, 10, 100]:
        for trial in range(3):
            L, F = [la.qr(rng.normal(size=(dim, dim)))[0] for _ in range(2)]
            sig = np.geomspace(1, 1 / cond, dim)
            A = (L * sig) @ F.T
            key = f"d{dim}_c{cond}_r{trial}"
            matrices[key] = A
            for w in ["0", u, v]:
                g = rate(w, [dense(A, i, H) for i in range(2)])
                pred = max(rate(w, family(H * s, b)) for s in sig)
                DENSE.append(
                    dict(
                        key=key,
                        dim=dim,
                        cond=cond,
                        trial=trial,
                        word=w,
                        full=g,
                        pred=pred,
                        error=abs(g - pred),
                    )
                )
                assert abs(g - pred) < 1e-8
A = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
for w in [u, v]:
    x = np.arange(1.0, 16.0)
    y = prod(w, [dense(A, i, H) for i in range(2)]) @ x
    assert np.array_equal(x[[1, 3, 4]], y[[1, 3, 4]])
    matrices["null_" + w] = np.array([x, y])
np.savez_compressed(raw / "dense.npz", **matrices)
table("dense", DENSE)
# Symmetric Markov chains. Reuse each sequence and history across all h.
N = cfg["random_steps"]
K = cfg["random_trials"]
data = []
rand = []
seq = {}
for j, p in enumerate(cfg["stay"]):
    streams = [
        np.random.default_rng(np.random.SeedSequence([cfg["seed"], j, k]))
        for k in range(K)
    ]
    init = np.stack([r.normal(size=6) for r in streams])
    flips = np.stack([r.uniform(size=N) for r in streams], axis=1) >= p
    flips[0] = [r.integers(0, 2) for r in streams]
    bits = np.cumsum(flips, axis=0).astype(np.uint8) % 2
    seq[f"b{j}"] = np.packbits(bits, axis=0)
    seq[f"x{j}"] = init
    for h in cfg["random_h"]:
        mats = np.stack(family(h, b))
        x = init / la.norm(init, axis=1)[:, None]
        s = np.zeros(K)
        for d in bits:
            x = (mats[d] @ x[:, :, None])[:, :, 0]
            length = np.sqrt((x * x).sum(1))
            s += np.log(length)
            x /= length[:, None]
        g = s / N
        for k in range(K):
            data.append(
                dict(
                    h=h,
                    stay=p,
                    trial=k,
                    ones=int(sum(bits[:, k].astype(int))),
                    log_rate=g[k],
                )
            )
        rand.append(
            dict(
                h=h,
                stay=p,
                mean=g.mean(),
                sd=g.std(ddof=1),
                se=g.std(ddof=1) / np.sqrt(K),
                positive=sum(g > 0),
                lo=np.quantile(g, 0.05),
                hi=np.quantile(g, 0.95),
            )
        )
table("markov", data)
table("markov", rand, proc)
np.savez_compressed(raw / "markov.npz", **seq)
# Critical-phase construction. Evaluate powers by recurrence near the boundary.
theta = np.arccos(0.75)
phi = np.arctan2(-9 / (4 * np.sqrt(7)), 5 / 4)
tt = []
for n in range(5, 501):
    for h in [1 / np.sqrt(8), 1 / np.sqrt(8) - 1e-5]:
        A, B = family(h, 2)

        def rr(j):
            return rho(
                B
                @ np.linalg.matrix_power(A, n + j)
                @ B
                @ np.linalg.matrix_power(A, n - j)
            )

        tt.append(dict(n=n, h=h, phase=np.cos(n * theta - phi), near=rr(1), far=rr(2)))
table("long_words", tt)
info = dict(
    seconds=time.perf_counter() - start,
    system=platform.system(),
    release=platform.release(),
    machine=platform.machine(),
    python=platform.python_version(),
    numpy=np.__version__,
    scipy=scipy.__version__,
    sympy=sympy.__version__,
    matplotlib=matplotlib.__version__,
    constant_error=max(r["error"] for r in rows),
    dense_error=max(r["error"] for r in DENSE),
    wogda_error=max(r["error"] for r in W),
    phase_mixed=int(
        (
            (R[:, :, 2] < 1 - 1e-9) & (R[:, :, 3] > 1 + 1e-9) & (R[:, :, 0] < 1 - 1e-9)
        ).sum()
    ),
)
json.dump(info, open(proc / "run.json", "w"), indent=2)
print(info)
