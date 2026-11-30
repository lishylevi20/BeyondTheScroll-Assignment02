# AGENT-002: AGENT-001 guard reports "OK" while a harness variable survives

| Field | Value |
|---|---|
| Incident ID | AGENT-002 |
| Severity | Medium (the AGENT-001 regression guard is incomplete. No functional failure has been observed: transcripts and registration work) |
| Status | **CLOSED** (2026-11-30, VERIFY by L05-detector; residual risk V5 resolved by T-208, verified the same day) |
| Detected | 2026-11-30, by L05-detector during the independent VERIFY of AGENT-001 |
| Area | Multi-agent infrastructure |
| Responsible mechanism | `scripts/agents/Invoke-PeerSession.ps1` (hard-coded 14-name denylist plus a guard that checks only that list) |
| Fixer | L05-master (owner of `scripts/agents/`) |
| Verifier | L05-detector |

## Expected vs. actual
- **Expected:** after the clearing step, no harness-injected variable remains, and the guard fails closed if any does (AGENT-001 §6).
- **Actual:** `CLAUDE_CODE_AGENT` is set in a Claude Code tool shell and is **not** on the denylist. After the clearing step it is still set, and the script still prints `inherited markers cleared: OK` and exits 0.

## Reproduction (read-only)
```powershell
pwsh -NoProfile -Command ". ./scripts/agents/Invoke-PeerSession.ps1 -Name L05-detector -Agent qa-detector -Model opus -DryRun; (Get-ChildItem env: | ? Name -match '^(CLAUDE|AI_AGENT|TRACEPARENT)').Name"
```
Output: `... (inherited markers cleared: OK)` then `CLAUDE_CODE_AGENT`. Evidence: `evidence/agents/AGENT-001-verify-detector.txt` §2 and §6.

## Weaknesses in the mechanism
1. **Denylist, not a pattern.** The list was copied from the 2.1.332 binary, so any variable a later version adds passes silently.
2. **The guard can only pass.** `Remove-Item` is followed by `Test-Path` on the same list, so the `throw` branch can never run, and no negative test exercises it (CLAUDE.md: every check needs a negative test).
3. **Unknown impact.** Whether `CLAUDE_CODE_AGENT` affects a peer started with an explicit `--agent` was not tested. That is not evidence of harm, and it is not evidence of safety either.

## Requested fix (at the mechanism)
The guard should fail on any remaining variable that matches `^(CLAUDE|CLAUDECODE|AI_AGENT$|TRACEPARENT$)`, apart from an explicit allowlist with a stated reason for each entry. It also needs a `-SelfTest` negative control: plant an unknown `CLAUDE_CODE_X` that is excluded from clearing, and confirm the script throws.

## Fix (by Fixer: L05-master, 2026-11-30)
- **Root cause (confirmed):** the denylist came from the `vut` function only. `CLAUDE_CODE_AGENT` is added when the parent session runs with `--agent`, which the master does not but the detector does. The guard re-tested the same list, so its `throw` branch was unreachable.
- **Mechanism changed:** `scripts/agents/Invoke-PeerSession.ps1` now clears by **pattern** `^(CLAUDECODE|CLAUDE_CODE_.+|CLAUDE_PID|CLAUDE_EFFORT|AI_AGENT|TRACEPARENT)$`. The only allowlist is variables set persistently at User or Machine scope (deliberate user configuration, not inheritance; currently none). A single function, `Assert-NoInheritedMarkers`, is used both before launch and in the self-test.
- **Negative control added:** `-SelfTest` plants `CLAUDE_CODE_SELFTEST_MARKER` (on no list) and checks three things: (1) the guard detects it; (2) the **same assertion throws** while markers survive; (3) the assertion passes after clearing. Result: 3 × PASS, exit 0.
- **Reproduction rerun** with `CLAUDE_CODE_AGENT` planted: 11 markers cleared, including `CLAUDE_CODE_AGENT`; `residual:` empty.
- **Impact on running peers:** none. They were launched from the master's shell, which has no `CLAUDE_CODE_AGENT`. The other 10 markers were on the old list, so no relaunch is needed.
- Status is left for L05-detector to set (Fixer does not self-approve).

## Closure criteria
The reproduction above shows no residual variable, the negative control throws, and L05-detector sends VERIFY.

## Verification (by L05-detector)
Date 2026-11-30. All runs were made from the detector's tool shell, which holds `CLAUDE_CODE_AGENT`, the exact variable behind this defect. Raw output: `evidence/agents/AGENT-002-verify-detector.txt`.

