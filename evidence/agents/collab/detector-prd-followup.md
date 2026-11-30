# RT-PRD1-F: Detector focused follow-up on PRD v1.1 / PLAN v1.1 / TODO / matrix v2.1

Author: L05-detector · 2026-11-30 · Scope (per RT-22): only the adjudicated items and PLAN/TODO against prompt §10–§12. No full re-read of unchanged PRD sections. Checked files: `PRD.md` v1.1, `PLAN.md` v1.1, `TODO.md`, `config/page-budget.json` v1.0, `docs/REQUIREMENTS_TRACEABILITY.md` v2.1, `docs/PRD_REVIEW_HISTORY.md`.

**Σ25, independent check:** `.venv\Scripts\python.exe -I` over `config/page-budget.json` → `sum 25 total 25 contiguous True last_page 25`. PASS.

## 1. Are the 48 adjudications reflected? (one row per adjudication row in `PRD_REVIEW_HISTORY.md`)

| Adjudication | Where checked | Verdict | Note |
|---|---|---|---|
| RT-01 + RV-P-01 + RV-R-13 (G4-BIB) | PRD l.139–144, l.300; JSON; PLAN §4; TODO T-511 | PASS (reflected) | See new issues N1–N3 |
| RT-02 + RV-R-07 (Ch. 3) | PRD l.123, l.137; PLAN §4 (1 050 words) | PASS | |
| RT-03 + RV-R-06 (Ch. 2) | PRD l.122 | PASS | |
| RT-04 + RV-R-09 (T-207 rules) | PRD l.161–165, l.303; TODO T-606 | PASS | |
| RT-05 + RV-R-08 (no diverging chart) | PRD l.220–221; TODO T-610 | PASS | |
| RT-06 + RV-P-02 (one Ch. 5 figure; provenance enum) | PRD l.125, l.220, l.227; TODO T-505/T-609 | **FAIL (minor)** | PLAN §5.4 step 2 still reads `bsc_style.save(…, illustrative=…)`, the boolean API that the enum replaced |
| RT-07 (check ownership) | PRD l.251–259; TODO T-606, T-613, T-407 | PASS | |
| RT-08 (code listing) | PRD l.125; TODO T-609 | **FAIL (minor)** | "qa-code also runs on the supplementary PDF" is missing from PRD §19 (l.247) and TODO T-503 |
| RT-09 + RV-P-09 (PA) | PRD l.265–266; PLAN H3b | PASS; the partial is justified | Condition: the MUST part relies on AutoInstall = 0, which is the pending human decision D-028. If the human declines D-028, WF-06 [M] has no compliant AC, so a fallback must be recorded |
| RV-R-01 + RT-15 (FP-1…3) | PRD l.29, l.122 | **FAIL (minor)** | TODO T-603 still says "Flagship analysis **F1**", while T-611 uses "F1 data-flow checklist" for the DBF constraint. This is the collision the rename was meant to remove |
| RV-R-02 + RT-16 (§2 wording) | PRD l.15 (grep hit "to be verified") | PASS | |
| RV-R-03 (meta-analyses allowed) | PRD l.26 | PASS | |
| RV-R-04 (evidence-link column) | PRD l.97–101 | PASS | |
| RV-R-05 (evidence alignment definition) | PRD l.107 | PASS | |
| RV-P-03 + RT-18 (fill metric) | PRD l.132 | PASS | |
| RV-P-04 (missing glyphs) | PRD l.188, l.301 | PASS | |
| RV-P-05 (manifest hashes) | PRD l.223; TODO T-505 | PASS | |
| RV-P-06 (outlined fills) | PRD l.211 | PASS | |
| RV-P-07 (whole token) | PRD l.193 | PASS | |
| RT-10 (MA-01) | PRD l.68; matrix l.80 | PASS | |
| RT-11 (PA on boxes) | PRD l.64, l.128 | PASS; the partial is justified (Ch. 8's limitations table replaces its box, per RV-R-12) | |
| RT-12 (DOC-08) | PRD l.67 | PASS | |
| RT-13 (SKILLS_INVENTORY) | PRD l.78; matrix l.56, l.74 | PASS | |
| RT-14 (DOC-03) | matrix l.15 | PASS | |
| RT-17 (provisional font; c5) | PRD l.192, l.195 | **FAIL (minor)** | c5 (primary-report RTL scan) has no TODO task. T-409 covers only c1 and c2 |
| RT-19 + RV-P-12 (p. 4; boxes not floats) | PRD l.113, l.120 | PASS | |
| RT-20 (cover names) | PRD l.274; PLAN H2 | PASS | |
| RT-21 + RV-P-10 (privacy patterns) | PRD l.273; TODO T-613 | PASS | |
| RT-22 (follow-up scope) | this review | PASS | |
| RV-R-10 (WHO edition unverified) | PRD l.101 | **FAIL (minor)** | §21 l.276 still says "follows the WHO safe-messaging guideline" without the "edition to be verified" qualifier |
| RV-R-11 (minors) | PRD l.275 | PASS | |
| RV-R-12 (Ch. 8 table) | PRD l.128 | PASS | |
| RV-P-08 (Deep Teal sizes; Navy H2/H3) | PRD l.172, l.210 | PASS | |
| RV-P-11 (`tex-packages.txt`) | PRD l.187; TODO T-403 | **FAIL (minor)** | Matrix REP-P3 (l.131) still says "tracked package manifest". Name it `tex-packages.txt` |
| RV-P-13 (engine decision; no niqqud) | PRD l.192, l.194 | PASS | |
| **Rejection RV-P-02** | History l.28 | Justified | A two-panel figure would print the matrix scores a second time, against HB-10's single-place principle and RT-06 |

**Result:** 27 of 33 adjudication rows are fully reflected. 6 have a **minor** reflection gap: RT-06 (PLAN), RT-08, RV-R-01 (TODO), RT-17 (TODO), RV-R-10 and RV-P-11 (matrix). None of the six is blocking or major.

## 2. PLAN.md and TODO.md against prompt §10–§12
- **PLAN §10 contents** (21 items: phases … resource management): all present. Phases and milestones §1; WBS §2; dependencies via the critical path §1 and TODO "Depends on"; quality gates G1–G8; agent and file ownership plus RACI §3; page budget §4; research, visual, CLS, chart, automated-QA, Detector-Fixer and red-team workflows §5.1–5.7; human milestones §8; build procedure §6; git §7; submission §9; resources §10. **PASS.**
- **TODO §11 required fields** (ID, requirement IDs, owner, dependencies, deliverable, AC, independent reviewer, status): present in sections B–E. Section A (completed work) omits dependencies and AC, which is acceptable for finished work. **PASS.**
- **TODO §11 explicit items (21):** CLS (T-404/410/413/501/506/507) · modular sources T-509 · build automation T-408 · source verification T-602 · flagship T-603 · IEEE bibliography T-604 · writing T-608 · illustrations T-611/T-506 · charts T-610 · data provenance T-605 · tables and maths T-612 · BiDi validation T-409/T-412 · BIDI-001 T-410 · BIDI-002 T-411 · regression verification T-702 · page-by-page inspection T-703 · 25-page validation T-704 · clean build T-705 · human review T-707 · README T-708 · GitHub publication and access T-710. **PASS (21/21).**
- **8 QA Skills scheduled:** qa-infra T-401 · qa-cls-version T-405 · qa-typeset T-406 · qa-bidi T-409 · qa-table T-502 · qa-code T-503 · qa-img T-504 · qa-super T-508. **PASS (8/8).**
- **§12 verification list** (visual rendering … final page count): each item maps to a check in PRD §14–§24 or a TODO task. **PASS.**
- **Minor (not new major):**
  - (m1) T-303 has owner "all" and reviewer De, who wrote C-04. That breaks TODO's own rule that owner and reviewer always differ.
  - (m2) T-504 (qa-img) depends on T-505 (the chart module and its demo chart), so a chart artefact exists before its Skill. That contradicts PRD §19 ("built before the first artefact it guards"). Reverse the dependency.
  - (m3) PLAN §5.6 says ENV-001 is open "once registered", but it was registered on 2026-11-30.

## 3. NEW BLOCKING/MAJOR issues introduced by v1.1
| ID | Where | Sev. | Issue | Proposed fix |
|---|---|---|---|---|
| N1 | PRD l.141 (G4-BIB, middle case) | **MAJOR** | The dead zone is closed by **lowering the bar**: p. 25 may be only 25 % filled. A page three-quarters empty is a "near-empty page" under HB-12 / B p.78, and it is visible on the last page of a "premium" report. | Widen the bibliography bounds within the A3 floor (`\bibfont` 8.5–10.5 pt, item separation 1–4 pt) and set the floor to ≥ 50 %. If that fails, record an explicit HB-12 deviation (G item) in DECISION_LOG with the measured fill; do not leave it implicit. |
| N2 | PRD l.140 (case x ≤ 1.0) | **MAJOR** | "The freed page goes to Ch. 3", but no content is reserved for that page. At ≥ 75 % fill it needs ≈ 400 more words of genuine content, invented late. That is the inflation prompt §9 forbids. With a "manageable selection" of sources at 9 pt, x ≤ 1.0 is a **likely** outcome, not an edge case. | Name the reserve content now, e.g. expanded quantitative evidence or a moderator subsection with its sources, as a conditional item in PLAN §4. Alternatively, plan for a 1-page bibliography from the start and give Ch. 3 five pages now, with G4 reverting if x > 1.0. |
| N3 | TODO T-511 (G4-BIB) depends on T-510 (skeleton, Phase 05); sources are finished at G5 (Phase 06, T-602/T-604) | **MAJOR** | *x* (the bibliography length) is measured at G4, **before** the verified source set exists, so the decision rests on an incomplete `.bib`. The x > 2.0 branch also picks "the chapter with the most measured slack" from **placeholder** text. | Make T-511 depend on T-604 (final `references.bib`) and run G4-BIB at G5 or G6. Keep a provisional G4 based on an estimated count, and re-fix the JSON at G5/G6 through the same rule. |

No new BLOCKING issue was found.

G1: PASS (no blocking finding remains; N1–N3 MAJOR and the 6 minor reflection gaps are to be adjudicated or fixed before G4, not before Phase 03 closes)
