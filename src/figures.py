"""Plots and numeric LaTeX fragments. No experiments are rerun here."""

import json

import matplotlib as mpl
import numpy as np
import pandas as pd

mpl.use("Agg")
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch, PathPatch, Rectangle
from matplotlib.path import Path as VectorPath

mpl.rcParams.update(
    {
        "font.size": 8.6,
        "font.family": "DejaVu Sans",
        "axes.labelsize": 9,
        "axes.titlesize": 9,
        "legend.fontsize": 7.5,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "pdf.fonttype": 42,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.linewidth": 0.65,
        "grid.linewidth": 0.5,
        "grid.alpha": 0.26,
        "legend.frameon": False,
        "lines.linewidth": 1.45,
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.edgecolor": "#566578",
        "text.color": "#172d3c",
        "axes.labelcolor": "#172d3c",
    }
)
blue, red, green, gray, purp = "#0072B2", "#C74808", "#00856C", "#536478", "#80529d"
colors = [blue, red, green, gray, purp]
cfg = json.loads(Path("config.json").read_text())
u, v = cfg["stable"], cfg["unstable"]


def frame(name, d="raw"):
    return pd.read_csv(f"results/{d}/{name}.csv", dtype={"word": str})


def fig(w=3.28, h=2.18):
    return plt.subplots(figsize=(w, h), layout="constrained")


def save(name):
    plt.savefig(
        "paper/figures/" + name + ".pdf",
        metadata={"CreationDate": None, "ModDate": None},
    )
    plt.close()


def one(ax):
    ax.axhline(1, color="#172d3c", lw=0.85, ls=":")


def label(ax, x, y):
    ax.set(xlabel=x, ylabel=y)


def schedule_strip():
    """Compare the two records, including the numerical factor of each full period."""
    data = frame("necklaces").set_index("word")
    f = plt.figure(figsize=(3.28, 1.04))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set(xlim=(-1.15, 15.75), ylim=(-0.15, 3.05))
    ax.set_axis_off()
    ax.text(-1.02, 2.63, "Step", fontsize=7, va="center", color=gray)
    ax.text(13.92, 2.63, "Per period", fontsize=7, va="center", ha="center", color=gray)
    for i in range(12):
        ax.text(
            i + 0.5, 2.63, str(i + 1), color=gray, fontsize=7, va="center", ha="center"
        )
    for seq, name, y, color in ((u, "U", 1.72, blue), (v, "V", 0.63, red)):
        assert data.loc[seq, "p"] == 12
        ax.text(
            -0.55,
            y,
            name,
            ha="center",
            va="center",
            weight="bold",
            color=color,
            fontsize=9,
        )
        for i, bit in enumerate(seq):
            fill, ink = ("#245269", "white") if bit == "1" else ("#e2edf2", "#16374b")
            ax.add_patch(
                Rectangle(
                    (i + 0.035, y - 0.45), 0.93, 0.90, facecolor=fill, edgecolor="none"
                )
            )
            ax.text(i + 0.5, y, bit, color=ink, va="center", ha="center", fontsize=8.7)
        multiple = data.loc[seq, "rate"] ** len(seq)
        ax.text(
            13.92,
            y,
            f"{multiple:.3f}×",
            color=color,
            fontsize=8.6,
            weight="bold",
            ha="center",
            va="center",
        )
    save("schedules")


schedule_strip()
a = frame("baseline")
f, ax = fig()
for i, (g, l) in enumerate([("GDA", "GDA"), ("OGDA", "OGDA"), ("EG", "EG")]):
    ax.plot(a.h, a[g], ["--", "-", "-."][i], color=[red, blue, green][i], label=l)
one(ax)
ax.set(xlim=(0, 0.8), ylim=(0.66, 1.61))
ax.legend(loc="upper left", ncol=3, columnspacing=0.9)
label(ax, "Effective step $h$", "Growth per step")
save("baseline")
f, ax = fig()
for i, (d, a) in enumerate(frame("overlap").groupby("a")):
    ax.plot(
        a.h,
        a.rate,
        color=colors[i],
        marker="os^Dx"[i],
        mfc="white",
        ms=4,
        markevery=(4 * i, 20),
        label=f"{d},{4 - d}",
        lw=1,
        ls=["-", "--", ":", "-.", "-"][i],
    )
