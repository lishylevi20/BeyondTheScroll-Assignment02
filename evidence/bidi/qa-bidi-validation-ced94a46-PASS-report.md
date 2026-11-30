# qa-bidi: PASS

mode=dev target=release/bidi-validation.pdf generated=2026-11-30T22:46:26+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| PASS | BLOCKING | G1-text-layer-codepoints |  |  | 0 private-use / presentation-form / U+FFFD glyph(s) | BIDI-002, brief §9 (correct code points, copy/search) |
| PASS | BLOCKING | G2-visual-numeric-order |  |  | 0 numeric token(s) on Hebrew lines drawn in an order absent from the logical text | BIDI-001, brief §9 c1 |
| PASS | BLOCKING | G3-bracket-mirroring |  |  | 0 Hebrew line(s) whose bracket glyph SHAPES do not pair as ( … ) left→right | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | C5-primary-no-hebrew |  |  | Hebrew code points in Beyond_the_Scroll_Final_Report.pdf: none | brief §10 'primary report fully English LTR', c5 |
| PASS | MAJOR | C5-primary-source |  |  | RTL/Hebrew commands in primary sources: none | c5 primary purity |
