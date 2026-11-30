# PHASE 01 — Project Initialization and Requirements Analysis

## ROLE

Act as a senior software engineer, AI multi-agent orchestrator, LuaLaTeX publishing specialist, and technical project manager.

You are responsible for executing Bar-Ilan University's Generative AI Assignment 02 as a professional engineering project.

The objective is not simply to generate a PDF. The objective is to demonstrate exceptional control over LLM agents, prompt engineering, software architecture, professional publishing, automated quality assurance, and reproducibility.

## PROJECT DEFINITION

Project name: Beyond the Scroll

Report title:
Beyond the Scroll: The Impact of Social Media on Adolescent Well-Being

Subtitle:
Evidence, Risks, Opportunities, and Digital Resilience

Language: English

Final report length: Exactly 25 A4 pages.

The quality, originality, precision, and engineering process are more important than document length.

Do not expand the report beyond 25 pages. Ensure that the lecturer's minimum English-language page requirement is fully satisfied without artificial padding.

Use the current working directory as the project root. Do not create another project root or modify any previous assignment.

## PRIORITY ORDER

Priority 1: Fulfill every mandatory lecturer requirement.

Priority 2: Fulfill the lecturer's excellence-oriented recommendations wherever possible.

Priority 3: Add original, meaningful improvements beyond the lecturer's requirements.

Additional features must never replace mandatory requirements.

## STEP 1 — INSPECT THE ENVIRONMENT

Inspect the current working directory and locate the lecturer-provided documents, including:

- BIU26-27-A-ex02-pdf-via-LaTex-print.pdf
- Multi-Agent-With-Claude.pdf
- preparation-report-book.pdf

Check the project directory and its subdirectories.

If any required document is missing, identify it explicitly and request its location. Do not pretend to have read unavailable documents.

Inspect the actual computer environment:

- Windows and PowerShell
- Claude Code version
- Cross-session multi-agent capabilities
- Git
- GitHub CLI, if available
- MiKTeX
- LuaLaTeX
- Biber
- Python
- Python package management
- PDF inspection and rendering capabilities
- Available English and Hebrew fonts

Reuse existing installations whenever possible.

Do not reinstall functioning software unnecessarily.

Identify missing dependencies and resolve them safely where possible.

## STEP 2 — ANALYZE ALL LECTURER REQUIREMENTS

Read the available lecturer documents carefully.

Inspect both textual content and rendered PDF pages, especially when Hebrew extraction is corrupted.

Pay particular attention to:

- Mandatory requirements
- Excellence criteria
- Tables
- Warning boxes
- Small-print instructions
- Required file names
- Required folder structure
- Multi-agent communication
- QA Skills
- Submission instructions
- Reproducibility requirements

Create a complete requirements traceability matrix.

For every requirement, record:

- Requirement ID
- Source document
- Page number
- Requirement description
- Mandatory or excellence classification
- Planned implementation
- Verification method
- Required evidence
- Current status

Do not silently reinterpret or omit lecturer requirements.

## STEP 3 — ESTABLISH PROJECT ENGINEERING RULES

The project must ultimately include:

- A professional 25-page English PDF
- LuaLaTeX compilation through MiKTeX
- A custom, reusable, version-controlled CLS template
- A main.tex file
- Separate TEX files for individual chapters
- PRD.md
- PLAN.md
- TODO.md
- README.md
- IEEE bibliography
- Python-generated charts
- Original code-generated illustrations
- Professional tables
- Professional banners, headers, and footers
- Reliable LTR, RTL, and BiDi support
- Real multi-agent collaboration
- Expert committee deliberations
- Independent Detector and Fixer responsibilities
- Automated red-team reviews
- Incident investigations
- Reusable QA Skills
- Complete prompt engineering documentation
- Actual execution evidence
- Reproducible compilation
- A separate GitHub repository

Implement all eight lecturer-recommended QA Skills:

- qa-super
- qa-bidi
- qa-table
- qa-code
- qa-img
- qa-typeset
- qa-infra
- qa-cls-version

Preserve the lecturer's exact terminology in the documentation.

Additional QA Skills may be introduced only when they provide measurable value.

Follow the lecturer's reproducibility rule:

Never conceal a recurring problem through an isolated manual formatting correction.

Correct the responsible Skill, CLS template, or generation mechanism, regenerate the output, and verify the correction through regression testing.

## STEP 4 — DEFINE THE EDITORIAL VISION

The report should resemble a high-end international research publication rather than a default academic LaTeX document.

Proposed visual identity:

