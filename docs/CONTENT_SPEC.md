# Content Specification: Beyond the Scroll (v0.1, skeleton stage)

Owner: L05-research (AGENT_ROLES, D-034).

**Inputs:**
- `config/page-budget.json` v1.0
- PRD v1.2 §4, §10 and §13
- PLAN §4: word targets are provisional estimates, and planned words must be ≤ 0.9 × the capacity measured at CLS stage 1

**Status:** a plan, not prose. The skeleton files put this structure into effect with the placeholder macro (§5).

**Component names:** taken from PRD §13, because `docs/CLS_DOCUMENTATION.md` does not exist yet:
- boxes: `bsinsight`, `bskeyfinding`, `bsmethod`, `bsrisk`, `bsrecommend`
- tables: `bstable`
- code listings: `bscode`
- source notes: `\bssource`

Rename them here once production publishes the CLS docs.

**Label scheme:** `ch:` · `sec:` · `subsec:` · `fig:` · `tab:` · `box:` · `eq:` · `lst:`.

## 1. Headings, word budgets and components

### Front matter (frontmatter/)
| Part | Pages | File | Content | Words |
|---|---|---|---|---|
| Executive summary | 2 | `frontmatter/summary.tex` | Purpose. One sentence each on what the evidence shows, what it does not show, and what the DBF proposes. Then 5–7 keywords | 300 ± 50 |
| Cover, Contents, Lists | 1, 3, 4 | production (`main.tex`, CLS) | The abbreviation entries come from research (§3) | — |

### Ch. 1 Introduction: pp. 5–6, 650 words, `chapters/ch1.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 1.1 | Context and problem | `sec:context` | 250 | — |
| 1.2 | Population, scope and terminology | `sec:population` | 200 | `bsmethod` box "What 'impact' means in this report" (L7), `box:impact` |
| 1.3 | Research questions, objectives and structure | `sec:rq` | 200 | RQ1–3 and O1–O4 as a list (not a float) |

The conditional figure `fig:context-trend` is used only if a verified series exists (PRD §10). It has no placeholder until then.

### Ch. 2 Literature review: pp. 7–10, 1,150 words, `chapters/ch2.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 2.1 | Search and appraisal method | `sec:search` | 200 | — |
| 2.2 | Thematic critical review | `sec:review` | 600 | figure `fig:evidence-map` (data: `data/evidence-map.csv`); `bsinsight` `box:review-consensus` |
| 2.3 | Flagship study: developmental windows of sensitivity | `sec:flagship` | 300 | `bskeyfinding` `box:flagship` (design · sample · finding · limits). **FP-1 must be read in full first** |
| 2.4 | Knowledge gap | `sec:gap` | 200 | — |

### Ch. 3 Multidimensional impacts: pp. 11–14, 1,050 words, `chapters/ch3.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| (intro) | unnumbered lead-in: how to read the evidence table and the lenses | — | 60 | **the** O1 table `tab:evidence` (`bstable`, design-tagged); figure `fig:intervals` (per-study interval plot, common metric or panels per metric, PRD §17) |
| 3.1 | Mental health and well-being | `sec:mental` | 165 | — |
| 3.2 | Sleep | `sec:sleep` | 165 | — |
| 3.3 | Body image and social comparison | `sec:bodyimage` | 165 | — |
| 3.4 | Cyberbullying and online harassment | `sec:cyberbullying` | 165 | `bsrisk` `box:evidence-limits` |
| 3.5 | Connection, belonging and identity | `sec:connection` | 165 | — |
| 3.6 | Academic functioning and attention | `sec:academic` | 165 | ≤ 1 further figure `fig:ch3-extra`, **only from verified data**. Otherwise it is dropped and never labelled illustrative |
| 3.7 | *Reserve:* Moderators in depth | `sec:moderators` | 400 | Activated only by BIB-FIT x ≤ 1.0. The file is `chapters/ch3-reserve.tex`, and production includes it only when the activation is recorded in DECISION_LOG. If it is not activated, the content goes into the lens sentences of 3.1–3.6 |

Each block from 3.1 to 3.6 must contain at least one risk-direction and one benefit-direction finding, or state that none exists (RR-4). It must also apply both lenses: active vs passive use, and individual and contextual differences.

### Ch. 4 Existing solutions and landscape: pp. 15–16, 700 words, `chapters/ch4.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 4.1 | Platform and device tools | `sec:platform-tools` | 250 | `bstable` `tab:landscape` (comparison) |
| 4.2 | Parental, educational and regulatory approaches | `sec:other-approaches` | 200 | Legal statements only if verified (DOC-P11) |
| 4.3 | Algorithmic recommendation systems and remaining gaps | `sec:algorithms` | 250 | `bsinsight` `box:landscape-gap` |

### Ch. 5 Design alternatives and decision analysis: pp. 17–18, 400 words, `chapters/ch5.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 5.1 | Alternatives considered | `sec:alternatives` | 120 | — |
| 5.2 | Criteria, weights and scoring | `sec:criteria` | 140 | `bsmethod` `box:scoring` ("How the scores were assigned"); equation `eq:score` ($S_j=\sum_i w_i s_{ij}$); `bscode` `lst:score` (≤ 15 lines) |
| 5.3 | Results and sensitivity | `sec:results` | 140 | `bstable` `tab:matrix` (weights row; "author assessment, not empirical measurement"); figure `fig:sensitivity` |

