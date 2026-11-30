# Capacity measurements (L05-production, CLS 0.5.0, 2026-11-30)

Scripts: `build/L05-production/capacity/` (figures, bibliography), `evidence/design/leading_probe.py` (words per page). Text block: 160 × 249 mm (706 bp high).

## Text
About **496 words per full text page** (dummy prose, no headings or floats; `evidence/design/leading-probe.txt`).

## Charts (natural size, plus about 40 bp for caption and source)
| Figure | Height (bp) | Share of a page |
|---|---|---|
| evidence-map | 246 | 0.40 |
| study-intervals | 238 | 0.39 |
| gantt | 238 | 0.39 |
| risk-matrix (optional) | 194 | 0.33 |
| fp1-windows | 180 | 0.31 |
| decision-sensitivity | 153 | 0.27 |

All six: **2.11 pages**. The two TikZ diagrams are about 0.55 and 0.30 of a page (read from `evidence/design/diagrams-fixture.png`, not measured from boxes).

## Bibliography (22 entries in `references.bib` at the time, item separation 3 pt, including the 21 mm banner)
| Size / leading | Pages used |
|---|---|
| 8.5 / 10.5 pt | 0.94 |
| 9.5 / 12 pt | 1.26 |
| 10.5 / 13 pt | 1.39 |

**BIB-FIT (PRD §10), provisional:** x at the tightest bound is at most 0.94, so x ≤ 1.0: the bibliography takes p. 25 only and §3.7 is activated. The margin is small: about two more entries could push x above 1.0. If x is then between 1.0 and 2.0, even the loosest setting (1.39 pages) leaves p. 25 under the required 50 %. The fit is final only on the final `references.bib` (G6).

## Not measured yet
Table and box heights on real content.
