---
name: qa-bidi
description: Lecturer QA Skill "qa-BiDi" (A p.4 Table 2) for "Beyond the Scroll". Use after every build of the BiDi validation PDF or any change to bsc-bidi.sty or the Hebrew font set, and when asked whether numbers inside Hebrew render in the right order (decimals, %, dates, ranges, currency, parentheses), whether Hebrew letters and final forms round-trip in the PDF text layer (copy, search, no private-use code points), or whether the primary English report contains any Hebrew. Executable: tests/bidi/check_bidi.py; fixture: tests/bidi-stress-test.tex.
---
# qa-bidi: rendered direction, Hebrew text layer, primary-report purity

**Owner:** L05-detector. **Fixer:** L05-production (`bsc-bidi.sty`, fonts), following the `qa-fixer` Skill. **Requirements:** SK-01, DOC-07, BIDI-001, BIDI-002, brief §9–§10, PRD c1–c3 and c5, handbook §14.

## Purpose
A clean compile and correct extracted text do not prove correct direction: BIDI-001 compiled silently and extracted "1.0" while it rendered "0.1". This Skill therefore tests the rendered geometry (glyph x-positions and glyph shapes) and the text layer, separately.

## Inputs
- `--pdf X.pdf`: any PDF with Hebrew. The generic checks G1–G3 run on it.
- `--stress`: X is `tests/bidi-stress-test.tex` compiled with the CLS. The C1 and C2 cases run.
- `--primary-pdf`: the English report, for the c5 check.

## Procedure
1. Build the stress test, either as a small test build in `build/L05-detector/` or by L05-production:

   ```
   TEXINPUTS=<repo>;
   lualatex --disable-installer -output-directory=… tests/bidi-stress-test.tex
   ```

   Run it twice.
2. Run the checker on the stress test:

   ```
   .venv\Scripts\python.exe -I tests/bidi/check_bidi.py --pdf <stress.pdf> --stress
   ```

3. Run it on the validation PDF and the report:

   ```
   .venv\Scripts\python.exe -I tests/bidi/check_bidi.py --pdf release/bidi-validation.pdf --primary-pdf release/Beyond_the_Scroll_Final_Report.pdf
   ```

4. **Visual inspection (mandatory):**
   - Render every stress page and every validation page that has Hebrew, at ≥ 100 dpi.
   - Confirm by eye that numbers read correctly, that brackets open toward their content, and that paragraph cases are right-aligned.
   - Crop any doubtful line at 300 dpi.
   - Store the renders in `evidence/bidi/`.
5. Register each FAIL as an incident and cite the case id, the page and the token seen.

## Executable checks
| ID | Check | Severity |
|---|---|---|
| G1 | No private-use (U+E000–F8FF), Hebrew presentation-form (U+FB1D–FB4F) or U+FFFD code points in the text layer | BLOCKING |
| G2 | On every line with Hebrew, each visual numeric token (glyphs sorted by x; edge separators stripped; %, $ and ₪ kept) occurs in the line's logical text. Catches a reversed decimal | BLOCKING |
| G3 | On every Hebrew line with balanced brackets, the glyph shapes, read from the render, pair as `( … )` left→right. Code points cannot show mirroring | BLOCKING |
| C1 | Stress c1: 17 cases × {inline, paragraph}. The visual tokens equal the expected list, whole token: decimals, %, two date formats, ranges (both orders accepted), ₪, $, thousands, parentheses, ratio, mixed `\EN`, version, time. The logical text contains the source token. Brackets are checked by shape | BLOCKING / MAJOR (logical) |
| C2 | Stress c2: 22 letters and 5 finals present with correct code points; every test word is found by `search_for` in logical order. A reversed or absent word fails | BLOCKING / MAJOR |
| C5 | The primary PDF contains no Hebrew code point; `main.tex`, `chapters/` and `frontmatter/` use no Hebrew or RTL command and no `bidi` class option | BLOCKING / MAJOR |

## Acceptance criteria
PASS means 0 failed BLOCKING checks and 0 failed MAJOR checks, plus the stored renders reviewed. BIDI-001 and BIDI-002 closed on stress 90/90 with CLS 0.6.1.

## Known limits
- G2 cannot catch palindromic tokens ("11", "1.1"); C1 covers those.
- The author interface is mapped in one place at the top of the stress test (`\HE`, `HEpar`, `\EN`).
- BIDI-003 (WONTFIX): extractors drop the inter-word space at each LTR/RTL boundary, because LuaTeX emits glue, not space glyphs. Phrase search across a boundary fails; search within one direction run works (C2).
- `david.ttf` must not be used: its cmap maps U+F8FF to the nun glyph (BIDI-002 root cause).

## Remediation
Fix at `bsc-bidi.sty` (direction or isolation mechanism) or in the Hebrew font choice. Never reverse digits by hand, never wrap numbers one occurrence at a time, and never convert text to images.

## Regression
Run `.venv\Scripts\python.exe -I tests/bidi/check_bidi.py --selftest`. It must print `selftest: PASS (13/13)`:
- **Must fail:**
  - the original BIDI-001 output, on G2 and on G1
  - the legacy stress build (the original David/polyglossia preamble), on C1
  - synthetic fixtures (Culmus font): a reversed decimal (G2), a PUA nun (G1), unmirrored brackets (G3), and a reversed decimal with a period (G2)
  - c5: a Hebrew command in a chapter, and a Hebrew PDF given as the primary report
- **Must pass:**
  - a synthetic correct RTL line
  - mirrored brackets
  - a sentence period to the left of a number
  - the current primary report
