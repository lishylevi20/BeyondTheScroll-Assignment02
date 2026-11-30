---
name: qa-typeset
description: Lecturer QA Skill "qa-typeset" (A p.4 Table 2) for "Beyond the Scroll". Use after every build of the report, the showcase or the BiDi validation PDF, before every gate, and when asked about compilation warnings (errors, missing characters, undefined references, reruns, overfull boxes), page count against config/page-budget.json, the PRD §10 fill rule, headings in the bottom quarter, split boxes, spacing hacks in chapters, font size, colour contrast, font embedding, text outside the margins, bookmarks, PDF metadata, or local paths and e-mails leaking into the PDF. Executable: tests/typeset/check_typeset.py.
---
# qa-typeset: log, pagination, fill, layout, legibility, fonts, metadata, PDF privacy

**Owner:** L05-detector. **Fixer for its findings:**
- CLS, layout and fonts: L05-production.
- Chapter text, such as a spacing hack in a chapter: L05-research.

Fixes follow the `qa-fixer` Skill and are made at the mechanism, never by `\vspace` in a chapter.

**Lecturer family:** typesetting (B p.78–79). **Requirements:** SK-06, DOC-01, DOC-04, DOC-P1, DOC-P7 (A1 contrast, A3 size, A4 bookmarks/metadata), HB-05, HB-12, REP-P1, PRD §10, §13, §14, §21 and §24, D-006, D-033 (BIB-FIT). This Skill includes T-407 (span size and contrast) and T-613 (PDF privacy and metadata).

