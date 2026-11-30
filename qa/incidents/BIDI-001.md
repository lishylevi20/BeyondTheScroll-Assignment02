# BIDI-001 — Decimal inside inline Hebrew renders reversed (1.0 → 0.1)

| Field | Value |
|---|---|
| Incident ID | BIDI-001 |
| Status | **CLOSED** (2026-11-30, detector, CLS 0.6.1; see "Verification (by Detector)") |
| Severity | High (factual corruption of numbers; silent) |
| Detection stage | Phase 01 toolchain smoke test (2026-11-30) |
| Detected by | Visual page render + zoomed crop (human-style inspection), confirmed by glyph-position analysis |
| Owner of permanent fix | LaTeX Production & Fixer agent (CLS) + Detector agent (qa-bidi regression) |
| Scheduled fix stage | CLS development stage + qa-bidi Skill development stage |
| Affects | Supplementary bilingual BiDi document; any English report text that embeds Hebrew |

## 1. Reproduction

Source (frozen copy): `evidence/bidi/BIDI-001-source.tex` (identical to `tests/toolchain/smoke.tex` at detection time). Offending line:

```latex
Inline Hebrew: \texthebrew{שלום עולם, גרסה 1.0} and back to English.
```

Commands (from the project root):

```powershell
$o = "build\smoke"; New-Item -ItemType Directory -Force $o | Out-Null
Push-Location tests\toolchain
lualatex -interaction=nonstopmode -halt-on-error "-output-directory=..\..\$o" smoke.tex
Copy-Item smoke.bib "..\..\$o"; Push-Location "..\..\$o"; biber smoke; Pop-Location
lualatex -interaction=nonstopmode -halt-on-error "-output-directory=..\..\$o" smoke.tex
lualatex -interaction=nonstopmode -halt-on-error "-output-directory=..\..\$o" smoke.tex
Pop-Location
pdftoppm -r 220 -png -f 1 -l 1 -x 280 -y 470 -W 1400 -H 160 build\smoke\smoke.pdf build\smoke\zoom
.venv\Scripts\python.exe -I scripts\pdf_spans.py build\smoke\smoke.pdf 1 build\smoke\spans.txt --chars
```

## 2. Configuration at detection

| Component | Version |
|---|---|
| Engine | LuaHBTeX 1.24.0 (MiKTeX 25.12), format lualatex 2026.11.4 |
| luaotfload fontloader | fontloader-2023-12-28, Context OpenType loader 3.134 |
| fontspec | 2025/09/29 v2.9g |
| polyglossia (+ gloss-hebrew.ldf) | 2026/09/11 v2.13 |
| luabidi | 2026/11/01 v1.2 (loaded by polyglossia) |
| biblatex / biber | v3.21 / 2.21 |
| Fonts | Main: Georgia; Hebrew: David (`david.ttf`, Windows 11) |
| Language setup | `\setdefaultlanguage{english}`, `\setotherlanguage{hebrew}` |

## 3. Expected vs. actual

| | Visual result (left → right on page) |
|---|---|
| Expected | `… Inline Hebrew: ,שלום עולם` / `1.0 גרסה and back to English.` (digits read 1.0) |
| Actual | `… Inline Hebrew: ,שלום עולם` / `0.1 גרסה and back to English.` (**digits read 0.1**) |

Evidence: `evidence/bidi/BIDI-001-crop-220dpi.png` (crop), `BIDI-001-page-80dpi.png` (full page), `BIDI-001-output.pdf` (actual output), `BIDI-001-pdf-spans.txt` (glyph positions), `BIDI-001-lualatex.log`.

## 4. Investigation

### Confirmed (from evidence)

