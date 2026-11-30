# Environment Audit

Audited 2026-11-30 (Phase 01, verified again in Phase 01B). All values were observed by running commands on this machine.

## Platform and tools

| Item | Observed | Status |
|---|---|---|
| OS | Windows 11 Pro 10.0.26200 | OK |
| Shell | PowerShell 7.7.0 | OK |
| Windows Terminal | `wt.exe` present | OK (used for named tabs) |
| Claude Code | 2.1.332 (≥ 2.1.234 required for Windows cross-session, M p.35) | OK |
| Cross-session tools | `ListAgents` responds. This session: **`l05-8f`**. 0 peers running. Remote Control off | Capability present; **connectivity not yet tested** |
| `crossSessionInbound` | Not set in `~/.claude/settings.json` (default) | Review in Phase 02 |
| `claude --name` flag | Present (`-n, --name <name>`) | OK |
| Git | 2.48.1.windows.1 | OK |
| GitHub CLI | 2.105.0; authenticated as `lishylevi20` (scopes gist, read:org, repo) | OK, **nothing published** |
| Global git identity | Not set | Repo-local identity pending confirmation (D-009) |
| Node / npx | Present | Available (not needed so far) |
| Perl | **Missing** | `latexmk` cannot run, so a PowerShell build script will be used |
| qpdf / mutool / Ghostscript / Inkscape / pandoc / ImageMagick | Missing | Not needed. PyMuPDF and Poppler cover PDF work |

## TeX

| Item | Observed |
|---|---|
| Distribution | MiKTeX 25.12, user install `%LOCALAPPDATA%\Programs\MiKTeX` |
| Engine | LuaHBTeX 1.24.0 (format lualatex 2026.11.4) |
| Biber | 2.21 |
| On-the-fly install | Was `2` (ask; blocks agents). **Set to `1`** (D-002) |
| Installed and confirmed | fontspec 2.9g, polyglossia 2.13 (with gloss-hebrew), luabidi 1.2, babel, bidi, biblatex 3.21 with `ieee` style (biblatex-ieee), tcolorbox 6.9.0, TikZ/pgfplots 1.18.1, booktabs, tabularray, fancyhdr, titlesec, hyperref, microtype, needspace, geometry, xcolor, siunitx, minted, listings, eso-pic, csquotes, enumitem, caption, graphicx, unicode-math |
| Not installed (auto-install on demand) | babel-hebrew, culmus, hebrew-fonts, fontawesome5, pdfpages, lua-ul, luacolor, lipsum, qrcode, pdfx, emoji |
| PDF tools | Poppler 24.04 (pdftotext, pdftoppm, pdfinfo, pdffonts, pdfimages), chktex |

**Smoke test** (`tests/toolchain/smoke.tex`): lualatex → biber → lualatex ×2, exit 0 at every step. 1 page, 70 s for the 4 passes (first run includes the font cache). Fonts embedded and subset (Georgia, David, Consolas, CMR/CMMI from pgfplots ticks). IEEE bibliography rendered. **Visual inspection found BIDI-001 and the text-layer check found BIDI-002** (see `qa/INCIDENT_REGISTER.md`). Also observed: Georgia renders old-style numerals (D-013), and pgfplots tick labels fall back to Computer Modern (CMR10). The CLS must set the plot fonts.

## Fonts (Windows)

| Family | Files | Role candidates |
|---|---|---|
| David | david, davidbd | Hebrew serif (BIDI-002 under investigation) |
| Frank Ruehl | frank, FRANKB, GFRANK | Hebrew serif alternative |
| Arial | full family incl. Narrow | Hebrew/Latin sans |
| Calibri | full family incl. Light | Latin sans (has lining figures) |
| Cambria | full family | Latin serif (has lining figures) |
| Georgia | full family | Latin serif (old-style figures only) |
| Times New Roman | full family | Latin serif (fallback) |
| Segoe UI | present | UI sans |
| Consolas | full family | Monospace |
| Not present | Noto, Source Sans, IBM Plex, Inter, Heebo, Rubik, Assistant, Alef, Culmus, DejaVu, Libertinus, Cascadia | Only installable via MiKTeX packages or downloads if a later decision requires them |

## Python

| Item | Observed |
|---|---|
| Interpreters | 3.12.10 (`python`), 3.13.3 (`py` default) |
| Package managers | pip 25.0.1, **uv 0.13.10** |
| Project env | `.venv` (uv, CPython 3.12.10), git-ignored; reproducible from `requirements.txt` (27 pinned packages) |
| Key packages | matplotlib, numpy, pymupdf 2.2, pypdf 7.2.0, pillow, pyyaml 6.0.4, pytest 9.2.0 |
| Global packages | numpy and jinja2 only (global env left untouched) |

## Repository hygiene (`.gitignore` verification)

Checked with `git check-ignore -v` on representative paths (see PROJECT_STATE completion gate for the results). Excluded: `lecturer-docs/`, `.venv/`, `build/`, LaTeX auxiliaries, credential patterns, `.claude/settings.local.json`. Kept: `release/*.pdf`, `figures/**` (vector PDFs), `evidence/**` (including PDFs and logs), `.claude/skills/**`, `prompts/`, `docs/`, `qa/` (except regenerable `qa/out/`, `qa/renders/`).

## Missing lecturer resources

- `C:\25D\CLS-examples` (A p.5 tip) does not exist on this machine.
- L04 summary chapters 5.1, 6 and 9 (expert committee) are referenced by the multi-agent excerpt but not provided.
