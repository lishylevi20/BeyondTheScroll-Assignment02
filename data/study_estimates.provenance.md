# Provenance: study_estimates.csv (Ch. 3, fig:intervals)

- **Purpose:** a per-study interval plot. **No pooling** is done by this report. Each panel uses one metric, so metrics are never placed on a shared axis (PRD §17). No values were converted or transformed.
- **Panel A: Pearson r, as published in two meta-analyses.**
  - Saiphoo & Vahedi 2019 (`saiphoo2019meta`): r = 0.169, 95 % CI [0.131, 0.206]. Source: the abstract, read via Semantic Scholar (raw file `evidence/sources/raw/10.1016_j.chb.2019.07.028.s2.json`).
  - Ivie et al. 2020 (`ivie2020meta`): r = 0.11 (k = 12, p < .01, I² = 95.22 %). The abstract reports no CI, so the point is plotted **without an interval** and must be marked "no CI reported".
- **Panel B: adjusted relative risk ratios (RRR) versus no use, from Riehm et al. 2019 (`riehm2019associations`).** Values are as stated in the abstract (PubMed PMID 31509167): US PATH study, ages 12–15 at wave 1, N = 6,595.
- **Reading rule:** these are associations. None of them estimates a causal effect (L2).
- **Verified:** 2026-11-30, L05-research. Every value appears verbatim in the abstract named above (DR-2).