1. **The logical text is correct.** The PDF text layer of the span reads `גרסה1.0` in reading order, so copy and search return `1.0`.
2. **The visual glyph order is reversed.** Per-glyph x-positions (`BIDI-001-pdf-spans.txt`, span at y=168.6, font David): `1` x0=125.37, `.` x0=122.65, `0` x0=117.83. The x-values decrease, so the digits were laid out right-to-left exactly like the Hebrew letters before them.
3. **The digits were set in the Hebrew font (David)**, not the Latin font. They were treated as part of the Hebrew run.
4. **Explicit LTR marking avoids the defect in the same build.** `\textenglish{10--20}` inside the `hebrew` environment is set in Georgia with increasing x (1 at 216.99, 0 at 221.68) and reads correctly. *Caveat:* this is a different number in a different context (environment rather than inline), so it is supporting evidence, not a controlled A/B test.
5. **The compiler emitted no relevant warning.** The log's only warnings are an unrelated biblatex note ("Language 'hebrew' not supported") and an info line.

### Hypotheses (not yet confirmed)

- **H1 (primary):** LuaTeX does not apply the Unicode Bidirectional Algorithm (UAX #9) to node lists. Inside `\texthebrew`, polyglossia/luabidi set the run direction to RTL, so European digits inherit RTL glyph progression unless they are isolated in an LTR box. Under UAX #9 the digits would form an LTR run automatically. *Test:* compile the same decimal inside `\texthebrew{… \textenglish{1.0}}` and inside a bare `hebrew` environment, then compare glyph x-order.
- **H2:** luabidi 1.2 may auto-isolate digit runs in some contexts (paragraph-level `hebrew` environment) but not in inline `\texthebrew`. This is untested, because no unwrapped number in the `hebrew` environment was compiled.
- **H3:** The behaviour may differ under babel (`babel-hebrew`, `bidi=basic`), which implements more of UAX #9 for LuaTeX. *Test:* same snippet under babel. Note that `babel-hebrew` is not installed yet; MiKTeX auto-install is now enabled.

## 5. Why a successful compilation did not detect it

- Direction is a legal typesetting decision for the engine, not an error. LuaTeX has no notion of "visually wrong", so it reports success and the log stays clean.
- The PDF **text layer stays logically correct** (`1.0`). Any QA that only extracts text (pdftotext, search, word counts, spell-check) passes. Only checks that inspect **visual order** can see it: a page render, or glyph x-coordinates.
- The output still looks like a valid number. `0.1` is a plausible value, so no glyph is missing, nothing overflows, and no box overruns.

This is why qa-bidi must test *rendered geometry*, not extracted text.

## 6. Policy and permanent correction plan

- **Forbidden:** typing the digits reversed, or hand-wrapping individual occurrences in the report text as a one-off fix. Both are banned by the lecturer's reproducibility "iron law" (assignment p.3) and handbook Prompt B3.
- **CLS fix (scheduled):** the class must provide and enforce a single number-isolation mechanism. Candidate approaches, to be decided in the CLS stage:
  (a) a class command (e.g. `\num`/`\ltr`) required for all numerics in RTL context, plus a lint that flags bare digits inside RTL runs;
  (b) automatic isolation of digit runs in RTL via a Lua callback;
  (c) switching the bilingual layer to babel `bidi=basic` if H3 is confirmed.
  The CLS version is bumped and a changelog entry added.
- **qa-bidi fix (scheduled):** an automated check that renders the regression page and verifies glyph x-order of numeric tokens (via `scripts/pdf_spans.py`). It also applies handbook B2 heuristics: final-form Hebrew letter at word start, reversed decimals, ranges and currency.

## 7. Required regression test (acceptance criteria for closing)

A dedicated test document `tests/bidi/regression-numerics.tex`, compiled with the project CLS, must render correctly, verified both automatically (glyph x-order) and visually (render). Mandatory cases, each inline (`\texthebrew`) **and** at paragraph level (`hebrew` environment):

| # | Case | Example |
|---|---|---|
| 1 | Decimal | 1.0, 0.25, 3.14 |
| 2 | Percentage | 45%, 12.5% |
| 3 | Date | 30/11/2026, 2026-11-30 |
| 4 | Range | 10–20, 2019–2024 |
| 5 | Thousands / currency | 1,500; ₪1,500; $2.5 |
| 6 | Version / ratio | v2.1.332, 3:1 |
| 7 | Mixed English phrase + number | GPT-4, LuaLaTeX 1.24 |
| 8 | Numbers in caption, table cell, header/footer, TOC entry | (structural levels per handbook §14.2) |

Closure requires the test to pass, qa-bidi to detect a deliberately broken control case (a negative test), the evidence to be stored under `evidence/bidi/`, and this file to be updated to **CLOSED** with the CLS version that fixed it.

## 8. Related

- BIDI-002 (text-layer PUA substitution for Hebrew nun, found during this investigation).
- Handbook §14.2 to §14.7 (levels of direction, troubleshooting tables, prompts B1 to B4).

## Fix (by Fixer)
L05-production, 2026-11-30, CLS 0.6.0. Not independently verified.

**Root cause (supported by the A/B result):** the legacy configuration (polyglossia with luabidi) does not apply the Unicode bidirectional algorithm to bare digits inside a right-to-left run. The detector's stress test fails with that preamble and the same body passes with the new layer.

**Fix at the class:** `bsc-bidi.sty` (option `bidi`) uses babel `bidi=basic`. Authors type numbers bare, in logical order; nothing is reversed or wrapped. An en dash is classed as a number separator so ranges read left to right (handbook 14.2). Mirrored brackets keep their logical code in the text layer through ActualText.

**Self-check:** `tests/bidi/check_bidi.py --stress`: 89 pass, 1 fail. The failure, `c1-17p` (`seen ['2:', '14:30']`), appears to be the checker's clip taking in the following heading "c2: …"; the render and the glyph positions show 14:30. Evidence: `evidence/bidi/BIDI-fix-stress-0.6.0.pdf`, `BIDI-fix-stress-p1.png`. Captions, table cells, running head, contents and cover: `release/bidi-validation.pdf`.

**Limits:** left-to-right page structure only; the `--` ligature does not form the one-unit range (use a literal en dash).

## Verification (by Detector)
L05-detector, 2026-11-30, CLS 0.6.1. Independent build of `tests/bidi-stress-test.tex` (detector-owned; not modified by others since 18:15) in `build/L05-detector/bidi/`.

| Check | Before (legacy preamble = original BIDI-001 configuration) | After (CLS 0.6.1, option `bidi`) |
|---|---|---|
| qa-bidi `--stress` (c1 17 cases × inline/paragraph, c2) | FAIL: 42 failing checks. Every bare number reversed ("0.1", "41.3", "%54", "6202/11/03", "81–31") | **PASS 90/90** |
| G2 on the original `evidence/bidi/BIDI-001-output.pdf` | FAIL: "0.1" seen for logical "1.0" | n/a (frozen evidence) |
| `release/bidi-validation.pdf` (RC3, sha256 9d0bac9c…) G1–G3 | — | **PASS** |
| Render inspection, both pages at 100 dpi | reversed, see `evidence/bidi/stress-legacy-p1.png` | correct: decimals, %, dates, ranges (whole LTR range, accepted order), ₪, $, thousands, parentheses, ratio, version, time; paragraph cases right-aligned (`stress-cls-0.6.1-p1.png`, `-p2.png`) |

**Hypothesis H2 refuted:** in the legacy build, paragraph-level `hebrew` text is reversed as well, not only inline text.

**Detector checker corrections made during verification, reported by the Fixer:**
- c1 paragraph region: the last case of a group no longer includes the following heading.
- G2: edge separators are stripped from tokens, because RTL sentence punctuation correctly sits beside a number.
- Brackets: checked by rendered glyph shape, because mirrored glyphs keep their logical code points. The legacy brackets were in fact correct (`stress-legacy-brackets-c1-12i.png`).
- Regression cases: qa-bidi `--selftest` passes 13/13.

Evidence: `evidence/bidi/qa-bidi-legacy-FAIL-report.md`, `qa-bidi-cls-0.6.1-PASS-report.md`, `qa-bidi-validation-RC3-PASS-report.md`, `stress-legacy-FAIL.pdf`, `stress-cls-0.6.1-PASS.pdf`.

**Status: CLOSED** (CLS 0.6.1).
