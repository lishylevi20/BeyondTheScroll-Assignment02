# PRD Review History

## v1.0 → v1.1: one consolidated adjudication pass (2026-11-30)
Three reviews were written independently. The detector confirmed it had not read the other two. The detector's review started late: the session was interrupted by an API ENOTFOUND error and the task was re-sent from a "not started" checkpoint (Phase 03B).

| Review | Reviewer (model) | Findings | File |
|---|---|---|---|
| RT-PRD1 | L05-detector (opus): adversarial, full PRD | 22 (1 BLOCKING, 8 MAJOR, 13 MINOR) | `evidence/agents/collab/detector-prd-review.md` |
| RV-PRD1-R | L05-research (opus): research sections | 13 (0 BLOCKING, 9 MAJOR, 4 MINOR) | `evidence/agents/collab/research-prd-review.md` |
| RV-PRD1-P | L05-production (sonnet): production sections | 13 (1 BLOCKING, 6 MAJOR, 6 MINOR) | `evidence/agents/collab/production-prd-review.md` |

**Convergence:** the two blocking findings (RT-01, RV-P-01) are the same defect, found independently. Seven further themes were raised by two reviewers each: Ch. 2 and Ch. 3 overflow, the diverging chart, Ch. 5 chart count, the F1–F3 label collision, the T-207 rules missing from §12, the fill-rule metric, and the privacy-scan patterns.

Decisions: **A** = ACCEPTED · **PA** = PARTIALLY ACCEPTED · **R** = REJECTED WITH JUSTIFICATION · **U** = UNRESOLVED.

### Blocking
| Finding(s) | Decision | Resolution in v1.1 |
|---|---|---|
| RT-01 + RV-P-01 (+ RV-R-13): bibliography dead zone 1.0–1.6 pp; §24.1 checks a budget that G4 changes | **A** (merged rule) | §10 rule G4-BIB. (1) The CLS defines bibliography bounds (`\bibfont` 9–10 pt, item separation 1–3 pt), set once globally, never per page. (2) Let *x* be the bibliography length at the tightest bound and *X* at the loosest. If x ≤ 1.0, the bibliography takes **1 page** and the freed page goes to Ch. 3. Otherwise it takes **2 pages**, at the setting within bounds that maximises p. 25 fill. The bibliography is the final section and is exempt from the 60 % rule but must reach **≥ 25 %**. If x > 2.0, one page is taken from the chapter with the most measured slack. (3) Sources are **never** added or dropped to fit. (4) The budget lives in `config/page-budget.json` (master-owned, versioned). Each G4 change is recorded in DECISION_LOG, and §24.1 checks the file version **as fixed at G4**. Every outcome keeps the total at 25 |

