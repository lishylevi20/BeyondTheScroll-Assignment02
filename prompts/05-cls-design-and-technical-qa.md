# PHASE 05 — Premium Editorial CLS, Technical Infrastructure and Quality Assurance

## 1. CONTINUATION AND EXECUTION AUTHORITY

Continue the existing Beyond the Scroll project in L05.

Phase 03 is complete:
- PRD v1.2 approved.
- PLAN v1.2 and TODO completed.
- All 29 mandatory lecturer requirements mapped.
- Traceability matrix v2.1.
- Four independent agent sessions verified.
- Full mesh connectivity: 12/12.
- Local commits: 81e5aef and 041077d.

Read the current PRD, PLAN, TODO, page-budget configuration, CLAUDE.md and project state.

Treat the approved requirements as authoritative.

Do not restart completed phases, repeat committee reviews, or recreate existing deliverables.

Use the existing four-agent team.

The Master coordinates.
Production implements.
Research prepares relevant content specifications.
Detector independently reviews and verifies.

Archive this exact prompt verbatim as:

prompts/05-cls-design-and-technical-qa.md

## 2. NON-NEGOTIABLE CONSTRAINTS

The final primary report must contain exactly 25 total physical A4 pages in English, including the cover, front matter and bibliography.

The supplementary bilingual validation PDF remains separate.

All mandatory lecturer requirements must be satisfied before additional improvements.

Use LuaLaTeX through MiKTeX.

Use IEEE bibliography.

Use a custom reusable CLS.

Maintain main.tex and separate TEX files for each chapter.

Generate quantitative charts through Python.

Use original code-generated illustrations.

Preserve genuine engineering evidence.

Do not introduce unnecessary agents, dependencies, documentation or token consumption.

Do not publish to GitHub.

Use the already confirmed Git author identity for local milestone commits.

Missing contributor names and GitHub handles do not block technical development. Keep those values as clearly identified configuration placeholders. Never invent contributor information.

## 3. RESOLVE ENV-001 AND MIKTEX CONFIGURATION

Address ENV-001 before substantial template compilation.

Use the independently corrected finding that 27 silent package installations occurred, including 18 from the Phase 01 smoke test.

Do not repeat the invalid kpsewhich --disable-installer command.

Inspect the actual installed MiKTeX version and supported commands.

Prefer project-scoped or process-scoped dependency controls rather than changing persistent user-wide settings.

If a supported local override exists, implement and test it.

Otherwise apply the already documented D-032 fallback:

- Detect unexpected package installation.
- Fail the reproducibility gate when the dependency environment changes.
- Record installed packages and relevant versions.
- Distinguish initial dependency provisioning from a reproducible release build.

Do not change persistent user-wide MiKTeX settings without explicit authorization.

Provide a reliable build procedure that does not hang on interactive package prompts.

Record the actual mechanism selected and its limitations.

Have the Detector independently verify the solution.

Close ENV-001 only if its documented acceptance criteria are genuinely satisfied.

## 4. IMPLEMENT THE LECTURER'S EIGHT QA SKILLS

Implement all eight lecturer-recommended QA Skills using actual project-level Claude Code Skill definitions:

- qa-super
- qa-bidi
- qa-table
- qa-code
- qa-img
- qa-typeset
- qa-infra
- qa-cls-version

Follow the dependency order in TODO.md.

Start with the project-structure QA Skill, T-401.

Each Skill must exist before the production task it is responsible for checking.

Each Skill must contain:

- Valid Skill metadata
- Purpose
- Required inputs
- Inspection procedure
- Executable checks where feasible
- Visual inspection instructions where necessary
- Measurable acceptance criteria
- Severity classification
- Evidence requirements
- Remediation procedure
- Regression procedure

Preserve the lecturer's terminology, including qa-BiDi, in the documentation.

Use lowercase Skill identifiers where required by Claude Code.

Integrate the existing Detector and Fixer Skills.

Do not produce generic checklist-only Skills when an executable check is practical.

The qa-super Skill must coordinate the other seven lecturer Skills and any existing relevant checks.

Map the already identified research, privacy, data and reproducibility checks to their responsible QA Skills.

Do not create redundant Skills.

## 5. ESTABLISH THE ORIGINAL EDITORIAL DESIGN SYSTEM

Create a professional publication identity for:

BEYOND THE SCROLL

The Impact of Social Media on Adolescent Well-Being

Evidence, Risks, Opportunities, and Digital Resilience

