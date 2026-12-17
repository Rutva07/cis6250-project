# Beyond Total Delay

Research repository for the CIS 6250 course draft prepared for Rutva Patel, University of Pennsylvania. Start with [the paper](paper/main.pdf), [the handoff](HANDOFF.md) and [the final checks](research_notes/final_verification_checklist.md). The report has 8 pages of main text, 1 page of references and 10 pages of supplementary material. The linked guide on page 8 identifies all seven appendices.

**Authorship and permission.** AI generated the analysis, experiments, code and prose. The roadmap asks for independent student writing. The student reports a later in-class clarification permitting AI-assisted writing. Confirm the scope with the instructor and review the work independently before submission. No external submission or human approval is represented.

## Main result

In the scalar game with payoff xy, let 0 mean ages (0,1) and 1 mean (1,0). The two primitive words 000100110111 and 000110111001 agree on every cyclic block count through length four. For fixed optimism 2, the first is exponentially stable and the second has a growing direction throughout the closed step interval [0.32, 0.35]. Each constant allocation is stable there. The exact certificate and generalization appear in Section 7 and Appendix B. The result assumes two adjacent stale-gradient reads. Its interpretation is sensitive to that assumption.

## Reproduce

Use a Python 3.12 installation with a compatible package index, and Tectonic for the PDF. The tested environment used Python 3.12.14 on macOS arm64. The initial dependency and TeX package downloads require network access. The numerical rebuild reads local inputs only. The supplied manuscript compiles using the included figures without rerunning any experiments.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/rebuild.py
.venv/bin/python src/review_checks.py
(cd paper && tectonic --keep-logs --keep-intermediates main.tex)
.venv/bin/python src/pdf_check.py
.venv/bin/python src/audit.py
.venv/bin/python src/manuscript_checks.py
```

The first program regenerates raw data, processed tables, certificates and vector figures and runs the tests. The second runs additional challenges from the reviewer pass. The render and audit commands check the assembled manuscript. The audit locates the references and Appendix A in the compiled PDF and enforces a maximum of 10 main pages. The final command compares printed matrices with the certificates and checks the links and appendix page numbers for this edition. Timing and PDF metadata change between builds. Floating-point eigensolvers, QR conventions, font libraries and optimizer solutions can vary across platforms. The certified central matrices are exact.

For a fast check of the delivered rational witnesses use `python3 src/independent.py` from the repository root. It uses only the standard library and reads the supplied certificates. The optional exploratory searches are `src/explore.py` and `src/search_quadratic.py`. Their floating-point output is not required to verify the fixed witnesses. Run commands without Python's -O flag because verification uses assertions.

## Organization

| Location | What it contains |
|---|---|
| [Paper](paper/main.tex) | Modular manuscript, unmodified ICML 2026 files, author-year BibTeX database, vector figures and numeric inputs |
| [Configuration](config.json) | Rational central step, schedules, seed, grid and random settings, integer Lyapunov matrix |
| [Core dynamics](src/model.py) | Scalar lift, products, growth factors and primitive rotation representatives |
| [Experiments](src/experiments.py) and [additional designs](src/extended.py) | Data generation, sweeps, direct trajectories, controlled spectra and common-norm search |
| [Replication](src/reproduction.py) | Figure 1 reconstruction for the 2026 WOGDA preprint |
| [Exact checks](src/certify.py), [direct rational verifier](src/independent.py) and [all words](src/additional_certificates.py) | Characteristic, interval, projection and positive-definiteness certificates |
| [Saved records](results/README.md) | Raw CSV and compressed arrays, processed summaries and exact JSON certificates |
| [Derivations](research_notes/derivations.md) and [negative findings](research_notes/failed_conjectures.md) | Mathematical argument map, assumptions, failed extensions and open issues |
| [Literature](research_notes/literature.md) and [citation audit](research_notes/citation_audit.md) | Model comparison and source support for all 23 bibliography entries |
| [Novelty assessment](research_notes/novelty_audit.md) and [search log](research_notes/novelty_search_log.md) | Comparison with prior results on delayed control, short patterns and historical gradients |
| [Reviewer pass](research_notes/reviewer_report.md) | Falsification attempts, substantive limitations and requested revisions |
| [AI record](research_notes/ai_methodology.md) | Research decisions, role of the supplied roadmap and policy discrepancy |

The code is organized by shared calculations to avoid duplicating a transition matrix or rerunning a sweep for each figure. The data dictionary maps E0 through E9 to the files used in the paper. No GPU, external training data or proprietary solver is required.
