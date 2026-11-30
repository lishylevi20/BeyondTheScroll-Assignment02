# PHASE 02 — Real Multi-Agent Orchestration and Connectivity

## CONTEXT

Phase 01 has been completed.

Continue from the existing L05 project directory.

Read CLAUDE.md, docs/PROJECT_STATE.md, docs/DECISION_LOG.md, and docs/REQUIREMENTS_TRACEABILITY.md.

Do not repeat the completed environment audit or lecturer document analysis.

Preserve all existing files, evidence, and decisions.

Save this exact prompt verbatim as:

prompts/02-multi-agent-orchestration.md

## 1. RESOLVE PROJECT DECISIONS

D-006:
The primary English report must contain exactly 25 total A4 pages, including front matter and bibliography.

Do not expand the report beyond 25 pages.

Document that this interpretation is based on the lecturer's stated minimum of 25 English pages, with no explicit exclusion of front matter.

The supplementary BiDi validation PDF is separate and does not count toward the primary report length.

D-007:
Proceed with Beyond the Scroll as a professional research and preparatory report, which is within the document categories described by the lecturer.

Do not claim explicit lecturer approval that has not been obtained.

D-008:
Additional student contributor details will be supplied before publication and submission. This does not block current development.

D-009:
Verify the configured repository-local Git identity against the authenticated GitHub account.

The intended GitHub username is lishylevi20.

Present the verified author configuration and obtain confirmation if required before creating the first commit.

Preserve BIDI-001 and BIDI-002 as genuine open engineering incidents.

Do not fix them prematurely through isolated formatting workarounds.

They must later be addressed through the custom CLS, relevant Skills, and regression tests.

## 2. ESTABLISH A REAL FOUR-SESSION TEAM

Use the lecturer's cross-session messaging approach described in Multi-Agent-With-Claude.pdf.

This must be actual communication between independent Claude Code sessions.

Do not replace this requirement with simulated conversations or sequential role-playing.

Establish the following team:

### L05-master

Role: Master Orchestrator and Engineering Lead.

Responsibilities:
- Lecturer requirement compliance
- Project management
- Expert committee coordination
- Task allocation
- Decision tracking
- Integration
- Git management
- Final release approval

### L05-research

Role: Research and Content Specialist.

Responsibilities:
- Academic research
- Source verification
- Evidence interpretation
- Report writing
- IEEE bibliography
- Research integrity
- Balanced academic analysis

### L05-production

Role: LaTeX Production Engineer and Fixer.

Responsibilities:
- Custom CLS
- LuaLaTeX engineering
- Professional editorial design
- Python-generated graphics
- Tables and diagrams
- Build automation
- Systematic defect correction

### L05-detector

Role: Independent QA Detector and Red-Team Reviewer.

Responsibilities:
- Lecturer requirement verification
- Academic and technical review
- Visual inspection
- LTR, RTL, and BiDi validation
- Defect detection
- Adversarial review
- Regression verification

The Detector must remain independent from production.

The Detector identifies defects and verifies corrections.

The Fixer implements corrections.

The Master adjudicates disagreements and authorizes integration.

## 3. LAUNCH AND IDENTIFY SESSIONS

Inspect scripts/Start-AgentTeam.ps1.

Verify that the script launches the intended sessions safely, uses correct working directories, assigns unique session names, and does not modify unrelated projects.

Rename the current master session to L05-master if necessary.

If renaming requires a human slash command, provide the exact command.

Launch the remaining three sessions using the existing script where technically supported.

If a separate terminal action is necessary, provide the exact PowerShell command.

Verify actual process and session existence.

Do not create duplicate sessions.

Do not claim that an agent is connected merely because its terminal was opened.

Use available models intelligently.

Prefer efficient models for routine production and stronger reasoning models for research synthesis, architecture, and adversarial review.

Where feasible, use a reviewer model different from the production model.

Do not activate unnecessary additional agents.

## 4. CREATE PERSISTENT ROLE SKILLS

Implement actual project-level Claude Code Skills using the supported SKILL.md format.

Create:

.claude/skills/master-orchestrator/SKILL.md
.claude/skills/research-specialist/SKILL.md
.claude/skills/latex-production/SKILL.md
.claude/skills/qa-detector/SKILL.md
.claude/skills/qa-fixer/SKILL.md
.claude/skills/agent-connectivity/SKILL.md

Each Skill must contain:

- Name and purpose
- Responsibilities
- Invocation conditions
- Required inputs
- Expected outputs
- Operational procedure
- Quality criteria
- File ownership boundaries
- Escalation conditions
- Evidence requirements
- Communication protocol

Keep Skills concise, actionable, reusable, and project-specific.

Do not create generic placeholder Skills.

Where supported, also create corresponding agent definitions under .claude/agents/.

Distinguish agent definitions from live independent sessions.

## 5. EXECUTE THE LECTURER'S FULL MESH TEST

Follow the five-step connectivity testing method described in Multi-Agent-With-Claude.pdf, particularly the PING/PONG procedure.

Use ListAgents and SendMessage where supported.

First discover all four active sessions.

Cross-check the discovered sessions against actual running processes.

Then execute a complete directed PING/PONG connectivity test.

Every session must send a PING to every other session.

Every recipient must return a PONG containing its actual session identity.

Every session must report which peers it can discover and which PONG responses it received.

With four sessions, there are exactly 12 directed communication links.

