# TODO: Beyond the Scroll

Atomic, traceable tasks. Owner and reviewer are always different people (Fixer ≠ verifier). A task becomes **DONE** only with linked evidence. Status values: TODO · IN PROGRESS · REVIEW · DONE · BLOCKED. The live board is `docs/TEAM_TASK_BOARD.md`; this file is the full backlog. Owner and reviewer codes: Ma = L05-master, Re = L05-research, Pr = L05-production, De = L05-detector.

## A. Completed (evidence-backed)
| ID | Req | Owner | Deliverable | Evidence | Reviewer | Status |
|---|---|---|---|---|---|---|
| T-101 | TEC-01, WF-01 | Ma | Environment audit, git repo, `.venv` | `docs/ENVIRONMENT_AUDIT.md` | De | DONE |
| T-102 | all | Ma | Requirements digest + matrix (now v2) | `docs/LECTURER_REQUIREMENTS.md`, `docs/REQUIREMENTS_TRACEABILITY.md` | De (C-04 a) | DONE |
| T-201…T-207 | MA-02/03/04, PROC-P1 | Ma/all | Team, mesh 12/12, collaboration review | `evidence/agents/PING_PONG_MATRIX.md`, `COLLABORATION_DEMO.md` | De | DONE |
| T-208 | PROC-P1 | Ma | Marker pattern `^CLAUDE.*` + self-test | `evidence/agents/T-208-verify-detector.txt` | De | DONE |
| T-303 | MA-07 | all | Committee papers C-01…C-04 + adjudication | `docs/EXPERT_COMMITTEE.md` | De | DONE |
| T-304 | TEC-06 | Ma | PRD v1.1 after red team (48 findings adjudicated) | `PRD.md`, `docs/PRD_REVIEW_HISTORY.md` | De, Re, Pr | REVIEW (focused follow-up RT-PRD1-F pending) |
| T-305 | TEC-07/08 | Ma | PLAN.md, TODO.md | these files | De | REVIEW |

## B. Phase 04: CLS stages 1–3 and core QA Skills
| ID | Req | Owner | Depends on | Deliverable | Acceptance criteria | Reviewer | Status |
|---|---|---|---|---|---|---|---|
| T-401 | SK-07, TEC-03…09 | De | — | **qa-infra** Skill + fixtures | Planted "PRD.md missing" and "ignored file tracked" both FAIL; the clean repo PASSES | Ma | TODO |
| T-402 | REP-P3 | De | — | Register ENV-001 (27 silent MiKTeX auto-installs) + regression test | Incident file (registered: `qa/incidents/ENV-001.md`); test fails on a package missing from the manifest | Ma | IN PROGRESS (registered; test pending) |
| T-403 | REP-P3, WF-06 | Pr | T-402, **D-028 (human)** | ENV-001 fix: tracked `tex-packages.txt` + font list; preflight fails on AutoInstall ≠ 0 or an unlisted package; `\listfiles` cross-check; logged `mpm --install`. (`kpsewhich --disable-installer` does **not** exist in MiKTeX 25.12) | Detector test PASS | De | TODO |
| T-404 | DOC-06, TEC-02/05, HB-09 | Pr | T-403 | **CLS stage 1 (0.1.0):** `beyondscroll.cls` + `bsc-colors`, `bsc-fonts`, `bsc-layout`; Libertinus; geometry and type scale per PRD §13 | Test page compiles with 0 `!`; `pdffonts` lists only Libertinus; lining tabular figures | De | TODO |
| T-405 | SK-08 | De | T-404 | **qa-cls-version** Skill | Planted version ≠ CHANGELOG FAILS | Ma | TODO |
| T-406 | SK-06, DOC-01, HB-12 | De | T-404 | **qa-typeset** Skill: log parser, page count, page spans, fill ratio, bottom-quarter heading, split box, spacing-hack lint | Each planted defect FAILS | Ma | TODO |
| T-407 | DOC-P7 | De | T-404 | Extend `tests/a11y/palette_contrast.py` to CLS usage pairs + span-size scan | Planted Deep-Teal body text FAILS | Ma | TODO |
| T-408 | WF-06/07, MA-05, REP-P1 | Pr | T-404 | `scripts/build.ps1` (lock with PID + start time, preflight, sequence, gates) + `bsc-repro` | Stale lock with a reused PID is detected (De test); metadata scan clean | De | TODO |
| T-409 | SK-02, HB-08 | De | T-404 | **qa-bidi** Skill + `tests/bidi/regression-numerics.tex` (c1, whole-token order) + Hebrew round-trip test (c2) + **c5** primary-report RTL-purity scan, all written **before** the fixes | c1 and c2 FAIL on `evidence/bidi/BIDI-001-output.pdf`; c5 FAILS on a planted unmarked Hebrew run | Ma | TODO |
| T-410 | DOC-07, BIDI-001 | Pr | T-409 | **CLS stage 2 (0.2.0)** `bsc-bidi`: BIDI-001 fix at the mechanism | c1 PASS; render matches | De (closes BIDI-001) | TODO |
| T-411 | DOC-07, BIDI-002 | Pr | T-409 | BIDI-002 fix: font/renderer configuration (Libertinus `Renderer=Node`; covers ayin → U+FB20) | c2 PASS: 0 private-use or presentation-form code points | De (closes BIDI-002) | TODO |
| T-412 | DOC-P6, HB-15 | Pr | T-410 | `supplementary/bidi-validation.tex`: c3 case pages (Tables 14.2–14.3) | Each case PASSES qa-bidi; compiles from the same CLS version as `main.tex` | De | TODO |
| T-413 | DOC-04, HB-01 | Pr | T-404 | **CLS stage 3 (0.3.0):** headings, banner slot, numbering, TOC level 3, front-matter numbering (roman/arabic) | Render review; TOC fits one page with 40 dummy entries | De | TODO |
| T-414 | G2/H1 | Ma | T-404 | Human review H1 of the stage-1 test page | Human feedback recorded verbatim | Human | TODO |