The visual identity must resemble a premium international research publication.

It must be visibly different from default LaTeX report styling.

Use the following approved palette:

Midnight Navy: #102135
Deep Teal: #0D9488
Bright Teal: #45C9BC
Warm Coral: #F5AE83
Ivory: #F5F2EC
Charcoal: #253341

Use navy for structural elements, teal for analytical information, and coral sparingly for risks or important contrasts.

Use predominantly white or near-white reading surfaces to maintain print readability.

Do not use excessive full-page backgrounds, generic gradients, decorative overload, platform logos or copyrighted internet images.

The visual system should communicate:

- Scientific credibility
- Digital technology
- Human-centered research
- Adolescent well-being
- Editorial sophistication

Select compatible and legally available fonts.

Use a readable serif or appropriately justified sans-serif for body text, a distinctive sans-serif for headings, and a legible monospaced font for code.

Verify:

- Font availability
- Font licensing
- PDF embedding
- Hebrew glyph coverage
- Lining numerals
- Tabular numerals where supported
- Text extraction correctness
- Actual rendering quality

Do not retain a font merely because it compiled successfully.

Resolve D-005 and D-013 through actual typographic testing and documented decisions.

## 6. CREATE THE CUSTOM CLS

Create an original, version-controlled beyondscroll.cls.

Start at version 0.1.0 and increment the version after meaningful verified improvements.

Use LuaLaTeX-compatible packages.

Centralize all recurring presentation rules in the CLS.

Implement:

- A4 paper geometry
- Professional margins
- Consistent body typography
- Readable line spacing
- Heading hierarchy
- Compact chapter openings
- Chapter and section numbering
- Professional banners
- Running headers
- Footers
- Page numbering
- Table of contents
- List of figures
- List of tables
- Abbreviation lists
- IEEE bibliography integration
- Figure and table numbering
- Caption typography
- Source-note styling
- Cross-references
- PDF hyperlinks and bookmarks
- Code listings
- A reusable pythonbox component
- Mathematical notation
- Accessible color contrast
- English LTR defaults
- Hebrew RTL support
- Mixed-direction BiDi mechanisms
- Template version metadata

Develop reusable editorial components:

1. Key research insight box
2. Evidence interpretation box
3. Methodology note
4. Research limitation box
5. Risk callout
6. Practical recommendation block
7. Figure source note
8. Table source note
9. Compact chapter opening
10. Executive summary layout

Use these components selectively and consistently.

Avoid unnecessary decorative boxes and inefficient chapter-opening pages.

All components must fit the approved 25-page budget.

Prevent recurring visual problems through reusable class mechanisms rather than manual spacing hacks.

## 7. DESIGN AN EXCEPTIONAL ORIGINAL COVER

Create a professional A4 cover using TikZ or another original code-generated vector mechanism.

Design concept:

A sophisticated dark navy editorial cover with abstract digital networks, concentric attention patterns, and carefully positioned teal and coral connection points.

The illustration should communicate the relationship between social media, human connection and attention without using third-party imagery or platform branding.

Use a strong title hierarchy.

Display prominently:

BEYOND
THE SCROLL

Followed by:

The Impact of Social Media on Adolescent Well-Being

Evidence, Risks, Opportunities, and Digital Resilience

Include:

- Bar-Ilan University
- Generative AI
- Assignment 02
- Relevant verified course information
- Configurable student contributor fields
- Submission year

Do not invent student names or lecturer-approved metadata.

Do not download or reproduce the university logo without appropriate authorization.

Ensure that the final cover is professional, restrained, original, and print-ready.

Create the cover as a reusable template component rather than a manually assembled one-off page.

## 8. BUILD THE MODULAR LATEX SKELETON

Create main.tex and separate chapter files following the approved PLAN.md.

Preserve the exact approved chapter structure and page budget.

Implement front matter and bibliography architecture.

Use centralized metadata configuration.

Prepare figure and table environments.

Prepare the IEEE bibliography pipeline.

Implement a Windows-native PowerShell build script using LuaLaTeX and Biber.

The standard build sequence must be:

LuaLaTeX
Biber
LuaLaTeX
LuaLaTeX

Repeat only when required for reference stabilization.

Do not require latexmk or Perl.

Use explicit error handling, exit codes, dependency checks and relative paths.

Avoid unnecessary absolute local paths.

Do not pretend that the skeleton is the final report.

