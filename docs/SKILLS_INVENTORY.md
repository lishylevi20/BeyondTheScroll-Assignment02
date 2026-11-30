# Skills Inventory

Submission requirement (A p.4): list every Skill used **and include the files**. All Skills are project-level, in `.claude/skills/<name>/SKILL.md` (tracked in git).

## Role and process Skills (Phase 02)
| Skill | Used by | Purpose | Status |
|---|---|---|---|
| `master-orchestrator` | L05-master | Task allocation, plan red-team, adjudication, integration, checkpoints | Created; registered by harness |
| `research-specialist` | L05-research | Source verification, evidence interpretation, IEEE bib, chapter drafting | Created; registered |
| `latex-production` | L05-production | CLS, build loop, charts, BiDi layer, pagination | Created; registered |
| `qa-detector` | L05-detector | Detect → classify → reproduce → register → regression → verify | Created; registered |
| `qa-fixer` | L05-production (L05-research for content) | Fix at the responsible mechanism; never self-approve | Created; registered |
| `agent-connectivity` | all | Lecturer's five-step full-mesh PING/PONG test, plus step 0 launch health check (AGENT-001 signature) | Created; registered; **used in Phase 02 (mesh-01/01b, 12/12)**; corrected after use ("including the sender") |

## Lecturer QA Skills (Table 2, A p.4): scheduled (PRD v1.1 §19, TODO), owner L05-detector
Each Skill = `SKILL.md` + script in `tests/<x>/` + a planted fixture that must FAIL + a clean fixture that must PASS + a run log in `qa/reports/`. Each Skill is built **before** the artefact it guards. The source files stay in the final repository (SK-00).

| Skill (lecturer spelling) | Directory | Purpose (A p.4) + handbook family (B ch.19) | Due (TODO) | Status |
|---|---|---|---|---|
| qa-infra | `qa-infra` | Project structure; repository privacy scan; TeX package manifest (file structure) | before CLS stage 1 (T-401) | Planned |
| qa-cls-version | `qa-cls-version` | CLS version vs. CHANGELOG (template) | CLS stage 1 (T-405) | Planned |
| qa-typeset | `qa-typeset` | hbox/vbox, page count, page spans, fill, spacing hacks, span-size/contrast scan, PDF privacy scan (pagination) | CLS stage 1 (T-406) | Planned |
| qa-BiDi | `qa-bidi` | c1–c3 + c5 (directionality); closes BIDI-001/002 | CLS stage 2, before the fixes (T-409) | Planned |
| qa-table | `qa-table` | Alignment, column order, header row (tables) | CLS stage 4 (T-502) | Planned |
| qa-code | `qa-code` | Code background, pythonbox overflow (code); targets the Ch. 5 listing and the supplementary PDF | CLS stage 4 (T-503) | Planned |
| qa-img | `qa-img` | Placement, frames, captions, provenance, manifest (images **and cover**) | CLS stage 4 (T-504) | Planned |
| qa-super | `qa-super` | Orchestrates all; **references** family (two-way IEEE, DOI re-resolution); content lints (causal verbs, lexicon, design tag, number match, balance) | once ≥ 3 Skills exist (T-508, T-606) | Planned |

Additional Skills are added only with measurable value (PRD §19). None is planned beyond the 8 lecturer Skills and the 6 role/process Skills.

## Adopted test assets (detector)
- `tests/agents/Test-PeerSessionGuard.ps1`: AGENT-001/002/T-208 guard regression, with a mutant negative control.
- `tests/a11y/palette_contrast.py`: WCAG contrast of the palette, with a negative control (to be extended to the CLS usage pairs, T-407).

## Agent definitions (`.claude/agents/`)
`master-orchestrator`, `research-specialist`, `latex-production`, `qa-detector`. These are boot templates for the live sessions (`claude --agent …`), not additional workers (D-018).
