# CLS changelog

All of `beyondscroll.cls` and the `bsc-*.sty` modules carry one version and date.

## [1.2.0] - 2026-12-01
Bright "Social Connect" identity and selective thematic TikZ outline icons (Bar Aluma Savti, final design contribution):
- `bsc-colors.sty`: applied Ocean Blue (`#365B9D`), Sky Blue (`#6DA8DE`), Turquoise (`#65C5C1`), Lavender (`#B3A0E4`), Ice Blue (`#EAF5FB`), and White (`#FFFFFF`), paired with Deep Ocean Ink (`#1E2D45`) for body text and high-contrast labels.
- `bsc-cover.sty` & `scripts/cover/make_cover.py`: redesigned into a light White and Ice Blue cover with generous whitespace, bold Ocean Blue title, Turquoise accent bar, and subtle Sky Blue / Turquoise / Lavender network patterns.
- `bsc-layout.sty`: added selective vector TikZ outline icons (`smartphone`, `messages`, `connections`, `mentalhealth`, `sleep`, `privacy`, `research`, `analysis`, `roadmap`, `insight`) inside chapter banners (`bsIce` on `bsOcean`) and thematic content headers without altering prose or page breaks.
- `bsc-boxes.sty`, `bsc-floats.sty`, `bsc-code.sty`, `scripts/charts/`, `figures/dbf-*.tex`, `supplementary/bidi-validation.tex`: updated all UI components, diagrams, and charts to the Social Connect palette and regenerated figures from source.

## [1.1.1] - 2026-12-01
Consistent bold heading enforcement (Bar Aluma Savti, contribution 03):
- `bsc-layout.sty`: added explicit `\sffamily\bfseries` `numberless` rules for `\section*` and `\subsection*` plus `\subsubsection` (numbered and numberless), matching chapter banners, numbered headings, and list headings.
- `bsc-boxes.sty`: explicitly wrapped box header title (`#2 \thebsbox: #4`) in `\textbf` alongside `\sffamily\bfseries` so box titles remain consistently bold in every context.
- `bsc-floats.sty`: verified `row{1}` table headers remain `\sffamily\footnotesize\bfseries` across all tables.

## [1.1.0] - 2026-12-01
Unified digital editorial color palette (Bar Aluma Savti, contribution 01):
- `bsc-colors.sty`: replaced previous palette with Digital Midnight (`#19182F`), Deep Indigo (`#5145A6`), Muted Violet (`#8661B8`), Sophisticated Magenta (`#B84D78`), Digital Cyan (`#287F92`), Soft Lavender (`#F5F3F9`), Pure White (`#FFFFFF`), and Body Text Charcoal (`#252536`).
- `bsc-cover.sty` & `scripts/cover/make_cover.py`: applied Digital Midnight upper field, Soft Lavender lower band, Deep Indigo structural typography, Muted Violet network edges, Digital Cyan node accents, and restrained Sophisticated Magenta focus rings and title rule (composition unchanged).
- `bsc-layout.sty`, `bsc-boxes.sty`, `bsc-floats.sty`, `bsc-code.sty`: updated chapter banners (Deep Indigo with Soft Lavender kicker and Muted Violet edge), section headings, page numbers, header rule, hyperlink borders, tables, editorial boxes, and code listings with WCAG AA/AAA text contrast.
- `scripts/charts/bsc_style.py`, `chart_*.py`, `figures/dbf-*.tex`, `supplementary/bidi-validation.tex`: updated visualization palette and regenerated all vector figures from source.

## [1.0.0] - 2026-11-30
Release freeze (REL-001, PRD 14). Version strings only; no feature or layout change from 0.6.1.

## [0.6.1] - 2026-11-30
- Approved author names in `config/metadata.tex`, shown on the cover and written to the PDF Author field.
- The cover no longer has an academic-year line (it repeated "BIU"); the year comes from `SOURCE_DATE_EPOCH`. `\bsAcademicYear` removed.

## [0.6.0] - 2026-11-30
Stage 2 (BiDi), built after the content stages. Fixes BIDI-001 and BIDI-002; not yet independently verified.
- New `bsc-bidi`, loaded only by the class option `bidi`: babel with `bidi=basic`, Hebrew in Libertinus Serif with `Renderer=Node`; `\HE`, `\EN`, `HEpar`.
- Mirrored brackets keep their logical character in the text layer (ActualText added at shipout).
- An en dash between digits joins them into one left-to-right unit (handbook 14.2).
- The shekel sign comes from David CLM; Libertinus has no glyph for it. `build_gates.py` allows that font only when `bsc-bidi` is loaded.
- Added packages through the explicit Provision route: `luatexbase`, `ctablestack`.
- The English report does not load any of this.