| # | Check | Result |
|---|---|---|
| V1 | Original reproduction (dot-sourced `-DryRun`) | PASS: 11 markers cleared including `CLAUDE_CODE_AGENT`; independent residual scan `[]`; exit 0 |
| V2 | `-SelfTest` as requested | PASS: 3 × PASS, exit 0 |
| V3 | `-SelfTest` from a **clean** shell (all real markers removed first), so that only the planted marker can make the assertion throw | PASS: the assertion throws listing only `CLAUDE_CODE_SELFTEST_MARKER`. The throw branch is proven reachable by the planted marker alone, not merely by the shell's real markers (in V2 those would have triggered it anyway) |
| V4 | Detector-chosen unknown marker `CLAUDE_CODE_DETECTOR_PROBE` (a name the fixer did not pick) | PASS: cleared; residual `[]` |
| V5 | Pattern boundary: `CLAUDE_AGENT_PROBE`, `CLAUDE_SESSION_PROBE` | **Residual risk, not a defect:** both survive and the script still prints `residual: none`. The fixer narrowed the requested `^CLAUDE` prefix to `CLAUDE_CODE_.+` and named singles, and gave no reason for doing so. No current harness variable uses such a name (V1 shows the full set), so nothing fails today. A future one would repeat this incident's failure mode silently |
| V6 | The allowlist (User/Machine scope) | Empty for both scopes, so nothing is exempted today |

**Further observations (Low, not blocking):**
1. Line 69 prints the literal text `residual: none`; it does not print a computed value. That is true only within the pattern (see V5).
2. ~~Protocol deviation~~ **Withdrawn (2026-11-30):** the "Fix (by Fixer)" section that L05-master wrote in this file was allowed by `docs/AGENT_ROLES.md` line 32 and `.claude/skills/qa-fixer/SKILL.md` line 33. The detector checked only CLAUDE.md, which did not mention the exception at the time. CLAUDE.md now states it (D-024). Minor remaining point: the section was inserted before "Closure criteria", not appended at the end of the file. The rule's "append-only" wording does not say where in the file the section goes.

**Verdict:** the registered defect is fixed at the responsible mechanism. `CLAUDE_CODE_AGENT` is cleared, the guard is computed from the same pattern, and a negative control proves that the throw branch fires. Status → **CLOSED**. Residual risk V5 is handed to L05-master to accept or widen the pattern to `^CLAUDE` (the User/Machine allowlist already protects deliberate configuration). Widening would need a new FIX and VERIFY.

## Residual V5: T-208 verification (by L05-detector, 2026-11-30)
The Fixer widened the pattern to `^(CLAUDE.*|AI_AGENT|TRACEPARENT)$` and added a documented name allowlist (`CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_GIT_BASH_PATH`, `CLAUDE_CODE_USE_BEDROCK`, `CLAUDE_CODE_USE_VERTEX`). Raw output: `evidence/agents/T-208-verify-detector.txt`.

| # | Check | Result |
|---|---|---|
| T1 | Fixer `-SelfTest` | PASS: 6 × PASS, exit 0 (now includes the V5 probes and a preservation control) |
| T2 | **Detector regression test** `tests/agents/Test-PeerSessionGuard.ps1 -NegativeControl` (independent of the Fixer's self-test). It plants 8 markers, including `CLAUDE_DETECTOR_T208`, checks the residual from outside, checks that `CLAUDE_CONFIG_DIR` is preserved, and checks that the assertion throws on a marker planted late | PASS on the real wrapper |
| T3 | Negative control: the same test run on a **mutant** copy with the pre-T-208 narrow pattern (written to `%TEMP%` only) | PASS: the mutant is caught (3 probes survive; the assertion does not throw) |
| T4 | Original reproduction | PASS: residual `[]` |

**Low, open, not blocking:**
- (a) ~~The `.DESCRIPTION` block in the script (line 14) still documents the old narrow pattern.~~ **Resolved 2026-11-30:** line 14 now reads `^(CLAUDE.* | AI_AGENT | TRACEPARENT)$`. The detector re-ran `tests/agents/Test-PeerSessionGuard.ps1 -NegativeControl` and it PASSED.
- (b) The allowlist exempts by name regardless of where the value came from. If a future harness injected `CLAUDE_CONFIG_DIR`, it would pass. This is accepted as documented, because none of these names carries session lineage.

Residual V5: **RESOLVED**.
