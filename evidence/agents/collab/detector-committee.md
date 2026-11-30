# C-04: Expert committee position of L05-detector

Perspectives: independent QA · critical research review · adversarial evaluation · accessibility · BiDi · lecturer-requirement verification. Written independently: no other member's paper was read. Sources: digest `docs/LECTURER_REQUIREMENTS.md`, matrix `docs/REQUIREMENTS_TRACEABILITY.md` (state 2026-11-30), A p.2 rendered and read visually, `prompts/03…` §4–§12. Each recommendation is written as an **acceptance criterion (AC)** with its **verification method (VM)**.

## (a) Lecturer requirements MISSING or MIS-STATED in the matrix

| # | Source | Gap | Proposed fix to the matrix |
|---|---|---|---|
| a1 | M p.37 §11.9 | **Missing (M, safety):** destructive, publishing or paying commands always wait for a human; passwords never go on a command line. MA-05 covers only "message ≠ approval" and heavy jobs. | New MA-08. AC: zero `git push`/`gh` publish/credential arguments in any transcript without a user-turn approval. VM: transcript grep by the detector. |
| a2 | B p.32 (Table 11.1) | **Missing:** equations numbered; SI units. HB-05 lists only font, spacing and margins. | Extend HB-05. AC: every display equation is numbered, and units use `siunitx` or SI symbols. VM: qa-typeset grep for unnumbered display math. |
| a3 | B p.36–40 (ch.12) | **Missing:** coloured boxes for definition, example and warning; tables with a coloured header row. HB-12 covers only pagination. | New HB-14, verified by render inspection (qa-table, qa-super). |
| a4 | B p.76–79 (ch.19) | **Mis-stated:** the handbook's nine QA families include **cover** and **references**. None of the 8 Skills owns them, and the sign-off checklist's "another person read the abstract and understood it" has no human gate. | Map cover → qa-img and references → qa-super (biber log + DOI re-resolution). Add a human-gate row: AC is one named human reader's sign-off in `qa/reports/`. |
| a5 | B ch.15 p.63 | **Under-stated:** the template checklist "two document types compile from one template" is the natural evidence for DOC-P6, but HB-09 only says "checklist". | Make it an explicit row. AC: `main.tex` and `supplementary/*.tex` both compile with zero `!` lines from the same CLS version (same `\ProvidesClass` string). |
| a6 | B ch.15 vs A p.5 | **Contradiction:** "year from the compile date" (B ch.15) conflicts with an identical rebuild (WF-06, A p.5). | Decision needed. Proposed: the year comes from `SOURCE_DATE_EPOCH`. AC: two clean builds on different days give the same SHA-256. |
| a7 | A p.5 (Tips) | **Mis-classified:** WF-07 (compile sequence) is M, but its source is the Tips box, which makes it E. The M duty in the "Important!" box is *all working files present, so a re-run gives an identical PDF*. Also missing (E): "run lualatex repeatedly" and "use qa-super early". | Re-class WF-07 as E (behaviour unchanged). Link WF-06 to SUB-02. AC: a **clean clone** builds the identical PDF. |
| a8 | A p.2 | **Omitted:** the length alternative "15 pages Hebrew + English mixed". | Record it in DOC-01 as a declined option (relevant to c4). |
| a9 | M p.35–36 | **Stale:** MA-02 and MA-03 are still PLANNED, and MA-03 names `.claude/skills/mesh-check`. The Skill is `agent-connectivity`, and the mesh has been run. | Update the implementation path, evidence and status. |

## (b) Accessibility: palette contrast (computed, `tests/a11y/palette_contrast.py` → `evidence/a11y/palette-contrast.txt`)
The script's own maths passes its negative control (#767676 = 4.54 pass, #777777 = 4.48 fail). Ratios for the relevant pairs:

