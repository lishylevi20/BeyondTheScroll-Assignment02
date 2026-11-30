# Final Compliance Report (detector draft)

**Author:** L05-detector, independent QA. **Date:** 2026-11-30. **Basis:** `docs/REQUIREMENTS_TRACEABILITY.md`.
**Target:**
- RC5, commit bc43325: report `release/Beyond_the_Scroll_Final_Report.pdf`, sha256 `34c6bbd49bd8598e…8149`, 25 pp, CLS 1.0.0. The full red team ran on RC3. RC4 changed only pp. 7–8 and RC5 only p. 8; each delta was re-rendered and checked.
- `release/bidi-validation.pdf`, sha256 `ced94a46…`, 10 pp (D-048 re-flow).

**Verdict: RELEASABLE (detector), RC5 at bc43325. The remaining step is human-only: SUB-01 (repository and lecturer access).** qa-super release run on RC5: 23/0, all 8 Skills PASS (`evidence/qa/2026-11-30-qa-super-release-RC5.md`). The DOI check ran online on RC4 (24/0); the bibliography is unchanged since.

Statuses:
- **PASS:** verified by the detector, with the evidence path given.
- **PARTIAL:** met with a documented limit.
- **FAIL:** an open defect.
- **HUMAN ACTION REQUIRED:** outside agent authority.
- **NOT RE-VERIFIED:** the detector relies on another agent's record.
- **N/A:** not applicable.

## 1. Open blockers (must close before release)
| ID | Finding | Owner | Evidence |
|---|---|---|---|
| REL-001 | **CLOSED (RC4).** CLS 1.0.0 in both build logs; qa-cls-version release 26/0 | L05-production | `evidence/qa/2026-11-30-qa-super-release-RC4.md` |
| CONTENT-001 | **CLOSED (RC4).** The values are now in Table 3.1 and §3.1 (pp. 7–8 rendered) | L05-research → production | `qa/incidents/CONTENT-001.md`, `evidence/qa/2026-11-30-qa-super-content-RC3.md` |
| T-705 | **CLOSED (RC5).** Two clones IDENTICAL for both PDFs. The detector checked the clone hashes against `git show bc43325:release/*.pdf` (34c6bbd49bd8598e… and ced94a462f601466…): equal. Limit: same machine only. The RC4 record (`repro-43eebaa.md`) is superseded | L05-production | `evidence/repro/repro-bc43325.md` |

## 2. Lecturer requirements (A, M), mandatory and excellence
| ID | Status | Evidence / note |
|---|---|---|
| DOC-01 | PASS | 25 A4 pages, English (qa-typeset P1–P4, release 65/0; `qa/out/qa-typeset-report/report.md`) |
| DOC-02 | PASS | 8 figures, 5 tables, boxes, executive summary (qa-img G0, qa-table T0; render review pp. i–21) |
| DOC-03 | PASS | Images, tables, Equation 5.1 (p.14) |
| DOC-04 | PASS | 8 chapters, contents (p.iii), IEEE bibliography p.21; 22 keys verified (qa-super N3) |
| DOC-05 | PASS | Running header and footer on every content page; chapter banner (render review) |
| DOC-06 | PASS | `beyondscroll.cls` with bsc-* modules (qa-cls-version V1–V6, V8, V9 PASS) |
| DOC-07 | PARTIAL (ceiling per PRD) | BiDi validation PDF PASSes qa-bidi; BIDI-001/002 CLOSED. BIDI-003 WONTFIX: phrase search across an LTR/RTL boundary loses the space |
| DOC-08 | NOT RE-VERIFIED | The topic is from the listed types per master's records |
| TEC-01 | PASS | LuaHBTeX producer (PDF metadata); MiKTeX `--disable-installer` (ENV-001 CLOSED) |
| TEC-02, TEC-05 | PASS | Custom class in the repo root (qa-infra I1) |
| TEC-03, TEC-04 | PASS | `main.tex` plus `chapters/ch1–8.tex` (included-file resolution, qa-table / qa-code) |
| TEC-06…TEC-09 | PASS | PRD, PLAN, TODO and README present (qa-infra I1, release 34/0) |
| WF-01, WF-05 | PASS | qa-infra I1–I6 |
| WF-02, SK-00…SK-08 | PASS | All 8 Skills have a SKILL.md and an executable. Self-tests: qa-infra 17/17, qa-cls-version 8/8, qa-typeset 25/25, qa-bidi 13/13, qa-table 9/9, qa-code 11/11, qa-img 9/9, qa-super 8/8. qa-super release run on RC4: all 8 PASS (24/0) |
| WF-03, WF-10 | PASS | `prompts/` archive (10 files) |
| WF-04, WF-09 | PASS | Fixes made at the mechanism: BIDI-001/002 in `bsc-bidi.sty` and the font, CLS-001/002 in `bsc-layout.sty`, ENV-001 in the build. Detector defects were fixed in the Skills with regression cases: QA-I9-01, the qa-bidi c1-17p region and G2 punctuation, QA-T4-01 (`\&`), QA-N6-01 (abbreviated criteria) |
| WF-06 | PASS (same machine) | T-705 on bc43325: IDENTICAL, equal to `release/`. A second machine was not tested |
| WF-07 | PASS | Sequence lualatex → biber → lualatex ×2 (ENV-001 E6 checks the biber call) |
| WF-08, WF-11 | NOT RE-VERIFIED | Process history (git log) |
| SUB-01 | HUMAN ACTION REQUIRED | Create or share the GitHub repo and grant lecturer access (iron law 8). The lecturer address is allowlisted only in `prompts/**` (D-047, active) |
| SUB-02…SUB-05 | PASS (local) | Tracked in git (qa-infra I4–I6, release mode). They become PASS for submission once SUB-01 is done |

