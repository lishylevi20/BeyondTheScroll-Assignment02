<p align="center"><img src="evidence/design/readme/banner-1600x400.png" alt="Beyond the Scroll banner (original, code-generated)" width="100%"></p>

# Beyond the Scroll

**The Impact of Social Media on Adolescent Well-Being: Evidence, Risks, Opportunities, and Digital Resilience**

**Lishay Levi** · **Bar Aluma Savti**

Bar-Ilan University · Generative AI · Assignment 02 · 2026

A 25-page English research and design report on how social media relates to the well-being of adolescents aged about 13–18. It reviews the evidence critically, separating association from causation. It compares intervention options with a weighted decision matrix and proposes a conceptual **Digital Balance Framework** (Awareness · Personalization · Support). The report was produced by a four-session Claude Code team and typeset with a custom LuaLaTeX class.

| Deliverable | File | Pages | SHA-256 |
|---|---|---|---|
| Final report | [`release/Beyond_the_Scroll_Final_Report.pdf`](release/Beyond_the_Scroll_Final_Report.pdf) | 25 | `06472942…b891` |
| Supplementary BiDi validation | [`release/bidi-validation.pdf`](release/bidi-validation.pdf) | 10 (not part of the 25) | `ced94a46…129c` |

> **Status:** final release (CLS 1.0.0, commit `43eebaa` sources). Independent detector verdict: **RELEASABLE**. qa-super release run 24/0 with all 8 QA Skills passing. Compliance: [`qa/FINAL_COMPLIANCE_REPORT.md`](qa/FINAL_COMPLIANCE_REPORT.md).

## Preview

| Cover (p. 1) | Contents (p. 3) and literature review (p. 7) | Framework architecture (p. 21) |
|---|---|---|
| <img src="evidence/design/readme/01-cover-report-p01.png" width="260"> | <img src="evidence/design/readme/02-contents-p03-and-literature-p07.png" width="260"> | <img src="evidence/design/readme/03-framework-architecture-report-p21.png" width="260"> |

| Roadmap: Gantt, RACI (p. 22) | BiDi validation (p. 3): Hebrew, English, mixed numerics |
|---|---|
| <img src="evidence/design/readme/04-roadmap-gantt-raci-report-p22.png" width="260"> | <img src="evidence/design/readme/05-bidi-mixed-numerics-bidi-p03.png" width="260"> |

Representative Python charts (every chart declares its provenance: `data`, `illustrative` or `author_assessment`):

| Evidence map (data) | Per-study estimates, no pooling (data) | Decision sensitivity (author assessment) |
|---|---|---|
| <img src="evidence/design/preview-chart-evidence-map.png" width="260"> | <img src="evidence/design/preview-chart-study-intervals.png" width="260"> | <img src="evidence/design/preview-chart-decision-sensitivity.png" width="260"> |

## The report at a glance
| Pages | Part |
|---|---|
| 1 | Original TikZ cover (no logo, no internet imagery) |
| 2 | Executive summary and keywords |
| 3–4 | Contents; lists of figures, tables and abbreviations |
| 5–6 | Introduction, research questions, objectives |
| 7–10 | Thematic literature review, flagship paper (Orben et al., 2022, *Nature Communications*), knowledge gap |
| 11–15 | Multidimensional impacts and quantitative evidence, including §3.7 *Moderators in depth* |
| 16–17 | Existing solutions and technology landscape |
| 18–19 | Design alternatives and weighted decision analysis, $S_j=\sum_i w_i s_{ij}$ |
| 20–21 | Digital Balance Framework: architecture and privacy by design |
| 22–23 | Roadmap: WBS, RACI, Gantt, risks |
| 24 | Conclusions, recommendations, limitations, future research |
| 25 | IEEE bibliography (22 verified sources) |

**Honest result:** the author-assessed decision matrix ranks digital-literacy education first (3.80) and the Digital Balance Framework second (3.60), stable in 16/16 sensitivity cases. The report therefore presents the framework as a **complement** to literacy education (D-045). The framework is conceptual; it has not been implemented or evaluated.

## How it was built: a four-agent team
| Session | Role | Owns |
|---|---|---|
| **L05-master** | Orchestration, requirements, decisions, git | `PRD.md`, `PLAN.md`, `TODO.md`, `docs/` |
| **L05-research** | Source verification, analysis, writing, IEEE bibliography | `chapters/`, `references.bib`, `data/` |
| **L05-production** | CLS, LuaLaTeX, charts, diagrams, build; **Fixer** | `beyondscroll.cls`, `bsc-*.sty`, `scripts/` |
| **L05-detector** | Independent QA, red team, regression tests; **Detector** | `.claude/skills/qa-*`, `tests/`, `qa/` |

