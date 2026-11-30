# Design system

Authoritative values live in the class files; this page records the decisions and their evidence.

## Typography decisions (D-005, D-013, D-022)
**Libertinus** superfamily, loaded by file name from the MiKTeX tree (`libertinus-fonts`, licence type `ofl` in MiKTeX's package manifest; SIL OFL in the font files).

| Role | Face |
|---|---|
| Body | Libertinus Serif, 11/15.5 pt |
| Headings, tables, captions, charts, furniture | Libertinus Sans |
| Code | Libertinus Mono, unscaled |
| Mathematics | Libertinus Math |
| Hebrew (from CLS stage 2) | **Libertinus Serif in every context**, including headings, `Renderer=Node` (D-040) |

| Criterion | Result | Evidence in `evidence/design/` |
|---|---|---|
| Availability, licence | MiKTeX package, OFL | `config/tex-packages.txt` |
| Embedding | All faces embedded, subset, with ToUnicode | `type-specimen-measurements.txt` |
| Lining figures | Default in both text faces | `type-specimen-150dpi.png` |
| Tabular figures | Serif and Sans: ten "1" and ten "8" have equal width | measurements |
| Hebrew coverage and extraction | 27 forms in 4 faces plus words; character multiset equal; 0 private-use or presentation-form code points | measurements |
| Render quality | **Defect in the font:** Libertinus Sans Bold has no bold Hebrew (27/27 outlines identical to Sans Regular). Serif Bold is a real bold. Hence the Hebrew rule above | `hebrew-faces.txt` |
| Renderer | HarfBuzz with Serif Regular extracted ayin as U+FB20 in the committee probe; Node did not | `evidence/agents/collab/production-committee.md` |

Not covered: niqqud (out of scope, PRD §15); right-to-left layout of mixed content (BIDI-001, stage 2). BIDI-002 is **not** closed by these results.

Rejected: Source Serif 4 and Source Sans 3 (no Hebrew); David CLM (digits not equal width); Windows fonts (D-022).

### Body setting (D-005)
11 pt with 15.5 pt leading on 25 mm side margins, replacing the handbook's one-and-a-half spacing. Measured on dummy text (`leading-probe.txt`):

| Setting | Words per full page | Characters per line |
|---|---|---|
| 11/15 | 512 | ~100 |
| **11/15.5** | **496** | ~100 |
| 11/16 | 485 | ~100 |
| 11/20.4 (one-and-a-half) | 382 | ~100 |
| 12/21.75 | 355 | ~91 |

**Accepted trade-off (D-039):** about 100 characters per line is longer than the usual 60 to 90 comfort range. The geometry is kept for the 25-page density, with 15.5 pt leading to compensate; it is reopened only if visual QA raises it with evidence.

## Scale
Chapter title (in banner) 19/23 · section 13.5/17 · subsection 11.5/15 · body 11/15.5 · captions, bibliography, placeholders' labels 9.5/12 · running head 8.5/10.5. **Nothing below 8.5 pt**, including math sub and superscripts.

## Colour roles (`bsc-colors.sty`, single source)
| Token | Hex | Use | Contrast on white |
|---|---|---|---|
| bsNavy | #102135 | banners, headings | 16.3 |
| bsCharcoal | #253341 | body text, furniture | 12.9 |
| bsTeal | #0D9488 | rules, link underlines, graphics; text only ≥ 18 pt or ≥ 14 pt bold | 3.7 |
| bsBrightTeal | #45C9BC | accents; text only on Navy (8.0) | 2.0 |
| bsCoral | #F5AE83 | sparing accent; text only on Navy (8.7) | 1.9 |
| bsIvory | #F5F2EC | light fills | – |

## Page furniture
A4; margins 25 mm sides, 24 mm top and bottom. Running head: report title left, chapter right, teal rule. Foot: subtitle left, page number right. Chapter and front-matter openings use a 21 mm Navy banner with a Bright Teal edge, at the top of the text block; no standalone opener pages. Cover unnumbered; front matter roman; arabic from Chapter 1.

## Pending (guarding QA Skill not yet available)
Editorial components, tables, `pythonbox` and listings, cover art, BiDi layer, chart style.
