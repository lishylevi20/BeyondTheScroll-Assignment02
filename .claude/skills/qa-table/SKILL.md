---
name: qa-table
description: Lecturer QA Skill "qa-table" (A p.4 Table 2) for "Beyond the Scroll". Use after any change to a chapter table, bsc-floats.sty or the bstable component, before every gate, and when asked whether tables go through the CLS component, carry a caption, tab: label and source note, are referenced in the text, avoid vertical rules, have consistent cells, or are numbered continuously in the PDF. Executable: tests/table/check_table.py.
---
# qa-table: tables through the CLS component, captioned, sourced, referenced

**Owner:** L05-detector. **Fixer:** L05-research (table content in `chapters/`), L05-production (`bsc-floats.sty`). **Requirements:** SK-03, DOC-P5, HB-12, PRD §13, CLAUDE.md "every figure and table is referenced and interpreted".

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/table/check_table.py --pdf <report.pdf> [--mode release]`. It scans `main.tex` and every file it includes; comments are ignored.
2. Read `qa/out/qa-table/report.md`.
3. **Visual inspection (mandatory):**
   - Render each page that holds a table at ≥ 110 dpi.
   - Confirm that no table is split across pages, that the header row is shaded, that no cell overflows, and that numbers are right-aligned.
   - Confirm that the text interprets the table, not only cites it.

## Checks
| ID | Check | Severity |
|---|---|---|
| T1 | No raw `tabular`, `tabularx`, `longtable`, `tblr` or `array` outside `bstable` | MAJOR |
| T2 | Caption of ≥ 10 characters, `tab:` label, `\bssource` note | MAJOR |
| T3 | The label is referenced (`\ref`, `\autoref`, `\cref`) | MAJOR |
| T4 | No `\|` in the colspec (MAJOR). Each row's cell count equals the column count; escaped `\&` is not a separator (MINOR) | MAJOR / MINOR |
| T5 | With `--pdf`: the PDF has at least as many "Table N" captions as there are bstables, with no duplicate numbers | MAJOR |

## Acceptance criteria
0 failed BLOCKING or MAJOR checks, plus the visual inspection done. Status on RC3 (d9871f32…): **PASS 38/0/0**, 5 bstables.

## Remediation
Convert a raw table to `bstable` in the chapter. Fix the style in `bsc-floats.sty`, never per table.

## Regression
`--selftest` must print `PASS (9/9)`:
- **Must fail:**
  - a raw tabular
  - a missing source note
  - an unreferenced label
  - a vertical rule
  - a non-`tab:` label
- **Must pass:**
  - a clean table
  - a commented-out raw tabular
  - a ragged row (warning only)
  - an escaped `\&` in a cell (detector false positive QA-T4-01, fixed)
