# C-03 committee round 1: L05-production (design, LuaLaTeX, dataviz, architecture, publishing)

AI-generated expert perspective, written without reading other members' papers. AC = acceptance criterion; V = verification. Probes: `build/L05-production/fontprobe.py`, `committee_probe.py` (small documents only; no CLS).

## (a) Fonts (D-013, D-022)
**Found** with `kpsewhich` and a file listing (`fc-list` not run): Libertinus Serif/Sans/Mono/Math, Culmus (David, FrankRuehl, Simple, Miriam), Source Serif 4, Source Sans 3, IBM Plex Serif, TeX Gyre Pagella, DejaVu Sans. No result for Noto Hebrew, IBM Plex Sans Hebrew, Heebo or Alef.
**Static probe:** Libertinus Serif/Sans = Latin 95/95, Hebrew 27/27, default lining, equal-width digits, `lnum`+`tnum`, OFL. Source families have no Hebrew. David CLM digits are not equal-width.
**Round-trip probe** (27 forms + BIDI-002 words, forced RTL, character multiset): Node renderer 7/7 faces pass (Libertinus Serif R/B/I, Sans R/B, David CLM, FrankRuehl CLM), 0 private-use. HarfBuzz: 6/7; **Libertinus Serif Regular extracts ayin U+05E2 as U+FB20**.
**Proposal:** one superfamily: Libertinus Serif (body), Sans (heads, tables, charts), Math, Mono (code, LTR only; no Hebrew). Hebrew = Libertinus with `Renderer=Node`, set explicitly. Fallback: FrankRuehl CLM (licence not verified: field empty).
- AC: extracted Hebrew equals source for every face used, 0 code points in U+E000–F8FF or U+FB1D–FB4F. V: Detector round-trip with `BIDI-001-output.pdf` as failing control.
- AC: only listed families embedded, no system fonts; lining tabular figures in tables. V: `pdffonts` allow-list + digit x-advance check.
- **Not tested:** visual glyph order, polyglossia/babel integration, niqqud. BIDI-001/002 stay OPEN.
- **Correction (after round 1):** my own `kpsewhich` probe auto-installed these packages under AutoInstall=1 (traced by L05-master; confirmed in MiKTeX `kpsewhich.log`, from 10:55:45). "Found" therefore means *installable and now installed*, not pre-installed. This breached the adopted PR-3 rule (explicit, logged installs); registered as ENV-001. The earlier "installer unknown / no install log" statement was wrong.

## (b) CLS architecture
`beyondscroll.cls` (root, options `english`|`bidi`) + `bsc-colors`, `bsc-fonts`, `bsc-layout`, `bsc-boxes`, `bsc-floats`, `bsc-bidi` (loaded only on `bidi`), `bsc-repro` `.sty`. One readable command help file.
**Versioning:** SemVer; every file's `\Provides…` carries the same date and version; `CHANGELOG.md` top entry matches; 0.1–0.6 for the six build stages, 1.0.0 at freeze. AC/V: qa-cls-version fails on any mismatch (planted-mismatch test).

| Component | Interface | No-split rule |
|---|---|---|
| Insight, key finding, method note, risk, recommendation | `bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk`, `bsrecommend` (tcolorbox, text label + icon, not colour alone) | non-breakable; ≤ 1/3 page |
| Source note | `\bssource{key}` inside float/box | moves with parent |
| Tables | `bstable` (booktabs/tabularray, caption above, source below) | float; no longtable |
| Math | amsmath + unicode-math, numbered | no break in display |
| Code | `bscode` (listings, no shell-escape) | boxed; ≤ 30 lines |
| Headings | chapter on new page; `needspace` 0.25 text height | none stranded in bottom quarter |

AC: no `\definecolor`, `\setmainfont`, `\vspace`, `\newpage` in `chapters/`/`frontmatter/`; each box starts and ends on one page. V: source lint; begin/end labels compared in `.aux`; render review.

## (c) Geometry, type, furniture, colour
- A4 one-sided; left/right 25 mm, top/bottom 24 mm (text 160 × 249 mm). D-005: keep 2.5 cm sides and 11 pt; leading 15.5 pt instead of 1.5 spacing (density; editorial design).
- Scale (size/leading, pt): body 11/15.5; table 9.5/12; caption, source, bibliography 9.5/12; running head/foot 8.5; H1 Sans Bold 20/24; H2 13.5/17; H3 11.5/15; cover title 32/38. **Floor 8.5 pt, chart text included.** Fixed bounds (T-207): leading 15–16 pt, parskip 4–7 pt.
- Header: short title left, chapter right, teal rule. Footer: page number outer edge. Cover unnumbered; pages 2–4 roman; arabic from page 5 (HB-01). Banner: CLS TikZ band ≤ 22 mm atop each chapter's first page; no standalone opener pages.
- Colour (measured contrast on white): Navy 16.3 = headings, banner; Charcoal 12.9 = body; Deep Teal 3.7 = rules, borders, chart series, text only ≥ 18 pt or ≥ 14 pt bold; Bright Teal 2.0 and Coral 1.9 = fills/accents, **never text on light** (on Navy 8.0 / 8.7); Ivory = box fill (Charcoal 11.5).
- AC: text contrast ≥ 4.5:1 (large ≥ 3:1); 0 overfull > 1 pt. V: span colour/size scan (PyMuPDF), log parser.

