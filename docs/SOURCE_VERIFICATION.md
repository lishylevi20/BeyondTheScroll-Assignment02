# Source Verification Log

Owner: L05-research. This is the single register of verified sources: a key appears in `references.bib` **only** if it has a row here (HB-06, DOC-P10, DR-1, DR-2). It also serves as the search log for Ch. 2 §2.1.

**Procedure for every row (date searched 2026-11-30):**
1. Resolve the DOI through Crossref `api.crossref.org/works/<doi>`. Title, authors, journal, volume, pages and date must match the bib entry.
2. Check retractions and corrections through Crossref `updated-by`.
3. Read the abstract. The source is PubMed `efetch` where the article is indexed. Otherwise it is the Crossref abstract, the OpenAlex abstract, or the Semantic Scholar abstract (column *abstract source*).
4. Store the raw responses, with e-mail addresses removed, in `evidence/sources/raw/<doi with / → _>.*`. The detector re-resolves them independently in `evidence/sources/verify/`.

**Access (DR-2):** `abstract` means numbers may be used only if they appear in the abstract. `fulltext` means the whole article was read.

## A. Identity, integrity and access

| Key | Role | DOI / URL | Abstract source | Retraction / correction | Access |
|---|---|---|---|---|---|
| orben2022windows | FP-1 flagship | 10.1038/s41467-022-29296-3 | PubMed 35347142 + PMC8960761 full text | none | **fulltext** (PMC XML) |
| kelly2018social | FP-2 | 10.1016/j.eclinm.2018.12.005 | PubMed 31193561 | none | abstract |
| orben2019association | FP-3 | 10.1038/s41562-018-0506-1 | PubMed 30944443 | none. Two 2020 comments exist (10.1038/s41562-020-0839-4, -0840-y); PubMed has no abstract for them, so they are **not read and not cited** | abstract |
| valkenburg2022umbrella | review | 10.1016/j.copsyc.2021.08.017 | PubMed 34563980 | none | abstract |
| odgers2020annual | review | 10.1111/jcpp.13190 | PubMed 31951670 | none | abstract |
| ivie2020meta | meta-analysis | 10.1016/j.jad.2020.06.014 | PubMed 32734903 | none | abstract |
| keles2020systematic | systematic review | 10.1080/02673843.2019.1590851 | OpenAlex | none | abstract |
| alonzo2021interplay | systematic review | 10.1016/j.smrv.2020.101414 | PubMed 33385767 | none | abstract |
| saiphoo2019meta | meta-analysis | 10.1016/j.chb.2019.07.028 | Semantic Scholar | none | abstract |
| holland2016systematic | systematic review (foundational, pre-2018) | 10.1016/j.bodyim.2016.02.008 | PubMed 26995158 | none | abstract |
| yoon2019facebook | meta-analysis | 10.1016/j.jad.2019.01.026 | PubMed 30711871 | none | abstract |
| kowalski2014bullying | meta-analysis (foundational, pre-2018) | 10.1037/a0035618 | PubMed 24512111 | **correction** 10.1037/a0036634 (2014 erratum, p. 1137). Not a retraction | abstract |
| fisher2016peer | meta-analysis (pre-2018) | 10.1007/s10964-016-0541-z | PubMed 27447707 | none | abstract |
| uhls2017benefits | narrative review (pre-2018) | 10.1542/peds.2016-1758E | PubMed 29093035 | none | abstract |
| valkenburg2022active | scoping review | 10.1177/14614448211065425 | Crossref | none | abstract |
| riehm2019associations | longitudinal cohort | 10.1001/jamapsychiatry.2019.2325 | PubMed 31509167 | none (2 published comments, not cited) | abstract |
| coyne2020time | longitudinal cohort | 10.1016/j.chb.2019.106160 | Semantic Scholar | none | abstract |
| twenge2018increases | repeated cross-sectional surveys | 10.1177/2167702617723376 | Crossref | **correction** 10.1177/2167702618824060 (2019). Not a retraction | abstract |
| beyens2020effect | experience sampling (intensive longitudinal) | 10.1038/s41598-020-67727-7 | PubMed 32612108 | none | abstract |
| kleemans2018picture | randomised between-subjects experiment | 10.1080/15213269.2016.1257392 | OpenAlex | none | abstract |
| braghieri2022social | natural experiment (difference-in-differences) | 10.1257/aer.20211218 | Crossref | none | abstract |
| surgeongeneral2023 | institutional report | NCBI Bookshelf NBK594761 (PubMed 37721985) | PubMed record summary | n/a | abstract (summary only) |

## B. Key-finding rows (RR-7). Values come from the access level stated in A

