# Requirements Traceability Matrix

**Classification:** **M** = mandatory (lecturer); **E** = excellence or recommendation (lecturer); **G** = handbook guidance applicable to this deliverable; **P** = project requirement set by the student (Phase 01 prompt). Priority order: M > E > G/P. A P or G item never displaces an M item.
**Status:** NOT STARTED · PLANNED · IN PROGRESS · DONE (verified) · AT RISK · BLOCKED.
Sources: A = assignment PDF page; M = L04 summary printed page; B = handbook printed page (see `LECTURER_REQUIREMENTS.md`).

## 1. Final document (A §2)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| DOC-01 | A | 2 | Length ≥ 25 pages (English) | M | Exactly 25 A4 pages, English (P: DOC-P1). Page budget fixed in PLAN.md | `pdfinfo` page count in qa-typeset; counting-basis decision D-006 | `qa/out/pagecount.txt` per build | AT RISK (D-006 open) |
| DOC-02 | A | 2 | Content: images, graphs, summaries, texts, tables | M | Python charts, TikZ illustrations, chapter key-takeaway boxes, booktabs/tcolorbox tables | qa-img + qa-table inventory vs. LOF/LOT | LOF/LOT pages; QA report | PLANNED |
| DOC-03 | A | 2 | ≥1 image, ≥1 table, a mathematical formula (optional) | E | Multiple figures and tables; ≥1 numbered equation (e.g. effect-size or Digital Balance index definition, labelled conceptual) | Automated count of figure/table/equation environments | QA report | PLANNED |
| DOC-04 | A | 2 | Chapters, table of contents, bibliography (IEEE) | M | `\chapter` per file; `\tableofcontents`; biblatex `style=ieee` + biber | qa-infra + log check (no undefined citations) | Build log; PDF | PLANNED |
| DOC-05 | A | 2 | Professional Footer + Banner | E | CLS-driven header banner and footer (fancyhdr/TikZ overlay) with brand palette | Visual render check (qa-typeset/qa-super) | Page renders | PLANNED |
| DOC-06 | A | 2 | Design via CLS | M | `beyondscroll.cls` (name TBD in CLS stage), versioned | qa-cls-version | CLS changelog | PLANNED |
| DOC-07 | A | 2 | Full BiDi, Hebrew + English | E | Supplementary bilingual BiDi validation document from the same CLS (outside the 25 pages); CLS BiDi layer | qa-bidi geometric + text-layer tests; BIDI-001/002 regression | `evidence/bidi/` | PLANNED (2 incidents OPEN) |
| DOC-08 | A | 2 | Applied topic; pre-approval if substantially different from listed types | M (cond.) | Topic framed as a professional research report (a listed type) | Confirm with lecturer if in doubt | Approval record (if obtained) | AT RISK (D-007) |

## 2. Technical (A §3)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| TEC-01 | A | 2 | LuaLaTeX via MiKTeX | M | MiKTeX 25.12 / LuaHBTeX 1.24.0 | Log banner check in qa-infra | `docs/ENVIRONMENT_AUDIT.md`; smoke log | DONE (toolchain verified) |
| TEC-02 | A | 2 | Customised `.cls` | M | Own class, built in six stages (B ch.15) | qa-cls-version | CLS + CHANGELOG | PLANNED |
| TEC-03 | A | 3 | `main.tex` | M | Root `main.tex` (short; chapter list only) | qa-infra | Repo tree | PLANNED |
| TEC-04 | A | 3 | Additional `.tex` files (one per chapter) | M | `chapters/*.tex`, `frontmatter/*.tex` | qa-infra | Repo tree | PLANNED |
| TEC-05 | A | 3 | `.cls` file in project | M | Root-level class file | qa-infra | Repo tree | PLANNED |
| TEC-06 | A | 3 | `PRD.md` | M | Written **after** the expert-committee stage (Phase 01 rule) | qa-infra presence + content review | File | NOT STARTED (by design) |
| TEC-07 | A | 3 | `PLAN.md` | M | Versioned plan, red-teamed (M p.36) | qa-infra | File + review log | NOT STARTED |
| TEC-08 | A | 3 | `TODO.md` (atomic tasks) | M | Task board with owner per task | qa-infra | File | NOT STARTED |
| TEC-09 | A | 3 | `README.md` at root | M | Build instructions, structure, skills list, reproducibility | qa-infra | File | NOT STARTED |

