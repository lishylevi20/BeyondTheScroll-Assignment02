# BIDI-003: Inter-word space lost at LTR/RTL boundaries in the PDF text layer

| Field | Value |
|---|---|
| Severity | Minor (supplementary BiDi PDF only; the English report has no Hebrew, c5 PASS) |
| Status | WONTFIX (2026-11-30, detector accepts the Fixer's rationale; documented limit) |
| Detected | L05-detector, D-048(2) re-flow verification, `release/bidi-validation.pdf` sha256 ced94a46… |
| Fixer | L05-production |

## Detection (by Detector)
PyMuPDF extraction drops the space on both sides of a Hebrew run:
- p.3 extracts `such as` + `רשתות חברתיות` + `and continue`, with no spaces between the parts.
- The running footer extracts `template:אנגלית ועברית2026`.

The render shows the spaces (`evidence/bidi/validation-ced94a46-contact-sheet.png`), so a phrase search across a direction boundary fails. Words inside one direction run are found (qa-bidi C2 PASS).

## Fix (by Fixer)
Production proposed WONTFIX:
- The effect is systemic: LuaTeX emits interword glue, not space glyphs, and each extractor infers spaces differently. MiKTeX `pdftotext` keeps most of them.
- A mechanism fix would inject real space glyphs document-wide and reopen BiDi verification just before release.
- The limit is documented in `docs/CLS_DOCUMENTATION.md` (BiDi limits).

## Verification (by Detector)
- The systemic claim is confirmed on p.3 and on the footer (`build/L05-detector/bidi/sp.py`).
- The pdftotext claim was not re-run by the detector.
- WONTFIX is accepted because the defect is limited to cross-boundary phrase search in a supplementary document.
- It must be listed under known limits (qa-bidi Skill) and reflected as PARTIAL for search under DOC-07 in `qa/FINAL_COMPLIANCE_REPORT.md`.
