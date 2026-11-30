# PRD: Beyond the Scroll

| | |
|---|---|
| Version | **1.2**: v1.0 committee consolidation → v1.1 (one adjudication pass over 48 review findings) → v1.2 (focused follow-up RT-PRD1-F: G1 PASS; N1–N3 and 6 minor gaps applied). Review history: `docs/PRD_REVIEW_HISTORY.md` |
| Date | 2026-11-30 |
| Owner | L05-master |
| Inputs | Committee papers C-01…C-04 and their adjudication (`docs/EXPERT_COMMITTEE.md`); requirements matrix v2 (`docs/REQUIREMENTS_TRACEABILITY.md`, **the authoritative register**); `docs/DECISION_LOG.md` |
| Notation | **[M]** = mandatory lecturer requirement (always MUST) · **[E]** = lecturer excellence item or recommendation · **[G]** = handbook guidance · **[P]** = project addition. IDs refer to the matrix. |

## 1. Project vision
A 25-page English research and preparatory report, of the quality expected from an international research publication. It gives a balanced, evidence-graded account of how social media relates to the well-being of adolescents aged 13–18, and it proposes a privacy-preserving, non-punitive **Digital Balance Framework** as an original, *conceptual* technology-management contribution. The report is produced as a reproducible software project: a custom CLS, automated QA Skills and an audited multi-agent workflow.

## 2. Problem definition
Adolescent social-media use is often discussed as if it were simply harmful; a verified source for this framing is still needed (DOC-P10). The research evidence appears mixed and is mostly associational. Associations appear small on average [FP-3] and appear to differ by age and sex [FP-1]. Differences by type of use and context are still to be verified (DOC-P10). Decision-makers therefore lack two things: a synthesis that is honest about evidence strength, and design principles that help adolescents without surveillance or punishment.

## 3. Target audience
- **Primary:** the course lecturer and graders (assignment compliance and quality).
- **Secondary:** educators, product and policy professionals, and informed parents. The report is written for professionals, not as clinical guidance.

## 4. Research questions
- **RQ1:** What does the best available evidence (reviews, longitudinal and experimental studies) show about how social-media use relates to the well-being of adolescents aged 13–18, across six blocks: (1) mental health incl. anxiety and depression; (2) sleep; (3) body image and social comparison; (4) cyberbullying; (5) connection, belonging, identity and benefits; (6) academic functioning and attention? How large and how consistent are those associations?
- **RQ2:** Which features of the use (type, activity, content, design including algorithms) and of the adolescent (age, sex, vulnerability) appear to shift the balance between risk and benefit?
- **RQ3:** How can a privacy-preserving, non-punitive conceptual framework translate this evidence into design principles, and how does it compare with alternative approaches?

**Population (DOC-P8):** ages 13–18. A finding counts as adolescent evidence only if its sample overlaps 13–18 **and** the source reports a result for that band. Other findings are labelled as context with their age range. The report performs **no pooling of its own**. Published pooled estimates (meta-analyses) are reported as published, with their age and country scope stated.

**Flagship and anchor papers** (verified by research: DOI resolved, abstract read):
- **FP-1** Orben et al. 2022, *Nat. Commun.*, DOI 10.1038/s41467-022-29296-3. This is the flagship; a full-text read is required.
- **FP-2** Kelly et al. 2018 (issue dated Dec 2018 per the verified record; key `kelly2018social`), *EClinicalMedicine*, DOI 10.1016/j.eclinm.2018.12.005.
- **FP-3** Orben & Przybylski 2019, *Nat. Hum. Behav.*, DOI 10.1038/s41562-018-0506-1.

## 5. Project objectives
| ID | Objective | Answers |
|---|---|---|
| O1 | Evidence table of the key findings: design, N, age, country, effect | RQ1 |
| O2 | Moderator synthesis: type of use, active vs. passive use, individual and contextual differences | RQ2 |
| O3 | Digital Balance Framework, plus a weighted decision matrix against five alternatives | RQ3 |
| O4 | Explicit limitations, covering the evidence, the framework and the method | all |
| O5 | Submission package that meets every [M] item, built reproducibly | assignment |

## 6. Scope and exclusions
- **In scope:**
  - Synthesis of published evidence.
  - One flagship paper analysed in depth.
  - A conceptual framework with an architecture and a privacy-by-design specification.
  - An implementation roadmap (WBS in the Gantt chart, RACI, risks).
  - Charts drawn from verified data.
  - A supplementary bilingual BiDi validation PDF, which is outside the 25 pages.
