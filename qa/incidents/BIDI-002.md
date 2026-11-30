# BIDI-002 — Hebrew letter nun extracted as U+F8FF in PDF text layer

| Field | Value |
|---|---|
| Incident ID | BIDI-002 |
| Status | **CLOSED** (2026-11-30, detector, CLS 0.6.1; see "Verification (by Detector)") |
| Severity | Medium (visual output looks correct; copy, search and accessibility are broken) |
| Detection stage | Phase 01B, while investigating BIDI-001 |
| Scheduled fix stage | CLS development stage (font selection) + qa-bidi text-layer check |

## Confirmed

- In `evidence/bidi/BIDI-001-output.pdf`, the word באנגלית (source: `\begin{hebrew} … מילה באנגלית …`) extracts as `בא\uF8FFגלית`. The letter נ (U+05E0) is replaced by private-use code point U+F8FF in the text layer (`evidence/bidi/BIDI-001-pdf-spans.txt`, span at y=182.2).
- The glyph renders visually as נ in the page image.
- Font: David (`C:\Windows\Fonts\david.ttf`), loaded through luaotfload.

## Hypotheses (not yet confirmed)

- H1: The David glyph used for נ (possibly a contextual or alternate glyph selected by HarfBuzz/luaotfload) has no Unicode mapping in the generated ToUnicode CMap, so the loader assigns a PUA code.
- H2: The issue is font-specific. Arial or Frank Ruehl Hebrew may not exhibit it. *Test:* same word with other Hebrew fonts; inspect with `pdffonts` and the span dump.

## Why compilation did not detect it

Visual output is correct and the log reports no missing characters. Only text-layer extraction reveals it.

## Closure criteria

The CLS uses a Hebrew font and loader configuration whose text layer round-trips all 27 Hebrew letter forms (including the 5 final forms). qa-bidi includes an automated round-trip test: extracted text must equal the source string.

## Fix (by Fixer)
L05-production, 2026-11-30, CLS 0.6.0. Not independently verified.

**Fix at the class:** `bsc-bidi.sty` sets all Hebrew in Libertinus Serif with `Renderer=Node` (D-040); David is no longer used. The shekel sign alone falls back to David CLM (MiKTeX `culmus`), because Libertinus has no U+20AA.

**Root cause:** not investigated further by me. The detector's self-test notes that `david.ttf` maps U+F8FF and U+05E0 to the same glyph, which would explain the extraction; the fix removes that font.

**Self-check:** qa-bidi G1 (no private-use or presentation-form code points) and the C2 letter, final-form and word-search cases pass on the stress test; G1 passes on `release/bidi-validation.pdf`.

## Verification (by Detector)
L05-detector, 2026-11-30, CLS 0.6.1.

- **Root cause, confirmed independently with a second tool:** the `david.ttf` cmap maps both U+05E0 (נ) and U+F8FF (private use) to glyph 170 (PyMuPDF `Font.has_glyph`). Any glyph→Unicode reverse mapping may therefore pick U+F8FF. MuPDF did so in a synthetic fixture without LuaTeX, which confirms hypothesis H2: the defect is font-specific, not a loader bug.
- **Before (legacy preamble, David):** c2 FAIL. 21/22 letters were present (U+05E0 missing), and "באנגלית" and "נוער" were absent from the text layer. G1 found 13 U+F8FF glyphs.
- **After (CLS 0.6.1):**
  - c2 PASS: 22/22 letters and 5/5 finals present with correct code points.
  - All 9 words of the c2 word list and the 3 inline words are found in the text layer in logical order (`search_for` hit).
  - G1: 0 private-use, presentation-form or U+FFFD code points, in the stress test and in `release/bidi-validation.pdf`.
  - Fonts: all embedded, no Type3. Culmus David CLM is used for U+20AA only, since Libertinus lacks the glyph; accepted as a documented design choice (font allow-list widened for the BiDi document only).
- Regression: `tests/bidi/check_bidi.py --selftest`, 13/13 (synthetic PUA nun FAILs G1).

**Status: CLOSED** (CLS 0.6.1).
