# Project State

**Current phase:** Phase 03 / 03B (expert committee, PRD, planning): **COMPLETE**, 2026-11-30.
**Next:** Phase 04, CLS stages 1–3 and the core QA Skills (PLAN §1). It starts **only on the user's instruction**. Human decision H0/D-028 is needed at CLS stage 1.

## Phase history
| Phase | Outcome |
|---|---|
| 01 / 01B | Requirements, environment, smoke test, BIDI-001/002, git init |
| 02 / 02B | Four-session team; AGENT-001 (found by **student's visual inspection**) fixed; 12/12 mesh; collaboration review; AGENT-002 |
| 03 | Human confirmations recorded (D-026); T-208 fixed and verified; **AGENT-001 CLOSED** by the detector, with human confirmation; first commit `81e5aef`; committee papers C-01…C-04 and adjudication; matrix v2; PRD v1.0; three independent reviews; ENV-001 found |
| 03B | Detector's API ENOTFOUND interruption recovered (review re-sent from a "not started" checkpoint); one adjudication pass over 48 findings → PRD v1.1; focused follow-up → **G1 PASS** → PRD v1.2; PLAN v1.2; TODO; milestone commit |

## Team (live, verified 2026-11-30)
| Session | Model | PID | Registered | Transcript |
|---|---|---|---|---|
| L05-master | Opus 5.5 | 2792 | ✔ | ✔ |
| L05-research | opus | 25820 | ✔ | ✔ |
| L05-production | sonnet | 30512 | ✔ | ✔ |
| L05-detector | opus | 15600 | ✔ | ✔ |

Exactly 4 ALIVE, no duplicates. The obsolete tabs were closed by the student (D-026).

## Phase 03 acceptance gate
| Criterion | Result | Evidence |
|---|---|---|
| Remaining Phase 02 tasks addressed | PASS | T-208 DONE; AGENT-001 CLOSED; board updated |
| AGENT-001 closure includes the actual human confirmation | PASS: the detector traced it to the human-typed record | `qa/incidents/AGENT-001.md`, D-026 |
| T-208 resolved and regression-tested | PASS: fixer self-test 6/6; detector test `tests/agents/Test-PeerSessionGuard.ps1 -NegativeControl` | `evidence/agents/T-208-*.txt` |
| Exactly four active sessions | PASS | `Get-AgentSessions.ps1` |
| Git identity recorded as confirmed | PASS | D-009, D-026 |
| Local commits created | PASS | `81e5aef` + the Phase 03 milestone commit |
| Real committee collaboration | PASS: 4 independent papers, 21 receiver-verified messages | `docs/EXPERT_COMMITTEE.md`, `evidence/agents/EXPERT_COMMITTEE_LOG.md` |
| PRD complete and independently reviewed | PASS: v1.2, 25 sections, 48 + 9 findings adjudicated, G1 PASS by the detector | `PRD.md`, `docs/PRD_REVIEW_HISTORY.md` |
| PLAN.md complete | PASS: detector checked 21/21 prompt §10 items | `PLAN.md` v1.2 |
| TODO.md complete | PASS: detector checked 21/21 prompt §11 items; 8/8 QA Skills scheduled | `TODO.md` |
| Page allocation = 25 | PASS: script check, contiguous 1–25 | `config/page-budget.json` |
| Every [M] requirement traceable | PASS: every [M] matrix row appears in PRD §7 (MA-01 added after RT-10) | matrix v2.1, PRD §7 |
| Additions don't replace required deliverables | PASS: priority rule; P items are separate rows | matrix §8 |
| Decisions and findings preserved | PASS | DECISION_LOG D-026…D-033 |
| Prompts archived verbatim | PASS | `prompts/03-…`, `prompts/03B-…` |
| State updated | PASS | this file |
| Screenshots | **PENDING (human)**; not blocking | list below |

## Open incidents
| ID | Status |
|---|---|
| BIDI-001, BIDI-002 | OPEN: TODO T-409…T-411 (CLS stage 2) |
| ENV-001 | OPEN (registered by the detector): 27 silent MiKTeX auto-installs; fix at CLS stage 1 (T-403), needs D-028 |
| AGENT-001, AGENT-002 | CLOSED |

## Pending human items
1. **D-028 (at CLS stage 1):** approve MiKTeX AutoInstall 1 → 0 (user scope). If declined, the fallback D-032 applies.
2. **D-008:** group members' GitHub handles, and the names approved for the public cover. Needed before H2 and publication.
3. **Genuine README screenshots:**
   - (a) the Windows Terminal tab bar showing the four `L05-*` tabs
   - (b) one peer tab showing a received `[TASK]` and its `[DONE]` reply (e.g. the detector's RT-PRD1)
   - (c) the `L05-detector` tab showing an AGENT-002 or T-208 VERIFY
   - (d) the master tab with incoming committee `[DONE]` messages
   - (e) later: the CLS stage-1 test page, a BiDi validation page and the final cover

## Next steps (Phase 04, not started)
T-401 qa-infra → (D-028) T-403 ENV-001 fix → T-404 CLS stage 1 → T-405/406/407 → T-409 qa-bidi tests → T-410/411 BIDI fixes. Research T-601/602 runs in parallel.
