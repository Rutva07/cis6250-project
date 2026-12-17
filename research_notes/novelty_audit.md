# Which findings appear to be new?

**Priority review for Beyond Total Delay · 15 December 2026**

[Manuscript](../paper/main.pdf) · [Search log](novelty_search_log.md) · [Original citation checks](citation_audit.md)

**Lead with Theorem 7.2 and illustrate it with Theorem 7.1.** The strongest contribution appears to be a limitation on what a delay log can tell us about a particular learning algorithm. Even the complete counts of all short, consecutive delay patterns can leave the stability verdict undetermined. The other plausible analytical contributions are the exact positive-delay boundary in Theorem 5.2 and the sufficient small-step condition in Theorem 7.4. I found no earlier proof covering any of these four statements in full. That is a qualified search result. It does not establish priority.

## Claim-by-claim assessment

| Manuscript finding | Assessment | What to claim |
|---|---|---|
| 7.2 · Any prescribed finite block length | **Strongest candidate** | For each length, two periodic delay words for this specific learning rule can agree on every cyclic block count through that length and have opposite stability. The step can depend on the length. |
| 7.1 · Period twelve | **Strong concrete candidate** | Two explicit schedules match four-block counts and run statistics throughout a certified separation interval, with both constant allocations stable. The claim concerns the schedules acting on this game. |
| 5.2 · Exact constant-delay boundary | **Plausible analytical extension** | For positive total delay and arbitrary nonnegative fixed weights, characterize the entire stable step interval and exclude return to stability. The no-delay case has prior solutions. |
| 7.4 · Arbitrary switching for small steps | **Plausible model-specific guarantee** | A simple sufficient inequality ensures uniform exponential stability for every admissible sequence. Its sharpness is unresolved. |
| 5.1 · Delay sum and rate product | **Supporting derivation** | Show the complete polynomial, including the zero modes from the chosen history. Round-trip delay invariance and coefficient rescaling have strong precedents. |
| 6.1 and 7.5 · Period products and singular modes | **Established techniques** | Apply periodic linear systems and simultaneous singular-coordinate reduction to this recurrence. |
| 7.3 · Two common quadratic certificates | **Specific certificates using a known method** | Report the verified intervals and numerical factor. Neither interval characterizes the whole switching-stable region. |
| §9 · Local weights, schedule searches, phase diagrams and Markov trials | **Supporting examples and measurements** | Preserve the exact local-weight counterexample. Keep the other conclusions conditional on the tested parameters and sampling rules. |

The six roadmap questions overlap. The period-twelve theorem simultaneously answers the equal-total, equal-histogram and individually-stable-switching questions. Counting those as three independent discoveries would overstate the result.

## What counts as a match?

In the [model](../paper/sections/problem_formulation.tex), the payoff is fixed, both players update simultaneously, and each reads adjacent samples of the opponent's history. For a scalar mode the minimizing player uses $(1+\beta_x)y_{t-a_t}-\beta_x y_{t-a_t-1}$ and the maximizing player uses the analogous expression at age $b_t$. Each round has $a_t+b_t=D$. A sample can be read repeatedly or skipped. The relevant quantity is last-iterate stability from arbitrary finite histories, with effective step $h=\sigma\sqrt{\eta_x\eta_y}$.

I counted an earlier theorem as prior coverage if a substitution or coordinate change recovered the claim, even where the algorithm had another name. I distinguished a general method that still needs a substantive construction, such as finding a special invariant plane, from an earlier result that already gives the conclusion. An exact match to the example's binary strings was never required.

## Why the ordering result is the strongest claim

In [Theorem 7.1](../paper/sections/theoretical_results.tex), a zero means $(0,1)$ and a one means $(1,0)$. Both weights are two. With the scalar payoff $xy$, these are the only possible splits of total delay one.

| Repeated word | Count of each symbol | Cyclic switches | Run lengths for each symbol | Per-step factor at $h=1/3$ |
|---|---:|---:|---|---:|
| **000100110111** | 6 | 6 | 1, 2, 3 | 0.9431305965 |
| **000110111001** | 6 | 6 | 1, 2, 3 | 1.0569203954 |

The two words agree on **every overlapping cyclic block of lengths one through four**, including windows crossing the period boundary. Their length-five counts differ. During this review I reconstructed both six-dimensional products with rational entries at $1/3$, recovered the two characteristic cubics and recomputed the counts and rates. The [interval proof](../paper/appendix/counterexample_certificates.tex) certifies opposite classifications throughout $[8/25,7/20]$, where both frozen matrices are Schur stable. A growing multiplier means that some initial histories grow. The zero history is always a solution.

