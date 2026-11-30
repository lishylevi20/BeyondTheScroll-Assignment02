# Expert Committee: Phase 03 (round 1)

**Nature of the committee:** four independent Claude Code sessions, each in a separate terminal with its own role Skill and agent definition. Their papers are **AI-generated expert perspectives, not human experts**. The method follows L04 summary §11.8 (M p.36): learn first, then a task for every member, red-team, adopt or reject with reasons, and a version bump. The L04 chapter 9 on the committee was not provided (MA-07 gap).

**Independence:** every member wrote before reading the others, as instructed in the briefs (C-01…C-04, verbatim in `evidence/agents/EXPERT_COMMITTEE_LOG.md`). The master wrote C-01 before opening any peer paper.

| Paper | Member (model) | Perspectives | File |
|---|---|---|---|
| C-01 | L05-master (Opus 5.5) | Technology management, product strategy, requirements engineering, PM, compliance | `evidence/agents/collab/master-committee.md` |
| C-02 | L05-research (opus) | Research methodology, adolescent development, social-media research, evidence quality, ethics | `evidence/agents/collab/research-committee.md` |
| C-03 | L05-production (sonnet) | Editorial design, LuaLaTeX, data visualisation, architecture, reproducible publishing | `evidence/agents/collab/production-committee.md` |
| C-04 | L05-detector (opus) | QA, critical review, adversarial evaluation, accessibility, BiDi, lecturer-requirement verification | `evidence/agents/collab/detector-committee.md` + `tests/a11y/palette_contrast.py` → `evidence/a11y/palette-contrast.txt` |

## Where the members converged without coordination
- **Page budget:** all four accepted the §9 structure with conditions. Three of them flagged pp. 21–22 as overloaded (C-01 b, C-03 g1, C-04 e2).
- **Bibliography:** a fixed two-page bibliography was flagged by three members (C-01 c, C-02 g, C-04 e4).
- **Fill rule:** all members wanted a rule tied to the new-page-per-chapter requirement (C-01 70 %, C-04 60 %, C-03 75 %).
- **Alternatives and criteria:** C-01 and C-02 independently proposed almost the same alternative set and criteria. The privacy weight was 0.20 in both papers.
- **The RR-5 conflict:** C-02 and C-03 each raised the conflict between RR-5 (no scores) and the decision matrix.

## Adjudication (decision · rationale)

### Research and evidence
| # | Point (source) | Decision | Rationale and resulting requirement |
|---|---|---|---|
| R1 | Population 13–18; overlap rule; no pooling (C-02 a) | ACCEPTED | → DOC-P8 (PRD §4). Two framing claims are marked UNVERIFIED until checked |
| R2 | Six evidence blocks; active/passive and individual differences as cross-cutting lenses; algorithms carried mainly into Ch. 4–6 (C-02 b) | ACCEPTED | Covers all 14 candidate dimensions within pp. 11–14 |
| R3 | RQ1–RQ3, O1–O4 (C-02 c) | ACCEPTED | → PRD §4–5 |
| R4 | Flagship FP-1 (renamed from "F1" in PRD v1.1 to avoid a clash with the DBF constraint labels) Orben et al. 2022, *Nat. Commun.*, DOI 10.1038/s41467-022-29296-3 (C-02 d) | ACCEPTED, conditional | Final only after a full-text read (`access=fulltext`) and detector re-resolution. F2 and F3 are kept as core sources |
| R5 | Evidence-labelling rules L1–L7 (C-02 e) | ACCEPTED | → DOC-P9 |
| R6 | Source-quality bar instead of a count (C-02 h) | ACCEPTED | → DOC-P10. No source-count target exists anywhere |
| R7 | Literature-search method, ½ page (C-04 e3) | ACCEPTED | Placed in Ch. 2 |
| R8 | Legal claims (GDPR, COPPA, AADC) only if verified and cited (C-04 f5) | ACCEPTED | → DOC-P11 |

### Digital Balance Framework (DBF)
| # | Point | Decision | Rationale |
|---|---|---|---|
| F1 | No raw usage data off the device by default; no parental content view (C-04 f1) | ACCEPTED | Privacy by design, brief §5 |
| F2 | The personalisation layer must be opt-in and explainable, with no engagement-maximising objective, or it is dropped (C-04 f2) | ACCEPTED | Resolves the contradiction with the report's critique of recommender systems |
| F3 | No inference of mental-health state; support is user-initiated signposting only (C-04 f3; C-02 f) | ACCEPTED | No unsupported clinical diagnosis (brief §5) |
| F4 | RR-5 scope (C-02 f, C-03 d) | **DECIDED** | The ban on scores, bands and thresholds applies to the **Framework and to adolescents**. Scoring **design alternatives** in the matrix is allowed, labelled "author assessment, not empirical measurement" (also sent to research) |
| F5 | Weights author-assigned with a rationale each; sensitivity analysis = rank robustness only; disclaimer box; lexicon lint (C-04 f4) | ACCEPTED | |
| F6 | Each component cites ≥ 1 verified evidence row or is labelled "design assumption" (C-04 f6) | ACCEPTED | |
| F7 | Alternatives (C-01 A1–A5, C-02 A1–A6) | MERGED | Final set: A1 platform screen-time tools (status quo), A2 hard limits or lock-outs, A3 parental monitoring apps, A4 digital literacy only, A5 regulation or design codes only (including algorithmic defaults), A6 DBF |
| F8 | Criteria and weights (C-01, C-02) | MERGED | Evidence alignment 0.20 · privacy 0.20 · autonomy/non-punitive 0.15 · feasibility 0.15 · age-appropriateness 0.10 · equity 0.10 · cost/scalability 0.05 · evaluability 0.05 (Σ 1.00). Evidence alignment drops from C-01's 0.25 to 0.20, because the evidence is mixed and age-appropriateness needed its own weight (C-02) |
| F9 | Self-scoring bias: the authors score their own proposal | ADDED (master) | Research proposes the scores with a rationale; the detector challenges each score before it is used. The text reports any criterion on which A6 does **not** lead. Sensitivity uses ±0.05 per weight plus equal weights |

