---
name: qa-code
description: Lecturer QA Skill "qa-code" (A p.4 Table 2) for "Beyond the Scroll". Use after any change to a code listing, to a quoted script under scripts/, to bsc-code.sty or to requirements.txt, before every gate, and when asked whether the code shown in the report is the real code that runs, is at most 30 lines, is referenced, leaks no paths or secrets, whether project Python compiles, or whether dependencies are pinned. Executable: tests/code/check_code.py.
---
# qa-code: shown code = running code; short, referenced, clean; Python sound

**Owner:** L05-detector. **Fixer:** L05-production (`bsc-code.sty`, `scripts/`) or L05-research (listing placement in a chapter). **Requirements:** SK-04, A p.3 reproducibility, PRD §13, iron law 7.

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/code/check_code.py --pdf <report.pdf> [--mode release]`.
2. Read `qa/out/qa-code/report.md`.
3. **Visual inspection (mandatory):**
   - Render each listing page at ≥ 150 dpi.
   - Confirm the box is LTR and unsplit, that the line numbers equal the source lines, that no line overflows the box, and that keyword colours have contrast (qa-typeset C1).
4. When a quoted script changes, re-run the script's own generator or test, and re-check K5 against the new PDF.

## Checks
| ID | Check | Severity |
|---|---|---|
| K1 | No raw `lstlisting`, `verbatim`, `minted` or `\lstinputlisting`; use `\bscodefile`, `bscode` or `pythonbox` | MAJOR |
| K2 | The quoted file exists. Range: 1 ≤ first ≤ last ≤ file length, ≤ 30 lines, first line not blank. Inline boxes ≤ 30 lines | MAJOR |
| K3 | An `lst:` label is referenced in the text | MAJOR |
| K4 | Every `scripts/**/*.py` and `tests/**/*.py` compiles (py_compile; nothing executed) | MAJOR |
| K5 | With `--pdf`: the printed listing equals the quoted source lines (whitespace-normalised, in order). This catches a stale PDF or a wrong range | BLOCKING |
| K6 | No local absolute path, e-mail or token in a listing | BLOCKING |
| K7 | `requirements.txt` pins every dependency with `==` | MAJOR |

## Acceptance criteria
0 failed BLOCKING or MAJOR checks, plus the visual check. Status on RC3 (d9871f32…): **PASS 7/0**; 1 listing (`lst:score`, `scripts/analysis/decision_matrix.py` 18–26, matches the PDF).

## Remediation
Fix the range in the chapter, or fix the script and rebuild. Never retype code into the chapter.

## Regression
`--selftest` must print `PASS (11/11)`:
- **Must fail:**
  - a raw lstlisting
  - a range beyond the end of the file
  - a range over 30 lines
  - a missing file
  - an unreferenced listing
  - a syntax error
  - a local path in a listing
  - an unpinned dependency
  - a PDF listing that is stale against its source
- **Must pass:**
  - a clean listing
  - a PDF listing equal to its source