- **Out of scope:**
  - Primary data collection.
  - Clinical advice or diagnosis.
  - Any claim that the framework is validated or effective.
  - Building an app.
  - Legal advice: legal statements are allowed only when verified (DOC-P11).
  - Any GitHub publication before human approval (MA-08).

## 7. Lecturer mandatory requirements: all MUST
Every [M] row of the matrix is listed. Owner abbreviations: **Ma** master · **Re** research · **Pr** production · **De** detector.

| ID | Implementation approach | Acceptance criterion (measurable) | Verification | Evidence | Owner |
|---|---|---|---|---|---|
| DOC-01 | English route, budget in §10 | `pdfinfo` Pages = **25**, every page A4 (595×842 pt ±1) | qa-typeset gate | `qa/out/pagecount.txt` | Pr |
| DOC-02 | Python charts, TikZ, tables, summaries | Every float planned in §10 exists; ≥ 1 graph from verified data, ≥ 1 image, ≥ 1 table, the executive summary; ≥ 1 box per chapter in Ch. 1–7 | `.lof`/`.lot` entries checked against `config/page-budget.json` | qa report | Pr/Re |
| DOC-04 | One chapter per file, TOC to level 3, biblatex `style=ieee` + biber | 0 undefined citations or references; TOC present; bibliography in IEEE numeric order | Log parser; qa-super (references family) | build log | Pr |
| DOC-06 / TEC-02 / TEC-05 | `beyondscroll.cls` + `bsc-*.sty` at the repo root | One class, versioned; every `\Provides…` version and date equal; `CHANGELOG.md` head matches | qa-cls-version with a planted mismatch | qa report | Pr |
| DOC-08 | Listed type: professional research report (D-007) | README and cover state "professional research report"; no file asserts lecturer topic approval | Phrase grep for "lecturer approved", "topic approved" | D-007 | Ma |
| MA-01 | Claude Code ≥ 2.1.234 | `claude --version` ≥ 2.1.234 (2.1.332 installed) | Version check | `docs/ENVIRONMENT_AUDIT.md` | Ma (DONE) |
| TEC-01 | MiKTeX LuaHBTeX | Log banner shows LuaHBTeX / MiKTeX | qa-infra | log | Pr |
| TEC-03 / TEC-04 | Short `main.tex`; `chapters/*.tex`, `frontmatter/*.tex` | `main.tex` contains only preamble, includes and no prose (≤ 60 lines) | qa-infra | repo | Pr |
| TEC-06 / TEC-07 / TEC-08 / TEC-09 | PRD/PLAN/TODO/README at the root | All 4 present; README has build steps, structure, Skills list, reproducibility, screenshots | qa-infra | repo | Ma |
| WF-01 | Dedicated folder and git repository | `git rev-parse` OK | qa-infra | repo | Ma |
| WF-02 | The 8 QA Skills (§19) | Each Skill has a run log in `qa/reports/`; qa-super, qa-bidi, qa-table, qa-code and qa-img are run on every release candidate | qa-super | `qa/reports/` | De |
| WF-03 | Numbered verbatim prompts with the five-part anatomy | Every phase prompt is archived verbatim in `prompts/` | qa-infra | `prompts/` | Ma |
| WF-04 | Iron law: fix at the Skill, CLS or generator | Every closed incident names a mechanism-level fix location and has a regression test | Detector incident audit | `qa/incidents/` | De/Pr |
| WF-05 | Track `.tex`, `.cls`, `.md` and the final `.pdf` | `git ls-files` contains every source and `release/*.pdf` | qa-infra | repo | Ma |
| WF-06 | Deterministic build (`SOURCE_DATE_EPOCH` constant, fixed metadata, pinned dependencies, tracked `tex-packages.txt` and font list) | (a) Two **fresh clones in different folders** (venv rebuilt, figures regenerated) give equal SHA-256 for the PDF and figures. (b) Builds run with AutoInstall = 0, and the `\listfiles`/font cross-check finds 0 unlisted packages or fonts. The identity claim is **same machine**; a second-machine build is SHOULD (H3b) | `scripts/repro.ps1` | `evidence/repro/` | Pr (De verifies) |
| SK-00 / SUB-05 | `.claude/skills/*` tracked; list in `docs/SKILLS_INVENTORY.md` and README | Every Skill used has its SKILL.md tracked and listed | qa-infra | repo | De/Ma |
| SUB-01 | Dedicated GitHub repo shared with group members | Repo exists; collaborators verified (`gh api …/collaborators`) | `gh` output | evidence file | Ma (**human-gated**, D-008) |
| SUB-02 / SUB-03 / SUB-04 | All sources, docs and `release/` PDF in git | A clean clone contains every listed file and builds (WF-06) | qa-infra on a clean clone | `evidence/repro/` | Ma |
| HB-06 (IEEE part) | biblatex-ieee | Two-way match: every `\cite` resolves and every bib entry is cited (0 uncited) | biber log + script | qa report | Re/De |
| MA-05 / MA-08 | Build lock (PID + start time); human gate on publishing | 0 concurrent full builds; 0 publish commands without a user-turn approval | Lock log; transcript grep | `qa/reports/` | Pr / De |

