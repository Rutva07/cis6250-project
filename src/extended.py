"""Roadmap experiments beyond the local counterexample search."""

import json
import time
from pathlib import Path

import cvxpy as cp
import numpy as np
import pandas as pd
import scipy.linalg as la
import sympy as s
from joblib import Parallel, delayed

from model import rate, step

cfg = json.load(open("config.json"))
u, v = cfg["stable"], cfg["unstable"]
raw = Path("results/raw")
proc = Path("results/processed")


def save(name, l, path=raw):
    pd.DataFrame(l).to_csv(path / (name + ".csv"), index=False)


def sweep(D):
    samples = []
    for b in [0, 1, 2, 4, 8, 16]:
        for h in np.geomspace(1e-4, 1, 81):
            M = [step(i, D, h, b) for i in range(D + 1)]
            rates = [rate([i], M) for i in range(D + 1)]
            rates += [
                rate([D * int(c) for c in w], M)
                for w in ["01", "0011", "00001111", "01101001"]
            ]
            samples.append(
                dict(
                    D=D,
                    b=b,
                    h=h,
                    constant=rates[0],
                    spread=np.ptp(rates[: D + 1]),
                    alt=rates[-4],
                    block=rates[-3],
                    burst=rates[-2],
                    irregular=rates[-1],
                    low=min(rates),
                    high=max(rates),
                )
            )
    return samples


def direct(A, w, h, z, T):
    # Direct vector recurrence without assembled matrix products.
    d = len(A)
    x = z.reshape(3, 2, d).copy()
    S = 0.0
    out = []
    for i in range(T):
        k = int(w[i % len(w)])
        X = x[0, 0] - h * A @ (3 * x[k, 1] - 2 * x[k + 1, 1])
        Y = x[0, 1] + h * A.T @ (3 * x[1 - k, 0] - 2 * x[2 - k, 0])
        x[1:] = x[:2].copy()
        x[0] = X, Y
        if (i + 1) in [1, 12, 120, 1200, T]:
            out.append(
                (
                    i + 1,
                    S + np.log(np.linalg.norm(x[0])),
                    S + np.log(np.linalg.norm([A @ Y, A.T @ X])),
                )
            )
        if (i + 1) % 12 == 0:
            a = np.linalg.norm(x)
            S += np.log(a)
            x /= a
    return S / T, out


def lift(A, h, k):
    d = len(A)
    M = np.kron(np.eye(3, k=-1), np.eye(2 * d))
    M[: 2 * d, : 2 * d] = np.eye(2 * d)
    for j, a in enumerate([3, -2]):
        i = (2 * (k + j) + 1) * d
        l = 2 * (1 - k + j) * d
        M[:d, i : i + d] = -h * a * A
        M[d : d * 2, l : l + d] = h * a * A.T
    return M


def datasets():
    rng = np.random.default_rng(cfg["seed"] + 1)
    for d in (2, 5, 10):
        yield "diagonal", d, 10, np.diag(np.geomspace(1, 0.1, d))
    for d in (5, 10, 50):
        yield "gaussian", d, 0, rng.normal(size=(d, d)) / np.sqrt(d)
    for d in (10, 50):
        L, R = [la.qr(rng.normal(size=(d, d)))[0] for _ in range(2)]
        for k in (1, 2, 5, 10, 50, 100):
            yield "controlled", d, k, (L * np.geomspace(1, 1 / k, d)) @ R.T


def matrix_runs():
    R = []
    T = []
    objects = {}
    rng = np.random.default_rng(cfg["seed"] + 2)
    for name, d, k, A in datasets():
        key = f"{name}_{d}_{k}"
        objects[key] = A
        sig = la.svdvals(A)
        h = 1 / (3 * sig[0])
        vec = rng.normal(size=6 * d)
        vec /= la.norm(vec)
        objects[key + "_z"] = vec
        M = [lift(A, h, i) for i in range(2)]
        for w in ["0", u, v]:
            predicted = max(
                rate(w, [step(i, 1, h * s, 2) for i in range(2)]) for s in sig
            )
            full = rate(w, M)
            g, trace = direct(A, w, h, vec, 6000)
            R.append(
                dict(
                    key=key,
                    dim=d,
                    condition=sig[0] / sig[-1],
                    h=h,
                    word=w,
                    pred=predicted,
                    full=full,
                    error=abs(predicted - full),
                    empirical=np.exp(g),
                )
            )
            assert abs(predicted - full) < 1e-8
            for t, e, r in trace:
                T.append(dict(key=key, word=w, t=t, log_error=e, log_residual=r))
    save("matrix", R)
    save("matrix_traces", T)
    np.savez_compressed(raw / "matrix.npz", **objects)


