# qa-super: PASS

mode=release target=C:\Users\user\L05 generated=2026-11-30T23:15:59+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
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
| PASS | MAJOR | N6-estimates-in-text |  |  | 6 charted estimates; not stated in the chapters: none | CLAUDE.md: numbers in images repeated in text or tables |
| PASS | MAJOR | N6-matrix-equals-csv |  |  | 8 criteria; mismatches: none | data↔text consistency |
| PASS | MAJOR | N7-score-rationale |  |  | 48 scores, 48 rationales; problems: none | T-609 score challenge |
| PASS | MINOR | N7-rationale-substance |  |  | rationales under 4 words (no stated reason): none | T-609 score challenge |
| PASS | BLOCKING | S-qa-infra |  |  | exit 0: qa-infra: PASS (pass=34 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-infra\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-cls-version |  |  | exit 0: qa-cls-version: PASS (pass=26 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-cls-version\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-table |  |  | exit 0: qa-table: PASS (pass=38 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-table\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-code |  |  | exit 0: qa-code: PASS (pass=7 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-code\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-img |  |  | exit 0: qa-img: PASS (pass=28 fail=0 warn=1 info=0) -> C:\Users\user\L05\qa\out\qa-img\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-typeset-report |  |  | exit 0: qa-typeset: PASS (pass=65 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-typeset-report\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-bidi |  |  | exit 0: qa-bidi: PASS (pass=5 fail=0 warn=0 info=0) -> C:\Users\user\L05\qa\out\qa-bidi\report.md | lecturer Table 2 |
| PASS | BLOCKING | S-qa-typeset-bidi |  |  | exit 0: qa-typeset: PASS (pass=23 fail=0 warn=0 info=1) -> C:\Users\user\L05\qa\out\qa-typeset-bidi\report.md | lecturer Table 2 |
