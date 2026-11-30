---
name: agent-connectivity
description: Lecturer's five-step full-mesh PING/PONG test (L04 ch.11.7) for the L05 four-session team. Use when sessions are (re)started, when a message seems lost, or when asked to verify that L05-master, L05-research, L05-production and L05-detector can all reach each other. Also defines how each session answers PING.
---
# agent-connectivity

**Purpose:** Prove, with real messages, which of the 12 directed links between the four sessions work. Discovery is never treated as delivery.

## Responsibilities
Session discovery cross-checked against processes · PING/PONG execution · two matrices · diagnosis of failures.

## Invoke when
After launching or renaming sessions · before a multi-agent stage · when a peer does not respond.

## Inputs
Expected roster: L05-master, L05-research, L05-production, L05-detector (cwd `C:\Users\user\L05`).

## Outputs (written by L05-master)
`evidence/agents/PEER_DISCOVERY.md`, `evidence/agents/PING_PONG_MATRIX.md`, `evidence/agents/COMMUNICATION_LOG.md`. Each session also keeps its own `evidence/agents/logs/<name>.md`.

## Procedure: initiator (L05-master)
0. **Launch health check (AGENT-001 guard):** peers must be started only through `scripts/Start-AgentTeam.ps1`, which runs `scripts/agents/Invoke-PeerSession.ps1` to clear inherited child-session markers. **Failure signature:** a `claude.exe` with `--name L05-*` is ALIVE in the process table but has no registration in `~/.claude/sessions`, or the tab shows "Transcript saving is off - inherited CLAUDE_CODE_CHILD_SESSION marker", or no `<sessionId>.jsonl` exists after the session's first turn. If you see it, stop, register or reopen AGENT-001, and relaunch through the script. Never use `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE` as a workaround.
1. **Find terminals:** `pwsh -File scripts/agents/Get-AgentSessions.ps1`. This cross-checks `~/.claude/sessions/*.json` against running processes and gives name, pid, cwd, status and ALIVE/STALE.
2. **Who do I know:** run ListAgents. A live session missing from the list is marked UNKNOWN.
3. **PING all peers in one turn:** send each peer `[PING] mesh-<run>: from L05-master | needs: (a) reply PONG with your name + ListAgents roster, (b) PING every other session **including L05-master** (lecturer: "including the sender"; omitted in mesh-01, so mesh-01b was needed), (c) answer every PING you get, (d) when done send L05-master one MESH line`. End the turn and do not poll.
4. **Collect:** each PONG fills a "who reached whom" cell (row = sender of the PING, column = responder). Each roster fills "who knows whom". Each MESH line reports that peer's own PONGs received.
5. **Report** when all have answered or after about 5 minutes: both matrices, PASS/FAIL/UNTESTED per directed link (self excluded), and a verdict `Full mesh: N of 12 links work`. Every PASS must be backed by a message found in the *receiving* session's transcript (`scripts/agents/extract_messages.py`).

## Procedure: responder (every peer)
- On `[PING] <run>: from X`, run ListAgents, then reply to X: `[PONG] <run>: <your exact session name> | roster: <names ListAgents shows>`.
- PING every other session (including the requester, never yourself) in one turn: `[PING] <run>: from <you>`.
- Answer every PING with a PONG. Do not PONG a PONG (that would loop).
- When you have the PONGs you expect, or after about 3 minutes, send the requester `[MESH] <run>: <you> received PONG from <names>; missing <names>`.
- Append each message you sent and received, verbatim, to `evidence/agents/logs/<your name>.md`.

## Quality criteria
12 directed links, each PASS, FAIL or UNTESTED. Self-links excluded. Missing reply = FAIL (or UNTESTED if never sent). No inferred delivery.

## Diagnosis checklist (on FAIL)
Name mismatch (`/rename`, `--name`) · registration file missing or stale · process not alive · `crossSessionInbound` set to hold or refuse · session busy or waiting on a permission prompt · different cwd or WSL · Claude Code < 2.1.234 · message queue full (50) or flood-limited.

## Escalation
If a human action is needed (approve a prompt, rename, restart a tab), give one concrete instruction naming the tab.

## Communication
Exactly the PING / PONG / MESH formats above. Nothing else.
