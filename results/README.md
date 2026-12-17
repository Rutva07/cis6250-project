# Experimental data dictionary

All records are generated locally. CSV word fields are strings. Preserve leading zeroes with `dtype={"word":str}` when using pandas. The central unit is the normalized per-step spectral radius. A positive margin means 1 minus that factor is positive. For stochastic output, negative natural log gain means decay of one sampled augmented state over the finite horizon.

| Study | Files relative to results | Interpretation |
|---|---|---|
| E0 | raw/baseline.csv, raw/long_paths.csv | Scalar controls, current log error every twelve steps, normalized where needed |
| Shared delay | raw/wogda.csv, raw/wogda.npz, raw/pennies.csv, raw/pennies.npz | Difference vs auxiliary runs, critical steps, 251 steps for each Matching Pennies prediction and the two reported-settings paths |
| E1 | raw/constant.csv, raw/overlap.csv | Direct lift vs polynomial radius and all fixed D=4 allocations. Ratio is the square root of the rate ratio |
| E2 | raw/grid.csv, raw/robustness.csv, raw/paths.csv | Broad parameter screen, detailed witness sweeps, current-state norms and prefix operator norms |
| E3–E4 | raw/necklaces.csv, processed/groups.csv, processed/witness.csv | Primitive representatives, numbers of nonsingleton and mixed groups by block length, witness margins |
| E5 | raw/phase.npz, raw/grid.csv | Axes b and h with rates indexed by weight, step and pattern. Pattern order is constant, alternating, U, V. In the broad grid low/high below or above one classify the finite panel |
| E6 | raw/adaptive.csv, raw/ablation.csv | Locally weighted constant splits and fixed versus delay-dependent schedules |
| E7 | raw/dense.csv, raw/dense.npz, raw/matrix.csv, raw/matrix.npz, raw/matrix_traces.csv | Replicated dense comparison, null-coordinate test, additional matrix families, saved matrices, initial histories, log distances and stationarity residuals |
| E8 | raw/markov.csv, raw/markov.npz, processed/markov.csv | Per-trial records, packed realized bits and starting histories, means, sample SDs, standard errors, empirical 5th and 95th percentiles |
| E9 | certificates/exact.json, certificates/sdp.json | Two common forms with positive principal minors. The former also stores the critical projection and exact parameter-interval polynomial bounds |
| Long runs | raw/long_words.csv | Spectral radii of complete periods at offsets one and two. The phase column is the cosine of the phase displacement |
| Further exact checks | certificates/necklaces.json, certificates/roadmap.json | Coefficients in descending order, integer Schur pairs and classifications. The latter includes full matrices |
| Execution | processed/run.json, processed/execution.json, processed/review.json, processed/build_audit.json | Platform and error maxima, measured stage wall times, independent review challenges and final PDF metadata |

The code uses Python's tuple order for lexicographic rotation minima. No reversal or player-complement quotient is taken. The count of mixed classes is not the count of distinct word pairs. In a Markov array, `np.unpackbits(records["b4"], axis=0)` gives time by trial at persistence 0.5. The corresponding histories are in `records["x4"]`. The same trial is reused across step sizes.