## 3. Multi-agent requirements (M)
| ID | Status | Evidence / note |
|---|---|---|
| MA-01, MA-02, MA-06 | NOT RE-VERIFIED | Message logs in `evidence/agents/logs/*.md` |
| MA-03 | PASS (earlier) | AGENT-001/002 CLOSED; the `agent-connectivity` Skill |
| MA-05, MA-08 | PASS | The detector refused relayed "approvals" (logged 44–58) and acted only on the direct human authorization (`evidence/qa/2026-11-30-human-authorization-FINAL-D.md`). Publication is still human-gated |
| MA-04, MA-07 | NOT RE-VERIFIED | Master's records |

## 4. Handbook guidance (B, G) checked in the red team
| ID | Status | Evidence / note |
|---|---|---|
| HB-01 | PASS | Cover without a page number; executive summary 304 words (250–350); 7 keywords (5–7) |
| HB-02 | PASS | Cover: image, title, subtitle, authors, affiliation, year, © (render p.i). Authors match the human-approved names; no IDs or e-mails (qa-typeset M-checks) |
| HB-03 | PASS | qa-table T3 and qa-img G1: every table and figure referenced; render review confirms each is interpreted |
| HB-04 | PASS | Figure captions below, table captions above, numbered per chapter (render) |
| HB-05 | PASS | qa-typeset Z1/Z2 and F0 geometry |
| HB-06 | PASS | 22/22 bib keys have a verification row, all DOIs resolve at doi.org (`--online`), and the one non-DOI entry has a URL (qa-super N3/N4) |
| HB-07 | PASS | Render review: third person throughout |
| HB-08 | PASS | No manual reversal; the CLS direction layer (qa-bidi) |
| HB-09, HB-15 | PASS | Version and changelog checked (qa-cls-version V5–V6); two document types from one class |
| HB-10 | PASS | CONTENT-001 CLOSED (N6 PASS); provenance and staleness PASS (qa-img G2–G4) |
| HB-11 | PASS | Red team by the detector, on a different model from production (D-011) |
| HB-12, HB-16 | PASS | Every chapter starts on a new page; no stranded heading (H1), split box (S1/S2) or split float (render pp. i–21). Cover and references are covered by qa-img and qa-super |
| HB-13 | PASS | `--online` sends DOIs only; I7 privacy scan PASS |
| HB-14 | PASS | 6 box types, shaded table headers (render) |

## 5. Project requirements (P)
| ID | Status | Evidence / note |
|---|---|---|
| DOC-P1 | PASS | 25 pp, no padding pages (F3 fill) |
| DOC-P2 | PASS | Title and subtitle exact (PDF metadata). Benefit and risk directions in every §3.x. N1 causal wording: 0 unhedged |
| DOC-P3, DOC-P11 | PASS | N2: no "validated" claim. Risk 6.1 (p.16) and Table 8.1 say "not implemented, tested or validated" |
| DOC-P4, DOC-P7 | PASS | CLS palette; qa-typeset C1 contrast. MINOR: 1 hard-coded grey in the README-only image script (qa-img G6) |
| DOC-P5, REP-P2 | PASS | 7 manifest charts with current hashes, not stale (qa-img G2–G3); no rasters below 300 dpi |
| DOC-P6 | PASS | `bidi-validation.pdf`, same CLS, outside the 25 pp |
| DOC-P8, DOC-P9, DOC-P10 | PASS | Age bands stated in Table 3.1; design tags; source bar (`docs/SOURCE_VERIFICATION.md`) |
| REP-P1 | PASS | qa-typeset M-checks: no local paths or e-mails in the PDF |
| REP-P3 | PASS | ENV-001 CLOSED (D-038, D-041) |
| SUB-P1 | HUMAN ACTION REQUIRED | See SUB-01 |
| PROC-P1, PROC-P2 | PASS | Detector ≠ Fixer held for every incident; all 8 Skills present |

## 6. Minor items (listed, not blocking)
1. Fixed in RC5: the Figure 3.1 Panel B caption now covers "internalising problems, alone and with externalising problems" (`evidence/qa/2026-11-30-RC5-p8-fig3.1.png`).
2. Fixed in RC5: the chart labels are British ("Internalising"), converted for display in `scripts/charts/bsc_style.py`; the CSV keeps the source wording.
3. In Listing 5.1, the docstring on line 19 wraps with ↪ (legible).
4. `scripts/cover/make_readme_images.py:82` has a hard-coded `#9AA0A6` (README image only).
5. BIDI-003 (WONTFIX), see DOC-07.
6. T-609: the terse rationales were expanded (N7 substance PASS in RC4).

## 7. Incidents
BIDI-001, BIDI-002, ENV-001, CLS-001, CLS-002, AGENT-001 and AGENT-002 are CLOSED. BIDI-003 is WONTFIX. CONTENT-001 is CLOSED (RC4). See `qa/INCIDENT_REGISTER.md`.