one(ax)
ax.set(xlim=(0, 0.32), ylim=(0.83, 1.29))
ax.legend(ncol=2, loc="upper left", columnspacing=1)
label(ax, "Effective step $h$", "Growth per step")
save("overlap")
f, ax = fig(h=2.35)
a = frame("paths")
for i, (w, n) in enumerate([(u, "U"), (v, "V"), ("0", "Fixed"), ("01", "Alternating")]):
    z = a[a.word == w]
    ax.semilogy(
        z.t, z.norm, ls=["-", "-", "--", ":"][i], color=colors[i], label=n, lw=1.15,
        marker=["o", "^", None, None][i], markevery=(12, 36), ms=3,
    )
ax.legend(ncol=2, loc="lower left", columnspacing=1)
label(ax, "Iteration", "Distance to equilibrium")
ax.set(xlim=(0, 240), ylim=(1e-19, 1e7))
save("paths")
f, ax = fig(h=2.38)
a = frame("robustness")
ax.axvspan(0.32, 0.35, color="#f5e5d5")
central = frame("witness", "processed").set_index("word")
for i, (key, n) in enumerate(
    [("U", "U"), ("V", "V"), ("constant", "Fixed"), ("alt", "Alternating")]
):
    ax.plot(a.h, a[key], ls=["-", "-", "--", ":"][i], label=n, color=colors[i])
    if i < 2:
        ax.scatter(
            1 / 3, central.loc[[u, v][i], "rate"], marker=["o", "^"][i],
            s=23, color=colors[i], edgecolor="white", linewidth=0.5, zorder=5,
        )
one(ax)
ax.set(xlim=(0.23, 0.38), ylim=(0.78, 1.23), xticks=[0.24,0.27,0.30,0.33,0.36])
ax.legend(loc="upper left", ncol=2, columnspacing=0.9)
label(ax, "Effective step $h$", "Growth per step")
save("robust")
f, ax = fig()
a = frame("necklaces")
b = a.groupby("p").rate.agg(["min", "max"])
ax.fill_between(b.index, b["min"], b["max"], color="#dfedf4")
for k, col, m in [("min", blue, "o"), ("max", red, "^")]:
    ax.plot(b.index, b[k], m + "-", label=k.title(), color=col, ms=3)
one(ax)
ax.legend(ncol=2, loc="lower left")
ax.set(xticks=[1, 2, 4, 6, 8, 10, 12], ylim=(0.69, 1.21))
label(ax, "Fundamental period", "Growth per step")
save("range")
a = np.load("results/raw/phase.npz")
R = a["rates"]
x = a["h"]
y = a["b"]
f, axes = plt.subplots(1, 2, figsize=(6.75, 2.72), sharey=True)
f.subplots_adjust(left=0.101, right=0.975, bottom=0.367, top=0.89, wspace=0.15)
code = np.where(R.max(axis=-1) < 1 - 1e-9, 0, np.where(R.min(axis=-1) > 1 + 1e-9, 2, 1))
code2 = (R[:, :, 2] > 1).astype(int) + 2 * (R[:, :, 3] > 1)
for ax, z, C, L, name in zip(
    axes,
    [code, code2],
    [[blue, "#dfb453", red], [blue, purp, "#e3a532", red]],
    [
        ["All stable", "Mixed / boundary", "All grow"],
        ["Both stable", "Only U grows", "Only V grows", "Both grow"],
    ],
    ["(a) Fixed, alternating, U and V", "(b) The matched pair"],
):
    ax.grid(False)
    # Combine each class into one vector path to avoid hairlines between adjacent cells.
    xe = np.r_[x[0], (x[1:] + x[:-1]) / 2, x[-1]]
    ye = np.r_[y[0], (y[1:] + y[:-1]) / 2, y[-1]]
    for idx, color in enumerate(C):
        rect = []
        for j, row in enumerate(z):
            cut = np.flatnonzero(np.diff(np.r_[False, row == idx, False].astype(int)))
            for l, r in cut.reshape(-1, 2):
                rect.append(
                    [
                        (xe[l], ye[j]),
                        (xe[r], ye[j]),
                        (xe[r], ye[j + 1]),
                        (xe[l], ye[j + 1]),
                    ]
                )
        if rect:
            ax.add_patch(
                PathPatch(
                    VectorPath.make_compound_path_from_polys(np.array(rect)),
                    facecolor=color,
                    edgecolor="none",
                )
            )
    ax.contour(
        x,
        y,
        R[:, :, 0],
        levels=[1],
        colors="black",
        linewidths=0.85,
        linestyles="dashed",
    )
    ax.plot(1 / 3, 2, "*", color="white", ms=9, mec="#172d3c", mew=0.65)
    ax.set(title=name, xlabel="Effective step $h$", xlim=(0.1, 0.45), ylim=(0.5, 4))
    ax.legend(
        handles=[Patch(facecolor=c, label=l) for c, l in zip(C, L)],
        loc="upper center",
        bbox_to_anchor=(0.5, -0.38),
        ncol=2 if len(C) == 4 else 3,
        handlelength=1,
        handletextpad=0.4,
        columnspacing=0.75,
        borderaxespad=0,
    )
