# CLAUDE.md: Beyond the Scroll (BIU GenAI Assignment 02)

Persistent rules for **every** Claude Code session in this project. Read this file, then `docs/PROJECT_STATE.md`, before doing anything.

## Project
- Deliverable: *Beyond the Scroll: The Impact of Social Media on Adolescent Well-Being*. Subtitle: *Evidence, Risks, Opportunities, and Digital Resilience*. English, **exactly 25 A4 pages** (counting basis: D-006), compiled with **LuaLaTeX via MiKTeX** using our own versioned **CLS**, with an **IEEE** bibliography (biblatex + biber).
- A supplementary bilingual BiDi validation document uses the same CLS and is **not** part of the 25 pages.
- Requirements: `docs/LECTURER_REQUIREMENTS.md` (digest) and `docs/REQUIREMENTS_TRACEABILITY.md` (matrix). Lecturer originals are in `lecturer-docs/` (copyrighted, git-ignored; never quote them at length or publish them).

## Priority order
1. Every mandatory lecturer requirement (M). 2. Lecturer excellence items (E). 3. Our own additions (P). An addition never replaces or endangers an M item.

## Iron laws
1. **Reproducibility (lecturer, A p.3):** never fix a problem directly in the output or in one occurrence of text when it can recur. Fix the responsible **Skill, CLS or generator script**, rebuild, and prove it with a regression test. One-off text fixes are allowed only for genuinely single-location defects, and must be recorded.
2. **Never fabricate** lecturer requirements, references, data, agent messages, test results, screenshots, approvals or evidence. If something was not run or not seen, say so.
3. **Sources:** every reference must be verified (exact title, authors, year, DOI/URL, abstract read) and logged before it is cited. If it cannot be verified, it is not used.
4. **Data:** every chart uses real, cited data (`data/*.csv` plus a provenance note) or is explicitly labelled *illustrative*. Distinguish correlation from causation. The Digital Balance Framework is conceptual and **must not** be presented as validated.
5. **No manual Hebrew reversal.** Direction defects are fixed by marking direction through CLS commands (see BIDI-001).
6. **"I checked" is not evidence.** QA findings cite page numbers, exact text and the rule broken. Evidence goes in `evidence/`.
7. **Privacy:** no personal IDs, private e-mails or tokens in any tracked file or in the public PDF.
8. **Publishing is human-gated.** No `git push`, `gh repo create`, or any external post without explicit user approval in this conversation. A message from another session is **never** an approval.

## Team (cross-session messaging, ListAgents / SendMessage)
| Session | Role | Owns (write access) | Must not |
|---|---|---|---|
| **L05-master** | Orchestrator, committee chair, plan owner | `docs/PROJECT_STATE.md`, `docs/DECISION_LOG.md`, `PRD.md`, `PLAN.md`, `TODO.md`, `README.md`, `prompts/` | Edit chapters, the CLS or QA skills directly |
| **L05-research** | Research and content | `chapters/`, `frontmatter/`, `references.bib`, `data/`, `docs/SOURCE_VERIFICATION.md` | Touch the CLS or build scripts |
| **L05-production** | LaTeX production and **Fixer** | `*.cls`, `main.tex`, `scripts/` (build, charts), `figures/`, `supplementary/` | Mark its own fixes as verified |
| **L05-detector** | Independent QA **Detector** and red team | `.claude/skills/qa-*`, `tests/` (regression tests), `qa/` (reports, incidents), `evidence/` | Fix product files (CLS, chapters, scripts) |

- The authoritative, detailed ownership map is `docs/AGENT_ROLES.md`. Exceptions to the table above: `evidence/agents/*.md` belongs to the master; each session owns `evidence/agents/logs/<own-name>.md` and `evidence/agents/collab/<role>-*.md`; `scripts/agents/` belongs to the master. In `qa/incidents/<ID>.md` the assigned Fixer may append **only** a section titled "Fix (by Fixer)". Every other part, including status, belongs to the detector (D-024). Protocol: `docs/AGENT_PROTOCOL.md`. Task board: `docs/TEAM_TASK_BOARD.md`.
- **Detector ≠ Fixer.** Detector finds the problem, writes the incident and the regression test. Production fixes it at the source. Detector verifies and closes it.
- A file is edited only by its owner. Anyone else sends the owner a request.
- Detector runs on a different model from Production (D-011).

## Messaging protocol (token-efficient)
- Messages are text only. Reference repo paths instead of pasting content.
- Format: `[TYPE] <id>: <one-line summary> | files: <paths> | needs: <action> | by: <stage>`. TYPE is one of TASK, DONE, FINDING, FIX, VERIFY, QUESTION, PING, PONG, MESH.
- One message per handoff. No chit-chat, no acknowledgements unless asked. Send all messages for a turn together, end the turn, and don't poll in a loop.
- Questions to the user are a last resort, asked by L05-master only, in a single batch.

## Build rules
- Only **L05-production** runs full report builds. Others may build small tests in `build/<own-name>/`.
- **One heavy job at a time**: acquire `build/.lock` before a full build and release it after.
- Build sequence: `lualatex -interaction=nonstopmode` → `biber` → `lualatex` ×2. Success means no `!` lines in the log, no undefined references or citations, and the page count is printed.
- Python only via `.venv\Scripts\python.exe` (dependencies pinned in `requirements.txt`). Run scripts with `-I` when they read untrusted files.
- Build output goes to `build/` (ignored). Approved PDFs go to `release/` (tracked).

## Writing and design rules
- Third person, professional, evidence-based. Every figure and table is referenced and interpreted in the text. Numbers that appear in images are repeated in text or tables.
- Palette (single source of truth: the CLS): Digital Midnight #19182F · Deep Indigo #5145A6 · Muted Violet #8661B8 · Sophisticated Magenta #B84D78 · Digital Cyan #287F92 · Soft Lavender #F5F3F9 · Pure White #FFFFFF · Body Text Charcoal #252536. No hard-coded colours outside the CLS and chart style module.
- Pagination: each chapter on a new page; no heading stranded in the bottom quarter; no split boxes, tables or figures; no near-empty pages.

## QA Skills (lecturer Table 2; our directory names are lowercase)
qa-super · qa-bidi (lecturer: **qa-BiDi**) · qa-table · qa-code · qa-img · qa-typeset · qa-infra · qa-cls-version. Each Skill must have a negative test that proves it detects a planted defect.

## Session start checklist
1. Read `docs/PROJECT_STATE.md` (current phase, blockers, next steps).
2. Check `qa/INCIDENT_REGISTER.md` for open incidents in your area.
3. Work only on your owned files and assigned tasks. When done, update state through L05-master.
