# PLAN: Beyond the Scroll

| | |
|---|---|
| Version | **1.2** (2026-11-30), aligned with PRD v1.2: Ch. 2/3/5/8 sub-budgets, BIB-FIT (provisional at G4, final at G6), Ch. 3 reserve §3.7, `config/page-budget.json`, H0/H3b, D-028 |
| Owner | L05-master |
| References | `PRD.md` (what) · this file (how and when) · `TODO.md` (atomic tasks) · `docs/TEAM_TASK_BOARD.md` (live status) |

Requirement IDs refer to `docs/REQUIREMENTS_TRACEABILITY.md`. Nothing here overrides an [M] item.

## 1. Phases and milestones
| Phase | Goal | Exit gate | Status |
|---|---|---|---|
| 01–02B | Requirements, environment, team, mesh, incidents AGENT-001/002 | Phase 02 gate | DONE (commit `81e5aef`) |
| 03 | Committee, PRD, PLAN, TODO | **G1** PRD reviewed | IN PROGRESS |
| 04 | CLS stages 1–3 (skeleton/fonts → direction → headings/TOC); QA Skills qa-infra, qa-cls-version, qa-typeset, qa-bidi | **G2** stage-1 test page + fonts; **G3** BiDi supplementary green (BIDI-001/002 CLOSED) | TODO |
| 05 | CLS stages 4–6 (tables/boxes/diagrams → cover/header/footer → bibliography/docs); qa-table/code/img/super; chart module; full skeleton at 25 pages with placeholder text | **G4** skeleton = 25 pages, page spans = budget | TODO |
| 06 | Research and writing (runs in parallel from phase 04): sources, flagship, chapters, data, charts | **G5** content complete, 100 % sources verified | TODO |
| 07 | Integration, pagination tuning (content only), qa-super, red team, page-by-page inspection | **G6** release-candidate gate (PRD §24) | TODO |
| 08 | Human review, freeze CLS 1.0.0, release PDF, README with screenshots | **G7** human sign-off | TODO |
| 09 | GitHub publication and access verification | **G8** human-approved publish; collaborators verified | TODO (human-gated) |

**Critical path:** CLS stage 1 (fonts, ENV-001 fix) → qa-bidi → BIDI-001/002 → CLS stages 2–6 → skeleton G4 → pagination tuning → freeze. Research runs alongside it, off the critical path, until G5.

## 2. Work breakdown structure
| WBS | Package | Owner | Main requirements |
|---|---|---|---|
| 1 | Project management: state, decisions, integration, git | Ma | TEC-06…09, WF-03, MA-* |
| 2 | CLS and build: modules, stages 0.1–0.6, build/repro scripts, supplementary PDF | Pr | DOC-05/06, TEC-01…05, WF-06/07, HB-09/14/15, DOC-P6, REP-P1/P3 |
| 3 | QA Skills and tests: 8 Skills, fixtures, a11y, lints, incident handling | De | WF-02, SK-00…08, HB-12/16, DOC-P7, PROC-P2 |
| 4 | Research: source search and verification, flagship, evidence table, data | Re | HB-06, DOC-P8…P11 |
| 5 | Writing: front matter, Ch. 1–8, bibliography | Re (content) · Pr (layout) | DOC-02/04, HB-01/03/07 |
| 6 | Visuals: chart module, charts, TikZ diagrams, cover | Pr (data from Re) | DOC-P5, HB-10, REP-P2 |
| 7 | Release: RC gates, human review, README, publication | Ma (De verifies) | SUB-01…05, MA-08 |

## 3. Ownership, RACI and file ownership
File ownership is defined in `docs/AGENT_ROLES.md`. A file is edited only by its owner; everyone else sends that owner a request. Shared files never have two concurrent writers.

| Activity | Master | Research | Production | Detector | Human |
|---|---|---|---|---|---|
| PRD / PLAN / TODO | A/R | C | C | C (red team) | I |
| CLS and build | A | I | R | C (verifies) | I |
| QA Skills and tests | A | I | C | R | I |
| Sources and evidence | A | R | I | C (re-verifies 100 %) | I |
| Chapter writing | A | R | C (layout) | C (red team) | I |
| Charts and diagrams | A | C (data) | R | C (qa-img) | I |
| Incident fixes | A | R (content) | R (mechanism) | R (detect, verify, close) | I |
| Git commits | A/R | I | I | I | C |
| Publication | R | I | I | C | **A** |

R = responsible, A = accountable, C = consulted, I = informed.

## 4. Page budget
PRD §10 defines the budget, and `config/page-budget.json` (v1.0, Σ 25, checked by script) is its machine-readable form, which qa-typeset reads. At every full build, production reports each chapter's page span from labels. A deviation becomes a content action for research, never a spacing hack. Rule BIB-FIT (PRD §10) sets the bibliography to 1 or 2 pages. The setting is provisional at G4, based on the estimated size of the verified set, and becomes **final at G6**, after `references.bib` is final. Each setting is a new JSON version, recorded in DECISION_LOG.

**Reserved content:** if a page is freed, Ch. 3 gains §3.7 "Moderators in depth" (RQ2/O2, ≈ 400 words). Research drafts it in any case, with sources verified in T-602. If no page is freed, it is condensed into the lens paragraphs. No content is invented late.

Per-part word targets are provisional **estimates** (about 450–520 prose words per full page). Production measures the real capacity at CLS stage 1, and planned words must stay ≤ 0.9 × the measured capacity.

| Part | Words (provisional) |
|---|---|
| Executive summary | 300 ± 50 |
| Ch. 1 | 650 |
| Ch. 2 | 1,150 (method 200 · review 600 · flagship 300 · gap 200) |
| Ch. 3 | 1,050 (6 × ≈170) |
| Ch. 4 | 700 (incl. algorithms) |
| Ch. 5 | 400 |
| Ch. 6 | 400 |
| Ch. 7 | 200 |
| Ch. 8 | 400 |

