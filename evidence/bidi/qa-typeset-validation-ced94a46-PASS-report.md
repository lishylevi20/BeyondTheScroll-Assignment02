# qa-typeset: PASS

mode=dev target=release\bidi-validation.pdf generated=2026-11-30T22:46:27+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| INFO | INFO | L0-log |  |  | no --log given; log checks skipped |  |
| PASS | MAJOR | P1-a4 |  |  | 10 page(s); non-A4: none | DOC-01 |
| PASS | MAJOR | P2-bookmarks |  |  | 42 bookmark(s) | DOC-P7 A4 (MUST) |
| PASS | INFO | P3-page-count |  |  | 10 pages (bidi: no page cap) |  |
| PASS | INFO | F0-geometry |  |  | [inferred] text block y 37–797 pt, x 71–524 pt; header ≤ 46, footer ≥ 797 |  |
| PASS | INFO | H1-bottom-quarter |  |  | no level-1–3 heading in the bottom quarter |  |
| PASS | INFO | H2-heading-proximity |  |  | 30 level-2/3 heading(s) measured; all closer to their own text |  |
| PASS | MAJOR | S1-breakable-lint |  |  | 'breakable' boxes in source: none | PRD §13 (boxes unbreakable), HB-12 |
| PASS | MAJOR | S2-split-box |  |  | possible boxes split across pages: none | HB-12 'no split boxes' |
| PASS | INFO | K1-spacing-hack |  |  | no manual spacing/colour/font commands in chapters, frontmatter |  |
| PASS | MAJOR | Z1-body-size |  |  | body text size 11.0 pt (≥ 10 pt) | DOC-P7 A3 |
| PASS | MAJOR | Z2-min-size |  |  | 0 span(s) below 8.5 pt | DOC-P7 A3 |
| PASS | MAJOR | C1-contrast |  |  | 0 span(s) below the WCAG threshold | DOC-P7 A1 |
| PASS | BLOCKING | O1-off-page |  |  | 0 span(s) outside the page | B p.79 'text outside margins' |
| PASS | MAJOR | O2-outside-text-block |  |  | 0 span(s) outside text block x 71–524 | brief §12 overflow/clipping |
| PASS | MAJOR | G1-bad-codepoints |  |  | 0 span(s) with U+FFFD or private-use code points | brief §12 missing glyphs / Unicode |
| PASS | MAJOR | R1-question-marks |  |  | '??' (unresolved reference marker) on pages none | DOC-04 |
| PASS | BLOCKING | E1-embedded |  |  | non-embedded fonts: none | brief §12, PDF/A practice |
| PASS | MAJOR | E2-type3 |  |  | Type3 (bitmap) fonts: none | print quality |
| PASS | MAJOR | E3-allowed-fonts |  |  | fonts outside allow-list /^(?:[A-Z]{6}\+)?(Libertinus\|DavidCLM)/: none (9 font objects) | PRD §13 (Libertinus only), D-022 |
| PASS | MAJOR | M1-title |  |  | title metadata: 'Beyond the Scroll: The Impact of Social Media on Adolescent Well-Being' | DOC-P7 A4 |
| PASS | MAJOR | M2-lang |  |  | /Lang = 'en-GB' (expected en…) | DOC-P7 A4 |
| PASS | BLOCKING | M3-pdf-privacy |  |  | PDF objects/streams contain: no paths, PTEX keys or e-mails | REP-P1, iron law 7, PRD §21 |
| PASS | INFO | M4-metadata |  |  | metadata: format='PDF 1.5', title='Beyond the Scroll: The Impact of Social ', author='Lishay Levi, Bar Aluma Savti', subject='Evidence, Risks, Opportunities, and Digi', creator='beyondscroll.cls', producer='LuaHBTeX' |  |