### Major
| Finding(s) | Decision | Resolution |
|---|---|---|
| RT-02 + RV-R-07: Ch. 3 overflow | **A** | Ch. 3 = 6 blocks of ≈ 170 words, 1 design-tagged evidence table (O1), ≤ 2 figures (one per-study interval plot plus one more **only if** verified data exists), 1 box. The algorithms paragraph moves to Ch. 4. New AC: planned words ≤ 0.9 × capacity **measured** at CLS stage 1 |
| RT-03 + RV-R-06: Ch. 2 overflow; duplicate evidence tables | **A** | Sub-budgets are now net of floats: method ½ p · thematic review 2 p (incl. evidence-map figure + 1 box) · flagship 1 p (incl. 1 box) · gap ½ p. The **only** O1 evidence table is in Ch. 3 |
| RT-04 + RV-R-09: adopted T-207 rules missing | **A** | §12 and §24.4 gain: claim check (100 % of quantitative claims and ≥ 30 % of qualitative claims), CSV ↔ source ↔ text number match, balance rule (RR-4), key-finding rows with measure and effect, L1 design-tag lint, and L6 lexicon lint. Each lint has a negative fixture |
| RT-05 + RV-R-08: diverging benefit/harm chart implies pooling; mixed metrics; unverified usage chart | **A** | Diverging chart **dropped**. The interval plot shows one row per study and outcome, with its measure, N and age; no pooled estimate; a common metric only where the source reports one, otherwise separate panels; every conversion recorded in the provenance file. Ch. 2–3 charts use **verified data only**: the illustrative label is forbidden there, and a chart without data is dropped |
| RT-06 (+ RV-P-02): Ch. 5 two charts vs one; scores duplicated; "illustrative" mislabel | **A** (RT-06) / **R** (RV-P-02 two-panel idea) | One figure: the sensitivity analysis (rank stability per weight scenario). Scores appear **only** in the matrix table. The chart-module flag becomes an enum `provenance = data \| illustrative \| author_assessment` with no default. RV-P-02's two-panel figure is rejected because it would print the matrix scores twice (HB-10 favours a single place) |
| RT-07: lints, privacy, manifest and a11y checks unowned | **A** | §19 mapping: causal-verb and lexicon lints and the number match → qa-super (content family), due by the first chapter draft · privacy scan → qa-infra (repo) and qa-typeset (PDF), due at CLS stage 5 · TeX package manifest → qa-infra, CLS stage 1 · span size and contrast → qa-typeset, CLS stage 1. Each has a failing fixture |
| RT-08: qa-code has nothing to check | **A** | Ch. 5 gets one listing of ≤ 15 lines (the Python computing $S_j$), counted in the budget. qa-code also runs on the supplementary PDF |
| RT-09 + RV-P-09: same-machine clones cannot prove completeness | **PA** | MUST: build with AutoInstall = 0, plus a `\listfiles` and font cross-check against the tracked `tex-packages.txt` and font list (fail on anything unlisted); `repro.ps1` creates `.venv` from `requirements.txt` and regenerates the figures; the same-machine identity claim is stated as such. **SHOULD, not MUST:** a build on a second account or machine (group member, milestone H3b). The group members are unknown until D-008 is settled, so making this a MUST would let a dependency outside the team block the release |
| RV-R-01 + RT-15: "F1–F3" names both papers and DBF constraints | **A** | The papers are renamed **FP-1…FP-3**. DBF constraints keep the labels F1–F9 from EXPERT_COMMITTEE |
| RV-R-02 + RT-16: §2 causal wording and unsupported claims | **A** | §2 rewritten in associational language, with pending claims marked "(to be verified, DOC-P10)" |
| RV-R-03: "no pooling" forbids citing meta-analyses | **A** | "The report performs no pooling of its own. Published pooled estimates are reported with their stated age and country scope" |
| RV-R-04: DBF layer table lacks evidence links | **A** | §9 adds an "Evidence link / assumption" column |
| RV-R-05: "evidence alignment" read as effectiveness | **A** | Redefined as "consistency of the design with verified findings, not evidence of effectiveness". A6's evaluability score reflects that it has not been tested |
| RV-P-03 + RT-18: fill metric undefined | **A** | Fill = (lowest content y − text-block top) ÷ text-block height, measured with PyMuPDF. All content counts. The banner area and the running header and footer are excluded. Applies to Ch. 1–8 only |
| RV-P-04: missing glyphs pass the gate | **A** | §14 and §24.2 require 0 `Missing character` and 0 rerun/label warnings |
| RV-P-05: palette change leaves stale figures | **A** | The manifest also hashes `bsc-colors.sty`, the font files and the cover generator |
| RV-P-06: few usable series colours | **A** | §16 A2: Bright Teal and Coral are used as fills only with a Navy or Charcoal outline (≥ 3:1) plus a pattern, marker or direct label. The outline counts as the mark for the 3:1 test |
| RV-P-07: digit order misses signs and symbols | **A** | c1 checks the whole token (digits, signs, %, currency, ©) against the expected visual order for each case |