## (d) Charts (data only from verified `data/*.csv`)
| Pages | Visual |
|---|---|
| 5–6 | usage-context dot/bar chart, only if a verified series exists |
| 7–10 | evidence map: study design × outcome (counts from our source table) |
| 11–14 | effect-size dot/interval plot; usage bar; diverging benefit/harm bar |
| 15–16 | comparison table (no chart) |
| 17–18 | weighted-score bar + weight-sensitivity dot plot (**illustrative**) |
| 19–20 | TikZ framework and architecture diagrams (no numbers) |
| 21–22 | Gantt (planned, illustrative); risk matrix |

`scripts/charts/bsc_style.py` reads hex values from `bsc-colors.sty` (one source), loads Libertinus Sans from the TeX tree, `pdf.fonttype=42`, fixed metadata, final size. `save(fig, id, *, illustrative: bool)` has **no default** and draws the label itself. `figures/manifest.json` (DR-4): id, CSV, script, style hashes → figure hash, illustrative flag, provenance path.
AC: build fails on manifest mismatch, missing CSV/provenance, or a figure without the flag; no hex literals in chart scripts. V: planted stale-figure and planted-hex tests.
**Master to settle:** RR-5 bans numeric scores in the Framework; confirm the weighted decision matrix (§5) is outside that ban.

## (e) Cover
Original network of nodes, concentric "attention" rings and a few coral human links. A seeded Python script emits explicit TikZ coordinates; title is live text on Navy. AC: no raster on page 1; two generations hash-identical; title contrast ≥ 7:1. V: `pdfimages -list -f 1 -l 1`, hashes, contrast scan.

## (f) Build and reproducibility (PR-5, DR-3)
`scripts/build.ps1`: lock (PID + start time) → preflight (versions, fonts) → charts/manifest → lualatex → biber → lualatex ×2 → gates → report. `bsc-repro` + environment: `SOURCE_DATE_EPOCH` from a tracked constant, `FORCE_SOURCE_DATE=1`, `suppressoptionalinfo`, fixed metadata. AutoInstall = 0 for release; package list recorded.
**Probe:** two same-folder rebuilds of a one-font text document were byte-identical; no `Users` path or PTEX filename after decompression. Hyperref, TikZ, biber, images and cross-folder builds **untested**.
- AC: two builds from two fresh local clones in different folders give equal SHA-256. V: `scripts/repro.ps1`, log in `evidence/repro/`.
- AC: no `Users\`, `Users/`, `@`, user names or PTEX keys in decompressed PDF and metadata (a legitimate `@` from a source needs an allow-list entry). V: scan with planted-path negative test.
- AC: log has no `!`, undefined refs/cites; pages = 25, all A4. V: gate script, `pdfinfo`.

## (g) 25-page feasibility: **FEASIBLE with conditions**
Density probe: 533 words/full page at 11/15.5 with 22 mm sides; scaled to 160 mm ≈ **510** (estimate; plain prose, no headings). Working figure for prose area: 450.

| Pages | Part | Floats / boxes | Est. page share of floats | Words |
|---|---|---|---|---|
| 1 | cover | 1 art | 1.0 | title only |
| 2 | exec summary | – | 0 | 250–350 + keywords |
| 3 | TOC | – | – | ≤ 45 lines |
| 4 | LOF, LOT, abbreviations | – | – | ≤ 45 lines |
| 5–6 | introduction | 1 fig, 1 box | 0.5 | ~650 |
| 7–10 | literature | 1 fig, 1 table, 2 boxes | 1.2 | ~1,250 |
| 11–14 | impacts | 3 fig, 1 table, 2 boxes | 1.7 | ~1,000 |
| 15–16 | solutions | 1 table | 0.5 | ~650 |
| 17–18 | decision | 2 tables, 1 fig, 1 equation | 1.1 | ~400 |
| 19–20 | framework | 2 diagrams, 1 box | 1.1 | ~400 |
| 21–22 | roadmap | WBS, RACI, Gantt, risk | 1.5 | ~200 |
| 23 | conclusions | 1 box | 0.2 | ~350 |
| 24–25 | bibliography | – | – | ~30–36 entries (estimate) |

Body ≈ 4,900 words. Conditions: (1) pp. 21–22 is **at risk**: merge WBS into RACI (3 floats) or move ~0.3 page from pp. 7–10; (2) TOC depth 3 must fit one page (≤ ~40 entries); (3) bibliography capped at what two pages hold, measured in the first skeleton build; (4) per-part word budgets in PLAN, no spacing hacks.
AC: each part starts and ends on its budgeted pages; total 25; no non-final page of a part under 75 % filled. V: label page-span report each build; fill-ratio scan.
