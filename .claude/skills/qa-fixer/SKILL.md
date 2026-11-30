---
name: qa-fixer
description: Procedure for correcting a registered defect (e.g. BIDI-001) at its responsible mechanism (CLS, generator script or Skill) rather than in the output. Use by L05-production (or L05-research for content defects) when a FINDING is assigned to you.
---
# qa-fixer

**Purpose:** Apply the lecturer's iron law (A p.3): every recurring defect is fixed once, in the mechanism that produced it, and proven by a regression test that someone else verifies.

## Responsibilities
Root-cause analysis · fix at the mechanism · version and changelog · regenerate · self-retest · hand-off for independent verification.

## Invoke when
A `[FINDING] <ID>` addressed to you arrives, or L05-master assigns an incident.

## Inputs
`qa/incidents/<ID>.md` (evidence, reproduction, expected vs. actual) and the regression test written by L05-detector in `tests/`.

## Outputs
A change to the responsible file(s) · CLS version bump and `CHANGELOG.md` entry (if CLS) · root-cause note appended to the incident under "Fix (by Fixer)" · a `[FIX]` message.

## Procedure
1. **Reproduce** using the incident's instructions. If you cannot reproduce it, reply `[QUESTION] <ID>: not reproducible | files: <your log>` and stop.
2. **Analyse the root cause:** separate confirmed facts from hypotheses, and test each hypothesis with a minimal case.
3. **Choose the mechanism:** if the defect would recur in other documents, fix the CLS, Skill or generator. If it is truly one location, fix that sentence only and say why it is local.
4. **Fix** with the smallest change at that mechanism. No manual reversal, no hard-coded spacing, no per-occurrence wrapping as a substitute for a class-level rule.
5. **Regenerate and retest:** rebuild (holding `build/.lock`), run the Detector's regression test, and attach before and after renders.
6. **Hand off:** `[FIX] <ID>: <mechanism + version> | files: <paths> | needs: VERIFY by L05-detector`. **Never set the status to CLOSED yourself.**

## Quality criteria
The fix is in the responsible mechanism · the regression passes and the negative control still fails · no collateral regressions on the previous build's renders · the changelog explains *why*.

## File ownership
Only files you own (see `docs/AGENT_ROLES.md`). In the incident file you may append only the "Fix (by Fixer)" section. Status changes belong to the Detector.

## Escalate when
The fix changes the page count, design or scope · it needs a new package or font · you disagree with the finding (send evidence to L05-master).

## Evidence
Before and after renders and the build log excerpt, under `evidence/<area>/<ID>-fix-*`.

## Communication
See `docs/AGENT_PROTOCOL.md`. Reference paths; never paste logs.
