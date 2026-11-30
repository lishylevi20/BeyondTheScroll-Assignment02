---
name: qa-infra
description: Lecturer QA Skill "qa-infra" (A p.4 Table 2), checking project structure for "Beyond the Scroll". Use before CLS stage 1, after any change to the repository layout, before every commit or release, and when asked whether required files exist, whether ignored or forbidden files are tracked, whether secrets or private e-mails leaked into the repo, whether contributor placeholders remain, or whether MiKTeX auto-installed packages missing from config/tex-packages.txt (ENV-001). Executable: tests/infra/check_infra.py.
---
# qa-infra: project structure, tracking, repo privacy, placeholders, TeX provenance

**Owner:** L05-detector (writes and runs it). **Fixer for its findings:** the owner of the offending file (`docs/AGENT_ROLES.md`), per the `qa-fixer` Skill. **Lecturer family:** file structure (B p.76–79). **Requirements:** SK-07, TEC-03…09, SUB-02…05, WF-05, REP-P3 / ENV-001, D-032, D-036, PRD §21.

## Purpose
Prove that the repository is a complete, reproducible, privacy-clean LaTeX software project (A p.3 §3.3, A p.4 §6, A p.5 "Important!"), using an executable check rather than "I checked".

## Inputs
- The repository root (default: this project). With `--mode dev|release`, release mode turns every "not yet created" item into BLOCKING.
- `tests/infra/email_allowlist.txt`: e-mail addresses allowed in tracked files, each with a reason.
- The MiKTeX log directory (default `%LOCALAPPDATA%\MiKTeX\miktex\log`), read only.

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/infra/check_infra.py --mode dev`. Use `--mode release` for a release candidate.
2. Read `qa/out/qa-infra/report.md`. Every FAIL row names the file, the line number and the rule it breaks.
3. Copy the report into `evidence/qa/<date>-qa-infra-<mode>.md` when it supports a gate or an incident.
4. Register every FAIL as an incident (qa-detector Skill, step REGISTER), unless it is a known pre-task INFO.
5. **Visual inspection:** none required. All checks are textual. Inspect `git status` by eye before a release.

## Executable checks
| ID | Check | Severity (dev / release) |
|---|---|---|
| I1 | `PRD.md`, `PLAN.md`, `TODO.md`, `CLAUDE.md`, `.gitignore` and `requirements.txt` exist | MAJOR / MAJOR |
| I1 | `README.md`, `main.tex`, `beyondscroll.cls`, `references.bib`, `docs/SKILLS_INVENTORY.md`, `docs/CLS_CHANGELOG.md`, `config/tex-packages.txt` and `config/page-budget.json` exist | INFO / BLOCKING |
| I2 | `chapters/` and `frontmatter/` contain `.tex` files | INFO / BLOCKING |
| I3 | All 8 lecturer Skills have a `SKILL.md` whose frontmatter `name` equals the directory name, plus a description | missing: INFO / BLOCKING · invalid: MAJOR |
| I4 | No tracked file matches `.gitignore` (`git ls-files -ci --exclude-standard`) | MAJOR |
| I5 | Nothing tracked under `lecturer-docs/`, `.venv/` or `build/`, and no `settings.local.json`, `.env` or key files | BLOCKING |
| I6 | `evidence/qa/*.png` stays trackable. Release mode: `release/*.pdf` is tracked | MAJOR / BLOCKING |
| I7 | Tracked and untracked-non-ignored text files contain no `_TOKEN=` value other than `<redacted>`, no GitHub token, no `sk-ant-` key, no private-key block, and no e-mail outside the allowlist. Values are never printed; e-mails are masked. D-047: `tests/infra/email_allowlist_scoped.txt` allows an address, stored only as its SHA-256 hash, in the listed globs only. An entry prefixed `pending` is inactive | BLOCKING |
| I8 | `\bsPlaceholder{…}` is still used in `config/metadata.tex` or tracked `.tex`/`.cls`/`.sty` files (D-036) | INFO / BLOCKING |
| I9 | Every package that any MiKTeX log records as "installing package X" is listed in `config/tex-packages.txt` (D-032, D-038). This covers kpsewhich auto-installs and explicit or package-manager installs; the "triggered by" form is no longer required (QA-I9-01). Release mode: no install after the manifest's last commit. AutoInstall is reported only (D-028 withdrawn) | manifest missing: INFO before the CLS exists, MAJOR after, BLOCKING in release · unlisted install: MAJOR / BLOCKING |

## Acceptance criteria
- **PASS:** 0 failed BLOCKING checks and 0 failed MAJOR checks. MINOR checks are WARN and INFO items are reported only.
- **Release gate (PRD §24):** `--mode release` passes.

## Severity
BLOCKING means it breaks an [M] requirement, an iron law (privacy, copyright) or release completeness. MAJOR means a reproducibility or traceability gap that must be fixed before the next gate. INFO is an expected state before the task that creates the item.

## Evidence
`qa/out/qa-infra/report.{md,json}` (regenerable). Curated copies go in `evidence/qa/`. An incident cites the FAIL row (file:line, rule).

## Remediation (by the Fixer, at the mechanism)
- Missing file: the owner creates it.
- Tracked-but-ignored: `git rm --cached`, by the master.
- Leaked secret: remove it, rotate the credential (human), and add a pattern to the scan if it was missed.
- Placeholder: fill `config/metadata.tex` once D-008 is settled.
- Unlisted package: add it to `config/tex-packages.txt` through a logged `mpm --install`, never by editing the MiKTeX tree.

## Regression
`.venv\Scripts\python.exe -I tests/infra/check_infra.py --selftest` builds throw-away git fixtures in `build/L05-detector/selftest-infra/`. It must print `selftest: PASS (17/17)`. Cases 13–17 cover D-047: the scoped address passes in `prompts/` and in `docs/PUBLICATION_STEPS.md`, and fails in `README.md`, in a chapter, and when the entry is pending. The 12th case is an unlisted package-manager install (QA-I9-01):
- 2 clean fixtures (dev and release) must pass.
- 9 planted defects must each fail: missing PRD, tracked ignored file, token, private e-mail, placeholder in release, unlisted auto-install, invalid Skill frontmatter, release without a tracked PDF. The placeholder case also has a dev variant, which must pass.

Run the self-test after any edit to the script. Add a planted case for every new defect class found in the wild.
