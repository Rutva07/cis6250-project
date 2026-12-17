"""Matching Pennies reconstruction of Fujimoto et al. (2026), Sec. 6, Fig. 1."""

import time

import numpy as np
import pandas as pd

from model import rate, step

start = time.perf_counter()
rows = []
paths = {}
# X=<x,c>, Y=<y,c>. c^T c=2. Zero prehistory, X_0=1, Y_0=0.
for n in (1, 6):
    a = np.arange(100, 351)
    eta = 10.0 ** (-a / 100)
    h = 2 * eta
    Z = np.zeros((10013, len(h)), complex)
    Z[11] = 1
    stop = np.full(len(h), 10000)
    live = np.ones(len(h), bool)
    for t in range(10000):
        Z[12 + t] = Z[11 + t] + 1j * h * ((11 + n) * Z[t + 1] - (10 + n) * Z[t])
        norm = abs(Z[12 + t])
        hit = live & ((norm < 1e-9) | (norm > 1e9))
        stop[hit] = t + 1
        live[hit] = False
        if hit.any():
            h[hit] = 0
    for j, e in enumerate(eta):
        T = stop[j]
        tail = np.log(abs(Z[11 + T - 99 : 12 + T, j]))
        fit = np.polyfit(np.arange(100), tail, 1)[0]
        rows.append(
            dict(
                n=n,
                eta=e,
                power=a[j] / 100,
                T=T,
                rate=np.exp(fit),
                spectral=rate([10], [step(i, 20, 2 * e, 10 + n) for i in range(11)]),
                last=abs(Z[11 + T, j]),
            )
        )
        if a[j] == (195 if n == 1 else 166):
            paths[str(n)] = Z[11 : 12 + T, j]
d = pd.DataFrame(rows)
d.to_csv("results/raw/pennies.csv", index=False)
np.savez_compressed("results/raw/pennies.npz", **paths)
print(d.loc[d.groupby("n").rate.idxmin()])
print(d.loc[d.groupby("n").spectral.idxmin()])
print("seconds", time.perf_counter() - start)
