# beyondscroll.cls: command reference (v1.2.0)

`\documentclass[english]{beyondscroll}` for the report; `[bidi]` adds Hebrew and mixed-direction support (`bsc-bidi.sty`).
Files: `beyondscroll.cls`, `bsc-repro.sty`, `bsc-colors.sty`, `bsc-fonts.sty`, `bsc-layout.sty`, `bsc-floats.sty`, `bsc-boxes.sty`, `bsc-code.sty`, `bsc-cover.sty`, `config/metadata.tex`. Build with `scripts/build.ps1`.

## Document structure
| Command | Effect |
|---|---|
| `\bsfrontmatter` / `\bsmainmatter` | roman / arabic page numbers |
| `\makecover` | cover: generated vector art plus the metadata fields |
| `\bsexecutivesummary{file}` | summary page with banner and bookmark |
| `\bskeywords{…}` | keyword line |
| `\bscontents` | contents, three levels, no link boxes |
| `\bslists{file}` | figures, tables and abbreviations on one page; `file` holds `bsabbreviations` |
| `\begin{bsabbreviations}\bsabbreviation{DBF}{Digital Balance Framework}\end{bsabbreviations}` | abbreviation list |
| `\chapter`, `\section`, `\subsection` | numbered headings; chapters open on a new page with a banner |
| `\bsbibsize{8.5}{10.5}{1}` | bibliography size, leading, item separation (bounds 8.5-10.5 pt, 1-4 pt) |
| `\addbibresource{…}` (preamble), `\cite{key}`, `\bsbibliography` | IEEE bibliography via biber |

## Text and figures
| Command | Effect |
|---|---|
| `\bstabularfigures` | tabular lining digits in the current group |
| `\bsplaceholder[kind]{words}{intent}` | content placeholder; kinds `text, figure, table, box, listing, equation, keywords`; **fails `build.ps1 -Final`** |
| `\bsPlaceholder{FIELD}` | missing metadata field in `config/metadata.tex` only (D-036) |

## Metadata fields (`config/metadata.tex`, via `\renewcommand`)
`\bsInstitution`, `\bsCourse`, `\bsAssignment`, `\bsContributors` (cover and PDF Author). The year on the cover comes from `SOURCE_DATE_EPOCH`.

## Rules for chapter authors
No `\vspace`, `\newpage`, `\fontsize`, colour or font commands in `chapters/` or `frontmatter/`. Bibliography bounds are set in the class (8.5 to 10.5 pt, item separation 1 to 4 pt).

## Boxes
`\begin{bsinsight}{<title>}\label{box:x} text \end{bsinsight}`, and the same for `bskeyfinding`, `bsmethod`, `bsrisk`, `bslimitation`, `bsrecommend`. Numbered "chapter.n" in one shared sequence; refer with `Box~\ref{box:x}`. Unbreakable, at most one third of the page; no floats or footnotes inside.

## Tables
```latex
\begin{bstable}{<caption>}{tab:x}{l c r X}
Header A & Header B & Header C & Header D \\
a & b & c & d \\
\bssource{<source or authorship>}
\end{bstable}
```
Column letters `l c r X` only. The first row is the header. No rules or font commands. The table floats by itself; `\bssource` must be the last item.

## Figures and equations
```latex
\begin{figure}\includegraphics{<name>.pdf}\caption{..}\label{fig:x}\bssource{..}\end{figure}
```
`figures/` is on the graphics path. `\bssource` adds the word "Source:", so do not type it. Equations use `equation` with `\label`.

## Code
| Command | Effect |
|---|---|
| `\bscodefile{<caption>}{lst:x}{<project file>}{<first>}{<last>}` | preferred: quotes the real script |
| `\begin{bscode}{<caption>}{lst:x} … \end{bscode}` (`pythonbox`) | inline listing |

## Charts
One module per chart, `scripts/charts/chart_<name>.py`, with `NAME`, `PROVENANCE` (`data`, `illustrative` or `author_assessment`), `SOURCE`, `INPUTS` and `draw()`. Run `.venv\Scripts\python.exe scripts/charts/make_all.py` after any data or script change.

## BiDi (class option `bidi`)
| Command | Effect |
|---|---|
| `\HE{…}` | Hebrew phrase inside English |
| `\EN{…}` | English phrase inside Hebrew |
| `\begin{HEpar} … \end{HEpar}` | right-to-left Hebrew paragraph (also around Hebrew lists) |

Type text and numbers in logical order. Never reverse or wrap numbers. Write ranges with a literal en dash (`–`), not `--`. Limits: the page structure stays left to right (a document with right-to-left main direction is not supported or tested); no niqqud.

Known extraction limit (BIDI-003, WONTFIX, `qa/incidents/BIDI-003.md`): the PDF stores no space characters, so extractors guess them from positions. Where text changes direction, MuPDF-based tools drop the space (`template:אנגלית`), so a search for a phrase that crosses such a boundary fails there; MiKTeX `pdftotext` keeps the space. Search within one direction is not affected. Not fixed.
