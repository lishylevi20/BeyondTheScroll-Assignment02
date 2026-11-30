# CONTENT-001: Figure values not stated in text (Riehm comorbid RRR 2.01 and 2.44)

| Field | Value |
|---|---|
| Severity | Major (CLAUDE.md writing rule "numbers that appear in images are repeated in text or tables"; balance of evidence) |
| Status | CLOSED (2026-11-30, RC4) |
| Detected | L05-detector, qa-super N6, 2026-11-30, RC3 report d9871f32… |
| Fixer | L05-research (`chapters/ch3.tex`) |

## Detection (by Detector)
- `figures/study-intervals.pdf` (`fig:intervals`, ch3) prints four Riehm et al. estimates from `data/study_estimates.csv`, rows B3–B4. The PDF text layer reads:
  - `Internalizing + externalizing: >3-6 h vs none 2.01 [1.51, 2.66]`
  - `>6 h vs none 2.44 [1.73, 3.43]`
- The chapters state only 1.60 and 1.78, the internalising-only rows: `chapters/ch3.tex:14` (Table `tab:evidence`, "internalising RRR 1.60--1.78") and `chapters/ch3.tex:34`.
- The omitted values are the largest effects in the panel, so the prose understates what the figure shows.
- Executable: `tests/super/check_super.py --content-only`, check N6-estimates-in-text FAIL.

## Required fix (at the source)
Add the comorbid RRRs (2.01 and 2.44, with CIs or "comorbid internalising and externalising problems") to the ch3 sentence or table, keeping associational wording. Alternatively, if they are out of scope, drop rows B3–B4 from the CSV and regenerate the chart through `scripts/charts/make_all.py`. Do not edit the figure.

## Regression
qa-super N6 must PASS on the rebuilt report. qa-img G3 must PASS (the chart is not stale if the CSV changes).

## Verification (by Detector)
RC4 (commit 43eebaa, report sha256 06472942…b891, CLS 1.0.0):
- qa-super N6-estimates-in-text PASS (6/6 charted estimates stated); full release run 24/0 (`evidence/qa/2026-11-30-qa-super-release-RC4.md`).
- Rendered p.7: Table 3.1 Riehm row "RRR 1.60–1.78 (internalising), 2.01–2.44 (with externalising)". p.8 §3.1 prose: "… and 2.01 and 2.44 for internalising and externalising problems together (Figure 3.1)", associational wording (`evidence/qa/2026-11-30-CONTENT-001-after-RC4-p7.png`, `-p8.png`).
- RC3→RC4 text diff: only physical pages 11–12 (printed 7–8) changed; no reflow elsewhere.
- Residual MINOR (not blocking): the Figure 3.1 caption still says Panel B shows RRR "for internalising problems", although it also plots the comorbid rows.

**Status: CLOSED.**
