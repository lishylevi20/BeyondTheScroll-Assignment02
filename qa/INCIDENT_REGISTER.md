# Incident Register

Every genuine defect found by any agent or check is registered here, then investigated in `qa/incidents/<ID>.md`.
Rule (lecturer iron law, assignment p.3): a recurring defect is fixed in the responsible Skill, the CLS or the generator, never by hand-editing output. An incident closes only when a regression test passes and the evidence is stored.

| ID | Title | Severity | Status | Detected (stage / date) | Fix location (planned) | Regression test | Evidence |
|---|---|---|---|---|---|---|---|
| [BIDI-001](incidents/BIDI-001.md) | Decimal inside inline Hebrew renders reversed (1.0 → 0.1) | High | OPEN | Phase 01 toolchain smoke test / 2026-11-30 | CLS + qa-bidi | `tests/bidi/regression-numerics.tex` (to be written) | `evidence/bidi/BIDI-001-*` |
| [AGENT-001](incidents/AGENT-001.md) | Peer session persistence disabled by inherited environment marker | High | VERIFIED-PENDING-HUMAN (L05-detector VERIFY 2026-11-30: registration, discovery and transcripts PASS for all 4; the student's tab check is outstanding; 12/12 mesh claim not re-verified by the detector) | Phase 02B, **human visual inspection** / 2026-11-30 | `scripts/Start-AgentTeam.ps1` → `scripts/agents/Invoke-PeerSession.ps1`; `agent-connectivity` Skill step 0 | Wrapper `-DryRun` + duplicate guard + registration/transcript check | `evidence/agents/AGENT-001-before.txt`, `-after.txt`, `-verify-detector.txt` |
| [AGENT-002](incidents/AGENT-002.md) | AGENT-001 guard reports "OK" while `CLAUDE_CODE_AGENT` survives; fail-closed branch untested | Medium | CLOSED (2026-11-30; pattern-based clearing + `-SelfTest` verified; residual risk: names outside `CLAUDE_CODE_*` still pass, handed to L05-master) | AGENT-001 VERIFY by L05-detector / 2026-11-30 | `scripts/agents/Invoke-PeerSession.ps1` (fixer: L05-master) | `Invoke-PeerSession.ps1 -SelfTest` (negative control, passes in a clean shell) + dot-sourced `-DryRun` residual scan | `evidence/agents/AGENT-001-verify-detector.txt` §6, `evidence/agents/AGENT-002-verify-detector.txt` |
| [BIDI-002](incidents/BIDI-002.md) | Hebrew nun extracted as U+F8FF in PDF text layer | Medium | OPEN | Phase 01B investigation / 2026-11-30 | CLS font config + qa-bidi | Hebrew alphabet round-trip test (to be written) | `evidence/bidi/BIDI-001-pdf-spans.txt` |

Status values: OPEN → INVESTIGATING → FIX-IN-PROGRESS → VERIFYING → VERIFIED-PENDING-HUMAN (detector checks pass; a human-only check remains) → CLOSED (or WONTFIX with justification).
