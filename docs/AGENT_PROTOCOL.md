# Agent Communication and Review Protocol

## Transport
Cross-session messaging (L04 ch.11): `ListAgents` discovers peers and `SendMessage` sends plain text by session name over a local named pipe. Messages carry **text only**: no files, no history, and slash commands are not executed. **A message never grants approval.**

## Message format (one line, plus paths)
```
[TYPE] <id>: <summary ≤ 20 words> | files: <paths> | needs: <action> | by: <stage/time>
```
TYPE ∈ `TASK` · `DONE` · `FINDING` · `FIX` · `VERIFY` · `QUESTION` · `DECISION` · `PING` · `PONG` · `MESH`.
Rules: reference files and don't paste them · one message per handoff · no acknowledgements unless requested · send all of a turn's messages together, end the turn, and don't poll · max about 15 lines when a short inline list is unavoidable.

## Task lifecycle
`TODO → IN PROGRESS → REVIEW → DONE` (or `BLOCKED`). The owner moves a task to REVIEW with a `[DONE]` message. Only the review owner's acceptance moves it to DONE, recorded by the master on `docs/TEAM_TASK_BOARD.md`.

## Detector–Fixer review cycle

| # | Step | Actor | Output |
|---|---|---|---|
| 1 | DETECT | Detector | Text **and** geometric or visual check result |
| 2 | CLASSIFY | Detector | Severity (Critical/High/Medium/Low), area, recurring vs local |
| 3 | REPRODUCE | Detector | Minimal reproduction + evidence in `evidence/<area>/` |
| 4 | ANALYZE ROOT CAUSE | Fixer (Detector may hypothesise) | Confirmed facts vs hypotheses in the incident file |
| 5 | FIX RESPONSIBLE MECHANISM | Fixer | Change in the CLS, Skill or generator (+ version/changelog) |
| 6 | REGENERATE | Fixer | Fresh build (holding `build/.lock`) |
| 7 | RETEST | Fixer | Detector-written regression test passes; negative control still fails |
| 8 | INDEPENDENTLY VERIFY | Detector | Reruns reproduction + regression on a fresh build → `[VERIFY] PASS/FAIL` |
| 9 | CLOSE | Detector (Master adjudicates disputes) | Status CLOSED with the fixing version |

**Required per defect:** unique ID · severity · actual evidence · expected behaviour · actual behaviour · reproduction instructions · assigned Fixer · root-cause analysis · responsible Skill/CLS/generator · regression test · independent closure verification. Template: `qa/incidents/BIDI-001.md`. Register: `qa/INCIDENT_REGISTER.md`.

**Prohibited:** Fixer self-approval; Detector editing product files; manual one-off patches for recurring defects; closing without a regression pass.

## Connectivity
Full-mesh PING/PONG per the `agent-connectivity` Skill. Delivery is proven only by the receiving session's transcript (D-017).

## Escalation to the user
Only the master contacts the user, in one batched message, for approvals, credentials, scope or page changes, or unresolved disputes.
