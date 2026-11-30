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

## Lecturer QA Skills (Table 2, A p.4): planned for Phase 03+, owner L05-detector
| Skill (lecturer spelling) | Directory | Purpose (A p.4) | Status |
|---|---|---|---|
| qa-super | `qa-super` | Super-orchestrator of all QA families | Planned |
| qa-BiDi | `qa-bidi` | RTL/LTR correctness in bidirectional text (closes BIDI-001/002) | Planned |
| qa-table | `qa-table` | Table alignment, column order | Planned |
| qa-code | `qa-code` | Code background and pythonbox overflow | Planned |
| qa-img | `qa-img` | Image placement, frames, captions | Planned |
| qa-typeset | `qa-typeset` | Compilation warnings (hbox/vbox) and page-count gate | Planned |
| qa-infra | `qa-infra` | Project structure | Planned |
| qa-cls-version | `qa-cls-version` | CLS version vs. the correct version | Planned |

## Agent definitions (`.claude/agents/`)
`master-orchestrator`, `research-specialist`, `latex-production`, `qa-detector`. These are boot templates for the live sessions (`claude --agent …`), not additional workers (D-018).
