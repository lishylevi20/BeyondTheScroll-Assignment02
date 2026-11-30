# C-01: Committee position of L05-master (Opus 5.5)

Perspectives: technology management, product strategy, requirements engineering, project management, assignment compliance. Written **before** reading the other members' papers (C-02…C-04). These are AI-generated expert perspectives, not human experts.

## 1. Compliance view (requirements engineering)
- The matrix (`docs/REQUIREMENTS_TRACEABILITY.md`) remains the authoritative register. The PRD must **reference** its IDs, not copy them. Three entries are stale and must be corrected in Phase 03:
  - DOC-01 still says "AT RISK (D-006 open)", but D-006 is DECIDED.
  - DOC-08 says AT RISK (D-007), but D-007 is DECIDED with no approval claimed. The residual risk stays visible.
  - MA-03 points to a non-existent `mesh-check` Skill; the real Skill is `agent-connectivity` and the test is DONE.
- Every **M** row needs an owner and an evidence path before the CLS stage. Acceptance: a script check finds no M row with an empty owner, verification or evidence cell.
- **Structural risk:** the handbook pagination rule (B p.78, "each chapter on a new page") combined with a 25-page cap means each chapter must fill **whole pages**. Acceptance: each chapter's last page is at least 70 % full (render check), with no `\clearpage`/`\vspace` padding in chapter files (grep = 0).

## 2. Product strategy
- **Positioning:** a professional research and preparatory report (D-007) whose original contribution is a **technology-management design**: the Digital Balance Framework (DBF). It is not a clinical study and not a product claim.
- **Value test:** a reader (lecturer/grader) can answer three questions from the executive summary alone: what the evidence shows, what it does **not** show, and what the DBF proposes. Acceptance: the summary contains one sentence for each, within 250–350 words (B p.5, word-count script).
- **Originality** sits in three places: (1) a critical synthesis that labels evidence strength; (2) the DBF with a weighted decision matrix; (3) the engineering apparatus (CLS, QA Skills, multi-agent evidence). The third is documented in the README, not in the report body.

## 3. DBF: alternatives and weighted decision matrix (proposal for committee challenge)
Alternatives to evaluate (chapter "Design alternatives"):

| ID | Alternative | Characteristic |
|---|---|---|
| A1 | Restrictive parental control (monitoring + hard time limits) | Surveillance-heavy and punitive; excluded by the brief as a *design*, but kept as a comparator |
| A2 | Platform default well-being tools (screen-time dashboards) | Low effort, low engagement |
| A3 | Digital-literacy education only | No product layer |
| A4 | Platform-side algorithmic redesign (e.g. chronological/limited-autoplay defaults) | Depends on regulators/platforms |
| A5 | **DBF**: awareness → opt-in personalisation → support pathways, privacy by design | The proposal |

Proposed criteria and weights (Σ = 1.00), with justification:

| Criterion | w | Why this weight |
|---|---|---|
| Plausibility of well-being benefit given the evidence | 0.25 | Primary objective, but evidence is mixed, so not higher |
| Privacy and data minimisation | 0.20 | Minors; iron law 7; brief §5 |
| Autonomy and non-punitive design | 0.15 | Brief §5; adolescent development |
| Implementation feasibility | 0.15 | Technology-management lens |
| Equity and inclusiveness | 0.10 | Effects differ by subgroup (RR-7) |
| Cost and scalability | 0.10 | Adoption realism |
| Evaluability (can it be tested later?) | 0.05 | Supports the "conceptual, not validated" stance |

- **Formula (DOC-03):** $S_j = \sum_i w_i s_{ij}$, with $s_{ij} \in \{1..5\}$. Every score has a one-line written rationale in the table. It is labelled *author judgement, not empirical measurement* (RR-5: no thresholds or bands for the DBF itself).
- **Sensitivity analysis:** worth half a page only if it can change the ranking. Method: shift each weight by ±0.05 (renormalised), and also use equal weights; report whether A5 stays first. Acceptance: a reproducible script (`scripts/analysis/decision_matrix.py`) produces the table and the sensitivity figure from `data/decision_matrix.csv`; the numbers in text, table and figure match (DR-4 manifest, HB-10).

## 4. Page budget verdict (on the §9 allocation)
- **Accept the structure.** It gives 8 chapters + bibliography, each a whole number of pages, which is compatible with the new-page rule.
- **Adjustments for committee challenge:**
  - (a) The handbook's preparatory-report elements (B Part A: market research, WBS, risks) map to Ch. 4 (landscape = market/technology review) and Ch. 7 (WBS/RACI/Gantt/risks). That gives coverage without a new chapter.
  - (b) Pages 21–22 are dense. RACI and risk register must be compact tables (≤ 1/3 page each), and the Gantt a single TikZ/pgfgantt figure.
  - (c) The bibliography gets 2 pages, a hard cap. If the verified sources need fewer, the spare half-page goes to Ch. 3, never to whitespace.

## 5. Project management
- **Critical path:** CLS stage 1 (fonts, D-022) → BIDI-001/002 A/B → CLS stages 2–6 → skeleton build at 25 pages with placeholders → content → pagination tuning → freeze.
- **Research runs in parallel** with CLS stages 1–3: source verification and the flagship paper.
- **Gates (all must PASS, evidence in `qa/`):**
  - G1: PRD reviewed
  - G2: CLS stage-1 test page plus fonts
  - G3: BiDi supplementary green
  - G4: skeleton at exactly 25 pages
  - G5: content complete with sources verified at 100 %
  - G6: qa-super clean, with page-by-page inspection
  - G7: human review
  - G8: publication (human-gated)
- **Token budget:** master reads summaries and diffs, not whole chapters. One red-team round per artefact plus one focused follow-up. Heavy builds are serialised (D-012).

## 6. Risks I own
| Risk | Measurable control |
|---|---|
| Scope creep from P items | An addition is accepted only with an M/E link or explicit user value, recorded in DECISION_LOG |
| Grader counts body pages only (D-006 residual) | Accepted by the user. The README states the counting basis |
| Lecturer topic pre-approval (DOC-08) | No approval claimed. If the lecturer raises it, the student decides |
| Missing L04 ch. 9 (expert committee method) | Committee run per M p.36 principles. The gap stays stated in MA-07 |