The four sessions are independent Claude Code processes that talk through real cross-session messages. A message only counts as delivered when it appears in the **receiver's** own transcript.
- **Connectivity:** 12/12 directed links PASS, see [`evidence/agents/PING_PONG_MATRIX.md`](evidence/agents/PING_PONG_MATRIX.md) and [`PEER_DISCOVERY.md`](evidence/agents/PEER_DISCOVERY.md).
- **Collaboration:** [`COMMUNICATION_LOG.md`](evidence/agents/COMMUNICATION_LOG.md), [`COLLABORATION_DEMO.md`](evidence/agents/COLLABORATION_DEMO.md), [`EXPERT_COMMITTEE_LOG.md`](evidence/agents/EXPERT_COMMITTEE_LOG.md).
- **Expert committee and PRD:** four independent committee papers, three independent PRD reviews (48 findings adjudicated) and the G1 gate. See [`docs/EXPERT_COMMITTEE.md`](docs/EXPERT_COMMITTEE.md) and [`docs/PRD_REVIEW_HISTORY.md`](docs/PRD_REVIEW_HISTORY.md).
- **Agent definitions:** [`.claude/agents/`](.claude/agents/). Launcher with an environment-marker guard: [`scripts/agents/Invoke-PeerSession.ps1`](scripts/agents/Invoke-PeerSession.ps1).

### Detector → Fixer → Detector
The detector registers a defect and writes a failing regression test. Production fixes the responsible mechanism (CLS, generator or script), never the output. The detector then verifies and closes. Register: [`qa/INCIDENT_REGISTER.md`](qa/INCIDENT_REGISTER.md).