## 8. Excellence-oriented requirements: [E], all targeted
| ID | Requirement | Level | Acceptance criterion |
|---|---|---|---|
| DOC-03 | ≥ 1 image, ≥ 1 table, a formula | MUST (we commit to it) | Weighted-score equation $S_j=\sum_i w_i s_{ij}$, numbered (Ch. 5) |
| DOC-05 | Professional footer and banner | MUST | CLS banner ≤ 22 mm on each chapter's first page; header and footer on every page except the cover |
| DOC-07 | Full BiDi, Hebrew + English | SHOULD; **ceiling PARTIAL** | Supplementary PDF passes c1–c3 (§15). The README states "capability demonstrated", never "met" |
| SK-01…08 | qa-super, qa-bidi, qa-table, qa-code, qa-img, qa-typeset, qa-infra, qa-cls-version | MUST (PROC-P2) | Each has a planted failing fixture and a passing clean fixture (§19) |
| WF-07…11 | Compile sequence, minimal start, Skill-first fixes, saved prompts, early qa-super | MUST in practice | Build script implements the sequence; the history shows the skeleton came first |
| MA-02…04, MA-07 | Names, mesh, team principles, expert committee | Done or ongoing | Evidence in `evidence/agents/` |

## 9. Original contribution: Digital Balance Framework (DOC-P3, DOC-P11)
**Statement:** an *original conceptual proposal* that has **not** been empirically validated. A disclaimer box opens Ch. 6.

| Layer | Purpose | Evidence link / assumption | Binding constraints |
|---|---|---|---|
| Awareness | Help adolescents understand the *type and context* of their use, not only the minutes | FP-3 (total time explains little variance). That awareness changes behaviour is a **design assumption** | On-device processing; no raw usage data leaves the device by default; no parental content view (F1) |
| Personalisation | Transparent, voluntary, age-appropriate suggestions | FP-1 (sensitivity differs by age and sex). The benefit of tailoring is a **design assumption** | Opt-in; a "why am I seeing this" explanation; **no engagement-maximising objective**; otherwise the layer is dropped (F2) |
| Support | Healthy routines (e.g. sleep), positive social engagement, signposting to support | FP-2 pathways (harassment, sleep, self-esteem, body image). That signposting works is a **design assumption** | User-initiated; **no inference of mental-health state** (F3); wording follows the WHO safe-messaging guideline, **edition to be verified at the research stage** (RR-8); signposting stays generic unless a resource is verified |

**Cross-cutting principles:** privacy by design, data minimisation, autonomy, age-appropriate interaction, transparency, non-punitive intervention, feasibility.

