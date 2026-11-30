# beyondscroll.cls: command reference (v0.1.2)

`\documentclass[english]{beyondscroll}` (`bidi` is reserved and raises an error until stage 2).
Files: `beyondscroll.cls`, `bsc-repro.sty`, `bsc-colors.sty`, `bsc-fonts.sty`, `bsc-layout.sty`, `config/metadata.tex`. Build with `scripts/build.ps1`.

## Document structure
| Command | Effect |
|---|---|
| `\bsfrontmatter` / `\bsmainmatter` | roman / arabic page numbers |
| `\makecover` | cover (provisional until stage 5) |
| `\bsexecutivesummary{file}` | summary page with banner and bookmark |
| `\bskeywords{…}` | keyword line |
| `\bscontents` | contents, three levels, no link boxes |
| `\bslists{file}` | figures, tables and abbreviations on one page; `file` holds `bsabbreviations` |
| `\begin{bsabbreviations}\bsabbreviation{DBF}{Digital Balance Framework}\end{bsabbreviations}` | abbreviation list |
| `\chapter`, `\section`, `\subsection` | numbered headings; chapters open on a new page with a banner |
| `\addbibresource{…}` (preamble), `\cite{key}`, `\bsbibliography` | IEEE bibliography via biber |

## Text and figures
| Command | Effect |
|---|---|
| `\bstabularfigures` | tabular lining digits in the current group |
| `\bsplaceholder[kind]{words}{intent}` | content placeholder; kinds `text, figure, table, box, listing, equation, keywords`; **fails `build.ps1 -Final`** |
| `\bsPlaceholder{FIELD}` | missing metadata field in `config/metadata.tex` only (D-036) |

## Metadata fields (`config/metadata.tex`, via `\renewcommand`)
`\bsInstitution`, `\bsCourse`, `\bsAssignment`, `\bsAcademicYear`, `\bsContributors`. The year on the cover comes from `SOURCE_DATE_EPOCH`.

## Rules for chapter authors
No `\vspace`, `\newpage`, `\fontsize`, colour or font commands in `chapters/` or `frontmatter/`. Bibliography bounds are set in the class (8.5 to 10.5 pt, item separation 1 to 4 pt).

## Not yet available
`bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk`, `bsrecommend`, `bstable`, `\bssource`, `bscode`, `pythonbox`, BiDi commands. Using them now is an error.
