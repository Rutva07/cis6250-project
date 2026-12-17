# Beyond Total Delay: Why Feedback Order Matters in Two-Player Zero-Sum Games

## About the project

Two players are learning to play a game against each other. In each round, one player sees the opponent's current move, while the other sees a move from one round ago. If both players receive delayed feedback equally often, can the order of those delays determine whether they reach equilibrium?

This project studies that question in two-player zero-sum bilinear games using a weighted version of optimistic gradient descent-ascent (OGDA). Each player uses two consecutive stored gradients to predict the next gradient. We study **last-iterate convergence**, which asks whether the players' current strategies approach equilibrium. Averaging past moves can hide persistent oscillations.

With fixed prediction weights and constant delays, we prove that stability depends on the sum of the two delays. When the delays change from round to round, their order matters.

In the simplest game, the first player tries to minimize $xy$ and the second tries to maximize it. The table shows what happens with a prediction weight of 2 and a step size of 1/3. A `0` means the first player sees current feedback and the second sees feedback from one round ago. A `1` reverses their roles.

| Schedule | Repeating sequence | Outcome |
|---|---|---|
| U | `000100110111` | Converges to equilibrium |
| V | `000110111001` | Can diverge |

Both schedules give each player delayed feedback six times and switch roles six times per cycle. Every pattern of up to four rounds appears equally often in both schedules, including patterns that cross the cycle boundary. Yet the same learning rule and step size produce opposite outcomes.

## Experiments

| Experiment | What it tests |
|---|---|
| E0–E1 | How learning behaves without delays and under different fixed allocations of the same total delay |
| E2–E4 | Whether switching between stable allocations can cause divergence, even when short pattern counts match |
| E5–E6 | How step size and prediction weight affect stability |
| E7 | Whether predictions from scalar games hold in higher-dimensional matrix games |
| E8 | How random delays compare with deliberately constructed schedules |
| E9 | Whether a common mathematical bound guarantees convergence under every allowed schedule |

## Running the experiments

The experiments use Python 3.12 and run on a CPU with synthetic data. From the repository root on macOS or Linux, create a virtual environment and install the dependencies.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Run all ten experiments, generate the figures and tables, verify the mathematical certificates, and run the automated tests.

```bash
.venv/bin/python src/rebuild.py
```

Run the independent checks on the generated results.

```bash
.venv/bin/python src/review_checks.py
```

`config.json` contains the random seed, delay schedules, step sizes, and trial settings. The scripts save raw data, summaries, and certificates in `results/`. Generated figures and tables appear in `paper/figures/` and `paper/tables/`.