## C. Phase 05: CLS stages 4–6, remaining Skills, skeleton
| ID | Req | Owner | Depends on | Deliverable | Acceptance criteria | Reviewer | Status |
|---|---|---|---|---|---|---|---|
| T-501 | HB-14, DOC-02 | Pr | T-413 | **CLS stage 4 (0.4.0):** `bsc-boxes` (5 boxes), `bsc-floats` (`bstable`, captions), math, `bscode` | Boxes unbreakable; captions placed per HB-04 | De | TODO |
| T-502 | SK-03 | De | T-501 | **qa-table** Skill | Planted column swap and overwide table FAIL | Ma | TODO |
| T-503 | SK-04 | De | T-501 | **qa-code** Skill; targets the Ch. 5 listing **and** the listings in the supplementary PDF | Planted pythonbox overflow FAILS | Ma | TODO |
| T-504 | SK-05, HB-03/10, REP-P2 | De | T-505 | **qa-img** Skill (incl. the cover family) | Figure without `\ref`, stale figure and missing provenance each FAIL | Ma | TODO |
| T-505 | DOC-P5, REP-P2, DOC-P7 A2 | Pr | T-404 | `scripts/charts/bsc_style.py` + `figures/manifest.json` (hashes of CSV, script, style, `bsc-colors.sty`, fonts) | Hex values read from the CLS; `provenance` enum (data / illustrative / author_assessment) with no default; outlined light fills; greyscale-legible demo chart | De | TODO |
| T-511 | DOC-01, PRD §10 | Pr (measures) / Ma (decides) | T-510 (provisional), **T-604** (final) | **BIB-FIT decision:** measure bibliography *x* at the tight and loose bounds. Provisional fit at G4 from the estimated set size; **final fit at G6** from the final `references.bib`. Each fit = new `config/page-budget.json` version + DECISION_LOG entry. p. 25 ≥ 50 %, otherwise an explicit HB-12 deviation is recorded | Σ = 25; spans match the JSON | De | TODO |
| T-506 | DOC-05, HB-02 | Pr | T-501 | **CLS stage 5 (0.5.0):** cover (`\makecover`), header, footer, banner; seeded TikZ cover generator `scripts/cover/` | No raster on p. 1; two generations hash-identical; title contrast ≥ 7:1 | De | TODO |
| T-507 | DOC-04, HB-06 | Pr | T-506 | **CLS stage 6 (0.6.0):** biblatex-ieee styling, command help file, examples, CHANGELOG | Two document types compile (HB-15); colour-propagation test PASSES | De | TODO |
| T-508 | SK-01, HB-16 | De | ≥ 3 Skills | **qa-super** Skill (aggregation + references family: two-way IEEE, DOI re-resolution) | Fails if any child fails or any child lacks a fixture | Ma | TODO |
| T-509 | TEC-03/04 | Pr | T-507 | Modular sources: short `main.tex`, `frontmatter/*.tex`, `chapters/ch1…ch8.tex` with placeholder text sized to the PLAN §4 word budgets | `main.tex` ≤ 60 lines, no prose | De | TODO |
| T-510 | DOC-01 | Pr | T-509 | Skeleton build: exactly 25 pages, page spans = PRD §10 | qa-typeset PASS (G4); bibliography size decision recorded | De | TODO |

