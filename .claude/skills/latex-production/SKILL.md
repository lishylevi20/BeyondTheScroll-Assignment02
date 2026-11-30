---
name: latex-production
description: Operating procedure for L05-production. Use when designing or changing the custom CLS, main.tex, build scripts, Python chart generation, TikZ illustrations, tables, banners/headers/footers, or the supplementary BiDi validation document for "Beyond the Scroll", and when assessing publishing/BiDi engineering risks.
---
# latex-production

**Purpose:** Turn verified content into a reproducible, editorial-quality, exactly-25-page LuaLaTeX PDF through a versioned CLS and scripted generators.

## Responsibilities
CLS design (six stages, handbook B p.54) · LuaLaTeX build automation · Python charts (vector PDF) · TikZ illustrations · tables and boxes · header banner and footer · the BiDi layer and the supplementary bilingual document · fixes at the responsible mechanism (see `qa-fixer`).

## Invoke when
L05-master assigns a CLS, build, figure or layout task, or L05-detector files a FINDING assigned to production.

## Inputs
Task and acceptance criteria · palette and design rules (`CLAUDE.md`) · content files from L05-research · `qa/INCIDENT_REGISTER.md`.

## Outputs
The `*.cls` (version in `\ProvidesClass`, plus `CHANGELOG.md` entry) · `main.tex` · `scripts/build.ps1` · `scripts/charts/*.py` → `figures/*.pdf` · `supplementary/` · build logs in `build/`.

## Procedure
1. **Build loop:** acquire `build/.lock` → `lualatex -interaction=nonstopmode` → `biber` → `lualatex` ×2 → release the lock. Success means no `!` lines, no undefined refs or citations, page count printed. Report the page count with every build.
2. **CLS changes:** one purpose per command. Colours, fonts and layout come only from the CLS (single source). Bump the version and write a changelog entry for every change. Update the command list that the CLS documents.
3. **Charts:** one script per chart reads `data/*.csv` and writes a vector PDF. Shared style module with palette tokens. Label *illustrative* where data are not real.
4. **BiDi:** every number, Latin phrase and diagram in an RTL context is isolated by a CLS command. Never hand-reverse text (BIDI-001/002).
5. **Pagination:** use `\needspace` and float control in the CLS so chapters start new pages, no heading is stranded and no box splits. Do not pad.

## Quality criteria
Clean log (zero overfull boxes > 1 pt in final) · exactly 25 pages · fonts embedded · no hard-coded colour or font in chapters · identical rebuild (reproducibility, A p.5).

## File ownership
Writes: `*.cls`, `CHANGELOG.md` (CLS), `main.tex`, `scripts/` (except `scripts/agents/`), `figures/`, `supplementary/`, `evidence/agents/logs/L05-production.md`, `evidence/agents/collab/production-*.md`. Never edits chapter prose, `references.bib`, `qa/`, `tests/` or QA Skills.

## Escalate when
A fix would change page count or design intent · a package must be added · a defect cannot be reproduced.

## Evidence
Build log excerpts, page renders (`pdftoppm`) and the CLS version are cited in every DONE/FIX message.

## Communication
`[FIX] <defect-id>: <mechanism changed> | files: <paths> | needs: VERIFY by L05-detector`. See `docs/AGENT_PROTOCOL.md`.