### Design, LaTeX and publishing
| # | Point | Decision | Rationale |
|---|---|---|---|
| P1 | Libertinus Serif/Sans/Math/Mono as a single superfamily, Hebrew through Libertinus `Renderer=Node` (C-03 a) | ACCEPTED, conditional | Meets D-022 (OFL, MiKTeX), D-013 (lining figures) and Hebrew coverage. **Condition:** HarfBuzz extracted ayin as U+FB20, so the BIDI-002 round-trip test has to pass in the real CLS. Until then, D-013 and D-022 are *provisionally* resolved. FrankRuehl CLM stays as a fallback, but only after its licence is verified |
| P2 | CLS architecture `beyondscroll.cls` + seven `bsc-*.sty` modules; SemVer versioning 0.1–0.6 by stage, 1.0.0 at freeze (C-03 b) | ACCEPTED | Meets HB-09 and SK-08 |
| P3 | Geometry 25 mm sides; 11 pt body with 15.5 pt leading in place of 1.5 spacing; type scale; 8.5 pt floor (C-03 c) | ACCEPTED (closes D-005) | HB-05 is guidance (G); the readability intent is kept. Bounds: leading 15–16 pt, parskip 4–7 pt |
| P4 | Contrast rules (C-04 b; consistent with C-03 c) | ACCEPTED | → DOC-P7, rules A1–A5. **Deep Teal is never used for body-size text; Bright Teal and Coral are never text or sole series colour on light backgrounds.** A4 (PDF tagging) is SHOULD |
| P5 | Chart style module reads the hex values from `bsc-colors.sty`; `illustrative` flag with no default; DR-4 manifest (C-03 d) | ACCEPTED | → DOC-P5, REP-P2 |
| P6 | Original cover: seeded network/attention TikZ, no raster, hash-identical (C-03 e) | ACCEPTED | |
| P7 | Build pipeline, `SOURCE_DATE_EPOCH` constant, metadata suppression, clean-clone SHA-256 (C-03 f; C-04 a6) | ACCEPTED | → WF-06, REP-P1. **Settles C-04 a6:** the cover year comes from `SOURCE_DATE_EPOCH`, not the wall clock, so it never conflicts with WF-06 |
| P8 | pp. 21–22: merge the WBS into the Gantt (C-04 e2) rather than into the RACI (C-03 g1) | ACCEPTED (C-04 variant) | A Gantt chart with WBS codes keeps the WBS visible as a structure. The RACI stays a compact table |
| P9 | No `\vspace`, `\newpage` or `\enlargethispage` in `chapters/` (C-03 b; C-04 e5) | ACCEPTED | Lint in qa-typeset |
| P10 | Fill thresholds (C-01 70 %, C-04 60 %, C-03 75 %) | MERGED | Non-final pages of a chapter ≥ 75 % filled; the last page of a chapter ≥ 60 %. Measured on the rendered page |

### Requirements and QA
| # | Point | Decision | Rationale |
|---|---|---|---|
| Q1 | Matrix gaps a1–a9 (C-04 a) | ACCEPTED (all 9) | Matrix updated (v2): new MA-08, HB-14, HB-15; HB-05 extended; WF-07 reclassified as E; DOC-01 records the declined 15-page mixed option; MA-02/03/07 refreshed |
| Q2 | Cover → qa-img, references → qa-super; human "abstract understood" gate (C-04 a4) | ACCEPTED | Human milestone H2 in PLAN |
| Q3 | QA Skill schedule, each Skill built **before** the artefact it guards, with a planted failing fixture (C-04 d) | ACCEPTED | → TODO |
| Q4 | BiDi closure criteria c1–c3; caveat c4 "PARTIAL: capability demonstrated" (C-04 c) | ACCEPTED | → PRD §15 and README |
| Q5 | Font provenance anomaly (C-03 a, flagged by production) | **Investigated by the master:** the MiKTeX `kpsewhich.log` shows production's own probe auto-installed 7 packages (10:55:45–10:57:29) under AutoInstall = 1. **Corrected by the detector (RT-PRD1):** the total was **27** silent installs, including 18 at 09:04–09:06 during the **master's own Phase 01 smoke test**, plus 2 more at 11:00. The master's proposed `kpsewhich --disable-installer` option does not exist in MiKTeX 25.12 | ENV-001 registered by the detector (`qa/incidents/ENV-001.md`). Its scope covers both sessions' probes. The fix is the tracked `tex-packages.txt` plus a preflight check plus AutoInstall = 0 (human decision D-028) at CLS stage 1. The packages are kept (official MiKTeX) |

**Rejected:** none in round 1. Where the members disagreed (fill thresholds, where the WBS goes, criteria weights), the points were merged with a stated reason rather than rejected.