Do not pad the skeleton to 25 pages.

The exact 25-page release gate applies to the completed report.

## 9. FIX BIDI-001 AND BIDI-002 SYSTEMATICALLY

Investigate and correct the two genuine previously documented incidents.

BIDI-001:

Decimal values within Hebrew RTL text are visually reversed even when the extracted text is correct.

BIDI-002:

A Hebrew nun character appears visually correct but is represented by an incorrect private-use Unicode character in the PDF text layer.

Reproduce both defects from the preserved original fixtures.

Preserve the original failing evidence.

Investigate actual interactions between:

- LuaLaTeX
- LuaHBTeX
- Font selection
- Font shaping
- polyglossia
- luabidi
- Language switching
- Numeric directionality
- PDF character mappings
- ToUnicode information

Do not assume the root cause without testing.

Do not manually reverse numeric strings.

Do not replace valid Hebrew content with visual approximations.

Do not convert text to images to conceal extraction problems.

Correct the responsible mechanism through the CLS, language macros, font configuration or supported generation mechanism.

Update the qa-bidi Skill to detect both defects.

Create a genuine regression test that verifies both visual output and extracted text.

For BIDI-001, verify:

- Decimal numbers
- Percentages
- Dates
- Numeric ranges
- Currency values
- Parentheses
- Mixed Hebrew-English numeric expressions

For BIDI-002, verify:

- All 22 Hebrew letters
- Hebrew final letter forms
- Common Hebrew words
- Correct Unicode code points
- Absence of unexpected private-use characters in tested Hebrew text
- Copy/paste behavior
- Searchability

Use automated PDF text and position inspection where technically feasible.

Require actual rendered-page review.

Do not mark these incidents closed until the independent Detector confirms that the original failures are corrected and the regression tests pass.

## 10. CREATE A BIDI VALIDATION DOCUMENT

Create a supplementary bilingual validation document using the same beyondscroll.cls.

Keep the primary report fully English LTR.

The supplementary document must demonstrate:

- Pure English paragraphs
- Pure Hebrew paragraphs
- Mixed-direction paragraphs
- Technical terminology
- Acronyms
- Dates and numbers
- Percentages and currency
- Mathematical expressions
- Mixed-direction headings
- Lists and numbering
- Tables with mixed-language cells
- Figure captions
- Footnotes
- URLs
- Code listings
- PDF text extraction
- PDF bookmarks

Use meaningful, compact test content rather than unnecessary pages.

Explicitly document that this supplementary PDF demonstrates template capability and does not automatically satisfy the lecturer's bilingual main-document excellence criterion.

Generate a validation PDF and curated preview images.

## 11. BUILD A PROFESSIONAL TEMPLATE SHOWCASE

Create a compact template demonstration document containing representative examples of:

- Cover
- Executive summary
- Chapter opening
- Body text
- Research insight box
- Professional table
- Original vector illustration
- Python-generated test chart
- Mathematical equation
- Code listing
- Figure caption and source note
- Citation and bibliography
- Footer and page numbering
- Mixed-direction content

All test-only data must be explicitly marked as synthetic or illustrative.

Do not present test data as research evidence.

Generate high-quality rendered previews for later use in README.md.

Make the preview files easy for the human project owner to open and evaluate.

## 12. INDEPENDENT VISUAL AND TECHNICAL QA

Assign the Production Agent to implement the template.

Assign the independent Detector to evaluate the actual rendered output.

The Detector must inspect the complete demonstration document and bilingual validation pages.

Check:

- Cover composition
- Typography
- Font embedding
- Text extraction
- Unicode correctness
- Visual hierarchy
- LTR and RTL directionality
- Numeric ordering
- Table alignment
- Code readability
- Figure placement
- Caption consistency
- Source-note consistency
- Page numbering
- Margins
- Clipping
- Overflow
- Orphan headings
- Excessive whitespace
- Color contrast
- Unresolved citations
- Undefined references
- Duplicate labels
- Missing glyphs
- PDF bookmarks
- PDF metadata
- Embedded local filesystem paths
- Unexpected dependencies
- CLS version consistency

Treat successful compilation as necessary but insufficient.

Use actual automated results and rendered visual evidence.

The Detector must register defects independently.

Production must implement systematic corrections.

The Detector must independently verify each correction.

Do not allow the Fixer to approve its own work.

Do not use isolated manual formatting patches to hide systemic problems.

Preserve before-and-after evidence for genuine defects.