**Decision analysis (Ch. 5):**
- **Alternatives:** A1 platform screen-time tools (status quo) · A2 hard limits or lock-outs · A3 parental monitoring apps · A4 digital literacy only · A5 regulation or design codes only · A6 DBF.
- **Weights (author-assigned, with a rationale each):** evidence alignment .20 (*consistency of the design with verified findings, not evidence of effectiveness*; A6's evaluability score reflects that it has not been tested), privacy .20, autonomy .15, feasibility .15, age-appropriateness .10, equity .10, cost/scalability .05, evaluability .05.
- **Scores:** 1–5 per cell. Research proposes them with a one-line rationale; the detector challenges each one.
- **Sensitivity:** each weight shifted by ±0.05 (renormalised), plus equal weights; reported as rank robustness only.
- **Labelling:** scores apply to **design alternatives, never adolescents**. They are labelled "author assessment, not empirical measurement" (F4).

## 10. Functional requirements: report architecture (exactly 25 pages)
Every chapter starts on a new page (B p.78). Budgets are in whole pages. At most 2 floats per page; boxes and listings do not count as floats. The machine-readable budget is `config/page-budget.json` (master-owned, versioned), and qa-typeset reads it.

| Pages | n | Part | Required content | Floats (planned) |
|---|---|---|---|---|
| 1 | 1 | Cover | Original seeded TikZ network and attention art; title, subtitle, authors (D-008), affiliation, date from `SOURCE_DATE_EPOCH`, ©. No page number; no keywords; no IDs | Cover art |
| 2 | 1 | Executive summary (ii) | 250–350 words + 5–7 keywords. Contains one sentence each on what the evidence shows, what it does not show, and what the DBF proposes | — |
| 3 | 1 | Contents (iii) | TOC to level 3, ≤ 40 entries | — |
| 4 | 1 | Lists (iv) | List of figures, list of tables, abbreviations (compact list style; ≤ 90 % filled, otherwise abbreviations are trimmed to terms used ≥ 2 times) | — |
| 5–6 | 2 | Ch. 1 Introduction | Context, problem, population definition, RQ1–3, objectives, "impact" wording note (L7), structure | 1 figure (only if a verified series exists), 1 box |
| 7–10 | 4 | Ch. 2 Literature review | Sub-budgets **net of floats**: search method ½ p · thematic critical review 2 p (incl. evidence-map figure + 1 box) · flagship paper FP-1 1 p (incl. 1 box) · knowledge gap ½ p | Evidence-map figure, 2 boxes |
| 11–14 | 4 | Ch. 3 Multidimensional impacts | Six blocks (≈170 words each) using the active/passive and individual-difference lenses; quantitative evidence | **The** O1 evidence table (design-tagged), a per-study interval plot, ≤ 1 further figure from verified data only, 1 box |
| 15–16 | 2 | Ch. 4 Existing solutions and landscape | Market and technology review (standing in for handbook Part A market research); algorithmic recommendation systems | 1 comparison table, 1 box |
| 17–18 | 2 | Ch. 5 Design alternatives and decision analysis | A1–A6; criteria and weights; equation; matrix; sensitivity; ≤ 15-line Python listing computing $S_j$ | Matrix table (weights row), sensitivity figure, 1 listing, 1 `bsmethod` box (§5.2) |
| 19–20 | 2 | Ch. 6 Digital Balance Framework | Disclaimer; 3 layers; architecture and data-flow diagram; privacy-by-design mechanisms | 2 TikZ diagrams, 1 box |
| 21–22 | 2 | Ch. 7 Implementation roadmap | Gantt with WBS codes; compact RACI; risk matrix (handbook Part A WBS and risks) | 3 floats, 1 `bsrecommend` box (§7.1) |
| 23 | 1 | Ch. 8 Conclusions | Answers to RQ1–3, recommendations, limitations (3-row table: evidence, framework, method), future research | Limitations table (no box) |
| 24–25 | 2 | Bibliography | IEEE. Sized from the verified set; no count target; rule BIB-FIT | — |
| **Σ** | **25** | | | |

**Fill metric:** fill = (lowest content y − text-block top) ÷ text-block height, measured with PyMuPDF. All content counts. The banner area and the running header and footer are excluded. Applies to Ch. 1–8.

**Fitting rule:**
- Non-final pages of a chapter are ≥ 75 % filled; the last page is ≥ 60 % filled.
- Fitting happens only through the content budget, within the CLS bounds (leading 15–16 pt, parskip 4–7 pt). There is no `\vspace`, `\newpage` or `\enlargethispage` in `chapters/`.
- Planned words ≤ 0.9 × the capacity per page **measured** at CLS stage 1.

**Rule BIB-FIT (resolves RT-01 / RV-P-01; revised by follow-up N1–N3).** The CLS fixes the bibliography bounds globally: `\bibfont` 8.5–10.5 pt (A3 floor), item separation 1–4 pt.

- **Timing:**
  - G4 makes a *provisional* fit from the estimated size of the verified set.
  - The **final** fit is made at G6, after `references.bib` is final (T-604).
- **The rule.** Let *x* be the bibliography length at the tightest bound.
  - **x ≤ 1.0:** the bibliography takes p. 25 only. The freed page goes to Ch. 3 and is filled with the **reserved content** §3.7, "Moderators in depth" (RQ2/O2, ≈ 400 words, sources verified in T-602). Research drafts this section in any case. If no page is freed, it is condensed into the lens paragraphs.
  - **1.0 < x ≤ 2.0:** the bibliography takes pp. 24–25, at the setting within bounds that maximises the fill of p. 25. p. 25 must be **≥ 50 %** filled. If that fails, an explicit **HB-12 deviation** (a [G] item) is recorded in DECISION_LOG with the measured fill. It is never left implicit.
  - **x > 2.0:** one page is taken from the chapter with the most measured slack in the **real** content.
- **Constraints:**
  - Sources are never added or dropped to fit.
  - Every outcome is recorded in DECISION_LOG and as a new version of `config/page-budget.json`.
  - The total is always 25.

**Supplementary PDF (DOC-P6):** `supplementary/bidi-validation.tex` uses the same CLS with option `bidi` and has no page cap.

## 11. Non-functional requirements
- **Professional:** third person and evidence-based (HB-07). Every figure and table is referenced and interpreted in the text (HB-03). Numbers shown in images are repeated in text or a table (HB-10).
- **Performance:** a full build takes ≤ 5 min on this machine, with one heavy job at a time (D-012).
- **Maintainability:**
  - Every visual rule lives in the CLS (HB-15). No `\definecolor`, `\setmainfont`, `\vspace` or `\newpage` in `chapters/` or `frontmatter/`.
  - One colour change in `bsc-colors.sty` propagates to text and charts.

## 12. Academic and research integrity
DOC-P8 (population), **DOC-P9** (labelling rules L1–L7), **DOC-P10** (source-quality bar: peer-reviewed or authoritative; DOI resolved with the raw response stored; abstract read at least; retraction checked via Crossref; age, country and design recorded; read first-hand; core evidence from 2018 or later unless foundational; supports ≥ 1 sentence) and DR-1/DR-2.
- **AC:** 0 sources fail the bar.
- **AC:** the detector re-resolves 100 % of DOIs (`evidence/sources/verify/`), and a planted wrong DOI fails.
- **AC:** causal verbs appear only with RCT, natural-experiment, RD or IV designs (lint with a negative fixture).
- **AC:** each RQ answer in Ch. 8 cites ≥ 2 verified sources.
- **AC (RR-2):** the detector checks 100 % of quantitative claims and ≥ 30 % of qualitative claims against the sources.
- **AC (RR-3):** a script matches CSV ↔ source ↔ text numbers; a planted mismatch FAILS.
- **AC (RR-4):** each of the six Ch. 3 blocks states ≥ 1 benefit-direction and ≥ 1 risk-direction finding, or states explicitly that none exists.
- **AC (RR-7):** every key-finding row records measure and effect, alongside design, N, age and country.
- **AC (L1, L6):** the design-tag lint finds no empty design field, and the lexicon lint finds 0 forbidden framework terms. Each lint has a negative fixture.
- **AC:** the flagship paper is read in full (`access=fulltext`).
- **Forbidden:** fabricated references, authors, DOIs, findings, sample sizes or numbers (iron laws 2–4).

## 13. Editorial and visual requirements
- **Palette tokens:** Midnight Navy #102135, Deep Teal #0D9488, Bright Teal #45C9BC, Warm Coral #F5AE83, Ivory #F5F2EC, Charcoal #253341. They are defined only in `bsc-colors.sty`; the chart module reads them from there (DOC-P4).
- **Type:** Libertinus Serif (body 11/15.5 pt), Sans (headings, tables, charts), Math and Mono. The type scale follows C-03 c, with a floor of 8.5 pt. The Hebrew setting is **provisional until c2 passes** in the real CLS.
- **Colour roles:** H1 may use Deep Teal only at ≥ 18 pt or ≥ 14 pt bold. H2, H3 and box titles are set in Navy.
- **Furniture:** a running header (short title left, chapter right, teal rule) and a footer with the page number on the outer edge. Roman numerals on pp. 2–4, arabic from p. 5. A chapter banner of ≤ 22 mm; no standalone chapter-opener pages.
- **Components (HB-14):**
  - Box environments `bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk` and `bsrecommend`. Each carries a text label plus an icon, so meaning never depends on colour alone. Boxes are unbreakable and ≤ ⅓ page.
  - Source notes via `\bssource`.
  - `bstable` (caption above, source note below).
  - Numbered mathematics.
  - `bscode` code listings (≤ 30 lines, LTR).
- **Captions:** figure captions go below and table captions above (HB-04).
- **Images:** no copyrighted images and no raster on the cover.

## 14. Technical LaTeX requirements
- **Engine and sequence:** LuaLaTeX (MiKTeX) → biber → LuaLaTeX ×2 (TEC-01, WF-07).
- **Class structure:** `beyondscroll.cls` with options `english` | `bidi`. Modules: `bsc-colors`, `bsc-fonts`, `bsc-layout`, `bsc-boxes`, `bsc-floats`, `bsc-bidi` and `bsc-repro`.
- **Build stages:** six stages (HB-09), versioned 0.1–0.6, then 1.0.0 at freeze. A readable command help file is provided.
- **Packages (amended by D-038):** listings with no shell-escape. Every build pass runs `lualatex --disable-installer`, a process-scoped and documented MiKTeX engine option, so no package can be installed during a build and the build cannot hang on a prompt. `config/tex-packages.txt` (60 packages, with version, digest and engine versions) is tracked. The `scripts/tex_env.py` gates (`preflight`, `verify`) fail on a missing or changed package, on any install since the build started, and on any loaded file outside the manifest. Explicit `Provision` mode is the only route for installs, and it is logged. The user-wide `[MPM]AutoInstall` setting is **left unchanged**: D-028 is no longer required (REP-P3, ENV-001).
- **Build success:** 0 lines starting with `!`; 0 undefined references or citations; 0 overfull boxes > 1 pt; 0 `Missing character`; 0 "labels may have changed"/rerun warnings.

## 15. LTR, RTL and BiDi requirements
- **Primary report:** consistently English LTR. Hebrew in the primary report only if needed, and then marked through CLS commands.
- **CLS:** supports Hebrew RTL and mixed direction through `bsc-bidi`. Hebrew is set in Libertinus with `Renderer=Node`, **provisional until c2 passes**; FrankRuehl CLM is a fallback once its licence is verified. The engine (polyglossia or babel) is decided at CLS stage 2 from the PR-3 matrix document.
- **c1 scope:** compares the **whole token** (digits, signs, %, currency, ©) with the expected visual order for each case.
- **c2 scope:** unpointed Hebrew only; niqqud is out of scope.
- **c5, primary-report purity:** a qa-bidi scan of the primary PDF finds 0 RTL characters outside CLS direction commands.
- **c1, BIDI-001 closure:** decimals, ranges, percentages, currency, dates, versions, negatives and © inside Hebrew, tested in inline text, paragraphs, captions, table cells, header/footer, TOC and cover.
  - AC: digit x-positions increase in logical order, and the render matches.
  - The old `evidence/bidi/BIDI-001-output.pdf` must FAIL.
  - The test is written by the detector **before** the fix.
- **c2, BIDI-002 closure:** all 27 letter forms, in every weight used, survive a text-extraction round trip.
  - AC: 0 code points in U+E000–F8FF or U+FB1D–FB4F (this range covers the ayin → U+FB20 case).
  - Negative control: the BIDI-001 PDF.
- **c3, coverage:** handbook Tables 14.2–14.3, each case an unbreakable block (cases flow continuously; amended by D-048, previously "one test page per case"), each with an expected-result note.
- **c4, caveat (PRD, README, matrix):** the supplementary PDF shows CLS *capability*. It does not make the submitted document bilingual. DOC-07 is reported as **PARTIAL**.
- **Rule:** no manual reversal of Hebrew text, ever (iron law 5).

## 16. Accessibility requirements (DOC-P7)
| Rule | Requirement |
|---|---|
| A1 | Text contrast ≥ 4.5:1, or ≥ 3:1 for text that is ≥ 14 pt bold or ≥ 18 pt. **Deep Teal** (3.74 on white, 3.35 on Ivory) is used only for text at exactly those sizes (≥ 14 pt bold or ≥ 18 pt), for rules and for graphics. White text on Deep Teal is allowed only at those sizes. **Bright Teal and Coral are never text on light backgrounds**; they are fine as text on Navy (8.0 and 8.7). |
| A2 | Chart marks reach ≥ 3:1 against the background. Every series also carries a marker, dash or direct label. Bright Teal and Coral (1.09 between them) are never the only distinction between series. They are used as fills only with a Navy or Charcoal outline (≥ 3:1, which counts as the mark) plus a pattern, marker or direct label. A greyscale render stays legible. |
| A3 | Body text ≥ 10 pt; nothing below 8.5 pt, including text inside charts. |
| A4 | PDF language `en`, title metadata and bookmarks (MUST). Tagging and alt text (SHOULD). |
| A5 | Links are distinguishable without colour. |

**Verification:** `tests/a11y/palette_contrast.py`, extended to the CLS usage pairs; a PyMuPDF span scan; a greyscale render.

## 17. Data visualisation requirements (DOC-P5, HB-10, REP-P2)
- **Data:** only verified `data/*.csv` files with a provenance note. Every CSV row records design, age, country and measure.
- **Provenance enum:** `provenance = data | illustrative | author_assessment`, with **no default**; the style module draws the label. Ch. 2–3 charts must be `data`, so a chart without verified data is **dropped**, never made illustrative. Ch. 5 scores are `author_assessment` ("author assessment, not empirical measurement"). `illustrative` is reserved for plans (the Gantt).
- **No pooling or mixed metrics:** the report draws no pooled estimate and no diverging benefit/harm chart (both imply pooling, DOC-P8). The interval plot shows one row per study and outcome with its measure, N and age. A common metric is used only where sources report one; otherwise separate panels per metric. Every conversion is recorded in the provenance file.
- **Style:** `scripts/charts/bsc_style.py` reads the palette from the CLS, uses Libertinus Sans, and sets `pdf.fonttype=42` and fixed metadata. No hex literals appear in chart scripts.
- **Manifest:** `figures/manifest.json` maps the hashes of the CSV, the script, the style module, `bsc-colors.sty`, the font files and (for the cover) the generator to the figure hash. The build fails on any mismatch.
- **Planned charts:**
  - Evidence map (Ch. 2, data).
  - Per-study interval plot, plus ≤ 1 further chart if verified data exists (Ch. 3, data).
  - Sensitivity / rank-stability chart (Ch. 5, author_assessment). The scores themselves appear only in the matrix table.
  - Gantt chart with WBS codes (Ch. 7, illustrative plan).
  - The framework diagrams are TikZ and carry no numbers.

## 18. Multi-agent orchestration requirements (PROC-P1, MA-*)
- **Sessions:** four live sessions only (D-018), each with an owner map (`docs/AGENT_ROLES.md`). Detector ≠ Fixer, and the detector runs on a different model from production (D-011).
- **Messages:** per the message protocol; the receiver's transcript is the proof of delivery (D-017).
- **Red team:** every major artefact gets one red-team round plus one focused follow-up.
- **Publishing:** a peer message is never an approval, and publishing is human-gated (MA-08).

## 19. QA requirements (WF-02, SK-00…08, HB-12, HB-16)
Each Skill = `SKILL.md` + script under `tests/<x>/` + a planted fixture that **must FAIL** + a clean fixture that must PASS + a run log in `qa/reports/`. Each Skill is built **before** the first artefact it guards.

| Skill | Due by | Checks (handbook family) | Negative fixture |
|---|---|---|---|
| qa-infra | before CLS stage 1 | File structure; ignored files not tracked | PRD.md missing; ignored file tracked |
| qa-cls-version | CLS stage 1 | Template | Version ≠ CHANGELOG |
| qa-typeset | CLS stage 1 | Pagination: overfull > 1 pt, heading in the bottom quarter, split box, near-empty page, page count ≠ 25, chapter page-span ≠ budget, spacing hacks | Each one planted |
| qa-bidi | CLS stage 2, before the BIDI fixes | Directionality: c1–c3 | BIDI-001 PDF |
| qa-table | CLS stage 4 | Tables: width, column order, header row, caption above | Column swap |
| qa-code | CLS stage 4 | Code: background, overflow | pythonbox overflow |
| qa-img | CLS stage 4 | Images **and cover**: caption, `\ref`, provenance, manifest, contrast | Figure without `\ref`; stale figure |
| qa-super | once ≥ 3 Skills exist | Aggregates all; **references** family (two-way IEEE, DOI re-resolution) | Fails if any child fails or any child lacks a fixture |

**Checks owned by Skills (RT-07):**

| Check | Skill | Due by | Failing fixture |
|---|---|---|---|
| Causal-verb lint, lexicon lint, design-tag lint, number match | qa-super (content family) | First chapter draft | Planted causal claim, "validated", empty design, mismatched number |
| PDF privacy scan | qa-typeset | CLS stage 5 | Planted path |
| Repository privacy scan | qa-infra | CLS stage 5 | Planted token |
| `tex-packages.txt` / AutoInstall / `\listfiles` check | qa-infra | CLS stage 1 | Unlisted package |
| Span size and contrast scan | qa-typeset | CLS stage 1 | Planted Deep-Teal body text |
| qa-code target | qa-code | — | The Ch. 5 listing in the primary PDF plus the listings in the supplementary PDF |

QA reports cite page numbers, exact text and the rule broken. "I checked" is not accepted (HB-12).

## 20. Reproducibility requirements (WF-06, REP-P1…P3)
- **Clean-clone build:** `scripts/repro.ps1` makes two fresh clones in different folders. For each, it creates `.venv` from `requirements.txt`, regenerates the figures and builds. The figure and PDF hashes must be equal. The claim is **same-machine** reproducibility. A build on a second machine or account is SHOULD (H3b) and depends on D-008.
- **Pinned inputs:** a tracked `SOURCE_DATE_EPOCH` constant; pinned Python dependencies (`requirements.txt`); `config/tex-packages.txt` plus font ownership, checked against `\listfiles` and the recorder file; every pass run with `--disable-installer` (D-038).
- **Python execution:** `.venv` only, with `-I` for untrusted input.
- **Manifest:** a figure manifest; generators are re-run, never hand-edited.

## 21. Ethical and privacy requirements (HB-02, HB-13, REP-P1)
- **Personal data:** no personal IDs, private e-mails or tokens in tracked files or in the PDF (iron law 7).
- **PDF scan:** the decompressed PDF and its metadata contain no `Users\` or `Users/`, OS account names or PTEX keys, and no e-mail addresses outside an allow-list. Checked with a planted-path fixture.
- **Repository scan:** flags a `_TOKEN=` not followed by `<redacted>`, `ghp_`/`gho_`, `sk-ant-`, and e-mails other than the confirmed noreply address. `C:\Users\user\` paths are acceptable in tracked *evidence* (a generic OS account, not personal data) and forbidden in the PDF.
- **Cover names:** the cover lists only names the human confirms for public release (milestone H2). No handles, student IDs or e-mails.
- **Minors:** no images, posts or case examples of identifiable minors. Any vignette is marked *hypothetical*.
- **Sensitive wording:** self-harm and suicide wording follows the WHO safe-messaging guideline, **edition to be verified at the research stage** (RR-8, T-607).
- **Framework:** no surveillance, no diagnosis and no manipulative engagement in the DBF (§9).
- **Lecturer materials:** remain git-ignored and are never quoted at length.

## 22. Resource and token constraints (PROC-P3)
- **Messages:** reference files rather than pasting them; one message per handoff; no polling.
- **Builds:** one heavy build at a time, done by production only.
- **Reviews:** one red-team round plus one focused follow-up per artefact.
- **Reading:** the master reads diffs and summaries, not whole chapters.
- **Checking:** done by scripts with fixtures; the only full manual page-by-page review is the final one.
- **Scope:** no extra sessions or subagents for role work (D-018).

## 23. Submission requirements (SUB-01…05, MA-08)
- **Repository:** one dedicated GitHub repository shared with the group members. It contains:
  - every `.tex`, `.cls`, `.sty` and `.bib` file
  - PRD, PLAN, TODO and README
  - `release/beyond-the-scroll.pdf`
  - the supplementary PDF
  - the Skills list and the Skill files
  - prompts and evidence
- **Gate:** creating, pushing and adding collaborators happens only after explicit human approval. Access is then verified from the collaborator list.

## 24. Measurable acceptance criteria: release gate
A release candidate passes only if **all** of the following hold. Evidence is written to `qa/reports/RC-<n>/`.
1. Pages = 25, all A4. Each chapter's page span equals `config/page-budget.json` **as last fixed by BIB-FIT** (final at G6). The fill rule and BIB-FIT hold.
2. Build log: 0 `!` lines, 0 undefined refs or citations, 0 overfull boxes > 1 pt, 0 `Missing character`, 0 rerun warnings.
3. qa-super PASS, with every child Skill PASS and every negative fixture still failing.
4. 100 % of sources pass DOC-P10, and DOI re-resolution is 100 %. The IEEE two-way match holds. The RR-2 claim check, the RR-3 number match and the RR-4 balance rule all PASS.
5. Clean-clone SHA-256 builds are identical (same machine; figures regenerated), and the `\listfiles` cross-check is clean.
6. The privacy scan is clean (PDF and repository).
7. A11y A1–A3 and A5 PASS; A4 metadata PASS.
8. Supplementary PDF: c1–c3 PASS. BIDI-001 and BIDI-002 are CLOSED by the detector.
9. Every incident is CLOSED or WONTFIX with a justification.
10. Page-by-page inspection at readable size, with findings cited by page number (detector).
11. The human milestones (PLAN §8) are signed off.

## 25. Definition of Done
"Done" means "ready to use" (M p.36): every §24 criterion passes, and the last review round left **no blocking finding**. The repository is published and access is verified **after** human approval. Every requirement in matrix v2 has the status DONE (verified), or a documented PARTIAL/WONTFIX with a reason: DOC-07 is PARTIAL by design. A task the detector has not verified is not done.
