---
name: qa-cls-version
description: Lecturer QA Skill "qa-cls-version" (A p.4 Table 2) for "Beyond the Scroll". Use after every change to beyondscroll.cls or a bsc-*.sty module, before every gate and release, and when asked whether the class and module versions match each other and the head of docs/CLS_CHANGELOG.md, whether a forked copy of the class exists, or whether a PDF was built with a stale class. Executable: tests/cls-version/check_cls_version.py.
---
# qa-cls-version: one versioned master class, consistent with its changelog and its builds

**Owner:** L05-detector. **Fixer for its findings:** L05-production, who owns `*.cls`, `bsc-*.sty` and `docs/CLS_CHANGELOG.md` (D-034, D-035). Fixes follow the `qa-fixer` Skill. **Lecturer family:** CLS maintenance (B ch.15: "one master copy", versioning). **Requirements:** SK-08, DOC-06, TEC-02, TEC-05, HB-09, HB-15, PRD §7 and §14, D-035.

## Purpose
Prove that exactly one master copy of the class exists, that its version is declared consistently in every file, that the version is recorded in the changelog, and that the PDFs under review were compiled with that version.

## Inputs
- The repository root (`--root`, default this project) and the mode (`--mode dev|release`).
- Optionally, one or more LaTeX `.log` files (`--log`) of documents built with the class: the report, the showcase and the BiDi validation document. These are needed for V8 and V9.

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/cls-version/check_cls_version.py --mode dev --log build/main.log --log build/<showcase>.log --log build/<bidi>.log`.
2. Read `qa/out/qa-cls-version/report.md`.
3. **Visual inspection:** open the first page of each PDF and check that any printed class or version stamp (for example in the colophon or the footer) shows the same version as V5. Record a mismatch as a finding with the page number.
4. Register every FAIL as an incident (`qa-detector` Skill, step REGISTER), naming the file, the line and the check ID.

## Executable checks
| ID | Check | Severity |
|---|---|---|
| V1 | `beyondscroll.cls` exists at the root | INFO in dev before CLS stage 1 / BLOCKING in release |
| V2 | No copy of `beyondscroll.cls` or `bsc-*.sty` outside the root (`build/`, `.git/`, `.venv/` and `lecturer-docs/` excluded) | MAJOR |
| V3 | Every file has a `\ProvidesClass`/`\ProvidesPackage` line with `[YYYY/MM/DD vX.Y.Z …]`, and the declared name equals the file name | MAJOR |
| V4 | The version is SemVer `X.Y.Z` | MAJOR |
| V5 | Every module carries the same version and date as the class | MAJOR |
| V6 | The first `## [X.Y.Z] - YYYY-MM-DD` heading of `docs/CLS_CHANGELOG.md` equals the class version (the date mismatch is MINOR) | MAJOR (missing changelog: BLOCKING in release) |
| V7 | Release: version ≥ 1.0.0 with no pre-release tag | BLOCKING |
| V8 | Every `--log` reports `Document Class: beyondscroll <date> v<version>` equal to the source | MAJOR |
| V9 | All documents given were built with the same class version (two document types, one template) | MAJOR |

## Acceptance criteria
PASS means 0 failed BLOCKING checks and 0 failed MAJOR checks. The release gate (PRD §24) requires `--mode release` with all three logs to pass.

## Severity
BLOCKING breaks release completeness or freezing. MAJOR is a versioning or traceability gap: a reviewer could not tell which class produced the PDF. MINOR is a cosmetic changelog inconsistency.

## Evidence
The report is `qa/out/qa-cls-version/report.{md,json}`. For a gate, copy it to `evidence/qa/<date>-qa-cls-version-<mode>.md`.

## Remediation (by L05-production, at the source)
- Bump all `\Provides…` lines together, from one version macro if possible, and add the changelog entry in the same change.
- Delete a forked copy and load the master through `TEXINPUTS` or the root.
- Rebuild any stale PDF.

## Regression
Run `.venv\Scripts\python.exe -I tests/cls-version/check_cls_version.py --selftest`. It must print `selftest: PASS (8/8)`. The fixtures are built in `build/L05-detector/selftest-cls-version/`:
- 2 clean fixtures must pass: dev 0.1.0, and release 1.0.0 with a matching log.
- 6 planted defects must each fail **on the named check**:
  - changelog mismatch (V6)
  - module mismatch (V5)
  - forked copy (V2)
  - non-SemVer version (V4)
  - stale build log (V8)
  - a 0.x class in release mode (V7)

A crash never counts as detection (`qa_lib.selftest`).
