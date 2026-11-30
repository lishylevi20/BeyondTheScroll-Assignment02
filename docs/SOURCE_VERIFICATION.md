# Source Verification Log

Owner: L05-research. This is the only register of verified sources: a key appears in `references.bib` only if it has a row here (HB-06, DOC-P10, DR-1, DR-2).

**Procedure, per row:**
1. DOI resolved via `https://doi.org/<doi>` (HTTP 302 to the publisher).
2. Crossref `api.crossref.org/works/<doi>` title, authors, journal, volume, pages and date match the bib entry.
3. Retraction or correction check: no `updated-by` or `update-to` notice in Crossref.
4. The abstract was read on PubMed (efetch).

Raw responses, with e-mail addresses removed, are in `evidence/sources/raw/<doi with / → _>.{crossref.json,pubmed.txt}`. The detector re-resolves independently in `evidence/sources/verify/`.

**Access rule (DR-2):** `abstract` means only the abstract was read, so numbers may be used only if they appear in the abstract. `fulltext` means the whole article was read.

## A. Identity and integrity

| Key | Role | DOI | Title / authors / year match | Retraction check | Access | Date searched | Verified by |
|---|---|---|---|---|---|---|---|
| orben2022windows | FP-1 (flagship) | 10.1038/s41467-022-29296-3 | yes (Crossref + PubMed PMID 35347142) | none | abstract (OA full text PMC8960761 **not yet read**; must become `fulltext`, PRD §12) | 2026-11-30 | L05-research |
| kelly2018social | FP-2 | 10.1016/j.eclinm.2018.12.005 | yes (PMID 31193561). See note 1 on the year | none | abstract | 2026-11-30 | L05-research |
| orben2019association | FP-3 | 10.1038/s41562-018-0506-1 | yes (PMID 30944443) | none. PubMed lists two 2020 comments (10.1038/s41562-020-0839-4, 10.1038/s41562-020-0840-y), **not yet read** (RR-6) | abstract | 2026-11-30 | L05-research |
| valkenburg2022umbrella | review | 10.1016/j.copsyc.2021.08.017 | yes (PMID 34563980) | none | abstract | 2026-11-30 | L05-research |
| odgers2020annual | review | 10.1111/jcpp.13190 | yes (PMID 31951670). PubMed lists one comment (10.1111/jcpp.13219), not yet read | none | abstract | 2026-11-30 | L05-research |

## B. Key-finding rows (RR-7). Every value comes from the abstract only

| Key | Design (L1) | N | Age | Country | Measure | Finding as stated in the abstract | May support |
|---|---|---|---|---|---|---|---|
| orben2022windows | cross-sectional + longitudinal (2 datasets) | 84,011 cross-sectional; 17,409 longitudinal | 10–80; 10–21 (longitudinal) | UK | self-reported estimated social-media use; life-satisfaction ratings | The cross-sectional association is most negative in younger adolescents. Longitudinal windows of sensitivity occur at ages 11–13 and 19 (females) and 14–15 and 19 (males). The reverse direction (lower life satisfaction predicting more use) was also found | Ch. 2 flagship; RQ2 age/sex; DBF personalisation link. **Not causal (L2).** The 13–18 band overlaps only part of the sample (DOC-P8) |
| kelly2018social | cohort data analysed at one age (14) with regression and path models. "Cross-sectional" is **inferred** from the abstract; confirm in the full text | 10,904 | 14 | UK | daily hours of social-media use; depressive-symptom scores | The association is larger for girls. Compared with 1–3 h/day, ≥ 5 h is associated with 50 % (girls) and 35 % (boys) higher scores. The pathways run via online harassment, sleep, self-esteem and body image | Ch. 3 blocks 1–4; DBF support link. The authors' call for regulation of hours is **their interpretation** (L5) |
| orben2019association | specification curve analysis of 3 large datasets | 355,358 | adolescents (bands not stated in the abstract) | not stated in the abstract | digital-technology use; well-being | The association is negative but small, explaining **at most 0.4 %** of the variation in well-being | Ch. 2/3 effect-size context; DBF awareness link. Correlational |
| valkenburg2022umbrella | umbrella review: 25 reviews (7 meta-analyses, 9 systematic, 9 narrative), published 2019 to mid-2021 | — | adolescents | — | — | Most reviews interpreted the associations as "weak" or "inconsistent"; a few called them "substantial" and "deleterious" | Ch. 2 thematic review (contested evidence, RR-6) |
| odgers2020annual | narrative review of reviews, preregistered cohorts and EMA studies | — | adolescents | — | depression and anxiety | Most research is correlational and gives a mix of small positive, negative and null associations. Recent rigorous studies show small associations that are unlikely to be of clinical or practical significance | Ch. 2 thematic review |

## Notes
1. **kelly2018social year.** Crossref gives the issue date as December 2018 (vol. 6). PubMed shows online publication on 4 Jan 2019, with an eCollection date of December 2018. The bib entry uses 2018-12, as IEEE uses the issue date. The PRD was corrected to 2018 (D-037).
2. Europe PMC returned HTTP 502/503 on 2026-11-30, so PubMed was used instead. No data came from Europe PMC.
3. These five entries exist to exercise the IEEE pipeline (P5-RES). No literature search has been run yet.
