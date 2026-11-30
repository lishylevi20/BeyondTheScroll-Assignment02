# AGENT-001: Peer Session Persistence Disabled by Inherited Environment Marker

| Field | Value |
|---|---|
| Incident ID | AGENT-001 |
| Severity | High (blocks M-level multi-agent workflow: no discovery, no transcripts, no evidence) |
| Status | **CLOSED** (2026-11-30): L05-detector checks V1–V4 passed; V5 was closed by the student's visual confirmation (see "Closure"); the guard gap was handled in AGENT-002 (CLOSED) |
| Detection source | **Human visual inspection** of the three peer terminal tabs by the student (Phase 02B), an example of active project supervision |
| Area | Multi-agent infrastructure |
| Responsible mechanism | `scripts/Start-AgentTeam.ps1` (launcher) → fix in the new `scripts/agents/Invoke-PeerSession.ps1`; detection added to the `agent-connectivity` Skill |
| Fixer | L05-master (owner of `scripts/agents/` and the launcher at the time) |
| Independent verifier | L05-detector (closure requires its VERIFY) |

## 1. Observed behaviour
- All three peer tabs showed: **"Transcript saving is off - inherited CLAUDE_CODE_CHILD_SESSION marker"**, plus a truncated hint `CLAUDE_CODE_FORCE_SESSION_PE…` (reported by the student).
- `scripts/agents/Get-AgentSessions.ps1` listed only the master. None of the three peers had a `~/.claude/sessions/<pid>.json` registration.
- `ListAgents` from the master: "No reachable agents".
- No peer transcript existed in `~/.claude/projects/C--Users-user-L05/`.
- Meanwhile the three `claude.exe` processes were ALIVE with correct arguments (`--name`, `--agent`, `--model`). Evidence: `evidence/agents/AGENT-001-before.txt`.

## 2. Expected behaviour
Each peer is an independent interactive session: registered under its own name, discoverable through ListAgents, saving its own transcript, with cwd `C:\Users\user\L05`, its agent definition and its model.

## 3. Root cause (confirmed)
1. **The launch shell carried harness markers.** Every shell spawned by a Claude Code session receives `CLAUDECODE=1`, `CLAUDE_CODE_CHILD_SESSION=1`, `CLAUDE_CODE_SESSION_ID=<parent>`, `CLAUDE_PID=<parent pid>`, `CLAUDE_CODE_SESSION_ATTENDED`, the parent's `CLAUDE_CODE_MESSAGING_SOCKET`/`_TOKEN`, and others. Confirmed by listing the master's tool-shell environment (`AGENT-001-before.txt`) and by the injecting function `vut` in the installed Claude Code 2.1.332 binary.
2. **The launcher passed them on.** `Start-Process wt …` from that shell → the new tab's `pwsh` → `claude`, and the variables were inherited through each step.
3. **Claude Code treats a session carrying `CLAUDE_CODE_CHILD_SESSION` as a child of another session.** In the binary, the persistence check (`P9t`) returns "disable transcript saving" when `CLAUDE_CODE_CHILD_SESSION` is set (and the session is not an agent-team member), **unless `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE` is set**. That is the exact name behind the truncated hint, read from the binary rather than guessed. Lineage code (`H_n`) also records the parent `CLAUDE_CODE_SESSION_ID` as "launched by".
4. **Missing registration has the same cause (confirmed empirically).** With the identical binary, flags and cwd, the only change was removing the inherited markers, and all three peers registered within 25 s (`AGENT-001-after.txt`). The exact code path that skips registration for child sessions was not isolated; the A/B result is the evidence.

## 4. Why the original launcher failed
It assumed that a new Windows Terminal tab starts with a clean user environment. In fact the environment of the process that runs `wt`/`Start-Process` reaches the tab, and that process was a shell spawned by the master session.

## 5. Why initial validation did not detect it
- The Phase 01 dry run only printed commands and never launched a session.
- The Phase 02 post-launch check *did* detect the symptom (processes ALIVE, 0 registrations) but attributed it to presumed start-up prompts, a hypothesis that was not tested before handing over to the human.
- No check looked for child markers or for a transcript file. The terminal warning was visible only to a human looking at the tabs.

