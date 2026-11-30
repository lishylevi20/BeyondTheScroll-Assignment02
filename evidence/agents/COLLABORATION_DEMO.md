# Collaboration Demonstration: cross-agent risk review (T-204 → T-207), 2026-11-30

The exercise was carried out by four independent sessions over real cross-session messages (transcript-verified in `COMMUNICATION_LOG.md`). No report writing, no PRD.

| Step | Session (model) | Input | Output |
|---|---|---|---|
| T-204 | L05-research (Opus) | Brief from master | `collab/research-risks.md`: RR-1…RR-8 |
| T-205 | L05-production (Sonnet) | Brief from master | `collab/production-risks.md`: PR-1…PR-8 |
| T-206 | L05-detector (Opus, ≠ production) | Both lists (read-only) | `collab/detector-challenge.md`: 16 verdicts, DR-1…DR-4, 1 cross-list conflict |
| T-207 | L05-master (Opus 5.5) | All three files | This adjudication |

Detector result: RR = 6 CHALLENGE, 2 MISSING-MITIGATION. PR = 7 CHALLENGE, 1 AGREE. Five wrong requirement IDs found (RR-1, 2, 3, 4, 8).

## Adjudication (ADOPT / REJECT, with rationale)

| Item | Detector point | Decision | Rationale and resulting rule |
|---|---|---|---|
| RR-1 | Wrong ID (HB-07); causal-verb lint doesn't exist; "quasi-experimental" too loose | **ADOPT** | IDs become DOC-P2, HB-06. Causal verbs are allowed only for a named design list (RCT, natural experiment, regression discontinuity, instrumental variable). Detector builds the causal-verb lint with a negative test (Phase 03 QA Skills) |
| RR-2 | Wrong ID (SUB-02); biber cannot catch misattribution; sample size undefined | **ADOPT** | ID becomes HB-06 (+ PROC-P1). 100 % scripted DOI resolution. Claim-level check: every quantitative claim, plus at least 30 % of qualitative claims, checked by the Detector |
| RR-3 | L understated; second check is self-check; WF-06 wrong ID | **ADOPT** | L = H. Automated CSV ↔ source ↔ text number match (Detector-owned script). ID becomes HB-10 |
| RR-4 | Not measurable; PLAN.md belongs to master | **ADOPT** | Master puts per-topic page budget in PLAN v1. Measure: each of the 8 topic areas states at least one benefit-direction and one risk-direction finding where evidence exists, or states explicitly that none exists |
| RR-5 | Lexicon incomplete; numeric bands/thresholds also forbidden | **ADOPT** | Expanded lexicon. **No numeric scores, bands or thresholds in the Framework's text or figures.** The optional formula (DOC-03) will define a standard statistic (e.g. an effect size), not the Framework |
| RR-6 | Impact understated; no retraction method; no date column | **ADOPT** | I = H. Retraction/correction check via Crossref update metadata (which includes Retraction Watch data); `date_searched` column added to `SOURCE_VERIFICATION.md` |
| RR-7 | Untestable | **ADOPT** | Key-finding rows record sample, country, age, measure and effect size. Detector checks chapter claims against them |
| RR-8 | Impact understated; no named guideline; wrong ID (HB-02) | **ADOPT** | I = H. Guideline: WHO, *Preventing suicide: a resource for media professionals* (edition verified in research stage). ID becomes HB-13 |
| DR-1 | Self-attested verification | **ADOPT** | Raw DOI/Crossref responses stored in `evidence/sources/`. Detector re-resolves 100 % by script, with one planted wrong DOI as negative test |
| DR-2 | Abstract-only reading | **ADOPT** | `access=abstract\|fulltext` per row. Numbers from abstract-only sources must appear in the abstract |
| PR-1 | Regression test missing; H1 acceptable only with a failing lint | **ADOPT** | Test is written by the Detector **before** the fix (already in BIDI-001 §7). Option H1 is admissible only if a bare-digit-in-RTL lint fails the build |
| PR-2 | Windows-bundled fonts conflict with portability; need tool + negative control | **ADOPT** | New principle D-022 (fonts portable via MiKTeX). Tool: `scripts/pdf_spans.py` (PyMuPDF). Negative control: `evidence/bidi/BIDI-001-output.pdf` already contains U+F8FF and must fail |
| PR-3 | Auto-install contradicts freeze | **ADOPT** | Package installs during CLS work are explicit (`mpm --install`) and logged in `CHANGELOG.md` |
| PR-4 | "D-006 still open" + no bounds on CLS parameters | **REJECT in part / ADOPT in part** | Rejected: D-006 was **decided** at the start of Phase 02 (25 total pages, `DECISION_LOG.md`), so the detector read a stale state. Adopted: the CLS declares fixed bounds for leading, spacing and float parameters, and fitting to 25 pages happens only through the content budget inside those bounds |
| PR-5 | Freeze not enforced; path/metadata leak | **ADOPT** | At freeze: AutoInstall 1 → 0 (reverses D-002 for release builds) and `mpm` package list recorded. Path scan merged into DR-3 |
| PR-6 | No evidence for "old-style figures"; fallbacks Windows-only | **REJECT in part / ADOPT in part** | Rejected: the evidence exists. `evidence/bidi/BIDI-001-page-80dpi.png` shows Georgia's old-style digits ("1.5", "10–20"). Adopted: portability (D-022), and lining-figure verification by render or glyph check, not `pdffonts` |
| PR-7 | AGREE; add palette check | **ADOPT** | Script compares chart-module hex values with CLS tokens (DOC-P4) |
| PR-8 | PID reuse | **ADOPT** | Lock stores PID + process start time. Negative test with a reused PID |
| DR-3 | Privacy leak via `/PTEX.FileName`, metadata | **ADOPT (priority)** | CLS suppresses PTEX optional info and sets fixed metadata. The release gate scans the decompressed PDF for `Users\`, `@` and user names, with a planted-path negative test. Iron law 7 |
| DR-4 | Stale generated figures | **ADOPT** | Build manifest (CSV hash + script hash → figure hash). Build fails on mismatch |
| Conflict | Who renders the "Illustrative" label | **ADOPT** | It is a parameter of the shared chart module, never hand-added text |

**Totals:** 22 items, 20 adopted in full, 2 adopted in part with one rejected sub-point each (PR-4, PR-6).

## Routing (sent as real messages, see `COMMUNICATION_LOG.md`)
- To L05-research: RR-1…8 + DR-1, DR-2 rules apply from the research stage.
- To L05-production: PR-1…8 + DR-3, DR-4 + conflict rule apply from CLS stage 1.
- The results feed PLAN v1 (Phase 03 committee). BIDI-001/002 stay OPEN.

## What the exercise demonstrated
Independent review found real defects in both risk lists: 5 wrong requirement IDs, 3 understated ratings and several untestable mitigations. It also added 4 missing risks, one of them a genuine privacy exposure (DR-3). In two places the master rejected the detector's claims, citing evidence. In parallel, the detector's verification of AGENT-001 surfaced **AGENT-002** (an incomplete guard), which the Fixer corrected at the mechanism and handed back for independent verification.
