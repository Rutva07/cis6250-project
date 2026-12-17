# Beyond Total Delay | Verification of the supplied paper

17 December 2026 · [Rebuilt PDF](pdf/paper_final-rebuilt.pdf) · 19 pages

The supplied `main.tex` produces an eight-page main text, references on pages 8–9 and Appendices A–G on pages 10–19. The folder’s existing `main.pdf` is a different, 27-page edition dated 16 December. Its 249 internal links also resolve, but its page numbers and text differ. All page numbers below refer to the fresh build.

**Result.** All 164 internal link areas resolve to valid destinations. All 18 links from the body into the appendix point to the promised material. All 23 bibliography entries are cited and have working citation links. The only external placeholder is `GITHUB_LINK` in Appendix F.

## Before submission

- **Appendix F, p. 19.** Insert the complete repository URL including `https://` and rebuild. The placeholder currently behaves as a local file link. I could not verify repository availability or contents.
- **Appendix G, p. 19.** The disclosure describes research, mathematical analysis and presentation. It omits drafting and revising manuscript prose and writing and running code, which are described in the supplied but unused `sections/ai_disclosure.tex`. Check that the submitted disclosure reflects the actual work and course guidance.
- **Section 5.2, p. 4.** The phrase “the following section” directs the reader to §6 for the step of 1/3. The next use is in §7.1. “Section 7.1” would be more precise. This is a prose reference, independent of the PDF links.

## All 18 links from the body into the appendix

| From | Linked text | Where to find the material |
|---|---|---|
| §2, p. 2 | C | C.1–C.4, p. 16. Table 2 compares the models. The last paragraph limits the priority claim. |
| §4, p. 3 | C | C.3, p. 16. Fixed delay gives the difference form. Changing read times can repeat or skip samples. |
| §5.1, p. 3 | A | A.2, p. 10. The determinant accounts for zero eigenvalues and the extra zeros for vanishing weights. |
| §5.2, p. 3 | (11), (12), A | A.3, pp. 10–12. The two equations on p. 10 define phase and gain. Page 11 explains how they give the endpoint. |
| §6.1, p. 4 | A | A.4, p. 12. Periodic stability and cyclic shifts, including singular matrices. |
| §7.1, p. 5 | B | B.1, p. 14. Exact products, cubic factors at 1/3 and bounds on the entire interval [0.32, 0.35]. |
| §7.2, p. 5 | Figure 12 | E, p. 18, lower right. The caption gives 1.258809 and 0.034867 for the 748-round example. |
| §7.2, p. 5 | B | B.2, p. 15. Pattern matching, critical projection, rank-one reduction and the choice of a common step. |
| §7.3, p. 6 | B | B.3, p. 15. Equation (22) supplies both quadratic matrices and the paragraph below explains the endpoint tests. |
| §7.3, p. 6 | A | A.6, pp. 12–13. The finite-memory estimate and the error bound prove the small-step guarantee. |
| §7.4, p. 6 | A | A.7, p. 13. The change of coordinates separates singular modes and accounts for null directions. |
| §8, p. 6 | D, E | Pages 17–18. Tables 3–6, Figures 7–12, search and classification, baselines, matrix games and replication. |
| §9.2, p. 7 | Table 6 | E, p. 18, upper right. The six rows support the fixed and local weight comparisons. |
| §9.4, p. 8 | Figure 11 | E, p. 18, lower left. The spectral predictions overlap and the finite trajectory deviates for high condition numbers. |
| §11, p. 8 | (23) | C.3, p. 16 defines the local rule. E, p. 18 gives the two rates at 7/25 for the example. |

Section links open the start of the named appendix. Figures 11 and 12 share a link destination at the top of their row. The “Appendix” bookmark opens A, with individual bookmarks for B–E. F and G are both on p. 19 without separate bookmarks.

## Citation check

The 23 keys cited in the compiled document match the 23 bibliography records and 23 PDF reference destinations. The 92 clickable citation areas include separate author and year links. Seventeen works appear in the main text. Six are cited only in A or C. I compared the uses below with publications, author versions, reprints or proceedings records. I found no material misattribution. This check cannot establish research priority.

