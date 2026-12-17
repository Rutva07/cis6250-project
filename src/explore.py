from collections import defaultdict

import numpy as np

from model import necklaces, rate, step, switches

for b in [1.25, 1.5, 2, 3, 4, 5]:
    best = (0,)
    for h in np.arange(0.05, 0.501, 0.005):
        M = [step(i, 1, h, b) for i in range(2)]
        base = rate("0", M)
        if base >= 1:
            continue
        for p in range(4, 11):
            r = defaultdict(list)
            for w in necklaces(p):
                r[(w.count("1"), switches(w))].append((rate(w, M), w))
            for a in r.values():
                score = min(1 - min(a)[0], max(a)[0] - 1, 1 - base)
                if score > best[0]:
                    best = (score, b, h, base, min(a), max(a), rate("01", M))
    print(best, flush=True)
