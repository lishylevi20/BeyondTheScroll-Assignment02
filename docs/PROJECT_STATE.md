# Project State

**Current phase:** Phase 02 / 02B (multi-agent orchestration and connectivity), 2026-11-30.
**Phase status:** see the completion gate below. **Next:** Phase 03 (expert committee → PLAN v1 → PRD), **only after explicit user authorisation.**

## Phase history
| Phase | Outcome |
|---|---|
| 01 / 01B | Requirements, environment, smoke test, BIDI-001/002, git init (no commits) |
| 02 | Decisions D-006…D-009 resolved; 6 role Skills + 4 agent definitions; team docs; first peer launch → peers unregistered |
| 02B | **Student spotted the "Transcript saving is off" warning in the peer tabs** (human supervision) → AGENT-001 root-caused from the binary and fixed in the launcher; peers relaunched; 12/12 mesh; collaboration exercise; detector found AGENT-002, fixed by the master and handed to the detector for verification |

## Team (live)
| Session | Model | PID | Agent definition | Registered | Transcript |
|---|---|---|---|---|---|
| L05-master | Opus 5.5 | 2792 | (main) | ✔ | ✔ |
| L05-research | opus | 25820 | research-specialist | ✔ | ✔ |
| L05-production | sonnet | 30512 | latex-production | ✔ | ✔ |
| L05-detector | opus | 15600 | qa-detector | ✔ | ✔ |

## Phase 02 completion gate
| Criterion | Result | Evidence |
|---|---|---|
| Four independent sessions exist | PASS | `evidence/agents/PEER_DISCOVERY.md`, `AGENT-001-after.txt` |
| Unique names | PASS | Registry `nameSource=user`, no duplicates |
| Each has a role | PASS | `docs/AGENT_ROLES.md`, `--agent` definitions |
| Role Skills exist and are usable | PASS: 6 registered by the harness and used (`agent-connectivity` by all 4) | `.claude/skills/*`, `docs/SKILLS_INVENTORY.md` |
| Peer discovery tested | PASS: 12/12 | `PEER_DISCOVERY.md` |
| 12 directed links tested | **PASS: 12/12** (receiver-transcript verified) | `PING_PONG_MATRIX.md` |
| Actual messages preserved | PASS | `COMMUNICATION_LOG.md` (extracted from 4 transcripts) + `evidence/agents/logs/*` |
| File ownership defined | PASS | `docs/AGENT_ROLES.md` |
| Detector/Fixer independent | PASS: demonstrated (AGENT-002: detector found, master fixed, detector verifies; AGENT-001 verified by detector, not by the fixer) | `qa/incidents/AGENT-00*.md` |
| Collaboration exercise executed | PASS | `COLLABORATION_DEMO.md` |
| BIDI-001/002 tracked | PASS: both OPEN, scheduled T-301/T-302 | `qa/INCIDENT_REGISTER.md` |
| Mandatory requirements prioritised | PASS | `CLAUDE.md`, traceability matrix unchanged |
| Prompts archived verbatim | PASS | `prompts/02-*.md`, `prompts/02B-*.md` |
| State updated | PASS | this file |
| Screenshots | **PENDING (human)** | none captured, none fabricated |

## Open incidents
| ID | Status |
|---|---|
| BIDI-001, BIDI-002 | OPEN: CLS stage (T-301/302) |
| AGENT-001 | VERIFIED-PENDING-HUMAN: needs the student's confirmation that the warning is gone from all 3 peer tabs |
| AGENT-002 | **CLOSED** by L05-detector (V1–V4 PASS). Residual V5 accepted temporarily (D-025) → T-208 before the next peer relaunch |

## Pending user actions
1. Look at the three peer tabs and confirm the "Transcript saving is off" warning is **absent** (closes AGENT-001).
2. Take screenshots for the README (list in the Phase 02B report).
3. Reply "confirm identity" for the git author (D-009) so the first commit can be made.

## Next steps (Phase 03, not started)
Expert committee (M p.36 principles) → PLAN v1 with a 25-page budget, red-teamed by all peers → PRD → CLS stage 1 (engine and fonts per D-022, BIDI-001/002 A/B tests).