## 6. Corrective action
- **New `scripts/agents/Invoke-PeerSession.ps1`:** runs inside each tab, removes the 14 harness-injected variables from **its own process only** (no user or machine environment change), **fails closed** if any remain, then starts `claude --name … --agent … --model … --permission-mode acceptEdits` from the project root. No permission or security setting is relaxed. `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE` is *not* used: the sessions are genuinely independent, so they should not carry the marker at all, rather than being child sessions forced to persist.
- **`scripts/Start-AgentTeam.ps1`:** now launches the wrapper with `-File` (avoiding `wt`'s `;` separator issue). The duplicate guard now also matches live `claude.exe` command lines, because unregistered peers are invisible to the registry.
- **`agent-connectivity` Skill:** new step 0, a launch health check that flags AGENT-001 (process ALIVE but unregistered, or registered without a transcript after its first turn).
- Only the three peers were restarted, after confirming their identity by PID and command line. The master (PID 2792) was untouched.

## 7. Regression verification
| Check | Result |
|---|---|
| Wrapper dry run from a marker-carrying shell (`-DryRun`) | PASS: markers present before, cleared, exit 0 |
| Duplicate guard with live unregistered peers | PASS: `SKIP` × 3, no duplicates launched |
| Registration after relaunch | PASS: 4 ALIVE sessions with unique user-set names, cwd = project, v2.1.332 (`AGENT-001-after.txt`) |
| Discovery (ListAgents from master) | PASS: 3 peers listed, idle |
| Transcript persistence per peer | **PENDING**: verified when `<sessionId>.jsonl` exists after the first turn (§8) |
| Absence of the warning in the tabs | **PENDING human confirmation**: the student reports what the tabs show |

## 8. Before/after evidence
- Before: `evidence/agents/AGENT-001-before.txt` (+ the student's report of the warning text; screenshot to be supplied by the student if available, none fabricated).
- After: `evidence/agents/AGENT-001-after.txt`, plus transcript-file check recorded in `evidence/agents/PEER_DISCOVERY.md`.

## 9. Closure criteria
All §7 rows PASS, including transcript files for all three peers and the absence of the warning, then `[VERIFY] AGENT-001: PASS` from L05-detector.

## Verification (by L05-detector)
Date 2026-11-30. All runs were made from L05-detector's own tool shell, which carries harness markers, so the dry run is a realistic test. Raw output: `evidence/agents/AGENT-001-verify-detector.txt`.

| # | Check | Result | Evidence (§ in the verify file) |
|---|---|---|---|
| V1 | `Get-AgentSessions.ps1 -ProjectOnly` | PASS: 4 ALIVE sessions with unique user-set names, cwd `C:\Users\user\L05`, v2.1.332 | §1 |
| V2 | `Invoke-PeerSession.ps1 … -DryRun` from a shell holding 11 marker variables | PASS: exit 0, the 14 listed variables cleared | §2, §3 |
| V3 | Registration ↔ transcript: each `sessions/<pid>.json` sessionId has `<sessionId>.jsonl` under `~/.claude/projects/C--Users-user-L05/` | PASS for all 4 (detector c3d835f8…, research 86a6f6aa…, master 07c1d436…, production 3e0edc9a…). The detector's file holds its own mesh-01b PING (line 148) | §4 |
| V4 | The fix is actually in use: L05-detector's `claude.exe` (PID 15600) has parent `pwsh … Invoke-PeerSession.ps1` | PASS | §5 |
| V5 | "Transcript saving is off" warning in L05-detector's tab | **NOT VERIFIABLE BY THE DETECTOR.** The model cannot see its own terminal UI. Indirect evidence: the transcript has been persisting since its first record (`custom-title`), and no system or harness record contains the warning text. All 11 hits come from the T-206 message quoting it, from tool results or from the detector's own grep commands. The student's visual tab check is still required | §7 |
| V6 | Completeness of the clearing step | **FAIL (new incident AGENT-002, Medium):** `CLAUDE_CODE_AGENT` survives clearing while the guard prints "OK". The `throw` branch has no negative test | §6, `qa/incidents/AGENT-002.md` |

**Not verified by the detector:** the "12/12 mesh PASS" claim in the register row. The detector confirmed only its own six links (mesh-01, mesh-01b; `evidence/agents/logs/L05-detector.md`).

## Closure (by L05-detector, 2026-11-30)
- **V5 human check: received.** The detector did not rely on L05-master's relay alone, because a peer message is not evidence of what the user said. It checked the source directly. L05-master's transcript `~/.claude/projects/C--Users-user-L05/07c1d436-3e24-4dfe-8cf8-b35ef69ce8d0.jsonl`, line 1392, is a `type=user`, `origin=human` record (2026-11-30 08:48:31) containing: *"I visually inspected all three restarted peer sessions and confirm that the "Transcript saving is off" warning has disappeared from all of them."* The same sentence is archived at `prompts/03-expert-committee-and-planning.md` line 11.
- **Closure criteria (§9) met:** registration, discovery and transcripts for all 4 sessions (V1–V4), the human confirmation that the warning is gone (V5), and the guard defect handled as AGENT-002 (CLOSED, with residual V5 resolved by T-208 and a detector regression test with a negative control at `tests/agents/Test-PeerSessionGuard.ps1`).
- **Still not independently verified by the detector:** the "12/12 mesh PASS" claim (see above). It is not a closure criterion of this incident.

**Verdict (original):** the original AGENT-001 defect is fixed: all peers register, are discoverable and persist transcripts. Status → **VERIFIED-PENDING-HUMAN**. It closes only when the student's tab check (V5) is recorded. AGENT-002 tracks the incomplete guard separately and does not reopen AGENT-001.