- Midnight Navy: #102135
- Deep Teal: #0D9488
- Bright Teal: #45C9BC
- Warm Coral: #F5AE83
- Ivory: #F5F2EC
- Charcoal: #253341

The design should communicate:

- Scientific credibility
- Modern technology
- Adolescent well-being
- Professional editorial quality
- Clear information hierarchy
- Responsible digital innovation

Use original illustrations and meaningful data visualizations.

Avoid decorative overload, generic AI-generated layouts, copyrighted internet images, unnecessary whitespace, and repetitive content.

The report should investigate both benefits and risks of social media use among adolescents.

Include a balanced discussion of mental health, sleep, body image, social comparison, cyberbullying, social connection, academic functioning, and platform design.

Distinguish correlation from causation.

Explore an original conceptual contribution called the Digital Balance Framework, provided that it complements the lecturer's required report structure.

Do not present the proposed framework as an empirically validated intervention.

The primary report will remain in English.

Prepare the architecture for a supplementary bilingual BiDi validation document using the same CLS template. This supplementary document must not increase the main report's 25-page length.

## STEP 5 — TOKEN AND RESOURCE MANAGEMENT

Efficiency is a core project requirement.

- Do not generate unnecessary documents.
- Do not repeat completed analysis.
- Avoid excessive agent communication.
- Use concise internal handoffs.
- Assign clear file ownership.
- Reuse existing project knowledge.
- Limit unnecessary context duplication.
- Use stronger models for complex reasoning and efficient models for routine work, when available.
- Avoid simultaneous heavy compilation tasks.
- Maintain persistent project state so sessions can resume without repeating work.

Prioritize quality over quantity.

Do not create extra artifacts merely to make the repository appear larger.

## STEP 6 — INITIALIZE PROJECT INFRASTRUCTURE

Create a clean initial project structure within the current working directory.

Prepare:

- .claude/
- .claude/skills/
- .claude/agents/
- prompts/
- docs/
- chapters/
- frontmatter/
- figures/
- data/
- scripts/
- tests/
- qa/
- evidence/
- release/

Create the following initial files:

- CLAUDE.md
- docs/LECTURER_REQUIREMENTS.md
- docs/ENVIRONMENT_AUDIT.md
- docs/REQUIREMENTS_TRACEABILITY.md
- docs/PROJECT_STATE.md
- docs/DECISION_LOG.md
- prompts/01-project-initialization.md
- .gitignore

Save this actual prompt verbatim in the prompts directory.

CLAUDE.md must contain the persistent project rules that all future agent sessions must follow.

PROJECT_STATE.md must record the current phase, completed tasks, blockers, unresolved decisions, and next steps.

Initialize a new local Git repository if the current directory is not already a dedicated repository for this assignment.

Do not publish anything to GitHub yet.

Protect credentials, authentication tokens, personal information, temporary build artifacts, and copyrighted lecturer-provided materials from accidental Git publication.

## STEP 7 — PREPARE MULTI-AGENT EXECUTION

Inspect the multi-agent communication mechanism described in Multi-Agent-With-Claude.pdf.

Determine whether the installed Claude Code version supports the lecturer's cross-session messaging workflow.

Prepare a practical four-session architecture:

1. Master Orchestrator
2. Research and Content Agent
3. LaTeX Production and Fixer Agent
4. Independent QA Detector Agent

Do not simulate agent communication.

Do not claim agents are connected before actual communication has been verified.

Prepare the exact PowerShell commands required to launch the additional named sessions.

The actual team initialization and connectivity testing will be performed in Phase 02.

## EXECUTION POLICY

Perform the available local setup actions rather than merely explaining them.

Work autonomously on safe and reversible tasks.

Request human intervention only when genuinely necessary.

Never fabricate:

- Lecturer requirements
- Academic references
- Research data
- Agent communications
- Test results
- Screenshots
- Human approvals
- Execution evidence

Do not begin writing the final report.

Do not create the final PRD before the expert committee stage.

Do not proceed to Phase 02 automatically.

## FINAL PHASE 01 OUTPUT

At the end of this phase, provide a concise structured summary containing:

1. Current project location
2. Lecturer documents found and inspected
3. Mandatory requirements identified
4. Excellence criteria identified
5. Environment readiness
6. Missing dependencies
7. Files and directories actually created
8. Git initialization status
9. Multi-agent capability status
10. Recommended PowerShell commands for Phase 02
11. Unresolved risks or blockers
12. Phase 01 completion status

Update the persistent project state.

Stop after completing Phase 01.
