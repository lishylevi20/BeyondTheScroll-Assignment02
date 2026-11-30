# Requirements Traceability Matrix

**Version 2.1** (PRD v1.1 review: DOC-03 and the SK-00/SUB-05 paths corrected; RT-13, RT-14). **Version 2** (Phase 03, 2026-11-30): detector gaps a1–a9 applied (MA-08, HB-14…16, HB-05 and WF-06 extended, WF-07 reclassified, WF-11), committee requirements added (DOC-P7…P11, REP-P1…P3), stale rows refreshed. No requirement was removed. PRD.md references these IDs and does not duplicate them.

**Classification:** **M** = mandatory (lecturer); **E** = excellence or recommendation (lecturer); **G** = handbook guidance applicable to this deliverable; **P** = project requirement set by the student (Phase 01 prompt). Priority order: M > E > G/P. A P or G item never displaces an M item.
**Status:** NOT STARTED · PLANNED · IN PROGRESS · DONE (verified) · AT RISK · BLOCKED.
Sources: A = assignment PDF page; M = L04 summary printed page; B = handbook printed page (see `LECTURER_REQUIREMENTS.md`).

## 1. Final document (A §2)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| DOC-01 | A | 2 | Length ≥ 25 pages (English) **or** 15 pages Hebrew + English mixed | M | English route chosen: exactly 25 A4 pages total (D-006, DOC-P1). The 15-page mixed route was **declined** (bearing on DOC-07 caveat) | `pdfinfo` page count in qa-typeset | `qa/out/pagecount.txt` per build | PLANNED (D-006 decided) |
| DOC-02 | A | 2 | Content: images, graphs, summaries, texts, tables | M | Python charts, TikZ illustrations, chapter key-takeaway boxes, booktabs/tcolorbox tables | qa-img + qa-table inventory vs. LOF/LOT | LOF/LOT pages; QA report | PLANNED |
| DOC-03 | A | 2 | ≥1 image, ≥1 table, a mathematical formula (optional) | E | Multiple figures and tables; ≥1 numbered equation: the weighted score $S_j=\sum_i w_i s_{ij}$ over **design alternatives** (Ch. 5). No index for the framework itself (F4/RR-5; v2.1 fix of RT-14) | Automated count of figure/table/equation environments | QA report | PLANNED |
| DOC-04 | A | 2 | Chapters, table of contents, bibliography (IEEE) | M | `\chapter` per file; `\tableofcontents`; biblatex `style=ieee` + biber | qa-infra + log check (no undefined citations) | Build log; PDF | PLANNED |
| DOC-05 | A | 2 | Professional Footer + Banner | E | CLS-driven header banner and footer (fancyhdr/TikZ overlay) with brand palette | Visual render check (qa-typeset/qa-super) | Page renders | PLANNED |
| DOC-06 | A | 2 | Design via CLS | M | `beyondscroll.cls` (name TBD in CLS stage), versioned | qa-cls-version | CLS changelog | PLANNED |
| DOC-07 | A | 2 | Full BiDi, Hebrew + English | E | Supplementary bilingual BiDi validation document from the same CLS (outside the 25 pages); CLS BiDi layer | qa-bidi geometric + text-layer tests; BIDI-001/002 regression | `evidence/bidi/` | PLANNED (2 incidents OPEN). **Ceiling: PARTIAL, capability demonstrated.** The primary PDF is English-only, so the supplementary PDF proves CLS capability, not a bilingual deliverable (C-04 c4) |
| DOC-08 | A | 2 | Applied topic; pre-approval if substantially different from listed types | M (cond.) | Topic framed as a professional research report, a listed type (D-007). No approval obtained or claimed | Student decides if the lecturer raises it | D-007 | PLANNED (residual risk accepted) |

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
| WF-06 | A | 5 | All working files submitted so that re-running `lualatex` yields an identical PDF (reproducibility proof; linked to SUB-02) | M | Scripted build; `SOURCE_DATE_EPOCH` constant (cover year derives from it, settling the B ch.15 "year from compile date" conflict); deterministic IDs; pinned Python deps | Two builds from **two fresh clones in different folders** → equal SHA-256 | `evidence/repro/` | PLANNED |
| WF-11 | A | 5 | Run lualatex repeatedly during work; use qa-super early (Tips) | E | Skeleton build from CLS stage 1; qa-super from the first full build | Build history | `qa/reports/` | PLANNED |
| WF-07 | A | 5 | Compile sequence lualatex → biber → lualatex ×2 (Tips box) | E (reclassified v2, C-04 a7; behaviour unchanged) | `scripts/build.ps1` | Build log | Log | PLANNED |
| WF-08 | A | 5 | Start minimal compilable project, then add content | E | Phase order: smoke → CLS stages → skeleton → content | Phase history | `docs/PROJECT_STATE.md` | IN PROGRESS (smoke done) |
| WF-09 | A | 5 | When a bug is found, update the matching Skill, not the file | E | Same as WF-04 | Same | Same | IN PROGRESS |
| WF-10 | A | 5 | Save example prompts that worked | E | `prompts/` + outcome notes | Review | `prompts/` | IN PROGRESS |

