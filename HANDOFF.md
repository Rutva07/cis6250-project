# Research handoff

The [revised report](paper/main.pdf) has eight pages of main text, one page of references and seven appendices. Use the guide on page 8 to find individual proofs or experiments. The [novelty assessment](research_notes/novelty_audit.md) explains the earlier results and the [search record](research_notes/novelty_search_log.md) records the searches.

**The key result.** Fixed allocation and switching are different stability problems. At optimism 2 and step 1/3 in the scalar game, the schedules below have six zeros, six ones, six cyclic switches, equal run-length multisets and equal counts of every block through length four. Symbol 0 means delay pair (0,1), and 1 means (1,0).

| Repeating schedule | Growth per iteration | Interpretation |
|---|---:|---|
| Either constant allocation | 0.938851 | Stable |
| 000100110111 | 0.943131 | Stable |
| 000110111001 | 1.056920 | Growing direction |

These are roots of period spectral radii. Exact inequalities certify opposite stability throughout [0.32, 0.35]. A second argument constructs a pair for every finite matching length, with the step chosen after the length. It leaves the fixed-interior-step question open. Common quadratic certificates cover [0.20, 0.21] and [0.245, 0.25] separately. They do not fill the gap between the two intervals.

**Interpretation.** All 2,560 sampled random trajectories showed negative directional log growth over 8,192 steps. They missed the certified growing repetition. The study concerns stale samples that can be read again or skipped. It does not imply that a network delivering each gradient once admits these words.

**Review priorities.** Start with the two schedules in Figure 1. Read Theorems 5.2, 7.1 and 7.2 and the proofs in Appendices A and B. Appendix C explains why the ordering result is specific to this game. The Matching Pennies reconstruction agrees at next-step prediction but selects a neighboring extra-prediction grid point. The related-work search does not establish priority. The AI reviewer ran separate computational checks. There has been no independent human sign-off.

**Before submission.** The earlier roadmap calls for independent writing. The student reported later permission for AI-assisted writing. Confirm that this degree of AI-generated prose, derivation and implementation is permitted, verify the mathematics and citations personally, and retain the disclosure. Nothing has been sent or submitted.
