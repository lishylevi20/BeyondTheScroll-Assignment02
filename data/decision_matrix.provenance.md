# Provenance: decision_matrix.csv and decision_matrix_rationale.csv

- **Status: ILLUSTRATIVE / AUTHOR ASSESSMENT.** These are not empirical measurements. The scores rate **design alternatives**, never adolescents (PRD §9, F4).
- **Weights:** taken from PRD §9 (committee decision F8). They sum to 1.00.
- **Scores:** integers from 1 to 5, proposed by L05-research on 2026-11-30, with a one-line rationale each in `decision_matrix_rationale.csv`. Rationales that cite a key rely only on the verified findings in `docs/SOURCE_VERIFICATION.md`. The detector challenges every score (PRD §9, F9).
- **Alternatives:**
  - A1: platform screen-time tools
  - A2: hard limits or lock-outs
  - A3: parental monitoring apps
  - A4: digital literacy only
  - A5: regulation or design codes only
  - A6: Digital Balance Framework
- **Formula:** $S_j=\sum_i w_i s_{ij}$ (eq:score).
- **Sensitivity:** 16 cases, each weight shifted by ±0.05 and the set renormalised, plus one equal-weights case.
- **Results computed with `.venv` Python on 2026-11-30, before any detector challenge:**
  - Base scores: A4 3.80 · A6 3.60 · A5 3.30 · A1 3.25 · A2 2.65 · A3 2.05.
  - A4 is first in all 16 cases, and A6 is second in all 16.
  - With equal weights: A4 3.625 · A1 = A6 3.375 · A5 3.125.
- If a score changes after the challenge, the chapter text must be regenerated from the script output, never hand-edited.