## Inputs
- `--pdf` (required). Use `--log` for the matching `.log`; in release mode the log is mandatory.
- `--doc report|showcase|bidi`. Only `report` applies the page budget.
- `--mode dev|release`. The page count, per-part spans and fill thresholds are enforced only in release (BLOCKING/MAJOR); in dev they are INFO.
- `--budget` (default `config/page-budget.json`: `total` plus `parts[{id,title,pages,first}]`), and `--root` for the source lint.
- Options:
  - `--font-allow` (default Libertinus only)
  - `--lang en`
  - `--cover-pages 1`
  - `--bib-deviation`, only when an HB-12 deviation for the last bibliography page is recorded in `docs/DECISION_LOG.md`

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/typeset/check_typeset.py --pdf build/main.pdf --log build/main.log --doc report --mode dev`. Use `--mode release` for a release candidate. Repeat with `--doc showcase` and `--doc bidi --lang he` (or `en`, matching the document) for the other PDFs.
2. Read `qa/out/qa-typeset/report.md`. Each FAIL row gives the page, the text excerpt and the rule.
3. **Visual inspection, which the script cannot replace:**
   - Render each page with `pdftoppm -r 110 -png <pdf> build/L05-detector/png/p`.
   - View every page and check these items from the brief §12 checklist:
     - cover composition
     - hierarchy
     - widows and orphans
     - rivers
     - uneven gaps
     - clipped figures
     - colour use
     - header and footer content
     - page-number continuity
   - Save the PNG of every page that has a finding as `evidence/qa/<date>-<doc>-p<N>.png`. Cite the page number and the exact text.
4. Register every FAIL as an incident (`qa-detector` Skill, step REGISTER). One incident covers one mechanism, not one occurrence.

## Executable checks
| ID | Check | Severity |
|---|---|---|
| L1 | No log line starts with `!` | BLOCKING |
| L2 | No `Missing character: There is no …` | BLOCKING |
| L3 | No undefined reference or citation | BLOCKING |
| L4 | No rerun request (`Label(s) may have changed`, `Rerun to get`, `Please (re)run Biber`) | BLOCKING |
| L5 | No multiply defined label | MAJOR |
| L6 | No overfull box > 1 pt | MAJOR / BLOCKING in release |
| L7 | No font-shape substitution warnings | MAJOR |
| P1 | Every page is A4 | MAJOR |
| P2 | The PDF has bookmarks | MAJOR |
| P3 | Report: page count equals `budget.total` | INFO dev / BLOCKING release |
| P4 | Report: each part's level-1 bookmark spans exactly its budgeted pages | INFO dev / BLOCKING release |
| F1 | Report, release: chapter pages are ≥ 75 % filled and a chapter's last page ≥ 60 % (PRD §10). Fill = (lowest content y − text-block top) ÷ text-block height; furniture is excluded | MAJOR |
| F2 | Last bibliography page ≥ 50 % filled (D-033 BIB-FIT) | INFO dev / MAJOR release / MINOR with `--bib-deviation` |
| F3 | No body page below 25 % filled; the document's last page is exempt in dev | MINOR dev / MAJOR release |
| H1 | No level 1–3 heading (from bookmarks) starts in the bottom quarter of the text block | MAJOR |
| S1 | No `breakable` tcolorbox in the CLS, modules or chapters | MAJOR |
| S2 | No same-colour box reaching the end of one page and continuing at the top of the next | MAJOR |
| K1 | No `\vspace`, `\vskip`, `\newpage`, `\pagebreak`, `\enlargethispage`, `\definecolor`, `\setmainfont`, `\fontsize` or hard-coded colour in `chapters/` and `frontmatter/`; `\clearpage` is MINOR | MAJOR |
| Z1 | The dominant (body) text size is ≥ 10 pt | MAJOR |
| Z2 | No span below 8.5 pt | MAJOR |
| C1 | Every span meets WCAG 2.x contrast against the filled shape beneath it: 4.5:1, or 3:1 for ≥ 18 pt or ≥ 14 pt bold | MAJOR |
| O1 | No span outside the page | BLOCKING |
| O2 | No non-furniture span outside the inferred text block (± 3 pt) | MAJOR |
| G1 | No U+FFFD or private-use code points in extracted text | MAJOR |
| R1 | No `??` in the text | MAJOR |
| E1 | All fonts are embedded | BLOCKING |
| E2 | No Type3 fonts | MAJOR |
| E3 | Every font matches the allow-list | MAJOR |
| M1 | Title metadata is set | MAJOR |
| M2 | Catalog `/Lang` matches `--lang` | MAJOR |
| M3 | No Windows or home paths, `PTEX.*` keys, or non-allow-listed e-mails in any PDF object or non-font stream | BLOCKING |

## Acceptance criteria
- PASS means 0 failed BLOCKING checks and 0 failed MAJOR checks.
- Release gate (PRD §24): `--mode release` passes for the report, and dev or release passes for the showcase and the BiDi document.
- The visual inspection log in `evidence/qa/` lists every page as viewed.

## Severity
- BLOCKING: the PDF is wrong or unsafe to publish (errors, missing glyphs, unresolved references, leaked paths, off-page text, non-embedded fonts, wrong page count at release).
- MAJOR: a visible layout or legibility defect, or a rule from HB-12 or PRD §10 broken.
- MINOR: cosmetic.
- INFO: reported only.

## Evidence
- The report is `qa/out/qa-typeset/report.{md,json}`.
- Gate copies go in `evidence/qa/<date>-qa-typeset-<doc>-<mode>.md`, with page PNGs beside them.

## Known limits (state them in a verdict; do not hide them)
- Unless `--text-block x0,y0,x1,y1` (pt, taken from the CLS geometry) is given, the text block is inferred:
  - top: the highest first content line on any body page;
  - bottom: the lowest content line, or the footer mirrored from the header gap on short draft pages;
  - left/right: the 5th and 95th percentiles of wide lines.

  Running headers and footers are lines in the top or bottom 7.5 % band that repeat on at least 2 pages with the same text (digits masked), or short lines at the same y on at least max(3, half) of the body pages. The `F0-geometry` row states the block used and its source; compare it with `bsc-layout.sty` before trusting O2, H1 or F1. Two detector false positives on CLS 0.1.1 were fixed this way: O2 with a right edge of 501 instead of 524, and H1 on p.11.
- A page whose layout differs on purpose (cover, part pages) must be excluded with `--cover-pages` or judged visually.
- Contrast uses the topmost filled vector shape under the span's centre. Text over raster images is assumed to be on white; check it visually under qa-img.
- S2 is a heuristic. Two separate boxes of the same colour at a page break also trigger it; confirm visually.

## Remediation (at the mechanism)
- Layout, spacing and fill: CLS or page-budget change by L05-production, or a content change by L05-research. Never use `\vspace` in a chapter (K1).
- Contrast or size: palette or style in the CLS.
- Metadata and privacy: `hyperref`/`pdfmeta` set in the CLS, `\pdfvariable suppressoptionalinfo` / `SOURCE_DATE_EPOCH` in the build.

## Regression
Run `.venv\Scripts\python.exe -I tests/typeset/check_typeset.py --selftest`. It must print `selftest: PASS (25/25)`. The fixtures are PDFs built with PyMuPDF and Libertinus in `build/L05-detector/selftest-typeset/`.
- **Must pass:**
  - the clean fixture, in dev and in release
  - a 30 % last chapter page in dev
  - a "realistic" fixture: running header whose text varies per page, short skeleton pages, and a dense contents page whose leaders end 23 pt short. It guards against the CLS-0.1.1 false positives; the old "most common edge" rule inferred 500 pt on it, the current rule 523 pt
- **Must fail on the named check (21 planted defects):**
  - 6 planted logs (L1–L6)
  - non-A4 page (P1)
  - 6 pt span (Z2)
  - grey text (C1)
  - white 11 pt on Deep Teal (C1)
  - margin overflow (O2)
  - local path in metadata (M3)
  - no bookmarks (P2)
  - no `/Lang` (M2)
  - bottom-quarter heading (H1)
  - `??` (R1)
  - split box (S2)
  - Base-14 non-embedded font (E1)
  - 30 % last page in release (F1)
  - page count ≠ budget (P3)
  - `\vspace` in a chapter (K1)