| Source | Pages cited in this paper | What the cited work supports |
|---|---|---|
| [von Neumann (1928)](https://link.springer.com/article/10.1007/BF01448847) | 16 | Minimax in finite zero-sum games. See also the [English translation](https://cs.uwaterloo.ca/~y328yu/classics/vonNeumann.pdf). |
| [Nash (1950)](https://pubmed.ncbi.nlm.nih.gov/16588946/) | 16 | Existence of equilibrium in finite games. The [reprinted article](https://api.pageplace.de/preview/DT0400.9781400829156_A40464778/preview-9781400829156_A40464778.pdf#page=21) gives the fixed-point argument. |
| [Robinson (1951)](https://ranger.uta.edu/~weems/NOTES6319/PAPERSONE/robinson.pdf) | 16 | Fictitious play and limiting empirical payoff bounds, pp. 296–301. |
| [Korpelevich (1976)](https://cs.uwaterloo.ca/~y328yu/classics/extragrad.pdf) | 2 | Extragradient evaluates the gradient at a trial point. The translation identifies the original journal and pages. |
| [Rakhlin & Sridharan (2013)](https://proceedings.neurips.cc/paper_files/paper/2013/hash/f0dd4a99fba6075a9494772b58f95280-Abstract.html) | 2 | Predictable sequences and optimistic mirror descent. |
| [Daskalakis et al. (2018)](https://arxiv.org/abs/1711.00141) | 2, 8 | Optimism in adversarial learning and bilinear games. |
| [Daskalakis & Panageas (2019)](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2019.27) | 16 | Last iterates for constrained games under their stated assumptions. |
| [de Montbrun & Renault (2025)](https://www.aimsciences.org/article/doi/10.3934/jdg.2024030?viewType=HTML) | 2, 4, 12 | Sharp OGDA rates in the zero-sum case. See also [§2 of the preprint](https://arxiv.org/pdf/2208.03085). |
| [Ao et al. (2023)](https://arxiv.org/pdf/2211.08980) | 2, 16 | The extended version’s §4.2 and Theorem 6 cover permuted bounded arrivals and an averaged gap. Appendix C identifies the version. |
| [Fujimoto et al. (2025)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/020e313d40a7c060ed07a10cef287750-Abstract-Conference.html) | 2 | Failure of ordinary optimism under delay and weighted prediction. See also [Theorem 7 in the preprint](https://arxiv.org/pdf/2509.22426). |
| [Fujimoto et al. (2026)](https://arxiv.org/pdf/2602.17486) | 2, 3, 16, 18 | §3.1, Eq. (8) gives the shared-delay recurrence. Theorems 4.1–4.2 give sufficient rates. Figure 1 reports the two reference optima. |
| [Feng et al. (2023)](https://proceedings.neurips.cc/paper_files/paper/2023/file/457ab261562014550e53351422f69834-Paper-Conference.pdf) | 2, 4, 16 | Proposition 2.4 gives the periodic criterion. Section 3 concerns varying payoffs. |
| [Anagnostides et al. (2023)](https://proceedings.neurips.cc/paper_files/paper/2023/hash/34f1c2e7ab91b6fa481ad0286a08ad02-Abstract-Conference.html) | 16 | Variation-sensitive bounds in time-varying games. |
| [Rota & Strang (1960)](https://semflajolet.math.cnrs.fr/wp-content/uploads/2022/03/Dumas-slides-IHP.pdf#page=25) | 12 | Definition of joint spectral radius in the reproduced article. [Strang’s bibliography](https://klein.mit.edu/~gs/papers/papers.html) confirms the publication details. |
| [Philippe et al. (2016)](https://www.sciencedirect.com/science/article/pii/S000510981630200X) | 6, 8 | Constrained switching and quadratic norms. The common norm is the single-node case of [Theorem 3.1 in the preprint](https://arxiv.org/pdf/1503.06984). |
| [Zhuang et al. (2026)](https://proceedings.mlr.press/v300/zhuang26a.html) | 2, 16 | Fixed-delay learning with regret guarantees. |
| [Esposito et al. (2026)](https://arxiv.org/abs/2611.07773) | 2, 16 | Unknown delays and regret. [Section 8, Theorem 7](https://arxiv.org/pdf/2611.07773#page=27) explicitly covers player-dependent delays. |
| [Zhang & Yu (2020)](https://cs.uwaterloo.ca/~y328yu/publication/zhang-yu-20/zhang-yu-20.pdf) | 2, 4, 16 | Eq. (3.6) gives the no-delay product term. Theorem 3.3 states a normalized convergence test with equal current coefficients. |
| [Anagnostides & Penna (2020)](https://arxiv.org/pdf/2010.03211) | 2, 16 | Theorem 4.1 gives the historical-gradient polynomial reduction used in C.2. |
| [Lücken et al. (2015)](https://doi.org/10.1137/14097183X) | 3 | Cycle delays in coupled systems are a parallel to the discrete derivation. See the [revised manuscript](https://arxiv.org/pdf/1301.2051). |
| [Cloosterman et al. (2009)](https://vandewouw.dc.tue.nl/IEEETAC2009_Cloosterman.pdf) | 2, 16 | Figure 5 and discussion on p. 1578 give a switching-instability example in control. |
| [Karhumäki et al. (2017)](https://www.sciencedirect.com/science/article/pii/S0304397516302468) | 2, 16 | Finite-word pattern counts. The paper explicitly explains its cyclic convention. See the [definition in the preprint](https://arxiv.org/pdf/1605.03319). |
| [Morris (2017)](https://www.sciencedirect.com/science/article/pii/S0024379517301222) | 2, 5, 15, 16 | [Lemma 2.2 of the preprint](https://arxiv.org/pdf/1510.00209) and its proof supply the rank-one product identity used in B.2. |

## Checks against the mathematics and data

- Reconstructed the two 12-round products from the printed updates and verified the characteristic coefficients, the strict signs and the interval bounds. Checked the critical projection, both quadratic forms and all eight endpoint inequalities. The 748-round example agreed to the six places printed when recomputed at 80-digit precision.
- Independently enumerated primitive binary schedules up to rotation through period 12 and classified them with exact arithmetic. Of 747 schedules, 643 are stable and 104 unstable. At period 12, nine of 97 comparable groups split at window four, and zero of 40 split at window five. Table 4 begins at period five. The first four periods add eight schedules, three of which grow.
- Compared the manuscript with the existing project data. The figure and table source files match those in the project byte for byte. The data confirm 1,352 of 19,881 grid points, 2,560 negative log gains over 8,192 rounds, 54 matrix comparisons and the 1,368 constant-weight checks. The experiments reuse paths across step sizes as stated in D. This review used stored data for the simulations.
- Appendix E accurately discloses that the extra-prediction optimum differed from [Fujimoto et al., Figure 1](https://arxiv.org/pdf/2602.17486#page=6) by one grid point. The next-step optimum agrees.
- Rendered all 19 pages. I found no missing figures, clipped equations, unresolved citations or broken reference markers. The final build log contains spacing warnings only.

The review used a separate build directory. All 51 files in the supplied folder retained their original hashes, sizes and modification times. No changes were applied to the manuscript.

Rebuilt PDF SHA-256  `876a6c98379423ded985e3d2c546c2eb7ed57d4230b606a960413b14d5806df3`