| Foreground / background | Ratio | WCAG verdict | Allowed use |
|---|---|---|---|
| Charcoal / Ivory · Charcoal / White | 11.54 · 12.90 | AAA | body text |
| Navy / Ivory · Navy / White | 14.56 · 16.27 | AAA | headings, body text, table header text inverted on Navy |
| Bright Teal · Coral / Navy | 8.00 · 8.73 | AAA | accent text on Navy banners and cover |
| **Deep Teal / White · Deep Teal / Ivory** | **3.74 · 3.35** | **fails AA for normal text** | headings ≥ 14 pt bold or ≥ 18 pt, rules and graphics only |
| **White / Deep Teal** (banner text) | 3.74 | fails AA for normal text | only ≥ 14 pt bold |
| **Navy / Deep Teal** | 4.34 | fails AA for normal text | not for body text |
| **Bright Teal · Coral / White or Ivory** | 1.67–2.03 | **fails even 3:1 for graphics (WCAG 1.4.11)** | fills behind dark labels only, never as lines, text or sole series colour |
| **Bright Teal vs Coral** | 1.09 | near-identical luminance | must not be the only distinction between two chart series (greyscale print, colour-vision deficiency) |

**Accessibility ACs:**
- **A1:** every text/background pair used in the CLS is ≥ 4.5:1, or ≥ 3:1 for text ≥ 14 pt bold or ≥ 18 pt. VM: the script parses the CLS colour tokens and usage pairs (TODO once the CLS exists) and fails on violations.
- **A2:** every chart line, marker or bar against its background is ≥ 3:1, and series are also distinguished by marker, dash or direct label. VM: qa-img checks the chart-style module plus a greyscale render.
- **A3:** body text is ≥ 10 pt and captions and tables ≥ 8 pt in the PDF. VM: `pdffonts` and span sizes from `scripts/pdf_spans.py`.
- **A4:** the PDF is tagged with a document language (`en`), title metadata and bookmarks. Figures carry alt text where the CLS supports it (LuaLaTeX tagging is immature, so this is a SHOULD). VM: `pdfinfo` and the PyMuPDF outline.
- **A5:** links are distinguishable without colour alone. VM: render inspection.

## (c) BiDi acceptance criteria (supplementary PDF; DOC-07, HB-08, SK-02)
- **c1 BIDI-001 closure:** `tests/bidi/regression-numerics.tex` (detector, written **before** the fix) places decimals (1.0, 3.14), ranges (10–20), percentages, currency, dates (30/11/2026), version strings (2.1.332), negative numbers and © inside Hebrew. It covers inline text, a paragraph, a caption, a table cell, a header/footer, a TOC entry and the cover. AC: the digits of each number have increasing x-coordinates in logical order (`pdf_spans.py`) **and** the render matches. Negative control: `evidence/bidi/BIDI-001-output.pdf` must FAIL.
- **c2 BIDI-002 closure:** all 27 letter forms (22 letters + 5 finals), in every weight used, survive PDF text extraction in round trip. AC: no code point in U+E000–U+F8FF. Negative control: the same BIDI-001 PDF (it contains U+F8FF) must FAIL.
- **c3 Coverage:** handbook Tables 14.2–14.3 (B p.44–51), meaning mirrored parentheses, English inside Hebrew and Hebrew inside English, RTL table column order, lists, footnotes and page numbers. Each case has one test page with an expected-result note. AC: every case PASS. VM: qa-bidi geometry and text-layer checks plus a visual check at 150 dpi.
- **c4 Caveat (must be stated in PRD and README):** the excellence item "Full BiDi, Hebrew + English" sits in the *Design* row of the deliverable's Table 1 (A p.2). The primary PDF is English-only, so the supplementary PDF proves the CLS **capability**, not that the submitted document is bilingual. Status must read "PARTIAL: capability demonstrated", never "met". The lecturer's own bilingual route was the 15-page mixed document (a8), and the project declined it.

## (d) Schedule and gate criteria for the 8 QA Skills (WF-02, SK-00…08, PROC-P2)
Common gate for each Skill: `.claude/skills/qa-<x>/SKILL.md` + script in `tests/<x>/` + one **planted-defect fixture that must FAIL** + one clean fixture that must PASS + a run log in `qa/reports/`. Owner: detector. Each Skill is built **before** the first artefact it guards, never after it.