axes[0].set_ylabel(r"Fixed optimism $\beta$")
save("phase")
f, ax = fig()
a = frame("ablation")
for i, (n, k, l) in enumerate(
    [
        (1, "fixed", r"$\beta=1$"),
        (2, "fixed", r"$\beta=2$"),
        (1, "local", "$n=1$ local"),
        (2, "local", "$n=2$ local"),
    ]
):
    d = a[(a.rule == k) & (a.n == n)]
    ax.plot(d.h, d.V, label=l, color=colors[i], ls=["--", "-", ":", "-."][i])
    mark = d[np.isclose(d.h, 0.32)]
    ax.scatter(mark.h, mark.V, s=19, color=colors[i], edgecolor="white",
               linewidth=0.5, zorder=5)
one(ax)
ax.set(xlim=(0.12, 0.37), ylim=(0.8, 1.37))
ax.legend(ncol=2, loc="upper left", columnspacing=0.75)
label(ax, "Effective step $h$", "Growth per step for V")
save("ablation")
f, ax = fig()
a = frame("markov", "processed")
for i, (h, z) in enumerate(a.groupby("h")):
    ax.plot(
        z.stay,
        z["mean"],
        label=["0.25", "0.32", "1/3", "0.35"][i],
        ls=["--", ":", "-", "-."][i],
        color=colors[i],
        marker="o",
        ms=2.5,
    )
    ax.fill_between(z.stay, z.lo, z.hi, color=colors[i], alpha=0.18)
ax.axhline(0, color="k", ls=":", lw=0.8)
ax.legend(loc="upper left", ncol=2, columnspacing=0.8)
label(ax, "Probability of keeping the delay pair", "Log growth per step")
ax.set(xlim=(0, 1), ylim=(-0.185, 0.008))
save("markov")
f, ax = fig()
a = frame("matrix")
a = a[a.key.str.startswith("controlled_50_") & (a.word == u)]
for key, label_, col, ls, m in [
    ("pred", "Modal", blue, "-", "o"),
    ("full", "Full lift", red, "None", "x"),
    ("empirical", "Trajectory", green, "--", "^"),
]:
    ax.loglog(
        a.condition,
        1 - a[key],
        label=label_,
        color=col,
        ls=ls,
        marker=m,
        ms=5,
        mfc="white",
    )