## 3. Workflow and reproducibility (A §4, §6, §7)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| WF-01 | A | 3 | Dedicated project folder | M | `C:\Users\user\L05` (own git repo) | `git rev-parse` | Git repo | DONE |
| WF-02 | A | 3 | Use QA Skills, esp. qa-super, qa-BiDi, qa-table, qa-code, qa-img | M | See §4 below | Skill run logs | `qa/` reports | PLANNED |
| WF-03 | A | 3 | Precise prompts including all requirements | M | `prompts/` numbered, verbatim; five-part anatomy (B p.70) | Review of prompts dir | `prompts/*.md` | IN PROGRESS (01, 01B saved) |
| WF-04 | A | 3–4 | **Iron law:** fix via Skill/CLS update, never directly in text | M | Rule in CLAUDE.md; incident process; Detector/Fixer separation | Incident records show fix location; git history | `qa/INCIDENT_REGISTER.md` | IN PROGRESS (process established) |
| WF-05 | A | 3 | Save all working files (.tex .cls .md .pdf) | M | All tracked in git; final PDF in `release/` | `git ls-files` audit | Repo | PLANNED |
| WF-06 | A | 5 | Re-running `lualatex` yields an identical PDF (reproducibility proof) | M | Scripted build; `SOURCE_DATE_EPOCH` + deterministic IDs; pinned Python deps | Build twice, compare SHA-256 (or normalised content hash) | `evidence/repro/` | PLANNED |
| WF-07 | A | 5 | Compile sequence lualatex → biber → lualatex ×2 | M | `scripts/build.ps1` | Build log | Log | PLANNED |
| WF-08 | A | 5 | Start minimal compilable project, then add content | E | Phase order: smoke → CLS stages → skeleton → content | Phase history | `docs/PROJECT_STATE.md` | IN PROGRESS (smoke done) |
| WF-09 | A | 5 | When a bug is found, update the matching Skill, not the file | E | Same as WF-04 | Same | Same | IN PROGRESS |
| WF-10 | A | 5 | Save example prompts that worked | E | `prompts/` + outcome notes | Review | `prompts/` | IN PROGRESS |

## 4. QA Skills (A §5, Table 2)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| SK-00 | A | 4 | Attach list of Skills used **and the Skill files** to the repo | M | `.claude/skills/*/SKILL.md` + `docs/SKILLS.md` list | qa-infra | Repo | PLANNED |
| SK-01 | A | 4 | qa-super: orchestrates all QA families | E (P: all 8 required) | Runs other skills, aggregates verdict | Run log | `qa/reports/` | PLANNED |
| SK-02 | A | 4 | qa-BiDi: RTL/LTR correctness | E/P | Skill dir `qa-bidi` (lowercase, D-004); geometric + text-layer checks; B2 heuristics | Negative test must fail | BIDI-001/002 | PLANNED |
| SK-03 | A | 4 | qa-table: table alignment, column order | E/P | Width ≤ text width, column order, header row | Render + log | Reports | PLANNED |
| SK-04 | A | 4 | qa-code: code background, pythonbox overflow | E/P | Code box overflow and background check | Render + overfull scan | Reports | PLANNED |
| SK-05 | A | 4 | qa-img: placement, frames, captions | E/P | Figure inventory, caption, reference-in-text, resolution | Script + render | Reports | PLANNED |
| SK-06 | A | 4 | qa-typeset: hbox/vbox warnings | E/P | Log parser (overfull > threshold = fail) + pagination rules (B p.78) | Log | Reports | PLANNED |
| SK-07 | A | 4 | qa-infra: project structure | E/P | Required files present; ignored files absent from git | Script | Reports | PLANNED |
| SK-08 | A | 4 | qa-cls-version: CLS version vs. correct version | E/P | Compare `\ProvidesClass` version with CHANGELOG/master | Script | Reports | PLANNED |

## 5. Submission (A §6)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| SUB-01 | A | 4 | One GitHub repository **shared with group members** | M | New dedicated repo (P: SUB-P1); collaborators added | `gh repo view`, collaborator list | URL | BLOCKED until publication approved + group members known (D-008) |
| SUB-02 | A | 4 | Contains all .tex/.cls/.bib | M | Git-tracked | qa-infra on clean clone | Clone test | PLANNED |
| SUB-03 | A | 4 | Contains PRD/PLAN/TODO/README | M | Root files | qa-infra | Repo | PLANNED |
| SUB-04 | A | 4 | Contains final PDF | M | `release/*.pdf` (exempt from ignore) | `git ls-files release` | Repo | PLANNED |
| SUB-05 | A | 4 | Contains list of Skills used | M | `docs/SKILLS.md` (+ README section) | qa-infra | Repo | PLANNED |

## 6. Multi-agent (M, ch.11)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| MA-01 | M | 35 | Claude Code ≥ 2.1.234 on Windows for cross-session messaging | M (for workflow) | Installed 2.1.332; ListAgents tool responds | `claude --version`; ListAgents | ENVIRONMENT_AUDIT | DONE |
| MA-02 | M | 35 | Name each session (`--name` / `/rename`); two names per agent | E | Names L05-master/-research/-production/-detector; WT tab title = session name | ListAgents output | Phase 02 transcript | PLANNED |
| MA-03 | M | 35–36 | Full mesh PING/PONG test (5 steps, 2 tables, verdict) packaged as a Skill | E | `.claude/skills/mesh-check` (Phase 02) | Real run; "N of 12 links" verdict | `evidence/mesh/` | PLANNED |
| MA-04 | M | 36 | Team principles: learn first; plan with a task per neighbour; red-team the plan (adopt/reject with reasons; version bump); nobody idle; user questions last resort; done = ready to use | E | Master orchestration protocol in CLAUDE.md; plan review log | Review records | `docs/` review logs | PLANNED |
| MA-05 | M | 35–36 | A message ≠ approval; limit concurrent heavy jobs | M (safety) | Rule in CLAUDE.md: single build lock (`build/.lock`), only Production compiles the full report | Lock usage in build script | Script | PLANNED |
| MA-06 | M | 35 | Messages are text-only (no files) | G | Handoffs reference repo paths; concise messages | Review | — | PLANNED |
| MA-07 | M | 36 | Expert committee (L04 ch.9) | E (P) | Committee stage before PRD (Phase 01 rule). **Source chapter not provided** | — | — | AT RISK (gap: ch.9 unavailable) |