## 4. QA Skills (A §5, Table 2)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| SK-00 | A | 4 | Attach list of Skills used **and the Skill files** to the repo | M | `.claude/skills/*/SKILL.md` + `docs/SKILLS_INVENTORY.md` list | qa-infra | Repo | PLANNED |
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
| SUB-05 | A | 4 | Contains list of Skills used | M | `docs/SKILLS_INVENTORY.md` (+ README section) | qa-infra | Repo | PLANNED |

## 6. Multi-agent (M, ch.11)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| MA-01 | M | 35 | Claude Code ≥ 2.1.234 on Windows for cross-session messaging | M (for workflow) | Installed 2.1.332; ListAgents tool responds | `claude --version`; ListAgents | ENVIRONMENT_AUDIT | DONE |
| MA-02 | M | 35 | Name each session (`--name` / `/rename`); two names per agent | E | `--name L05-*` via `scripts/agents/Invoke-PeerSession.ps1`; WT tab title = session name | `Get-AgentSessions.ps1` | `evidence/agents/PEER_DISCOVERY.md` | DONE |
| MA-03 | M | 35–36 | Full mesh PING/PONG test (5 steps, 2 tables, verdict) packaged as a Skill | E | `.claude/skills/agent-connectivity` | Real run, receiver-transcript verified | `evidence/agents/PING_PONG_MATRIX.md` (12/12) | DONE |
| MA-04 | M | 36 | Team principles: learn first; plan with a task per neighbour; red-team the plan (adopt/reject with reasons; version bump); nobody idle; user questions last resort; done = ready to use | E | Master orchestration protocol in CLAUDE.md; plan review log | Review records | `docs/` review logs | PLANNED |
| MA-05 | M | 35–36 | A message ≠ approval; limit concurrent heavy jobs | M (safety) | Rule in CLAUDE.md: single build lock (`build/.lock`), only Production compiles the full report | Lock usage in build script | Script | PLANNED |
| MA-06 | M | 35 | Messages are text-only (no files) | G | Handoffs reference repo paths; concise messages | Review | — | PLANNED |
| MA-07 | M | 36 | Expert committee (L04 ch.9) | E (P) | Four-session committee per §11.8 principles (ch.9 itself **not provided**; gap stated) | Real papers + adjudication | `docs/EXPERT_COMMITTEE.md`, `evidence/agents/EXPERT_COMMITTEE_LOG.md` | DONE (round 1) |
| MA-08 | M | 37 | Destructive, publishing or paying commands always wait for a human; no passwords on a command line | M (safety) | CLAUDE.md iron law 8; `git push`/`gh repo create` only after explicit user approval in the master conversation | Detector transcript grep: 0 publish/credential commands without a preceding user-turn approval | `qa/reports/` | IN PROGRESS (0 pushes to date) |

## 7. Handbook guidance (B)