Create two separate matrices:

1. Peer discovery matrix.
2. Actual PING/PONG delivery matrix.

Record each link as:

PASS
FAIL
UNTESTED

Do not infer successful delivery from successful discovery.

Do not fabricate agent messages.

Do not count self-connections.

Do not count missing replies as successful.

Do not wait indefinitely in a blocking loop.

Record actual messages as they arrive.

If a connection fails, diagnose:

- Session naming
- Session registration
- Local process availability
- Cross-session permissions
- Busy or blocked sessions
- Working directory conflicts
- Version compatibility

Resolve technical issues safely.

If user intervention is necessary, provide one concise actionable instruction.

The target is 12 of 12 verified links.

If this target cannot be reached, record the exact reason and do not falsely claim full mesh connectivity.

## 6. ESTABLISH TEAM MANAGEMENT

Create a lightweight shared task board.

Every task must include:

- Task ID
- Owner
- Objective
- Dependencies
- Expected deliverable
- Acceptance criteria
- Status
- Review owner

Establish explicit file ownership to avoid conflicting concurrent edits.

The Research Agent owns research materials and assigned chapter content.

The Production Agent owns the CLS, build scripts, figure generation, and technical production.

The Detector owns QA findings, inspection reports, and independent verification evidence.

The Master owns project requirements, decisions, integration, and release management.

Only the Master coordinates Git integration.

Prevent simultaneous edits to shared files.

Use concise handoff messages with references to existing files instead of repeatedly transmitting large documents.

Persist important information in the project directory.

## 7. ESTABLISH DETECTOR-FIXER COMMUNICATION

Define the operational review cycle:

DETECT
CLASSIFY
REPRODUCE
ANALYZE ROOT CAUSE
FIX RESPONSIBLE MECHANISM
REGENERATE
RETEST
INDEPENDENTLY VERIFY
CLOSE

For each defect, require:

- Unique defect ID
- Severity
- Actual evidence
- Expected behavior
- Actual behavior
- Reproduction instructions
- Assigned Fixer
- Root cause analysis
- Responsible Skill, CLS, or generator
- Regression test
- Independent closure verification

The Fixer must not approve its own corrections.

The Detector must not silently modify production files.

Preserve BIDI-001 and BIDI-002 as the initial genuine incidents.

Do not close either incident before the actual correction and successful verification.

## 8. DEMONSTRATE REAL COLLABORATION

After connectivity is established, conduct one small but meaningful cross-agent collaboration exercise.

Assign:

- Research Agent: identify the main research integrity risks for the proposed report.
- Production Agent: identify the main publishing and BiDi engineering risks.
- Detector: independently challenge both risk assessments.
- Master: consolidate the findings and record accepted or rejected recommendations with rationale.

Require actual messages between the sessions.

Do not start full report writing.

Do not create the final PRD yet.

The purpose is to demonstrate genuine collaboration before convening the formal expert committee in Phase 03.

## 9. RESOURCE MANAGEMENT

The report is limited to exactly 25 pages.

Quality is more important than output volume.

Minimize unnecessary token consumption.

Do not reread entire documents when verified summaries and requirement mappings already exist.

Avoid redundant reviews.

Avoid simultaneous heavy builds.

Use short, structured agent messages.

Create persistent checkpoints.

Do not introduce unnecessary tooling or dependencies.

Use four sessions only unless a documented technical requirement justifies otherwise.

## 10. REQUIRED DELIVERABLES

Create or update:

docs/AGENT_ARCHITECTURE.md
docs/AGENT_ROLES.md
docs/AGENT_PROTOCOL.md
docs/TEAM_TASK_BOARD.md
docs/DECISION_LOG.md
docs/PROJECT_STATE.md
docs/SKILLS_INVENTORY.md

evidence/agents/PEER_DISCOVERY.md
evidence/agents/PING_PONG_MATRIX.md
evidence/agents/COMMUNICATION_LOG.md
evidence/agents/COLLABORATION_DEMO.md

Preserve the six actual Skill source files.

Capture genuine terminal screenshots of the agents operating, if available.

Do not generate artificial terminal screenshots or fabricate execution evidence.

If screenshot capture requires human action, identify the exact windows and screens I should capture.

These screenshots will later be embedded in the GitHub README.

Keep the documentation concise and useful.

## 11. PHASE COMPLETION GATE

Before declaring Phase 02 complete, verify:

- Four actual independent sessions exist.
- Every session has a unique name.
- Every session has an assigned role.
- Required role Skills exist and are usable.
- Peer discovery was actually tested.
- All 12 directed communication links were tested.
- Actual agent messages were preserved.
- File ownership is defined.
- Detector and Fixer responsibilities are independent.
- The collaboration demonstration was executed.
- BIDI-001 and BIDI-002 remain properly tracked.
- All mandatory lecturer requirements remain prioritized.
- The exact prompt was archived.
- Persistent project state was updated.

Report:

1. Actual session names and models
2. Running session count
3. Peer discovery results
4. Verified communication links out of 12
5. Actual collaboration results
6. Skills created
7. Files created
8. Screenshot evidence status
9. Resource management configuration
10. Remaining blockers
11. Git status
12. Phase 02 status: COMPLETE, PARTIAL, or BLOCKED

Do not report planned actions as completed.

Do not begin Phase 03.

Stop after the Phase 02 completion gate.