**Theorem 7.2** goes beyond this one pair. For any finite $k$, consider two words of the form $0^{n-j}1\,0^{n+j}1$, with $j=1,2$. For large enough $n$, local windows see at most one isolated one. Nevertheless the two gaps can leave very different rotation phases when the next one arrives. At $h_c=1/\sqrt{8}$ a two-dimensional invariant plane carries a rotation with $\cos\theta=3/4$. The other transition, projected back to that plane, has rank one. The limiting **period** radii along a selected subsequence are $9/7$ and $1/28$. Continuity then gives a common strictly interior step for the two finite words.

The conclusion is **for each $k$ there exists a step $h_k$**. The proof leaves open whether one fixed interior step supports such pairs for all $k$. It also gives no uniform gap in per-step growth as the periods lengthen.

### Closest earlier work

- **Stable fixed delays can already become unstable under switching.** [Louisell (2001), opening example](https://www.kybernetika.cz/content/2001/3/239/paper.pdf) gives a continuous-time example. [Cloosterman et al. (2006)](https://repository.tno.nl/SingleDoc?docId=28008) give a discrete-time networked-control example. Their [2009 article, p. 1578, discussion of Fig. 5](https://vandewouw.dc.tue.nl/IEEETAC2009_Cloosterman.pdf#page=4) describes two delays whose alternation is unstable although every fixed value between them is stable. This directly rules out a broad priority claim about switching delays.
- **Periodic instability is known in game learning.** [Feng et al. (2023), Proposition 2.4 and Theorem 3.2](https://proceedings.neurips.cc/paper_files/paper/2023/file/457ab261562014550e53351422f69834-Paper-Conference.pdf) use a period product and show OGDA divergence under changing payoffs. [Synchronization in Learning in Periodic Zero-Sum Games](https://arxiv.org/pdf/2408.10595) studies resonance with periodic game variation. Our matrix $A$ stays constant. The age of each read changes.
- **Short pattern counts are a known object.** [Karhumäki, Puzynina, Rao and Whiteland (2016), §§1–3](https://arxiv.org/pdf/1605.03319) study equality of factor counts up to length $k$ in finite words, called $k$-abelian equivalence. Our counts wrap around a period. The word-count idea alone should receive no novelty claim.
- **Frequency constraints have been studied in matrix products.** [Kozyakin (2014), Eq. (4) and Theorem 1](https://arxiv.org/pdf/1403.5050) bounds symbol proportions inside each sliding window. [Cetinkaya, Ishii and Hayakawa, Theorem 2.4](https://arxiv.org/pdf/1704.07647) give sufficient stochastic stability conditions using mode-sequence frequencies and norms. A sufficient test can be inconclusive for two schedules with the same statistics. Our result rules out an exact classification from those cyclic counts uniformly over the step parameter.
- **The rotation and rank-one calculation has a direct antecedent.** [Morris, Lemma 2.2](https://arxiv.org/pdf/1510.00209#page=4) factors product radii into trigonometric terms depending on intervening rotation lengths. [Fan and Verbitskiy (2025), Theorems 1.1–1.2](https://pure.uva.nl/ws/files/302809493/Computation_of_Lyapunov_exponents_of_matrix_products.pdf#page=5) express Lyapunov exponents through return-word statistics under rank-one assumptions. In our game the original transitions have higher rank. The special step is to obtain this interaction by projection and bound the effect of the remaining directions before moving below the stability threshold.

### A check on how narrowly to frame Theorem 7.2

This example is my deduction from the prior matrix formula, included to test the scope of the claim. I did not find it stated as a matched-word theorem in Morris.

Take a rotation $R$ by $\pi/4$ and $E=\left(\begin{smallmatrix}1/4&5/4\\0&0\end{smallmatrix}\right)$. For any $k$, choose a multiple of four $n\ge k+2$ and set $r=(4/5)^{1/(2n)}$. Assign zero to $rR$ and one to $E$. Both matrices are individually Schur stable. For the same two-gap words as above, write $f(m)=(\cos(m\pi/4)+5\sin(m\pi/4))/4$. Rank-one multiplication, or Morris's Lemma 2.2 with the scalar factor restored, gives

$$
\rho\big(E(rR)^{n+j}E(rR)^{n-j}\big)
=r^{2n}|f(n+j)f(n-j)|
=\begin{cases}3/5 & j=1,\\5/4 & j=2.\end{cases}
$$

Thus the broad existence statement for freely chosen matrix pairs is an easy consequence of an older identity. The manuscript's contribution is to realize a separation inside the tightly constrained delay matrices of a fixed bilinear game. The example also illustrates why a search limited to the term “WOGDA” would overestimate novelty.

## What is left of the constant-delay claim?

The [fixed-delay analysis](../paper/sections/constant_delay.tex) separates the polynomial reduction from solving it. With $q_i(z)=(1+\beta_i)z-\beta_i$, the full characteristic polynomial in our padded history is

$$
z^D\left[z^{D+2}(z-1)^2+h^2q_x(z)q_y(z)\right].
$$

1. **The case $D=0$ has direct prior coverage.** [Zhang and Yu (ICLR 2020), §3, Eq. (3.6) and Theorem 3.3](https://cs.uwaterloo.ca/~y328yu/publication/zhang-yu-20/zhang-yu-20.pdf#page=5) give the simultaneous generalized optimistic polynomial, a scaling symmetry and necessary and sufficient convergence conditions. In their notation set $\alpha_i=\eta_i(1+\beta_i)$ and their lag coefficient to $\eta_i\beta_i$. The product in their polynomial becomes $h^2q_xq_y$. Their scaling symmetry equalizes the two current coefficients. [De Montbrun and Renault, Theorem 2.4](https://arxiv.org/pdf/2208.03085) also give the sharp ordinary OGDA result. Credit the familiar $1/\sqrt3$ endpoint to earlier work.
2. **Shared constant delays already fit a general polynomial method.** [Anagnostides and Penna, Eq. (21) and Theorem 4.1](https://arxiv.org/pdf/2010.03211#page=9) analyze historical gradients with shared coefficients. For $a=b=m$ and equal weights, take $S(z)=z^{m+1}(z-1)$ and $G(z)=(1+\beta)z-\beta$. Their scalar test recovers the nonredundant factor $S^2+h^2G^2$. Their method tests stability of a given polynomial. It leaves the work of deriving a single sharp interval for all positive delays and unequal weights. [Anagnostides and Panageas](https://arxiv.org/pdf/2109.04603) further establish frequency-domain analysis of generalized optimistic methods.
3. **There is a classical explanation for the delay sum.** The two cross-responses contribute $z^{-a}$ and $z^{-b}$, so a round trip contributes $z^{-(a+b)}$. [Lücken, Pade and Knauer, Theorems 1 and 4](https://arxiv.org/pdf/1301.2051) preserve characteristic exponents under component time shifts and describe cycle delays in continuous-time networks. This is a structural antecedent. Our discrete determinant also counts the extra zero eigenvalues of a chosen padding. The starting nonzero-mode calculation was already supplied in the project roadmap.
4. **Shared-delay WOGDA is prior work.** [Fujimoto, Abe and Ariu (2026), §3.1, Eq. (8), Theorems 4.1–4.2 and p. 8](https://arxiv.org/pdf/2602.17486) give the difference update for $a=b=m$, $\beta=m+n$, and sufficient linear rates for specified prediction choices. Their discussion raises robustness under uncertain delays. [Their NeurIPS 2025 paper, Theorem 7](https://proceedings.neurips.cc/paper_files/paper/2025/file/020e313d40a7c060ed07a10cef287750-Paper-Conference.pdf#page=4) already shows divergence of ordinary delayed optimistic learning in an unconstrained example. Neither cited result classifies our two independently changing reads.

**The defensible extension in Theorem 5.2** is the global solution for $D>0$. There exists a stable positive step exactly when $\beta_x+\beta_y>D+1$. When this holds, the stable set is precisely $0<h<h_c$, where a single positive phase zero determines $h_c$. The proof excludes a second stable interval by showing that every unit-circle crossing is outward. This extra argument matters because a small-step expansion alone cannot exclude a later stable interval. Equivalent root-location results in the difference-equation literature remain the chief source of priority uncertainty. A largest stable step and a step giving fastest convergence are distinct quantities.

## Arbitrary switching and supporting findings

**Theorem 7.4.** For finite $D$ and fixed $\min(\beta_x,\beta_y)>D+1/2$, every sufficiently small positive step gives exponential decay uniformly over all legal schedules. The constants can depend on the step. The [memory expansion](../paper/appendix/mathematical_derivations.tex) controls the remainder uniformly over words. This gives a concrete sufficient condition. It does not determine the sharp switching threshold.

| Closest guarantee | Why the distinction matters |
|---|---|
| [Ao, Cen and Chi (ICLR 2023), §4.2, Assumptions 3–4 and Theorem 6](https://arxiv.org/pdf/2211.08980#page=11) | Their bounded, permuted case uses positive-time feedback once per player and gives an average-iterate guarantee for regularized optimistic multiplicative weights. They also treat other delay models. A changing read here may reuse a timestamp. |
| [Adibi, Mitra and Hassani, Theorems 1–3](https://arxiv.org/pdf/2307.06886) | Delayed GDA and extragradient have guarantees under specified domain, gradient or curvature assumptions. Their strong convexity and concavity route to linear decay does not cover the unregularized bilinear field. |
| [Zhuang, Tsuchiya and Ito (2026), proceedings abstract](https://proceedings.mlr.press/v300/zhuang26a.html) and [Esposito et al. (November 2026), abstract and main results](https://arxiv.org/pdf/2611.07773) | These include fixed-delay copies of OFTRL and a mirror method handling arbitrary unknown delays, respectively. The latter explicitly includes player-dependent delays. Their regret bounds leave the last-iterate spectrum of this recurrence undecided. Avoid claiming that asymmetric feedback itself is new. |
| [Jungers, D'Innocenzo and Di Benedetto, Theorem 1](https://arxiv.org/pdf/1401.1673#page=8), [Philippe et al., Theorem 1.1](https://arxiv.org/pdf/1503.06984) and [Parrilo and Jadbabaie, §1](https://arxiv.org/pdf/0712.2887#page=2) | Augmenting the state for delays, growth tests over constrained products and common quadratic bounds are established. A new inequality for these matrices or a checkable certificate can still be useful. |

**Proposition 7.3.** For $D=1,\beta=2$, two separate rationally verified forms certify the contraction factor $0.99$ on $[0.20,0.21]$ and $[0.245,0.25]$. The gap between the intervals is uncertified by these two forms. Do not interpolate between certificates.

**Propositions 6.1 and 7.5.** Stability of a periodic linear recurrence is decided by the period product, with the per-step factor obtained by taking the corresponding root. The same singular-vector basis diagonalizes every game's gradient coupling when the coordinate delays and coefficients are shared. The maximum over active modes and the neutral null directions are useful consequences. Treat both as technical tools.

**Experiments.** The [local-weight comparison](../paper/appendix/additional_experiments.tex) at $D=2,n=1,h=7/25$ changes the weights together with the allocation. The fixed split $(1,1)$ is stable and $(0,2)$ unstable. This is a useful exact counterexample for a different rule. The $D=4$ schedule comparison, finite enumeration, conditioning tests and sampled Markov growth support the narrative. No random sample can certify safety for every possible sequence. A nearby grid point in the replicated Matching Pennies experiment is a replication discrepancy.

## How to present the result

A suitably narrow research claim is that, **in this fixed two-sample bilinear game, no prescribed finite length of cyclic block counts suffices to classify periodic stability uniformly over admissible step sizes, even when both constant allocations are stable**. Accompany it with the period-twelve example and the explicit quantifiers. Cite the control examples, the word-count literature and Morris alongside the game-learning papers. Present the exact constant boundary as a separate analytical contribution.

Avoid claiming the first treatment of asymmetric delays, the first switching instability, the invention of the rank-one product identity, or impossibility for every fixed step. The manuscript disclaims priority. This review supports retaining that caution.

## Evidence and limits

I searched by title, algorithm, recurrence, counterexample and equivalent terminology across game learning, minimax optimization, delayed control, switched systems, matrix products and combinatorics on words. The [log](novelty_search_log.md) records 137 distinct search strings, including 19 scholarly searches. This is a query count. Several retrieved the same sources. I checked the stated passages in the most relevant primary texts and marked comparisons based on abstracts. The review also traces related work from article references and tests direct mathematical substitutions. It did not include a complete forward-citation index, exhaustive non-English coverage or a search of private drafts. Indexing delays, differently parameterized theorems and inaccessible texts remain possible gaps.

This is an AI-assisted prior-work assessment. The rankings reflect how directly the located results cover each mathematical statement. They are separate from the [project's proof and experiment checks](final_verification_checklist.md). This assessment preceded the shorter edition. The subsequent rewrite incorporated its findings and updated the bibliography and both archives.