### Ch. 6 Digital Balance Framework: pp. 19–20, 400 words, `chapters/ch6.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 6.1 | Status and design principles | `sec:dbf-status` | 80 | `bsrisk` `box:dbf-disclaimer` (conceptual, not validated; it **opens** the chapter) |
| 6.2 | The three layers | `sec:layers` | 200 | — |
| 6.2.1 | Awareness | `subsec:awareness` | (≈65) | Evidence link: FP-3; the rest is a design assumption |
| 6.2.2 | Personalisation | `subsec:personalisation` | (≈65) | Evidence link: FP-1; the rest is a design assumption |
| 6.2.3 | Support | `subsec:support` | (≈70) | Evidence link: FP-2; the rest is a design assumption; WHO guideline edition still to be verified |
| 6.3 | Architecture, data flow and privacy by design | `sec:architecture` | 120 | TikZ `fig:dbf-architecture` and `fig:dbf-dataflow`, with no numbers |

### Ch. 7 Implementation roadmap: pp. 21–22, 200 words, `chapters/ch7.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 7.1 | Work breakdown, schedule and responsibilities | `sec:wbs` | 120 | figure `fig:gantt` (WBS codes); `bstable` `tab:raci`; `bsrecommend` `box:roadmap-recommendation` |
| 7.2 | Risk assessment | `sec:risks` | 80 | `bstable` `tab:risks` |

### Ch. 8 Conclusions: p. 23, 400 words, `chapters/ch8.tex`
| § | Heading | Label | Words | Components |
|---|---|---|---|---|
| 8.1 | Answers to the research questions | `sec:answers` | 180 | Each RQ answer cites ≥ 2 verified sources (PRD §12) |
| 8.2 | Recommendations | `sec:recommendations` | 120 | — |
| 8.3 | Limitations and future research | `sec:limitations` | 100 | `bstable` `tab:limitations` (3 rows: evidence, framework, method). No box (PRD §10) |

**Bibliography:** pp. 24–25 under BIB-FIT; it has a TOC entry.

## 2. Table-of-contents count (≤ 40, level 3)
- 8 chapters, 27 sections, 3 subsections and the bibliography make **39** entries.
- Activating the reserve §3.7 makes it **40**.
- This count assumes that front matter (executive summary, lists) has **no** TOC entries. If production lists them, a section must be merged first (proposed: 2.4 into 2.3).

## 3. Abbreviations (candidates; the final list keeps only terms used ≥ 2 times, counted by script after drafting)
| Abbr. | Expansion | Expected use |
|---|---|---|
| DBF | Digital Balance Framework | Ch. 1, 5–8 |
| RQ | research question | Ch. 1, 8 |
| WBS | work breakdown structure | Ch. 7 |
| RACI | responsible, accountable, consulted, informed | Ch. 7 |
| RCT | randomised controlled trial | Ch. 2, 3 (L2 design list) |
| SCA | specification curve analysis | Ch. 2, 3 (FP-3) |
| MCS | Millennium Cohort Study | Ch. 2, 3 (FP-2) |
| EMA | ecological momentary assessment | Ch. 2 (Odgers & Jensen) |
| WHO | World Health Organization | Ch. 6, 8 (only once the guideline is verified; not yet in the file) |

Implemented in `frontmatter/abbreviations.tex` (environment `bsabbreviations`, read by `\bslists`), alphabetical, with WHO left out for now.

**Capacity note:** production measured about 496 words per full text page with CLS 0.1.1, using dummy prose without headings or floats (`evidence/design/leading-probe.txt`). The 0.9 × capacity cap gives about 446 planned words per full text page. The PLAN §4 targets were set at 450–520, so each chapter's word total must be re-checked once headings and floats are measured.

Legal acronyms (GDPR, COPPA, AADC) are listed only if a verified, cited legal statement uses them (DOC-P11).

## 4. Resolved points (master decision, D-037)
1. **DOC-02 vs §10:** ACCEPTED. A `bsmethod` box goes in 5.2 and a `bsrecommend` box in 7.1. Boxes are not floats, so the page budget is unchanged.
2. **FP-2 year:** 2018, following the verified Crossref record. The master has corrected PRD §4.

## 5. Placeholder macro (agreed with L05-production)
Defined in `beyondscroll.cls`. `scripts/build.ps1 -Final` fails if any placeholder remains. Do not confuse it with `\bsPlaceholder` (capital P), which is reserved for the fields in `config/metadata.tex` (D-036). Chapters and front matter never use the capital-P form.

`\bsplaceholder[<kind>]{<planned words>}{<intent>}`:
- `kind` is one of `text` (the default), `figure`, `table`, `box`, `listing`, `equation` or `keywords`.
- It renders as a visibly marked block.
- **Any occurrence in a release build must fail the build** (qa gate).
- The skeleton is not padded to 25 pages.

`\cite` keys appear inside placeholders only to exercise the IEEE pipeline (two-way match). They are anchors, not claims.
