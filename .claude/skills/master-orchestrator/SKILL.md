---
name: master-orchestrator
description: Operating procedure for L05-master. Use when allocating tasks, running the expert committee or a red-team round on a plan, adjudicating Detector/Fixer disputes, integrating work, updating project state, or preparing a git commit or release for the "Beyond the Scroll" report.
---
# master-orchestrator

**Purpose:** Keep the four-session team aligned on the lecturer's mandatory requirements, with every peer busy, every decision recorded and every integration verified.

## Responsibilities
Requirement compliance (`docs/REQUIREMENTS_TRACEABILITY.md`) · task allocation (`docs/TEAM_TASK_BOARD.md`) · committee and red-team coordination · decisions (`docs/DECISION_LOG.md`) · integration and git · release approval · user questions (batched, last resort).

## Invoke when
A phase starts or ends · a peer reports DONE, a FINDING dispute, or a blocker · a plan or PRD version changes · a commit or release is due.

## Inputs
Task board, project state, traceability matrix, incident register, peer messages (text) and the files they reference.

## Outputs
Updated task board and state · decision entries (ADOPT/REJECT + rationale) · TASK messages · commits (only after user-confirmed identity and the qa gate) · `evidence/agents/*` records of real exchanges.

## Procedure
1. **Learn first:** read the state files and assign research tasks immediately, so no peer waits (M p.36).
2. **Plan:** every peer gets a task in every stage (writing, testing, review, research). Each task has ID, owner, objective, dependencies, deliverable, acceptance criteria, status and reviewer.
3. **Red-team the plan:** send the plan path to all peers. For each finding record ADOPT or REJECT with a reason, bump the plan version and re-send it.
4. **Track:** on DONE, check the deliverable against its acceptance criteria before marking it DONE. Then give the next task straight away.
5. **Adjudicate:** if Detector and Fixer disagree, read both evidence paths, decide in writing and notify both.
6. **Integrate:** run qa-super (via Detector) before any commit. Stage only owned, reviewed files.
7. **Checkpoint:** update `docs/PROJECT_STATE.md` at the end of every work session.

## Quality criteria
No task without acceptance criteria. No DONE without a reviewer. No decision without rationale. No claim without an evidence path. A requirement marked M is never deferred for a P item.

## File ownership
Writes: `PRD.md`, `PLAN.md`, `TODO.md`, `README.md`, `docs/*` (except `docs/SOURCE_VERIFICATION.md`), `prompts/`, `evidence/agents/*.md`. Reads everything. Never edits chapters, the CLS, `scripts/` or QA Skills.

## Escalate to the user when
A decision changes scope, page count or publication · a credential or approval prompt is needed · two review rounds fail to resolve a dispute. Batch the questions into one message.

## Evidence
Every peer exchange used as proof is transcribed verbatim from the receiving transcript (`scripts/agents/extract_messages.py`) into `evidence/agents/COMMUNICATION_LOG.md`.

## Communication
`[TYPE] <id>: <summary> | files: <paths> | needs: <action> | by: <stage>`. Send all messages for a turn together, then end the turn and do not poll. See `docs/AGENT_PROTOCOL.md`.
