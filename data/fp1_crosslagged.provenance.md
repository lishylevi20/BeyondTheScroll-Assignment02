# Provenance: fp1_crosslagged.csv (Ch. 3, fig:windows)

- **Source:** Orben, Przybylski, Blakemore and Kievit 2022 (`orben2022windows`), *Nature Communications* 13:1649, **Table 1**. The figures are the cross-lagged paths "Social media use → life satisfaction", taken from the best-fitting RI-CLPM model, separately for each sex.
- **Access:** full text, read from PubMed Central PMC8960761 (open access) on 2026-11-30. Raw copy: `evidence/sources/raw/10.1038_s41467-022-29296-3.pmc-fulltext.xml`.
- **Columns:**
  - `b`: unstandardised coefficient, with a 95 % CI given by `ci_low` and `ci_high`.
  - `beta`: standardised coefficient.
  - `p`: the p-value as printed. "0.000" is printed in the paper, so the text reports it as p < 0.001.
- **Sample:** Understanding Society, UK, ages 10–21. There are 17,409 participants and 52,556 measurement occasions. Both variables are self-reported: estimated social-media use and a single-item life-satisfaction rating. The lag between measurements is one year.
- **Reverse path:** life satisfaction predicting later use was constrained to be equal across age and sex: b = −0.02 [−0.03, −0.01], p = 0.004. It is not stored in this file.
- **No transformation** was applied. The values were copied as printed.
- **Reading rule:** these are within-person predictive associations. The authors list five assumptions that must all hold before they can be read as causal (full text, limitations paragraph).