## 7. Handbook guidance (B)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Status |
|---|---|---|---|---|---|---|---|
| HB-01 | B | 5–6 | Cover without page number; exec summary 250–350 words + 5–7 keywords; TOC to level 3; LOF, LOT, abbreviations; front matter numbered separately | G | Frontmatter files; Roman numbering (subject to D-006) | Word count script; render | PLANNED |
| HB-02 | B | 36 | Cover: frame, image, title, subtitle, author, affiliation, date, ©; keywords **not** on cover; no personal IDs in public copy | G | CLS `\makecover` | Render; privacy scan | PLANNED |
| HB-03 | B | 32–33 | Every figure/table referenced and explained in text | G | Lint: each `\label{fig:/tab:}` has a `\ref` | qa-img/qa-table script | PLANNED |
| HB-04 | B | 32 | Figure captions below; table captions above; numbered per chapter | G | CLS caption setup | Render | PLANNED |
| HB-05 | B | 32 | 11–12 pt, 1.5 spacing, justified, 2.5 cm margins + gutter | G | Adapted for editorial design (D-005) | — | PLANNED (adapted) |
| HB-06 | B | 33, 67–68 | IEEE two-way citation match; every source verified (title, authors/year/DOI, abstract read) | G (M for IEEE) | biber warnings = fail; `docs/SOURCE_VERIFICATION.md` | Log + verification table | PLANNED |
| HB-07 | B | 33 | Third person, professional style | G | Style rule in CLAUDE.md | Red team | PLANNED |
| HB-08 | B | 44–51 | BiDi rules B1–B4; never reverse letters manually | G | qa-bidi; CLS commands | Regression tests | PLANNED |
| HB-09 | B | 52–63 | CLS: 6-stage build; version + changelog from day one; readable help files; single master copy; template checklist | G | CLS stage plan | qa-cls-version + checklist | PLANNED |
| HB-10 | B | 65–66 | Graphs show real data or are labelled "illustrative"; numbers in images repeated in text/table; consistent colour semantics | G | Data provenance file per chart (`data/*.csv` + source) | qa-img provenance check | PLANNED |
| HB-11 | B | 74 | Red team in a fresh conversation, preferably another model | G | Detector session on a different model from Production | Red-team reports | PLANNED |
| HB-12 | B | 77–79 | Nine QA families; pagination rules (each chapter on new page, no stranded heading, no split boxes, no near-empty pages); sign-off checklist; demand page numbers, not "I checked" | G | qa-super aggregates; pagination checks in qa-typeset | QA reports with page numbers | PLANNED |
| HB-13 | B | 75 | No sensitive data to public tools | G | Privacy rule in CLAUDE.md | Pre-publish scan | PLANNED |

## 8. Project requirements (student, Phase 01 prompt)

| ID | Requirement | Planned implementation | Verification | Status |
|---|---|---|---|---|
| DOC-P1 | Exactly 25 A4 pages, English, no padding | Page budget in PLAN; qa-typeset page-count gate | `pdfinfo` | PLANNED (see D-006) |
| DOC-P2 | Title/subtitle as specified; balanced benefits/risks; correlation ≠ causation; 8 topic areas | PRD after committee | Red team checklist | NOT STARTED |
| DOC-P3 | Digital Balance Framework as a conceptual (non-validated) contribution | Explicit disclaimer box | Red team | NOT STARTED |
| DOC-P4 | Visual identity: #102135, #0D9488, #45C9BC, #F5AE83, #F5F2EC, #253341 | CLS colour tokens (single source) | qa-cls-version / grep for hard-coded colours | PLANNED |
| DOC-P5 | Python-generated charts + original code-generated illustrations; no copyrighted images | `scripts/charts/*.py` → vector PDF; TikZ | qa-img provenance | PLANNED |
| DOC-P6 | Supplementary bilingual BiDi validation doc, same CLS, outside the 25 pages | `supplementary/bidi-validation.tex` | Separate page count | PLANNED |
| SUB-P1 | New dedicated GitHub repo (no publication until approved) | `gh repo create` in a later phase | — | NOT STARTED |
| PROC-P1 | Real multi-agent work (4 sessions), Detector ≠ Fixer, automated red team, incident investigations, prompt documentation, execution evidence | CLAUDE.md roles; `qa/`; `evidence/`; `prompts/` | Transcripts/evidence | IN PROGRESS |
| PROC-P2 | All 8 QA Skills implemented | `.claude/skills/qa-*` | Each has a negative test | PLANNED |
| PROC-P3 | Token/resource efficiency | Ownership + concise handoffs + build lock + model tiering | Review | IN PROGRESS |