| Key | Design (L1) | N | Age | Country | Measure | Finding, as stated by the source |
|---|---|---|---|---|---|---|
| orben2022windows | cross-sectional + longitudinal RI-CLPM | 72,287 (cross-sectional, US Soc.); 11,724 (MCS); 17,409 longitudinal (52,556 occasions) | 10–80; 13–14 (MCS); 10–21 | UK | self-estimated daily social-media use (5 categories); single-item life satisfaction | Cross-sectional associations are most negative in adolescence, and sex differences favour separate models at ages 12–15. Longitudinal: higher than expected use predicted lower life satisfaction a year later only at specific ages: females 11–13 (e.g. age 12: b = −0.14 [−0.22, −0.07]) and males 14–15 (age 15: b = −0.18 [−0.29, −0.08]), plus age 19 for both sexes. Reverse path: b = −0.02 [−0.03, −0.01], p = 0.004. The authors describe the effects as small. Causal reading needs five assumptions. Sampling weights were not used. |
| kelly2018social | cohort data analysed at age 14 (cross-sectional inferred) | 10,904 | 14 | UK | daily hours; depressive symptoms | ≥ 5 h compared with 1–3 h: 50 % (girls) and 35 % (boys) higher scores. Pathways run via harassment, sleep, self-esteem and body image. |
| orben2019association | specification curve analysis, 3 datasets | 355,358 | adolescents | not stated | digital technology use; well-being | Negative but small; at most 0.4 % of variance. |
| valkenburg2022umbrella | umbrella review | 25 reviews | adolescents | — | — | Most reviews call the associations "weak" or "inconsistent"; a few call them "substantial" and "deleterious". |
| odgers2020annual | narrative review | — | adolescents | — | depression, anxiety | Mostly correlational; mixed small associations, unlikely to be of clinical or practical significance. |
| ivie2020meta | meta-analysis | k = 12 | 11–18 | — | social-media use; depressive symptoms | r = .11, p < .01; I² = 95.22 %. |
| keles2020systematic | systematic review | 13 studies (12 cross-sectional) | adolescents | — | time, activity, investment, addiction | All four domains correlated with depression, anxiety and distress, with caveats about design. |
| alonzo2021interplay | systematic review | 36 cross-sectional + 6 cohort studies | 16–25 | — | sleep quality; mental health | Excessive use is associated with poor sleep and poor mental health. In some studies sleep mediates. Directionality is unclear. |
| saiphoo2019meta | meta-analysis of cross-sectional studies | 63 samples, N = 36,552 | not stated | — | body image disturbance | r = 0.169 [0.131, 0.206]. Moderated by type of use, body image dimension, country and age. |
| holland2016systematic | systematic review | 20 studies | not stated | — | body image; disordered eating | Associated. Photo activities are especially problematic, and appearance comparison mediates. More longitudinal and experimental work is needed. |
| yoon2019facebook | meta-analysis | e.g. 33 articles, N = 15,881 (time) | not stated | — | depression | Small effect for time and checking. Upward comparison shows a medium effect, stronger than time spent. |
| kowalski2014bullying | review + meta-analysis | — | youth | — | cyberbullying correlates | Victimisation is most strongly associated with stress and suicidal ideation (report only at this level of detail; RR-8). Directionality is limited. |
| fisher2016peer | meta-analysis | 55 reports, 257,678 adolescents | adolescents | US | cybervictimisation; internalising and externalising problems | r = .14 to .34. |
| uhls2017benefits | narrative review | — | 13–18 | US | — | Use for sharing, peer interaction and identity development; covers both benefits and costs. |
| valkenburg2022active | scoping review | 40 studies, 36 operationalisations, 172 associations | not stated | — | active vs passive use | Most studies did not support the claimed active-good / passive-bad pattern. |
| riehm2019associations | longitudinal cohort (PATH) | 6,595 | 12–15 | US | daily time; internalising and externalising | Adjusted: > 3 h/day associated with internalising problems (RRR 1.60–1.78) and comorbid problems (RRR 2.01–2.44). Externalising alone was not associated. |
| coyne2020time | 8-year longitudinal, within-person | 500 | 13–20 | not stated | time on social media; depression, anxiety | At the within-person level, increases in time were not associated with increased mental-health problems. |
| twenge2018increases | 2 national surveys + mortality statistics | 506,820 | grades 8–12; 13–18 | US | new-media screen time; depressive symptoms | Outcomes increased 2010–2015. More new-media time was associated with more reported problems. The authors' interpretation: "may account for" the increases. |
| beyens2020effect | experience sampling, 6×/day for 1 week | 2,155 assessments | adolescents | not stated | passive use; momentary affect | 46 % felt better, 44 % felt no difference, 10 % felt worse. |
| kleemans2018picture | experiment (random assignment) | 144 girls | 14–18 | not stated | manipulated vs original Instagram selfies; body image | Manipulated photos led to lower body image, especially with higher comparison tendency. Manipulation was rarely noticed. |
| braghieri2022social | natural experiment (staggered Facebook roll-out) | US college students | college age (outside 13–18) | US | mental health; academic impairment | The roll-out had a negative impact on mental health and raised reported academic impairment. Suggested mechanism: unfavourable comparison. **Context only** under DOC-P8. |
| surgeongeneral2023 | institutional advisory | — | 13–17; 8–12 | US | usage | "Up to 95 %" of 13–17-year-olds use social media, and "more than a third" do so "almost constantly". Robust independent safety analyses have not yet been conducted. |

## C. Not verified, so not used
| Item | Attempt (2026-11-30) | Consequence |
|---|---|---|
| WHO, *Preventing suicide: a resource for media professionals* (T-607, RR-8) | who.int / IRIS returned HTTP 403; PubMed has no record | Not cited. The report contains no suicide-specific guidance and no helpline numbers. T-607 stays OPEN |
| APA *Health Advisory on Social Media Use in Adolescence* (2023) | apa.org page body was empty | Not cited |
| EU Digital Services Act, Art. 28 | EUR-Lex returned an empty body | Not cited. Ch. 4 names no specific law (DOC-P11) |
| Marker et al. 2018 and Liu et al. 2017 (academic achievement meta-analyses) | DOIs resolve, but no abstract could be retrieved (publisher login) | Not cited. Ch. 3.6 states that the evidence is thin |
| Coyne et al. 2020 full text | OA PDF returned 403 | Cited on the abstract only |

## Notes
1. **kelly2018social year:** the issue is dated December 2018 (vol. 6), so the bib uses 2018 (D-037).
2. Europe PMC returned 502/503, so PubMed was used.
3. **Pre-2018 sources** are flagged as foundational under DOC-P10: holland2016systematic, kowalski2014bullying, fisher2016peer and uhls2017benefits.
