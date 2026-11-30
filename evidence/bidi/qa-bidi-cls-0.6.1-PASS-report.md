# qa-bidi: PASS

mode=dev target=C:\Users\user\L05\build\L05-detector\bidi\stress-cls.pdf generated=2026-11-30T22:11:26+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| PASS | BLOCKING | G1-text-layer-codepoints |  |  | 0 private-use / presentation-form / U+FFFD glyph(s) | BIDI-002, brief §9 (correct code points, copy/search) |
| PASS | BLOCKING | G2-visual-numeric-order |  |  | 0 numeric token(s) on Hebrew lines drawn in an order absent from the logical text | BIDI-001, brief §9 c1 |
| PASS | BLOCKING | G3-bracket-mirroring |  |  | 0 Hebrew line(s) whose bracket glyph SHAPES do not pair as ( … ) left→right | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | S0-cases-found |  |  | 38/38 case ids found | tests/bidi-stress-test.tex |
| PASS | BLOCKING | C1-visual-order | 1 | c1-01i | [c1-01i] seen ['1.0']; expected ['1.0'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-01i | [c1-01i] copy/extract contains ['1.0']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-01p | [c1-01p] seen ['1.0']; expected ['1.0'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-01p | [c1-01p] copy/extract contains ['1.0']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-02i | [c1-02i] seen ['3.14']; expected ['3.14'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-02i | [c1-02i] copy/extract contains ['3.14']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-02p | [c1-02p] seen ['3.14']; expected ['3.14'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-02p | [c1-02p] copy/extract contains ['3.14']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-03i | [c1-03i] seen ['45%']; expected ['45%'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-03i | [c1-03i] copy/extract contains ['45%']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-03p | [c1-03p] seen ['45%']; expected ['45%'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-03p | [c1-03p] copy/extract contains ['45%']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-04i | [c1-04i] seen ['12.5%']; expected ['12.5%'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-04i | [c1-04i] copy/extract contains ['12.5%']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-04p | [c1-04p] seen ['12.5%']; expected ['12.5%'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-04p | [c1-04p] copy/extract contains ['12.5%']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-05i | [c1-05i] seen ['30/11/2026']; expected ['30/11/2026'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-05i | [c1-05i] copy/extract contains ['30/11/2026']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-05p | [c1-05p] seen ['30/11/2026']; expected ['30/11/2026'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-05p | [c1-05p] copy/extract contains ['30/11/2026']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-06i | [c1-06i] seen ['2026', '11', '30']; expected ['2026-11-30'] or ['2026', '11', '30'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-06i | [c1-06i] copy/extract contains ['2026-11-30']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-06p | [c1-06p] seen ['2026', '11', '30']; expected ['2026-11-30'] or ['2026', '11', '30'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-06p | [c1-06p] copy/extract contains ['2026-11-30']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-07i | [c1-07i] seen ['13', '18']; expected ['13', '18'] or ['18', '13'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-07i | [c1-07i] copy/extract contains ['13–18']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-07p | [c1-07p] seen ['13', '18']; expected ['13', '18'] or ['18', '13'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-07p | [c1-07p] copy/extract contains ['13–18']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-08i | [c1-08i] seen ['2019', '2024']; expected ['2019', '2024'] or ['2024', '2019'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-08i | [c1-08i] copy/extract contains ['2019–2024']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-08p | [c1-08p] seen ['2019', '2024']; expected ['2019', '2024'] or ['2024', '2019'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-08p | [c1-08p] copy/extract contains ['2019–2024']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-09i | [c1-09i] seen ['₪1,500']; expected ['₪1,500'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-09i | [c1-09i] copy/extract contains ['₪1,500']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-09p | [c1-09p] seen ['₪1,500']; expected ['₪1,500'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-09p | [c1-09p] copy/extract contains ['₪1,500']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-10i | [c1-10i] seen ['$2.5']; expected ['$2.5'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-10i | [c1-10i] copy/extract contains ['$2.5']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-10p | [c1-10p] seen ['$2.5']; expected ['$2.5'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-10p | [c1-10p] copy/extract contains ['$2.5']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-11i | [c1-11i] seen ['1,500']; expected ['1,500'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-11i | [c1-11i] copy/extract contains ['1,500']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-11p | [c1-11p] seen ['1,500']; expected ['1,500'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-11p | [c1-11p] copy/extract contains ['1,500']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-12i | [c1-12i] seen ['2026']; expected ['2026'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-12i | [c1-12i] copy/extract contains ['(2026)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 1 | c1-12i | [c1-12i] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | C1-visual-order | 2 | c1-12p | [c1-12p] seen ['2026']; expected ['2026'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-12p | [c1-12p] copy/extract contains ['(2026)']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-brackets | 2 | c1-12p | [c1-12p] bracket SHAPES seen left→right '()' | brief §9 parentheses (mirroring) |
| PASS | BLOCKING | C1-visual-order | 1 | c1-13i | [c1-13i] seen ['3:1']; expected ['3:1'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-13i | [c1-13i] copy/extract contains ['3:1']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-13p | [c1-13p] seen ['3:1']; expected ['3:1'] | BIDI-001, brief §9 c1 whole-token order |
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
| PASS | BLOCKING | C1-visual-order | 1 | c1-16i | [c1-16i] seen ['2.1.332']; expected ['2.1.332'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-16i | [c1-16i] copy/extract contains ['2.1.332']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-16p | [c1-16p] seen ['2.1.332']; expected ['2.1.332'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-16p | [c1-16p] copy/extract contains ['2.1.332']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 1 | c1-17i | [c1-17i] seen ['14:30']; expected ['14:30'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 1 | c1-17i | [c1-17i] copy/extract contains ['14:30']: True | brief §9 copy/search |
| PASS | BLOCKING | C1-visual-order | 2 | c1-17p | [c1-17p] seen ['14:30']; expected ['14:30'] | BIDI-001, brief §9 c1 whole-token order |
| PASS | MAJOR | C1-logical-text | 2 | c1-17p | [c1-17p] copy/extract contains ['14:30']: True | brief §9 copy/search |
| PASS | BLOCKING | C2-letters | 2 | c2-letters | [c2-letters] 22/22 code points present | BIDI-002 (22 letters + 5 finals) |
| PASS | BLOCKING | C2-letters | 2 | c2-finals | [c2-finals] 5/5 code points present | BIDI-002 (22 letters + 5 finals) |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'שלום' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'עולם' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'באנגלית' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'ספרייה' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'מחקר' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'נוער' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'רשתות' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'חברתיות' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-words | [c2-words] 'אמן' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-inline | [c2-inline] 'נוער' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-inline | [c2-inline] 'ברשת' in text layer; search_for hit: True | brief §9 searchability |
| PASS | MAJOR | C2-word-search | 2 | c2-inline | [c2-inline] 'באנגלית' in text layer; search_for hit: True | brief §9 searchability |
