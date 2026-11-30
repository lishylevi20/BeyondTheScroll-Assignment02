---
name: qa-img
description: Lecturer QA Skill "qa-img" (A p.4 Table 2) for "Beyond the Scroll". Use after any chart regeneration, data/*.csv change, figure or TikZ diagram change, and before every gate; and when asked whether figures are current against their data and generator (manifest hashes), carry provenance (real cited data or labelled illustrative/author assessment), are captioned, labelled and referenced, avoid low-resolution rasters, or use hard-coded colours. Executable: tests/img/check_img.py.
---
# qa-img: figures current, provenanced, referenced, print-quality, palette-clean

**Owner:** L05-detector. **Fixer:** L05-production (`scripts/charts`, `figures/`, the cover) or L05-research (`data/`, captions). **Requirements:** SK-05, iron law 4, A p.3 reproducibility, CLAUDE.md palette rule.

## Procedure
1. Run `.venv\Scripts\python.exe -I tests/img/check_img.py --pdf <report.pdf> [--mode release]`.
2. **Visual inspection (mandatory):**
   - Render each figure page at ≥ 110 dpi and the cover at 150 dpi.
   - Check that labels are legible, nothing is clipped, axes are labelled, and colours come from the palette.
   - Check that the numbers shown in an image are repeated in the text or a table.
   - Check that the Digital Balance Framework diagrams say "conceptual" or "proposed", not "validated".

## Checks
| ID | Check | Severity |
|---|---|---|
| G1 | Caption ≥ 10 chars, `fig:` label referenced, `\bssource` note | MAJOR |
| G2 | Each included graphic has a `figures/manifest.json` entry, and the file's sha256 equals the recorded hash (not hand-edited) | BLOCKING |
| G3 | Every recorded file dependency (data CSV, generator, style module) still has its recorded hash (chart not stale) | BLOCKING |
| G4 | `data`: a `data/<x>.provenance.md` exists. `illustrative`: the caption says so. `author_assessment`: the caption or source note says "author" | MAJOR |
| G5 | With `--pdf`: every raster ≥ 300 dpi effective | MAJOR |
| G6 | No hex colour literal outside `scripts/charts/bsc_style.py` (scripts, cover, figure TikZ) | MINOR |

TikZ diagrams (`figures/*.tex`) have no manifest entry; G1 and G6 cover them.

## Acceptance criteria
0 failed BLOCKING or MAJOR checks, plus the visual check. RC3 (d9871f32…): **PASS 28/0**, 1 warning (G6 `scripts/cover/make_readme_images.py:82`, a README-only image).

## Remediation
Regenerate with `scripts/charts/make_all.py`, which rewrites the manifest. Never edit a figure PDF. Add the provenance note to `data/`. Move colours into `bsc_style.py`.

## Regression
`--selftest` must print `PASS (9/9)`:
- **Must fail:**
  - data changed after the build (G3)
  - a hand-edited output (G2)
  - a missing provenance note (G4)
  - an unlabelled illustrative chart (G4)
  - an unreferenced figure (G1)
  - a 10-dpi raster (G5)
- **Must pass:**
  - a clean figure
  - a labelled illustrative chart
  - a colour literal (warning only)