## D. Phase 06: research, writing, visuals (Research starts in parallel with Phase 04)
| ID | Req | Owner | Depends on | Deliverable | Acceptance criteria | Reviewer | Status |
|---|---|---|---|---|---|---|---|
| T-601 | DOC-P10 | Re | — | `SOURCE_VERIFICATION.md` schema (`design`, N, `age`, `country`, `measure`, effect, `access`, `date_searched`, `retraction_check`) + `evidence/sources/raw/` | Schema reviewed by De | De | TODO |
| T-602 | HB-06, DOC-P10 | Re | T-601 | Academic source verification (search log = Ch. 2 method) | 0 sources fail the quality bar | De (100 % re-resolution) | TODO |
| T-603 | DOC-P9 | Re | T-602 | **Flagship analysis** FP-1 (full text): design, sample, measures, findings, the authors' interpretation, critique, relevance to the DBF | `access=fulltext`; De checks it against the full text | De | TODO |
| T-604 | HB-06 | Re | T-602 | `references.bib` (IEEE) | Two-way match; biber 0 warnings | De | TODO |
| T-605 | HB-10, DOC-P5 | Re | T-602 | `data/*.csv` + provenance notes for the Ch. 2/3 charts | Every value traced to a source table or page; CSV↔source↔text match script PASSES | De | TODO |
| T-606 | DOC-P9, PRD §12 | De | T-602 | qa-super content family: causal-verb lint, lexicon lint, design-tag lint, CSV↔source↔text number match, RR-4 balance check, plus negative fixtures | Planted causal claim, "validated", empty design field and mismatched number each FAIL | Ma | TODO |
| T-613 | REP-P1, PRD §21 | De | T-506 | Privacy scans: PDF (qa-typeset) and repository (qa-infra) | Planted path and planted token FAIL | Ma | TODO |
| T-607 | DOC-P11, RR-8 | Re | T-602 | Verify the WHO safe-messaging guideline and any legal sources | Rows in `SOURCE_VERIFICATION.md` | De | TODO |
| T-608 | DOC-02, HB-01/03/07 | Re | T-510, T-603 | **Report writing**, chapters 1–8 and the executive summary, within the word budgets | Lints PASS; every figure and table referenced and interpreted; summary 250–350 words | De (red team per chapter) | TODO |
| T-609 | DOC-03, DOC-P11, SK-04 | Re + Pr | T-608 | Ch. 5 decision matrix: `data/decision_matrix.csv`, `scripts/analysis/decision_matrix.py`, numbered equation, ≤ 15-line listing (qa-code target), one sensitivity / rank-stability figure (`author_assessment`) | Scores appear only in the table; text, table and figure match; De has challenged every score | De | TODO |
| T-610 | DOC-P5, DOC-P8 | Pr | T-505, T-605 | **Python-generated charts:** evidence map (Ch. 2), per-study interval plot with no pooling and per-metric panels (Ch. 3), ≤ 1 further Ch. 3 chart **only from verified data**, Gantt (Ch. 7). No diverging benefit/harm chart | Manifest PASS; qa-img PASS; every conversion recorded in the provenance file | De | TODO |
| T-611 | DOC-P5, DOC-P11 | Pr | T-506 | **Original code-generated illustrations:** DBF layers and architecture/data-flow TikZ, Gantt with WBS codes | F1 data-flow checklist PASSES (De) | De | TODO |
| T-612 | DOC-02, HB-05 | Pr | T-608 | **Tables and mathematical notation** typeset (evidence table, comparison, matrix, RACI, risk, limitations; numbered equation) | qa-table PASS; equation numbered | De | TODO |

## E. Phase 07–09: integration, verification, release
| ID | Req | Owner | Depends on | Deliverable | Acceptance criteria | Reviewer | Status |
|---|---|---|---|---|---|---|---|
| T-701 | DOC-01 | Pr | T-608…612 | Integration build + content-only pagination tuning | Exactly 25 pages; spans = budget; fill rule holds | De | TODO |
| T-702 | WF-04 | De | each FIX | **Independent regression verification** of every fix | Every incident CLOSED or WONTFIX with a reason | Ma | TODO |
| T-703 | HB-12 | De | T-701 | **Page-by-page visual inspection** at 150 dpi | Findings cite page and text; 0 blocking findings | Ma | TODO |
| T-704 | DOC-01 | De | T-701 | **Exactly-25-page validation** (`pdfinfo` + A4 sizes) | PASS | Ma | TODO |
| T-705 | WF-06, REP-P1 | Pr | T-701 | **Clean-build reproducibility:** `scripts/repro.ps1` (two clones, two folders) + privacy scan | Equal SHA-256; scan clean | De | TODO |
| T-706 | PRD §24 | De | T-702…705 | qa-super release-candidate gate RC-n | All 11 items PASS | Ma | TODO |
| T-707 | HB-16 | Human | T-706 | **Human review** H2/H3 | Sign-off recorded verbatim | Ma | TODO |
| T-708 | TEC-09, SUB-05 | Ma | T-707 | **README visual presentation**: build steps, structure, Skills list, evidence summary, DOC-07 caveat, **genuine** screenshots | All sections present; screenshots supplied by the human | De | TODO |
| T-709 | WF-05, SUB-04 | Ma | T-707 | Freeze CLS 1.0.0; `release/*.pdf`; final commit | qa-cls-version PASS | De | TODO |
| T-710 | SUB-01, MA-08 | Ma | H4 approval | **GitHub publication and access verification** | Repo created and shared; collaborator list recorded; clean clone from GitHub builds the identical PDF | De | BLOCKED (human gate, D-008) |
