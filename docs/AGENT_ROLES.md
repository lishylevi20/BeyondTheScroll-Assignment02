# Agent Roles and File Ownership

A file is written only by its owner. Anyone else sends the owner a request. Only **L05-master** stages and commits to git.

| Session | Role | Model | Agent definition | Primary Skill(s) |
|---|---|---|---|---|
| **L05-master** | Master Orchestrator & Engineering Lead | Opus 5.5 | `master-orchestrator` | master-orchestrator, agent-connectivity |
| **L05-research** | Research & Content Specialist | opus | `research-specialist` | research-specialist |
| **L05-production** | LaTeX Production Engineer & **Fixer** | sonnet | `latex-production` | latex-production, qa-fixer |
| **L05-detector** | Independent QA **Detector** & Red-Team Reviewer | opus (≠ production) | `qa-detector` | qa-detector (+ the 8 lecturer QA Skills, Phase 03+) |

## Responsibilities (from the Phase 02 brief)
- **Master:** lecturer requirement compliance · project management · expert committee coordination · task allocation · decision tracking · integration · git management · final release approval · adjudicating Detector/Fixer disputes.
- **Research:** academic research · source verification · evidence interpretation · report writing · IEEE bibliography · research integrity · balanced academic analysis.
- **Production:** custom CLS · LuaLaTeX engineering · editorial design · Python graphics · tables and diagrams · build automation · systematic defect correction.
- **Detector:** lecturer requirement verification · academic and technical review · visual inspection · LTR/RTL/BiDi validation · defect detection · adversarial review · regression verification.

## Ownership map

| Path | Owner | Notes |
|---|---|---|
| `PRD.md`, `PLAN.md`, `TODO.md`, `README.md`, `CLAUDE.md` | master | |
| `docs/*` | master | except `docs/SOURCE_VERIFICATION.md` (research) |
| `prompts/` | master | verbatim prompts |
| `evidence/agents/*.md` (matrices, logs, demo) | master | compiled from real transcripts |
| `evidence/agents/logs/<session>.md` | that session | each session's own verbatim message log |
| `evidence/agents/collab/<role>-*.md` | that role | collaboration inputs |
| `evidence/sources/raw/` | research | raw Crossref/PubMed responses per source (DR-1); author e-mails stripped before tracking |
| `evidence/sources/verify/` | detector | independent DOI re-resolution output (DR-1, DOC-P10) |
| `evidence/repro/` | production (writes) · detector (verifies) | clean-clone build hashes (WF-06) |
| `chapters/`, `frontmatter/` (text), `references.bib`, `data/` | research | |
| `*.cls`, `CHANGELOG.md`, `main.tex`, `scripts/` (not `scripts/agents/`), `figures/`, `supplementary/` | production | |
| `scripts/agents/` | master | connectivity tooling |
| `qa/`, `tests/`, `.claude/skills/qa-*`, `evidence/` (other subfolders) | detector | |
| `qa/incidents/<ID>.md` → section "Fix (by Fixer)" | assigned Fixer | append-only; status changes belong to the detector |
| `.claude/skills/` (role Skills), `.claude/agents/` | master | |
| `build/` | production (full builds) | others use `build/<session>/` for small tests |
| **Phase 05 additions (D-034)** | | |
| `bsc-*.sty`, `config/metadata.tex`, `config/tex-packages.txt`, `tests/template-demo.tex` (showcase, a production document placed in `tests/` per the brief), `scripts/build.ps1`, `scripts/clean.ps1`, `scripts/charts/`, `scripts/cover/` | production | |
| `docs/DESIGN_SYSTEM.md`, `docs/CLS_DOCUMENTATION.md`, `docs/CLS_CHANGELOG.md`, `docs/BUILD_INSTRUCTIONS.md` | production | template documentation (HB-09); exception to `docs/*` = master |
| `evidence/design/`, `evidence/build/` | production | curated renders and build logs it produces |
| `tests/bidi-stress-test.tex` and every other regression fixture, `evidence/qa/`, `evidence/bidi/` (new files) | detector | regression fixtures are written by the detector **before** the fix |
| `docs/CONTENT_SPEC.md` | research | chapter content specification (headings, word budgets, components) |
| `config/page-budget.json` | master | |

## Independence rules
- The Fixer never sets an incident to CLOSED. The Detector never edits product files.
- The Detector runs on a different model from Production (D-011).
- Disputes go to the Master, who decides in `docs/DECISION_LOG.md` with rationale.
