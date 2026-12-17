# Literature and novelty comparison

The [citation audit](citation_audit.md) links each bibliography key to the inspected passage. The full historical discussion and comparison of related guarantees appear in [Appendix C](../paper/appendix/related_context.tex). [Section 2](../paper/sections/related_work.tex) gives the main comparisons. See the [novelty assessment](novelty_audit.md) and [search log](novelty_search_log.md) for the extended review. Searches used titles, authors and combinations of “delayed feedback”, “WOGDA”, “asymmetric”, “bilinear”, “periodic”, “exact stability”, “switched systems” and “joint spectral radius”. The audit reflects material available and checked on 15 December 2026. It does not establish absence of related results.

## Which results are comparable?

| Setting | Guarantee or technique | Limitation of the comparison |
|---|---|---|
| von Neumann, Nash, Robinson | Minimax, equilibrium existence, fictitious-play value convergence | Finite mixed actions and empirical frequencies do not settle the last iterate here |
| Korpelevich, Rakhlin and Sridharan, Daskalakis and collaborators | Extra evaluation, predictable gradient information, optimistic last-iterate dynamics | Different geometries, projections and information assumptions |
| de Montbrun and Renault | Sharp asymptotic OGDA behavior in unconstrained zero-sum bilinear games | Calibration for the no-delay specialization |
| Ao, Cen and Chi | Regularized optimistic multiplicative weights, statistical and permuted feedback, last or average guarantees by setting | Entropy-regularized target. Positive-time observations in the permutation setting have a usage restriction absent here |
| Fujimoto, Abe and Ariu, 2025 | Weighted optimistic algorithms, delayed failure example, social regret and convergence statements | The final proceedings abstract and preprint use different convergence language. Use the published abstract for the last-iterate statement |
| Fujimoto, Abe and Ariu, 2026 | Difference-form WOGDA with shared known delay m, predictive coefficient m+n, sufficient linear rates | Discussion of robustness to delay uncertainty is tentative. Varying the timestamp in the cumulative representation changes the difference identity |
| Joulani and colleagues, Zhuang and colleagues, Esposito and colleagues | Delayed online learning and regret, including unknown delays for the last paper | Regret and outstanding-gradient statistics do not classify a given matrix product |
| Feng and colleagues, Anagnostides and colleagues | Periodic-payoff products and variation-sensitive guarantees | The game varies. Here the operators differ through which past state enters a fixed game |
| Rota and Strang, Bittanti and Colaneri, Philippe and colleagues, Parrilo and Jadbabaie | Joint radius, monodromy, constraints on words and common norms | General tools, not evidence of a priority claim for a particular witness |

## Closest algorithmic source

In the 2026 preprint, Assumption 2.1 requires a square regular game for the main linear-rate guarantees. Section 3.1 gives the auxiliary recurrence and Eq. (8). In this report the sign of the signed gradient field is changed to make x the minimizer. With a constant shared delay, the difference of successive auxiliary states is exactly one gradient. Theorems 4.1 and 4.2 concern next-step and extra prediction. The scalar experiments include the step in Theorem 4.1 when the active singular value and condition number are one. The larger extrapolation comparison uses the paper's n=m/2+1, a fixed shared step and an independently computed stability boundary. It does not claim reproduction of every theorem or all source experiments. The rank-one Matching Pennies experiment uses the active projections in Section 6.

The strongest comparison with Feng et al. is methodological. Their periodic game is analyzed by observing an iterate once per period. Our period matrix acts on a history and its individual factors can be singular. The cut identity in Section 6 avoids any assumption of invertibility.

## What remains unknown

No reviewed passage was used to claim that this precise fixed-weight stale-sample construction is unprecedented. Analogues may exist in other literatures. The comparison table lists the results that were checked for each cited setting. The accessible PMLR abstract of Zhuang et al. supports the regret and independent-copy statements. No unsupported conclusion is drawn from inaccessible full-text links.