| Incident | What went wrong | Mechanism fix |
|---|---|---|
| AGENT-001 | Peer sessions lost persistence through an inherited environment marker (found by the student's visual inspection) | Launcher guard plus fail-closed assertion; **closed** |
| AGENT-002 | The guard reported OK while a marker survived | Pattern-based clearing plus a negative-control test; **closed** |
| ENV-001 | 27 silent MiKTeX auto-installs | Process-scoped `lualatex --disable-installer`, package manifest, preflight/verify gates (D-038, D-041) |
| BIDI-001 | Decimal in Hebrew rendered reversed (1.0 → 0.1) | `bsc-bidi` direction handling (CLS 0.6.0) |
| BIDI-002 | Hebrew nun extracted as U+F8FF | Font/renderer configuration (CLS 0.6.0) |
| CLS-001/002 | Invisible placeholder marker; inverted heading spacing | `bsc-layout` (CLS 0.1.2) |

Before/after evidence: [`evidence/design/CLS-001-002-fix-fixture-before.png`](evidence/design/CLS-001-002-fix-fixture-before.png) → [`-after.png`](evidence/design/CLS-001-002-fix-fixture-after.png); [`evidence/bidi/`](evidence/bidi/).

## QA Skills (lecturer Table 2)
| Skill | Executable | Status |
|---|---|---|
| [qa-infra](.claude/skills/qa-infra/SKILL.md) | `tests/infra/check_infra.py` | implemented, self-test |
| [qa-cls-version](.claude/skills/qa-cls-version/SKILL.md) | `tests/cls-version/check_cls_version.py` | implemented |
| [qa-typeset](.claude/skills/qa-typeset/SKILL.md) | `tests/typeset/check_typeset.py` | implemented |
| [qa-BiDi (`qa-bidi`)](.claude/skills/qa-bidi/SKILL.md) | `tests/bidi/check_bidi.py` | implemented, self-test |
| [qa-table](.claude/skills/qa-table/SKILL.md) | `tests/table/check_table.py` | implemented, self-test |
| [qa-code](.claude/skills/qa-code/SKILL.md) | `tests/code/check_code.py` | implemented, self-test |
| [qa-img](.claude/skills/qa-img/SKILL.md) | `tests/img/check_img.py` | implemented, self-test |
| [qa-super](.claude/skills/qa-super/SKILL.md) (coordinator) | `tests/super/check_super.py` | release run on the final PDFs: **24 pass / 0 fail, all 8 Skills PASS** ([evidence](evidence/qa/2026-11-30-qa-super-release-RC4.md)) |

Role Skills: [master-orchestrator](.claude/skills/master-orchestrator/SKILL.md) · [research-specialist](.claude/skills/research-specialist/SKILL.md) · [latex-production](.claude/skills/latex-production/SKILL.md) · [qa-detector](.claude/skills/qa-detector/SKILL.md) · [qa-fixer](.claude/skills/qa-fixer/SKILL.md) · [agent-connectivity](.claude/skills/agent-connectivity/SKILL.md). Full inventory: [`docs/SKILLS_INVENTORY.md`](docs/SKILLS_INVENTORY.md).

## Reproducibility
Two clean clones of the release source commit `43eebaa`, built in different folders, gave **byte-identical** PDFs equal to the committed release files: report `0647294296b646862180d706869a2a36b15a1f9c3ccaeb830aa5915f56aab891` (25 pp) and BiDi `ced94a462f60146652355d15eb6f6fc9aac3e34a3dbe0cb8d10b00a72e47129c` (10 pp). Text, pixels, bibliography and figures are also equal. The detector verified this independently. Fixed `SOURCE_DATE_EPOCH`, LF line endings (`.gitattributes`) and a pinned package manifest make this possible. **Limit:** both builds ran on the same machine and toolchain. Record: [`evidence/repro/repro-43eebaa.md`](evidence/repro/repro-43eebaa.md).

## Build on Windows
Requirements: MiKTeX (LuaHBTeX, Biber), Python 3 with `requirements.txt`, PowerShell 7.
```powershell
py -m venv .venv; .venv\Scripts\python.exe -m pip install -r requirements.txt
pwsh scripts/build.ps1          # lualatex → biber → lualatex ×2, installer disabled, gates on
pwsh scripts/clean.ps1
```
Details, modes (Release, Manifest, Provision) and fonts: [`docs/BUILD_INSTRUCTIONS.md`](docs/BUILD_INSTRUCTIONS.md). Class reference: [`docs/CLS_DOCUMENTATION.md`](docs/CLS_DOCUMENTATION.md) and [`docs/CLS_CHANGELOG.md`](docs/CLS_CHANGELOG.md). Design system: [`docs/DESIGN_SYSTEM.md`](docs/DESIGN_SYSTEM.md).

## Repository structure
```
main.tex  beyondscroll.cls  bsc-*.sty      class and modules (one version)
frontmatter/  chapters/ch1…ch8.tex          report sources
references.bib  data/*.csv (+ provenance)    sources and chart data
scripts/  (build, charts, cover, analysis)  generators and build
figures/  release/                          generated figures, final PDFs
supplementary/                              BiDi validation document
.claude/skills/  .claude/agents/            Skills and agent definitions
tests/  qa/  evidence/                       QA code, incidents, evidence
docs/  prompts/                             project docs, verbatim prompts
PRD.md  PLAN.md  TODO.md                     plan of record
```

## Planning documents and prompt history
[`PRD.md`](PRD.md) · [`PLAN.md`](PLAN.md) · [`TODO.md`](TODO.md) · [`docs/REQUIREMENTS_TRACEABILITY.md`](docs/REQUIREMENTS_TRACEABILITY.md) · [`docs/DECISION_LOG.md`](docs/DECISION_LOG.md). Every user prompt is archived verbatim in [`prompts/`](prompts/), phases 01 to FINAL.

## Research integrity
- Every source was verified (title, authors, year, DOI, abstract) before it was cited: [`docs/SOURCE_VERIFICATION.md`](docs/SOURCE_VERIFICATION.md). Sources that could not be verified, such as the WHO safe-messaging guideline, the APA advisory and the EU DSA, are **not cited**.
- Chart numbers come from per-study values with provenance notes in `data/`. Nothing is pooled across incomparable studies.
- The decision-matrix scores are **author assessments**, not empirical results. The framework is **conceptual and unvalidated**. No human-subject data was collected.

## Status and limitations
<!-- updated at the final gate -->
- All incidents are closed by the detector (AGENT-001/002, ENV-001, BIDI-001/002, CLS-001/002, CONTENT-001, REL-001). BIDI-003 (some tools lose the space at a Hebrew/English boundary in the BiDi PDF) is a documented WONTFIX limit.
- Minor, non-blocking: one figure caption names only "internalising" for Panel B, and chart labels mix US and UK spelling.
- The supplementary bilingual PDF demonstrates the class's BiDi capability. It does not by itself satisfy the lecturer's bilingual main-document excellence criterion. A right-to-left main document is untested.
- Reproducibility was verified on one machine and toolchain only.
- The second author's GitHub access is pending; their handle is not known to the project. Genuine agent screenshots were not captured; see [`docs/PUBLICATION_STEPS.md`](docs/PUBLICATION_STEPS.md).

## Human and AI contributions
The project was carried out by four Claude Code sessions (Anthropic models) under human direction. The human project owner wrote the prompts (archived in `prompts/`), made the confirmations recorded in [`docs/DECISION_LOG.md`](docs/DECISION_LOG.md) (D-026), and visually inspected the work, which found AGENT-001. AI sessions did the research, writing, typesetting, code and QA, with real cross-session messages as evidence. **Authors:** Lishay Levi and Bar Aluma Savti (approved by the project owner, D-047). Git commits in this repository were made through the single confirmed git identity (D-026); they do not show which human did which part.

**Remaining human actions:** add Bar Aluma Savti as a collaborator once their GitHub handle is known; optionally add genuine agent screenshots (filenames in [`docs/PUBLICATION_STEPS.md`](docs/PUBLICATION_STEPS.md)).