| ID | Src | Pg | Requirement | Cls | Planned implementation | Verification | Status |
|---|---|---|---|---|---|---|---|
| HB-01 | B | 5–6 | Cover without page number; exec summary 250–350 words + 5–7 keywords; TOC to level 3; LOF, LOT, abbreviations; front matter numbered separately | G | Frontmatter files; Roman numbering (subject to D-006) | Word count script; render | PLANNED |
| HB-02 | B | 36 | Cover: frame, image, title, subtitle, author, affiliation, date, ©; keywords **not** on cover; no personal IDs in public copy | G | CLS `\makecover` | Render; privacy scan | PLANNED |
| HB-03 | B | 32–33 | Every figure/table referenced and explained in text | G | Lint: each `\label{fig:/tab:}` has a `\ref` | qa-img/qa-table script | PLANNED |
| HB-04 | B | 32 | Figure captions below; table captions above; numbered per chapter | G | CLS caption setup | Render | PLANNED |
| HB-05 | B | 32 | 11–12 pt, 1.5 spacing, justified, 2.5 cm margins + gutter; **equations numbered; SI units** | G | 11 pt, 15.5 pt leading (bounds 15–16), 25 mm sides, one-sided (D-005 closed via committee P3); numbered display math; `siunitx` | qa-typeset grep for unnumbered display math | PLANNED |
| HB-06 | B | 33, 67–68 | IEEE two-way citation match; every source verified (title, authors/year/DOI, abstract read) | G (M for IEEE) | biber warnings = fail; `docs/SOURCE_VERIFICATION.md` | Log + verification table | PLANNED |
| HB-07 | B | 33 | Third person, professional style | G | Style rule in CLAUDE.md | Red team | PLANNED |
| HB-08 | B | 44–51 | BiDi rules B1–B4; never reverse letters manually | G | qa-bidi; CLS commands | Regression tests | PLANNED |
| HB-09 | B | 52–63 | CLS: 6-stage build; version + changelog from day one; readable help files; single master copy; template checklist | G | CLS stage plan | qa-cls-version + checklist | PLANNED |
| HB-10 | B | 65–66 | Graphs show real data or are labelled "illustrative"; numbers in images repeated in text/table; consistent colour semantics | G | Data provenance file per chart (`data/*.csv` + source) | qa-img provenance check | PLANNED |
| HB-11 | B | 74 | Red team in a fresh conversation, preferably another model | G | Detector session on a different model from Production | Red-team reports | PLANNED |
| HB-12 | B | 77–79 | Nine QA families; pagination rules (each chapter on new page, no stranded heading, no split boxes, no near-empty pages); sign-off checklist; demand page numbers, not "I checked" | G | qa-super aggregates; pagination checks in qa-typeset | QA reports with page numbers | PLANNED |
| HB-13 | B | 75 | No sensitive data to public tools | G | Privacy rule in CLAUDE.md | Pre-publish scan | PLANNED |
| HB-14 | B | 36–40 | Coloured boxes (definition, example, warning); tables with coloured header row | G | CLS components `bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk`, `bsrecommend`; `bstable` header row | Render inspection (qa-table, qa-super) | PLANNED |
| HB-15 | B | 63 | Template checklist: two document types compile from one template; one colour change propagates; no manual formatting in documents; prompt file suffices; version + changelog | G | `main.tex` and `supplementary/bidi-validation.tex` from the same CLS version | Both compile with 0 `!` lines, same `\ProvidesClass` string; colour-propagation test | PLANNED |
| HB-16 | B | 76–79 | Nine QA families incl. **cover** (→ qa-img) and **references** (→ qa-super); sign-off: another person read the abstract and understood it | G | Family-to-Skill map in SKILLS_INVENTORY; human milestone H2 | Named human reader's sign-off in `qa/reports/` | PLANNED |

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
| DOC-P7 | Accessibility A1–A5: text contrast ≥ 4.5:1 (≥ 3:1 large); graphics ≥ 3:1 with non-colour series cues; body ≥ 10 pt, nothing < 8.5 pt; PDF language/title/bookmarks (tagging SHOULD); links distinguishable without colour | CLS colour-usage rules; chart style module | `tests/a11y/palette_contrast.py` extended to CLS usage pairs; span-size scan; greyscale render | PLANNED |
| DOC-P8 | Population 13–18; sample-overlap rule; no pooling across age bands or countries | `SOURCE_VERIFICATION.md` fields `age`, `country`, `measure` | Detector claim cross-check | PLANNED |
| DOC-P9 | Evidence-labelling rules L1–L7 (design tag; causal verbs only for causal designs; cross-sectional/longitudinal wording; finding vs interpretation; design assumptions; "impact" wording) | Writing rules + lints | Causal-verb and lexicon lints with negative fixtures | PLANNED |
| DOC-P10 | Source-quality bar (8 criteria, `research-committee.md` §h); no source-count target | `SOURCE_VERIFICATION.md` columns incl. `access`, `date_searched`, retraction check | Detector 100 % DOI re-resolution (`evidence/sources/verify/`) | PLANNED |
| DOC-P11 | DBF constraints F1–F9 (`docs/EXPERT_COMMITTEE.md`): no raw data off-device by default; opt-in explainable personalisation; no mental-health inference; no scores about adolescents; verified legal claims only; each component traced | Ch. 5–6 content rules | Detector review + lexicon lint | PLANNED |
| REP-P1 | PDF privacy: no `Users\`/`Users/`, user names, e-mails or PTEX keys in the decompressed PDF or metadata | `bsc-repro` (`suppressoptionalinfo`, fixed metadata) | Scan with a planted-path negative fixture | PLANNED |
| REP-P2 | Figure manifest: CSV + script + style hash → figure hash; `illustrative` flag mandatory | `scripts/charts/bsc_style.py`, `figures/manifest.json` | Build fails on a planted stale figure | PLANNED |
| REP-P3 | TeX package provenance: installs explicit and logged; no install possible during a build (`--disable-installer` on every pass, D-038; detection gates D-032; D-028 withdrawn) | `mpm --install` + tracked `tex-packages.txt` + font list; `\listfiles` cross-check | Detector check of the MiKTeX log vs. the manifest (ENV-001) | PLANNED |