## 5. Workflows
**5.1 Research.**
1. Search, recording the databases, dates and inclusion rules; this record becomes the method section in Ch. 2.
2. For each candidate, resolve the DOI, store the raw response in `evidence/sources/raw/`, read the abstract and run the Crossref retraction check.
3. Add a row to `SOURCE_VERIFICATION.md` (design, N, age, country, measure, effect, `access`, `date_searched`).
4. Add the `references.bib` entry.
5. The detector re-resolves the DOI into `evidence/sources/verify/`.
6. Only then may a chapter cite the source.

The flagship paper is read in full first.

**5.2 Visual design.** Tokens and type scale (PRD §13) → stage test pages → contrast and span scans → detector render review at 150 dpi. Any change to the visual identity goes into the CLS, never into a document.

**5.3 CLS development.** Six stages (HB-09). Each stage includes:
- a version bump with a CHANGELOG entry
- a test page with a render
- a qa-cls-version check and the stage's Skill fixtures
- a detector check

Stage 1 also fixes ENV-001: a tracked `tex-packages.txt`, a preflight that fails on an unlisted package or AutoInstall ≠ 0, and a `\listfiles` cross-check. Setting AutoInstall to 0 waits for the human decision D-028 (H0). The supplementary BiDi document is built from stage 2 onwards.

**5.4 Python charts.**
1. Verified CSV with provenance.
2. `scripts/charts/<id>.py` using `bsc_style.save(…, provenance=…)`, where `provenance` is `data`, `illustrative` or `author_assessment`, with no default. Ch. 2–3 charts must use `data`.
3. `figures/<id>.pdf` plus the manifest entry.
4. qa-img checks the chart.

Charts are run through `.venv\Scripts\python.exe -I`.

**5.5 Automated QA.** The build ends with gate scripts. qa-super aggregates them, and reports go to `qa/reports/`. A Skill exists **before** the artefact it guards (PRD §19 schedule).

**5.6 Detector-Fixer cycle** (`docs/AGENT_PROTOCOL.md`):
1. The detector finds the defect, reproduces it and registers it in `qa/`.
2. The detector writes the regression test, which fails before the fix.
3. The fixer fixes it at the mechanism.
4. The fixer rebuilds and reports with a FIX message.
5. The detector verifies and closes the incident.

The fixer never closes an incident. Open incidents: BIDI-001 and BIDI-002 (CLS stage 2), and ENV-001 (CLS stage 1, once registered).

**5.7 Red team.** One round per major artefact plus one focused follow-up on changed items. The reviewed artefacts are the PRD, the CLS at stage 3 and stage 6, each chapter (detector, with research cross-checks), and the release candidate. Each finding is adjudicated as ACCEPTED, PARTIAL, REJECTED with a reason, or UNRESOLVED. Every change bumps the version (M p.36).

## 6. Reproducible build procedure
`scripts/build.ps1` runs these steps:
1. Acquire `build/.lock` (PID + process start time).
2. Preflight: versions, fonts, AutoInstall = 0, package manifest.
3. Charts and manifest check.
4. `lualatex -interaction=nonstopmode` → `biber` → `lualatex` ×2, with the tracked `SOURCE_DATE_EPOCH`.
5. Gates: log, pages, spans, fill, privacy, a11y.
6. Report, then release the lock.

`scripts/repro.ps1` clones the repo twice into different folders, builds both and compares SHA-256; the output goes to `evidence/repro/`.

## 7. Git integration
- **Committer:** only the master commits, with the confirmed identity (D-009, D-026). There is one commit per gate or milestone, and the message lists the task IDs.
- **Before each commit:** a privacy scan of the staged files and a review of `git status`.
- **Excluded from commits:** `build/`, `lecturer-docs/`, `.venv`, local settings and credentials (`.gitignore`, verified).
- **Branch:** a single branch, `main`. Peers never run `git commit` or `git push`.

## 8. Human review milestones
| ID | When | What the human does |
|---|---|---|
| H1 | after G2 | Look at the CLS stage-1 test page (fonts, palette, cover direction) |
| H2 | after G5 | Read the executive summary and confirm it was understood (handbook sign-off, HB-16); supply contributor names (D-008) |
| H0 | CLS stage 1 | Decide D-028 (MiKTeX AutoInstall 1 → 0, user scope) |
| H3 | at G6 | Skim the release candidate and approve or return it |
| H3b | at G6 (SHOULD) | A group member builds from a clone on a second machine or account and compares the SHA-256 |
| H4 | before G8 | Approve publication, name the group members, check access |
| — | any time | Capture the genuine screenshots for the README (list in `docs/PROJECT_STATE.md`) |

## 9. Submission strategy
`release/beyond-the-scroll.pdf` (25 pages) and `release/bidi-validation.pdf` are committed after G7. The README covers build steps, structure, the Skills list and files, reproducibility proof, the multi-agent evidence summary, screenshots and the DOC-07 caveat. After H4, the master runs `gh repo create` (private, shared with group members) and pushes. Collaborator access is then verified and recorded.

## 10. Resource management
- Model tiering: Opus for master, research and detector; Sonnet for production (D-011).
- One heavy build at a time.
- Messages reference files instead of pasting them; one handoff per message; no polling.
- QA runs as scripts with fixtures, and the full manual page review happens once, at G6.
- No new sessions or subagents for role work (D-018).
- Independent work runs in parallel: research (WBS 4) runs alongside CLS stages (WBS 2) and Skill building (WBS 3).