| Skill | Due by | Planted negative fixture |
|---|---|---|
| qa-infra | now (repo exists) | `PRD.md` missing; a git-ignored file tracked |
| qa-cls-version | CLS stage 1 | `\ProvidesClass` version ≠ `CHANGELOG.md` head |
| qa-typeset | CLS stage 1 | overfull hbox > 1 pt; a heading in the bottom quarter; page count ≠ 25 |
| qa-bidi | CLS stage 2, **before** the BIDI fixes | BIDI-001/002 PDFs (c1, c2) |
| qa-table / qa-code / qa-img | CLS stage 4, first table, listing or chart | column order swapped / pythonbox overflow / figure without `\ref` or caption, chart lacking provenance |
| qa-super | once ≥ 3 Skills exist; final gate | aggregates the others; fails if any child fails or any Skill lacks a negative fixture. Also covers references (a4) |

## (e) 25-page gate: risks and verdict on the §9 allocation
§9 sums to exactly 25 (4 + 2 + 4 + 4 + 2 + 2 + 2 + 2 + 1 + 2). D-006 is decided, and the residual risk that a grader counts only body pages has been accepted by the student. **Verdict: ACCEPT WITH CONDITIONS.**
- **e1 Fragility:** every chapter starts a new page (B p.78), and every chapter has a 1–4 page budget, so any under-run creates a near-empty page and any over-run shifts every later page. AC: the build reports each chapter's page span from labels, and the span equals the budget. The last page of each chapter is ≥ 60 % filled. VM: qa-typeset (label spans + text-block fill).
- **e2 Overload:** pp. 21–22 hold WBS + RACI + Gantt + risk register (four dense artefacts), and pp. 19–20 hold the framework + architecture + privacy. The risk is the unreadable density that §9 forbids. AC: at most 2 floats per page, and A3 holds. Proposal: merge WBS into the Gantt chart.
- **e3 Missing content:** no explicit **literature-search method** (databases, dates, inclusion rules) despite the integrity rules (RR-1/2/6, DR-1/2). AC: half a page inside pp. 7–10.
- **e4 Bibliography:** 2 pages fixed in advance. AC: the entry count is planned so that page 25 is ≥ 60 % filled (≈ 25–35 IEEE entries at the CLS bibliography size). This must be checked at the first full build.
- **e5 Fitting rule:** fitting only through the content budget, within the CLS bounds already adopted in the PR-4 decision. AC: zero `\vspace`/`\enlargethispage`/`\newpage` in `chapters/`. VM: grep in qa-typeset.

## (f) Adversarial critique of the Digital Balance Framework (DOC-P3, §5)
- **f1 Surveillance by design:** "Awareness" needs usage logging of minors, and "Support" invites parental dashboards. AC: the architecture figure shows **no raw usage data leaving the device** by default, no third-party or parental content view, and adolescent-controlled sharing only. Any data flow is labelled with purpose and retention. VM: detector review of the data-flow figure against this list.
- **f2 Internal contradiction:** "Personalization" is itself an algorithmic recommender, the mechanism the report criticises. AC: the layer is opt-in, explainable ("why am I seeing this") and has no engagement-maximising objective, all stated in the text. Otherwise the layer is dropped.
- **f3 Clinical inference:** routing to "appropriate support" from behaviour amounts to unsupported mental-health classification. AC: **no inference of mental-health state.** Support is user-initiated signposting only.
- **f4 Validation veneer:** a weighted matrix and a sensitivity analysis look empirical. AC: weights are labelled "author-assigned", with a rationale per weight. The sensitivity analysis is described as rank robustness only. The matrix scores **design alternatives, never adolescents**. The words score/index/threshold/risk level/validated/proven/effective/reduces do not appear for the framework (lexicon from the RR-5 decision). A disclaimer box sits on the framework's first page. VM: lexicon lint with a negative fixture.
- **f5 Unsupported legal claims:** age assurance and data-protection obligations (e.g. GDPR, COPPA, UK Age Appropriate Design Code) **must be verified and cited by research before mention.** Nothing about them is asserted from memory. AC: every legal statement has a `SOURCE_VERIFICATION.md` row.
- **f6 Traceability:** AC: every framework component cites ≥ 1 verified evidence row or is labelled "design assumption". VM: detector cross-check.

## Resource note
All checks above are scripts with fixtures, run per stage. No repeated full-PDF manual reviews except the final page-by-page sign-off (B p.79).
