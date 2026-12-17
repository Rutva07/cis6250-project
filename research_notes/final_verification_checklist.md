# Final verification checklist

Updated 17 December 2026. This is a record of automated and AI-assisted checks for the delivered edition. The unresolved human items below are intentional.

## Theory and proofs

- [x] Every numbered theorem and proposition has an argument. The periodic criterion, SVD mechanism and common-norm principle are identified as standard or derived directly. The roadmap supplied the starting determinant calculation.
- [x] The augmented determinant includes redundant zeros. The proof covers zero optimism, unequal rates, unequal fixed weights and equality in the threshold condition.
- [x] The periodic product acts on the rightmost factor first. Rotation is justified without invertibility. Exponential stability uses strict radius below one. No assertion of divergence is based solely on radius one.
- [x] The exact witness includes matrices, primitive periods, cyclic histograms, rational coefficients and a closed interval certificate. The central radii were also recomputed with 80-digit working precision.
- [x] The projector, compression, traces and Schur cubic used by the arbitrary-length proof were checked directly. Length precedes step selection. Period radii are distinguished from per-step rates.
- [x] Both rounded quadratic forms have positive endpoint tests by exact rational arithmetic. They certify separate intervals. The small-step theorem has a schedule-independent remainder. No full arbitrary-switching boundary is claimed.
- [x] SVD and kernel behavior were checked by direct matrix products, a rectangular null-space example and independent trajectory calculations.

## Experiments, sources and revisions

- [x] Rebuilt the eight pipeline stages, including 11 passing pytest cases. Replayed a packed stochastic trajectory from stored samples. All sampled gains in the stated runs were negative. This is a finite directional observation.
- [x] Checked exact polynomials and signs against all 747 primitive classes and 12 additional rational examples. The reviewer pass used independent integer products, Newton identities and a Schur–Cohn form. The 1,036 further numerical threshold comparisons all passed.
- [x] Matched deterministic numbers and rounded table entries to the artifacts identified by the [data dictionary](../results/README.md). Reported the extra-prediction discrepancy. No rerun was selected to erase it.
- [x] All 23 cited keys appear in both the BibTeX database and [claim-level audit](citation_audit.md). Named sources, proceedings abstracts and selected mathematical passages were checked. No assertion of priority is made.
- [x] The review prompted a clearer order of quantifiers, explicit distinction between a direction and an operator norm, an algorithm description reflecting all-word certification, a twice-differentiability condition for the local curvature illustration and an expanded reproducibility note. The [review report](reviewer_report.md) retains limitations.
- [x] Source and disclosure distinguish the primary recurrence, original shared-delay WOGDA and the local-weight ablation. The reported permission change, AI generation and lack of human verification are disclosed.
- [x] Rechecked the two five-round factors and verified the example of a five-round pattern that separates the twelve-round words. Compared all cyclic pattern counts through length 371 for the 748-round example. The general result still chooses the step after the required length.

## Build and presentation

- [x] The five ICML support files match the official archive byte for byte. The document uses preprint mode with a course notice. No acceptance or submission is implied.
- [x] Tectonic 0.17.0 and its BibTeX pass completed. The 19-page PDF contains 8 pages of main text, 1 page of references and 7 appendices spanning pages 10–19. There are no undefined citations, broken cross-references, missing glyphs or overfull boxes. Eight underfull spacing messages remain in the build log. The affected pages were visually checked.
- [x] Rendered all pages, inspected the page sheets and checked figure-heavy pages at higher resolution. Corrected the paired product width, sparse final page and phase-axis clipping. All 13 generated vector plots pass embedded text-bound checks. The paper uses six in the main text and six in the appendix. The Matching Pennies plot remains in the research archive. The revised opening diagram uses the two saved schedules and the twelfth powers of their per-round rates.
- [x] The edition-level results are in [the build audit](../results/processed/build_audit.json), [execution logs](../results/processed/execution.json) and [additional checks](../results/processed/review.json).

## Final manuscript review on 16 December

- [x] Read the integer matrices directly from the LaTeX and compared the two full products, characteristic coefficients, critical projection and compressed map with the exact records. Both printed quadratic forms pass all eight endpoint tests. At 80-digit working precision, the four period radii for the 748-round example agree to the six decimal places reported.
- [x] Checked that all 23 citations link to the bibliography and the appendix guide reaches the correct first page of each appendix. Run [the edition-specific checks](../src/manuscript_checks.py) after compiling the paper.
- [x] Reviewed the plots against their data and theorems. The central figures show the matched schedules, observed trajectories and per-round growth factors. The general construction and random-delay plots are illustrations. The proofs and interval certificates are separate.

## Appendix revision on 17 December

- [x] Rechecked all 23 reference links, the seven entries in the appendix guide and the nested PDF bookmarks. The guide uses the new start pages 10, 13, 15, 16, 17, 18 and 19.
- [x] Reconstructed the history updates from the top rows in Equation (17) and the shared shift rows. Checked the two exact products, the projection and both contraction certificates against the underlying records.
- [x] The main-section source files are unchanged. Only the automatically generated page numbers for B through G differ in the rendered main section. The bibliography is unchanged.

## Before any submission

- [ ] The student should confirm the reported in-class permission covers complete AI-assisted drafting and the required disclosure. The earlier roadmap called for independent writing.
- [ ] The student should independently verify the proofs, sources, results and suitability for the course. This was an AI self-review, not independent human verification.
- [ ] No submission was made and no external message was sent.
