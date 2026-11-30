# qa-bidi: FAIL

mode=dev target=C:\Users\user\L05\build\L05-detector\selftest-bidi\legacy\stress-legacy.pdf generated=2026-11-30T22:10:33+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| FAIL | BLOCKING | G1-text-layer-codepoints | 1 |  | 13 private-use / presentation-form / U+FFFD glyph(s): p.1 U+F8FF (David); p.1 U+F8FF (David); p.1 U+F8FF (David); p.1 U+F8FF (David); p.1 U+F8FF (David); p.1 U+F8FF (David) | BIDI-002, brief §9 (correct code points, copy/search) |
| FAIL | BLOCKING | G2-visual-numeric-order | 1 |  | 36 numeric token(s) on Hebrew lines drawn in an order absent from the logical text: p.1 seen '0.1'; p.1 seen '41.3'; p.1 seen '%54'; p.1 seen '%5.21'; p.1 seen '6202/11/03'; p.1 seen '03'; p.1 seen '6202'; p.1 seen '81' | BIDI-001, brief §9 c1 |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-01i | [c1-01i] seen ['0.1']; expected ['1.0'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-01p | [c1-01p] seen ['0.1']; expected ['1.0'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-02i | [c1-02i] seen ['41.3']; expected ['3.14'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-02p | [c1-02p] seen ['41.3']; expected ['3.14'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-03i | [c1-03i] seen ['%54']; expected ['45%'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-03p | [c1-03p] seen ['%54']; expected ['45%'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-04i | [c1-04i] seen ['%5.21']; expected ['12.5%'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-04p | [c1-04p] seen ['%5.21']; expected ['12.5%'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-05i | [c1-05i] seen ['6202/11/03']; expected ['30/11/2026'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-05p | [c1-05p] seen ['6202/11/03']; expected ['30/11/2026'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-06i | [c1-06i] seen ['03', '11', '6202']; expected ['2026-11-30'] or ['2026', '11', '30'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-06p | [c1-06p] seen ['03', '11', '6202']; expected ['2026-11-30'] or ['2026', '11', '30'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-07i | [c1-07i] seen ['81', '31']; expected ['13', '18'] or ['18', '13'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-07p | [c1-07p] seen ['81', '31']; expected ['13', '18'] or ['18', '13'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-08i | [c1-08i] seen ['4202', '9102']; expected ['2019', '2024'] or ['2024', '2019'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-08p | [c1-08p] seen ['4202', '9102']; expected ['2019', '2024'] or ['2024', '2019'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-09i | [c1-09i] seen ['005,1₪']; expected ['₪1,500'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-09p | [c1-09p] seen ['005,1₪']; expected ['₪1,500'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-10i | [c1-10i] seen ['5.2$']; expected ['$2.5'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-10p | [c1-10p] seen []; expected ['$2.5'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | MAJOR | C1-logical-text | 1 | c1-10p | [c1-10p] copy/extract contains ['$2.5']: False | brief §9 copy/search |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-11i | [c1-11i] seen ['005,1']; expected ['1,500'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 2 | c1-11p | [c1-11p] seen ['005,1']; expected ['1,500'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-12i | [c1-12i] seen ['6202']; expected ['2026'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 2 | c1-12p | [c1-12p] seen ['6202']; expected ['2026'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-13i | [c1-13i] seen ['1:3']; expected ['3:1'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 2 | c1-13p | [c1-13p] seen ['1:3']; expected ['3:1'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-16i | [c1-16i] seen ['233.1.2']; expected ['2.1.332'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 2 | c1-16p | [c1-16p] seen ['233.1.2']; expected ['2.1.332'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 1 | c1-17i | [c1-17i] seen ['03:41']; expected ['14:30'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C1-visual-order | 2 | c1-17p | [c1-17p] seen ['03:41']; expected ['14:30'] | BIDI-001, brief §9 c1 whole-token order |
| FAIL | BLOCKING | C2-letters | 2 | c2-letters | [c2-letters] 21/22 code points present; missing U+05E0 | BIDI-002 (22 letters + 5 finals) |
| FAIL | BLOCKING | C2-word-search | 2 | c2-words | [c2-words] 'באנגלית' absent/corrupted in text layer | BIDI-002, brief §9 copy/search |
| FAIL | BLOCKING | C2-word-search | 2 | c2-words | [c2-words] 'נוער' absent/corrupted in text layer | BIDI-002, brief §9 copy/search |
| FAIL | BLOCKING | C2-word-search | 2 | c2-inline | [c2-inline] 'נוער' absent/corrupted in text layer | BIDI-002, brief §9 copy/search |
| FAIL | BLOCKING | C2-word-search | 2 | c2-inline | [c2-inline] 'באנגלית' absent/corrupted in text layer | BIDI-002, brief §9 copy/search |
| PASS | BLOCKING | G3-bracket-mirroring |  |  | 0 Hebrew line(s) whose bracket glyph SHAPES do not pair as ( … ) left→right | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | S0-cases-found |  |  | 38/38 case ids found | tests/bidi-stress-test.tex |
| PASS | MAJOR | C1-logical-text | 1 | c1-01i | [c1-01i] copy/extract contains ['1.0']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-01p | [c1-01p] copy/extract contains ['1.0']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-02i | [c1-02i] copy/extract contains ['3.14']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-02p | [c1-02p] copy/extract contains ['3.14']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-03i | [c1-03i] copy/extract contains ['45%']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-03p | [c1-03p] copy/extract contains ['45%']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-04i | [c1-04i] copy/extract contains ['12.5%']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-04p | [c1-04p] copy/extract contains ['12.5%']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-05i | [c1-05i] copy/extract contains ['30/11/2026']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-05p | [c1-05p] copy/extract contains ['30/11/2026']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-06i | [c1-06i] copy/extract contains ['2026-11-30']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-06p | [c1-06p] copy/extract contains ['2026-11-30']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-07i | [c1-07i] copy/extract contains ['13–18']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-07p | [c1-07p] copy/extract contains ['13–18']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-08i | [c1-08i] copy/extract contains ['2019–2024']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-08p | [c1-08p] copy/extract contains ['2019–2024']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-09i | [c1-09i] copy/extract contains ['₪1,500']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-09p | [c1-09p] copy/extract contains ['₪1,500']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-10i | [c1-10i] copy/extract contains ['$2.5']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-11i | [c1-11i] copy/extract contains ['1,500']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 2 | c1-11p | [c1-11p] copy/extract contains ['1,500']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-12i | [c1-12i] copy/extract contains ['(2026)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 1 | c1-12i | [c1-12i] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | MAJOR | C1-logical-text | 2 | c1-12p | [c1-12p] copy/extract contains ['(2026)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 2 | c1-12p | [c1-12p] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | MAJOR | C1-logical-text | 1 | c1-13i | [c1-13i] copy/extract contains ['3:1']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 2 | c1-13p | [c1-13p] copy/extract contains ['3:1']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-14i | [c1-14i] seen ['1.24']; expected ['1.24'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-14i | [c1-14i] copy/extract contains ['1.24']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-14p | [c1-14p] seen ['1.24']; expected ['1.24'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-14p | [c1-14p] copy/extract contains ['1.24']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-15i | [c1-15i] seen []; expected [] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-15i | [c1-15i] copy/extract contains ['(שלום עולם)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 1 | c1-15i | [c1-15i] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | C1-visual-order | 2 | c1-15p | [c1-15p] seen []; expected [] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-15p | [c1-15p] copy/extract contains ['(שלום עולם)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 2 | c1-15p | [c1-15p] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | MAJOR | C1-logical-text | 1 | c1-16i | [c1-16i] copy/extract contains ['2.1.332']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 2 | c1-16p | [c1-16p] copy/extract contains ['2.1.332']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 1 | c1-17i | [c1-17i] copy/extract contains ['14:30']: True | brief §9 copy/search |
| PASS | MAJOR | C1-logical-text | 2 | c1-17p | [c1-17p] copy/extract contains ['14:30']: True | brief §9 copy/search |
| PASS | BLOCKING | C2-letters | 2 | c2-finals | [c2-finals] 5/5 code points present | BIDI-002 (22 letters + 5 finals) |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'שלום' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'עולם' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'ספרייה' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'מחקר' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'רשתות' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'חברתיות' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'אמן' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-inline | [c2-inline] 'ברשת' in text layer; search_for hit: True | brief §9 searchability |