### Minor
| Finding(s) | Decision | Resolution |
|---|---|---|
| RT-10: MA-01 missing from §7 | A | Row added (DONE, ENVIRONMENT_AUDIT) |
| RT-11: DOC-02 targets unjustified | A (PA on boxes) | AC traces to §10: every planned float exists, ≥ 1 verified-data graph, ≥ 1 image, ≥ 1 table, the summary; counted from `.lof` and `.lot`. ≥ 1 box per chapter in Ch. 1–7. Ch. 8 uses the limitations table instead (RV-R-12) |
| RT-12: DOC-08 grep | A | Targeted phrase grep, plus the document type stated in the README and on the cover |
| RT-13: SKILLS.md vs SKILLS_INVENTORY.md | A | `docs/SKILLS_INVENTORY.md` everywhere; matrix updated |
| RT-14: matrix DOC-03 "index" | A | Matrix row updated to $S_j$ over alternatives |
| RT-17: Libertinus stated as decided; Hebrew in the primary PDF unchecked | A | "Provisional until c2 PASS" added. New c5: a scan of the primary PDF finds 0 RTL characters outside CLS direction commands |
| RT-19 + RV-P-12: p. 4 density; boxes as floats | A | Compact list style. AC: p. 4 ≤ 90 % filled, otherwise abbreviations are trimmed to terms used ≥ 2 times. Boxes do not count toward the 2-floats-per-page limit |
| RT-20: cover names | A | Only names the human confirms for public release; no handles, IDs or e-mails (milestone H2) |
| RT-21 + RV-P-10: privacy scan undefined | A | Patterns: a `_TOKEN=` not followed by `<redacted>`, `ghp_`/`gho_`, `sk-ant-`, e-mails other than the confirmed noreply, OS account paths in the PDF. Planted fixture. **Decision:** `C:\Users\user\` paths are acceptable in tracked *evidence* (generic OS account, not personal data) but forbidden in the PDF |
| RT-22: review token cost | A | The v1.1 follow-up re-checks only changed sections, by one reviewer (the detector) |
| RV-R-10: WHO guideline marked "verified" | A | "Edition to be verified (research stage)". Signposting stays generic unless a resource is verified |
| RV-R-11: identifiable minors | A | §21: no images, posts or cases of identifiable minors; vignettes marked hypothetical |
| RV-R-12: Ch. 8 tight | A | Box dropped; limitations become a 3-row table (evidence, framework, method) |
| RV-P-08: Deep-Teal bold sub-14 pt; white on teal | A | Threshold stated exactly (≥ 14 pt bold or ≥ 18 pt). H2, H3 and box titles are set in Navy |
| RV-P-11: package manifest path; AutoInstall | A | Tracked `tex-packages.txt`. Preflight fails if AutoInstall ≠ 0 or a package is missing. Setting AutoInstall to 0 reverses D-002 at CLS stage 1 |
| RV-P-13: BiDi engine decision point; niqqud | A | Polyglossia vs babel decided at CLS stage 2 from the PR-3 matrix document. c2 covers unpointed Hebrew only (no niqqud in scope) |

**Totals:** 48 findings → 47 accepted in full or in part (RT-09 and RT-11 partially), 1 rejected with justification (RV-P-02), 0 unresolved.

### Related correction (not a PRD finding)
RT-PRD1 §"ENV-001 pre-check" corrected the master's FINDING:
- There were **27** silent auto-installs, not 7.
- **18 of them (09:04–09:06)** happened during the **master's own Phase 01 smoke test**, run after D-002 set AutoInstall = 1. D-002 recorded the setting but not the packages it installed.
- `kpsewhich --disable-installer` does **not** exist in MiKTeX 25.12.

The correction is accepted. ENV-001's scope now covers both the master's and production's probes. The fix is AutoInstall = 0 together with the tracked manifest (REP-P3). `docs/EXPERT_COMMITTEE.md` Q5 is updated accordingly.

## v1.1 → v1.2: focused follow-up RT-PRD1-F (detector, changed sections only)
File: `evidence/agents/collab/detector-prd-followup.md`.

**Verdict: G1 PASS, no blocking finding.**
- 27 of the 33 adjudication rows were fully reflected.
- The one rejection (RV-P-02) and the partials (RT-09, RT-11) were judged justified.
- PLAN covers prompt §10 at 21/21; TODO covers prompt §11 at 21/21; QA Skills 8/8.
- The detector re-checked Σ 25 with its own script.

| Item | Decision | Applied in v1.2 |
|---|---|---|
| N1: the 25 % floor on p. 25 turns the near-empty-page rule into a lowered bar (HB-12) | **A** | Bibliography bounds widened to 8.5–10.5 pt and 1–4 pt (8.5 pt is the A3 floor). Floor raised to **≥ 50 %**. If it still fails, an explicit HB-12 deviation is recorded with the measured fill |
| N2: no content reserved for a freed page, so content would be written to fill space (inflation risk) | **A** | Reserve §3.7 "Moderators in depth" (RQ2/O2, ≈ 400 words). Research drafts it in any case; it is condensed if no page is freed (PRD §10, PLAN §4) |
| N3: bibliography measured at G4, before the sources exist | **A** | Rule renamed **BIB-FIT**. Provisional fit at G4, **final at G6**. T-511 now depends on T-604 |
| Minor: PLAN §5.4 still a boolean `illustrative=` | A | `provenance=` enum |
| Minor: qa-code did not cover the supplementary PDF | A | T-503 |
| Minor: TODO T-603 still said "F1" | A | Renamed to FP-1 |
| Minor: check c5 had no task | A | Added to T-409, with a planted unmarked Hebrew run |
| Minor: §21 WHO edition qualifier | A | Added |
| Minor: matrix REP-P3 did not name the manifest file | A | `tex-packages.txt` + `\listfiles` |
| RT-09 note: the MUST depends on D-028; record a fallback | A | D-032 |

**No further review cycle.** The detector verifies v1.2 when T-511 is checked at G4, per its own recommendation ("before G4"), so that no redundant PRD revisions are made.