ax.legend(loc="lower left")
label(ax, "Condition number", "One minus growth factor")
save("modes")
f, ax = fig()
a = frame("long_words")
a = a[(a.h < 0.35355) & (a.n >= 365) & (a.n <= 381)]
ax.axvspan(372.5, 373.5, color="#f5e5d5", zorder=0)
ax.vlines(a.n, a.near, a.far, lw=0.9, color="#acbac6", zorder=1)
ax.scatter(a.n, a.near, s=17, marker="o", color=red, label="$j=1$", zorder=3)
ax.scatter(a.n, a.far, s=20, marker="x", color=blue, label="$j=2$", lw=1.2, zorder=3)
one(ax)
ax.set(ylim=(-0.12, 2.75), xticks=[365, 369, 373, 377, 381])
ax.legend(ncol=2, loc="upper center", columnspacing=1)
label(ax, "Mean zero-run length $n$", "Growth per period")
save("phase_runs")
f, ax = fig()
a = frame("robustness")
ax.plot(a.h, a.quad, color=blue, label="Induced norm")
ax.plot(a.h, a.constant, color=green, ls="--", label="Fixed radius")
ax.axvspan(0.245, 0.25, color="#f3cb8e")
one(ax)
ax.legend(loc="upper center", ncol=2, columnspacing=0.7)
ax.set(xlim=(0.19, 0.29), ylim=(0.81, 1.21))
label(ax, "Effective step $h$", "One-step factor")
save("lyapunov")
f, ax = fig()
a = frame("pennies")
for j, (n, z) in enumerate(a.groupby("n")):
    z = z[z.spectral < 1]
    ax.plot(z.eta, 1 - z.spectral, color=colors[j], label=f"$n={n}$", ls=["-", "--"][j])
    s = z.loc[z.spectral.idxmin()]
    ax.scatter(s.eta, 1 - s.spectral, color=colors[j], s=15)
ax.set(yscale="log", ylim=(1e-7, 0.05), xlim=(0.0003, 0.026))
ax.legend(loc="lower right", bbox_to_anchor=(0.96,0.03))
label(ax, r"Step $\eta$", "Spectral margin")
save("pennies")


def tex(name, lines):
    Path("paper/tables/" + name + ".tex").write_text(
        "".join(s + r" \\" + "\n" for s in lines)
    )


tex(
    "witness",
    [
        f"{name} & {r.period} & {r.rho:.6f} & {r.rate:.6f} & {r.margin:+.6f}"
        for name, r in zip(
            ["0", "1", "01", "$U$", "$V$"], frame("witness", "processed").itertuples()
        )
    ],
)
a = frame("groups", "processed")
tex(
    "groups",
    [
        f"{p} & {g.words.iloc[0]} & {g.unstable.iloc[0]} & "
        + " & ".join(str(x) for x in g.split)
        for p, g in a[a.period >= 5].groupby("period")
    ],
)
a = frame("wogda")
tex(
    "wogda",
    [
        f"{r.m} & {r.n:g} & {r.critical:.6f} & {r.rate:.7f} & {r.relative_norm:.5f}"
        for r in a[a.rule == "shared"].itertuples()
    ],
)
a = frame("ablation")
tex(
    "ablation",
    [
        f"{r.rule.title()} & {r.n} & {r.constant:.5f} & {r.U:.5f} & {r.V:.5f}"
        for r in a[np.isclose(a.h, 0.32)].itertuples()
    ],
)
a = frame("markov", "processed")
tex(
    "random",
    [
        f"{r.stay:.2f} & {r.mean:.6f} & {r.sd:.6f} & {r.positive}"
        for r in a[np.isclose(a.h, 1 / 3)].itertuples()
    ],
)
import sympy as s

cert = json.loads(Path("results/certificates/exact.json").read_text())
for word, name in [(u, "U"), (v, "V")]:
    P = s.Matrix(cert[word]["matrix"])
    d = s.ilcm(*[s.denom(x) for x in P])
    fragment = (
        r"\frac{1}{"
        + str(d)
        + r"}\begin{pmatrix}"
        + (r" \\ ").join(" & ".join(map(str, row)) for row in (P * d).tolist())
        + r"\end{pmatrix}"
    )
    Path("paper/tables/product" + name + ".tex").write_text(fragment + "\n")