Update the CLS or responsible Skill and regenerate.

Perform focused review cycles until no blocking or major unresolved template defects remain.

Do not run endless or redundant review loops.

## 13. PRESERVE THE 25-PAGE CONSTRAINT

Evaluate representative layouts against config/page-budget.json.

Estimate realistic content capacity based on actual:

- Font sizes
- Line spacing
- Text width
- Figure sizes
- Table dimensions
- Chapter spacing
- Bibliography formatting

Identify any layout choice that threatens the approved 25-page allocation.

Use the approved global bibliography formatting limits.

Do not reduce text to unreadable sizes.

Do not compress spacing excessively.

Do not introduce artificial filler.

Do not change the approved total page count.

Record realistic chapter capacity estimates to guide the subsequent writing phase.

## 14. REQUIRED DELIVERABLES

Create or update the following artifacts, reusing existing equivalent files where appropriate:

beyondscroll.cls
main.tex
frontmatter/
chapters/
references.bib
scripts/build.ps1
scripts/clean.ps1
tests/template-demo.tex
tests/bidi-stress-test.tex
tests/ relevant regression fixtures
supplementary/ bilingual validation sources
docs/DESIGN_SYSTEM.md
docs/CLS_DOCUMENTATION.md
docs/CLS_CHANGELOG.md
docs/BUILD_INSTRUCTIONS.md
docs/SKILLS_INVENTORY.md
docs/REQUIREMENTS_TRACEABILITY.md
docs/DECISION_LOG.md
docs/PROJECT_STATE.md
docs/TEAM_TASK_BOARD.md
qa/INCIDENT_REGISTER.md
qa/ relevant QA and regression reports
evidence/design/
evidence/bidi/
evidence/build/
evidence/qa/
prompts/05-cls-design-and-technical-qa.md

Preserve all eight actual lecturer QA Skill source files.

Produce clearly named demonstration and bilingual validation PDFs.

Do not create duplicate documents merely to match filenames when an existing authoritative equivalent already serves the same purpose.

Use meaningful evidence paths and ensure required evidence is not accidentally excluded by .gitignore.

Do not fabricate screenshots or human approval.

## 15. RESOURCE MANAGEMENT

Use the existing agent roles and models.

Keep research work limited to design specifications and preparation at this stage.

Do not begin the full academic literature search.

Do not write the full 25-page report yet.

Minimize token consumption.

Use concise inter-agent handoffs.

Avoid unnecessary reading of complete historical transcripts.

Run only one heavy build at a time.

Reuse previously successful build artifacts when valid.

Preserve project checkpoints.

Resolve routine technical decisions autonomously and document them.

Request human intervention only for genuine blockers, external authorization or unavoidable persistent user-level changes.

## 16. PHASE COMPLETION GATE

Before completing Phase 05, verify:

- All mandatory lecturer requirements remain traceable.
- All eight lecturer QA Skills exist and have meaningful implementations.
- Project structure QA passes.
- ENV-001 is independently resolved or remains explicitly tracked with a justified limitation.
- Custom CLS exists and is version-controlled.
- Original professional cover is implemented.
- Modular LaTeX skeleton compiles.
- IEEE bibliography pipeline works.
- Python-generated test graphics render correctly.
- Template showcase compiles.
- Supplementary BiDi validation compiles.
- BIDI-001 has independent regression evidence.
- BIDI-002 has independent regression evidence.
- Visual QA has actually been performed.
- No unresolved blocking or major template defects remain.
- PDF metadata and local-path privacy checks pass.
- The layout is compatible with the approved 25-page budget.
- All evidence and prompt files are preserved.
- Project state and task board are updated.

Create a meaningful local Git milestone commit after independent verification.

Do not publish to GitHub.

Conclude with a concise structured report containing:

1. CLS version.
2. Design and typography decisions.
3. Eight QA Skills and actual execution status.
4. ENV-001 resolution.
5. BIDI-001 status.
6. BIDI-002 status.
7. Actual regression test results.
8. Independent Detector findings.
9. Compilation results.
10. Estimated 25-page layout capacity.
11. Generated PDF paths.
12. Preview image paths.
13. Local Git commit hash.
14. Remaining genuine blockers.

Provide exact PowerShell commands for opening the generated demonstration PDF, cover preview and bilingual validation PDF.

Stop after the Phase 05 acceptance gate.

Do not begin full report writing.

Do not claim that the final 25-page report has already been produced.
