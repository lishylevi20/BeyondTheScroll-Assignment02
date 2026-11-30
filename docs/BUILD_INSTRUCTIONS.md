# Build instructions (Windows)

## Requirements
MiKTeX 25.12 (LuaHBTeX 1.24.0, biber 2.21), PowerShell 7, and the Python environment:

```powershell
uv venv; uv pip install -r requirements.txt
```
latexmk and Perl are not needed. Run all commands from the repository root.

## Commands
| Command | Purpose |
|---|---|
| `pwsh -File scripts/build.ps1 -Mode Provision` | **first time:** install listed packages that are missing (logged to `evidence/build/provision.log`) |
| `pwsh -File scripts/build.ps1` | reproducible build of `main.tex` → `build/main/main.pdf` |
| `pwsh -File scripts/build.ps1 -Document tests/template-demo.tex` | another document |
| `pwsh -File scripts/build.ps1 -Mode Manifest` | after adding a package or font: record it in `config/tex-packages.txt` |
| `pwsh -File scripts/build.ps1 -Final -ExpectPages 25` | submission gates: no placeholders, exactly 25 pages |
| `pwsh -File scripts/clean.ps1` | remove report build folders |

Sequence: lock → preflight → LuaLaTeX → biber → LuaLaTeX ×2 (up to two more if references move) → environment check → gates.

Exit codes: `0` ok · `1` compile or biber error · `2` gate failure · `3` another build holds `build/.lock` · `4` preflight or provisioning failure.

## Packages (ENV-001)
Builds run `lualatex --disable-installer`: a missing package fails the build and is never installed silently, and nothing waits for a prompt. To add one, put `<id> - -` in `config/tex-packages.txt`, run `-Mode Provision`, then `-Mode Manifest`. Do not probe with `kpsewhich`: it can install packages and cannot be told not to. No MiKTeX user setting is changed by these scripts.

## Bibliography resources (ENV-001 R1, D-041)
Every `\addbibresource` must name a file inside the project by a relative path (not under `build/`, no wildcard, not remote); otherwise the build stops with exit 4 before Biber runs. Biber is run with `--configfile=config/biber.conf`. The reason: Biber calls plain `kpsewhich`, which can install packages, for files it cannot find and for its configuration. Other lookups Biber may make internally are not prevented; an install during the build is detected afterwards and fails it.

## Figures
`.venv\Scripts\python.exe scripts/charts/make_all.py` regenerates the charts, the cover art and `figures/manifest.json` from `data/`. `build.ps1` only checks them and stops if anything is stale.

## Reproducibility
`config/source_date_epoch.txt` fixes all dates; `bsc-repro` suppresses PTEX keys and the trailer ID; `.gitattributes` fixes line endings. `pwsh -File scripts/repro.ps1 -Revision <commit>` builds a committed revision in two clean clones in different folders and records SHA-256, page, text, render, bibliography and figure comparisons.

Observed: dry run on commit `b53d727`, identical (`evidence/repro/dryrun-b53d727.md`), same machine. **Not tested:** another machine, and the final release commit (to be run on it).
