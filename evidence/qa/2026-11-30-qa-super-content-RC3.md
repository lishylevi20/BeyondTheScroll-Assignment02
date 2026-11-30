# qa-super: FAIL

mode=dev target=C:\Users\user\L05 generated=2026-11-30T23:06:29+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| FAIL | MAJOR | N6-estimates-in-text |  |  | 6 charted estimates; not stated in the chapters: ['riehm2019associations=2.01', 'riehm2019associations=2.44'] | CLAUDE.md: numbers in images repeated in text or tables |
| WARN | MINOR | N7-rationale-substance |  |  | rationales under 4 words (no stated reason): ["Autonomy and non-punitive design/A1: 'Self-directed and optional'", "Feasibility/A3: 'Commercially available category'", "Cost and scalability/A2: 'Low cost'"] | T-609 score challenge |
| PASS | BLOCKING | N2-dbf-not-validated |  | chapters\ch1.tex | effective: It collects no data, offers no clinical advice and makes no claim that the framework is effective. | iron law 4: DBF is conceptual, never validated |
| PASS | MAJOR | N1-causal-wording |  | chapters\ch1.tex | 'cause' in: Longitudinal studies establish temporal order but not cause. | CLAUDE.md: distinguish correlation from causation |
| PASS | MAJOR | N1-causal-wording |  | chapters\ch1.tex | 'leads to' in: In the text, causal wording (\emph{effect}, \emph{leads to}) is reserved for randomised and natural experiments. | CLAUDE.md: distinguish correlation from causation |
| PASS | MAJOR | N1-causal-wording |  | chapters\ch1.tex | 'cause' in: Cross-sectional findings are reported as associations and longitudinal findings as predictions over time, because neither design can establish cause a | CLAUDE.md: distinguish correlation from causation |
| PASS | BLOCKING | N2-dbf-not-validated |  | chapters\ch8.tex | validated: \begin{bstable}{Limitations of this report.}{tab:limitations}{lX} Level & Limitation \\ Evidence & Mostly correlational and self-reported; UK and US s | iron law 4: DBF is conceptual, never validated |
| PASS | INFO | N1-N2-inventory |  |  | 3 causal-verb sentence(s), 2 framework-claim sentence(s) checked |  |
| PASS | BLOCKING | N3-cites-in-bib |  |  | 22 cited keys; missing from references.bib: none | iron law 3 |
| PASS | BLOCKING | N3-bib-verified |  |  | 22 bib entries; without SOURCE_VERIFICATION row: none | iron law 3, HB-06 |
| PASS | MINOR | N3-bib-uncited |  |  | bib entries never cited: none | tidy bibliography |
| PASS | MAJOR | N4-doi-or-url |  |  | entries without DOI or URL: none | DOC-P10 |
| PASS | MAJOR | N4-doi-resolves |  |  | DOIs not resolving at doi.org: none | iron law 3 |
| PASS | MAJOR | N5-provenance |  |  | CSV files without a provenance note: none | iron law 4 |
| PASS | MAJOR | N6-matrix-equals-csv |  |  | 8 criteria; mismatches: none | data↔text consistency |
| PASS | MAJOR | N7-score-rationale |  |  | 48 scores, 48 rationales; problems: none | T-609 score challenge |