def optimize():
    # Search for a second certificate, then clear denominators and test it exactly.
    P = cp.Variable((6, 6), symmetric=True)
    eps = cp.Variable()
    inequalities = [cp.trace(P) == 6, P >> eps * np.eye(6)]
    for h in (0.2, 0.21):
        for i in range(2):
            M = step(i, 1, h, 2)
            inequalities.append(0.99**2 * P - M.T @ P @ M >> eps * np.eye(6))
    Q = cp.Problem(cp.Maximize(eps), inequalities)
    Q.solve(solver="CLARABEL")
    record = dict(solver="CLARABEL", status=Q.status, slack=float(eps.value))
    if eps.value > 0:
        Z = s.Matrix(np.rint(10**6 * P.value).astype(int))

        def minors(X):
            l = [X[:k, :k].det() for k in range(1, 7)]
            assert min(l) > 0
            return list(map(str, l))

        record["Q"] = Z.tolist()
        record["base"] = minors(Z)
        for a in (20, 21):
            for i in range(2):
                M = s.Matrix(np.rint(100 * step(i, 1, a / 100, 2)).astype(int))
                record[f"{a}_{i}"] = minors(9801 * Z - M.T * Z * M)
    json.dump(record, open("results/certificates/sdp.json", "w"), default=int, indent=2)


def run():
    t = time.perf_counter()
    grid = Parallel(n_jobs=2, prefer="threads")(
        delayed(sweep)(D) for D in [0, 1, 2, 3, 4, 6, 8, 16]
    )
    save("grid", sum(grid, []))
    r = []
    for h in np.linspace(0.05, 0.4, 141):
        for n in (1, 2, 3):
            for mode in ["fixed", "local"]:
                M = [
                    step(i, 1, h, n, n)
                    if mode == "fixed"
                    else step(i, 1, h, n + i, n + 1 - i)
                    for i in (0, 1)
                ]
                r.append(
                    dict(
                        h=h,
                        n=n,
                        rule=mode,
                        constant=rate("0", M),
                        U=rate(u, M),
                        V=rate(v, M),
                    )
                )
    save("ablation", r)
    r = []
    for a in range(5):
        for h in np.linspace(0.01, 0.31, 151):
            r.append(
                dict(a=a, h=h, rate=rate([a], [step(i, 4, h, 4) for i in range(5)]))
            )
    save("overlap", r)
    r = []
    for w in ["0", "01", u, v]:
        for beta in [1, 2] if w == "0" else [2]:
            for D in [0, 1] if w == "0" else [1]:
                if D == 1 and beta == 1:
                    continue
                x = np.tile([1.0, -1.0], D + 2)
                x /= la.norm(x)
                logscale = 0.0
                for t0 in range(6001):
                    if t0 % 12 == 0:
                        a = la.norm(x)
                        x /= a
                        logscale += np.log(a)
                        r.append(
                            dict(
                                word=w,
                                D=D,
                                beta=beta,
                                t=t0,
                                log_error=logscale + np.log(la.norm(x[:2])),
                            )
                        )
                    x = step(int(w[t0 % len(w)]), D, 1 / 3, beta) @ x
    # GDA has a growing norm. Use robust hypot, avoiding overflow of its square.
    x = np.array([1.0, -1.0]) / 2
    for t0 in range(6001):
        if t0 % 12 == 0:
            r.append(dict(word="0", D=0, beta=0, t=t0, log_error=np.log(la.norm(x))))
        x = np.array([x[0] - x[1] / 3, x[1] + x[0] / 3])
    save("long_paths", r)
    matrix_runs()
    optimize()
    print("extension seconds", time.perf_counter() - t)


if __name__ == "__main__":
    run()
