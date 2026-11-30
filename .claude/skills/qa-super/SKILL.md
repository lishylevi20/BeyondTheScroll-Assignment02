---
name: qa-super
description: Lecturer QA Skill "qa-super" (A p.4 Table 2), the coordinator for "Beyond the Scroll". Use before every gate and release to run all eight QA Skills on the final artifacts in one pass, and whenever chapters, references.bib, data/ or docs/SOURCE_VERIFICATION.md change, to check content integrity: causal wording vs study design, the Digital Balance Framework never called validated, every citation in the bib and in the verification log, DOIs resolving, data provenance, numbers in figures and tables equal to the CSVs and stated in text, and the decision-matrix score rationales (T-609). Executable: tests/super/check_super.py.
---
# qa-super: coordinator + content integrity

**Owner:** L05-detector. **Fixers:** L05-research (content, bib, data), L05-production (anything flagged by a sub-Skill). **Requirements:** SK-08, iron laws 2–4, HB-06, DOC-P10, DR-1/2, correlation ≠ causation.

## Procedure
1. Full gate run:

   ```
   .venv\Scripts\python.exe -I tests/super/check_super.py --mode release --report-pdf release/Beyond_the_Scroll_Final_Report.pdf --bidi-pdf release/bidi-validation.pdf --log build/main/main.log --online
   ```

   `--online` contacts doi.org with the bib DOIs only; no project data is sent.
2. For a content-only run after an edit to chapters or data, use `--content-only`.
3. Read `qa/out/qa-super/report.md`. Every S-row links to the sub-Skill report in `qa/out/<skill>/`.
4. **Visual inspection:** mandatory as defined by each sub-Skill. Before release, add the page-by-page red-team review (qa-detector Skill) of every rendered page.

## Checks
| ID | Check | Severity |
|---|---|---|
| S-* | qa-infra, qa-cls-version, qa-table, qa-code, qa-img, qa-typeset (report and BiDi) and qa-bidi each exit 0 | BLOCKING |
| N1 | A causal verb appears only in a hedged or negated sentence, or one citing only experimental designs (`data/evidence_map.csv`) | MAJOR |
| N2 | The framework is never called validated, proven or effective without a negation | BLOCKING |
| N3 | Every `\cite` key is in `references.bib`, and every bib key has a `docs/SOURCE_VERIFICATION.md` row. Uncited entries are MINOR | BLOCKING |
| N4 | Every entry has a DOI or URL. With `--online`, each DOI resolves (HTTP < 400) | MAJOR |
| N5 | Every `data/*.csv` is named in a provenance note | MAJOR |
| N6 | Each charted estimate in `study_estimates.csv` is stated in the chapters. Each `decision_matrix.csv` row equals the chapter table row (criterion matched on its first word) | MAJOR |
| N7 | T-609: one rationale per criterion × alternative, with a score equal to the matrix (MAJOR). Rationales under 4 words (MINOR) | MAJOR / MINOR |

## Acceptance criteria
0 failed BLOCKING or MAJOR checks across all sub-Skills, plus the red-team review done.

## Known limits
- N1 is lexical. A hedge word anywhere in the sentence passes it, so the red team still reads every causal claim.
- N6 covers the two charted CSVs that carry estimates.

## Regression
`--selftest` must print `PASS (8/8)`:
- **Must fail:**
  - an unhedged causal claim on a correlational citation (N1)
  - the framework called validated (N2)
  - a bib key without a verification row (N3)
  - a charted estimate absent from the text (N6)
  - a matrix row differing from the CSV (N6)
  - a rationale score differing from the matrix (N7)
- **Must pass:**
  - clean content
  - an abbreviated criterion name (QA-N6-01 false positive, fixed)