## [0.5.3] - 2026-11-30
Found by qa-typeset on the showcase. Not yet independently verified.
- A box directly under a heading added its own space, leaving more space below the heading than above.
- Floats now use the body colour instead of black.

## [0.5.2] - 2026-11-30
Found by qa-typeset on the first full integration. Not yet independently verified.
- A heading could land in the bottom quarter (p.15): the `titlesec` test ignores the space above the heading, so the threshold is now 0.28 of the text height.
- A heading after a float had less space above than below (p.11): the space around in-text floats is now 14 pt.
- Bibliography setting in `main.tex` is 8.6 pt, because 8.5 TeX pt measures 8.4 pt in the PDF, below the floor.

## [0.5.1] - 2026-11-30
- `\bsbibsize{size}{leading}{separation}`: the BIB-FIT setting, with the PRD bounds enforced as class errors.

## [0.5.0] - 2026-11-30
Stage 5: cover. Not yet independently verified (qa-img).
- `bsc-cover`: `\makecover` with original, seeded vector artwork (`scripts/cover/make_cover.py` writes `figures/cover-art.tex`); all wording from the metadata macros; no raster, no logo. Replaces the provisional cover.
- Chart pipeline: `scripts/charts/bsc_style.py` (palette read from `bsc-colors.sty`), `make_all.py`, `figures/manifest.json`; `build.ps1` fails on a stale figure or cover.

## [0.4.0] - 2026-11-30
Stage 4: components. Not yet independently verified (qa-table, qa-code).
- `bsc-boxes`: `bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk`, `bslimitation`, `bsrecommend`; word label plus drawn icon; numbered per chapter; unbreakable; taller than one third of the page is an error.
- `bsc-floats`: `bstable` (caption above, styled header row, source note below), caption style, `\bssource`, figure path, float parameters, compact lists, TikZ libraries.
- `bsc-code`: `bscode`/`pythonbox` and `\bscodefile` (quotes a project file; more than 30 lines is an error).
- `bsc-fonts`: bold mono is an emboldened copy of the single mono face.
- Added package `ninecolors` (needed by `tabularray`) through the explicit Provision route.

## [0.1.2] - 2026-11-30
Fixes for incidents CLS-001 and CLS-002 (both from `\bsplaceholder`). Awaiting independent verification.
- CLS-001: the coral rule had zero height. The block is now boxed first and the rule takes its height and depth.
- CLS-002: a colour command opened the block's vertical list, so the `[t]` box had no height and the space below a heading grew (17 to 18 pt below, 14 pt above). The paragraph is now started first and the depth is reset after the block. Heading spacing (`\titlespacing`) is unchanged: on prose it already had more space above than below.

## [0.1.1] - 2026-11-30
Fixes found by qa-typeset (Z1, Z2) and by page-image review before hand-off.
- Chapter banner now starts at the top of the text block (it was 36 pt low).
- Contents entries no longer carry link boxes.
- DOIs and URLs use the text face; mono is no longer scaled down (spans had reached 8.2 pt).
- Placeholder blocks use body size and full width.

## [0.1.0] - 2026-11-30
Stages 1 to 3 of the template. Not yet independently verified.
- `bsc-repro`: PTEX keys, dates and trailer ID suppressed, so no local paths reach the PDF.
- `bsc-colors`: the six palette tokens, single source.
- `bsc-fonts`: Libertinus Serif, Sans, Mono and Math loaded by file name; type scale; 8.5 pt floor including math sizes.
- `bsc-layout`: A4 geometry; running head and foot; 21 mm chapter banner; heading hierarchy; no headings in the bottom quarter; contents, lists and abbreviation page; executive summary; roman and arabic numbering; biblatex IEEE; hyperlinks, bookmarks, language and title metadata; `\bsplaceholder` and `\bsPlaceholder`; provisional `\makecover`.
- Not included yet, because the guarding QA Skill does not exist: boxes, tables, code listings (`qa-table`, `qa-code`), cover art (`qa-img`), BiDi layer (`qa-bidi`). Option `bidi` raises an error.
- Packages added to `config/tex-packages.txt` through the explicit route: `lualatex-math` (required by `unicode-math`; found missing by the build).
