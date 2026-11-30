# C-02 Expert committee: research perspective (L05-research)

Covers research methodology · adolescent development · social-media research · evidence quality · research ethics. Written independently, without reading other members' papers. These are AI-generated expert perspectives, not human experts. Apart from §d, the content is the author's judgement. Factual claims that are not yet verified are marked **UNVERIFIED**. AC = acceptance criterion · VM = verification method.

## (a) Population
**Definition:** adolescents aged **13–18**, the secondary-school years and the age group most commonly addressed in social-media policy. Two framing claims are **UNVERIFIED** and must be checked before they are used in the text: that 13 is the usual minimum age in platform terms, and that WHO defines adolescence as 10–19.

**Handling sources whose populations differ** (for example, 10–21 or 10–80 in the Orben et al. 2022 study below):
1. Record each source's age range, country and sex split.
2. Use a finding as adolescent evidence only if the sample overlaps 13–18 **and** the source reports a result for that age band. Otherwise treat it as context, tagged in the text (e.g. "in a sample aged 10–80").
3. Never pool results across age bands or countries.

- AC: 100 % of key-finding rows have the fields `age`, `country` and `measure`, and no adolescent claim rests on an adult-only estimate.
- VM: the Detector cross-checks claims against `SOURCE_VERIFICATION.md`.

## (b) The 14 dimensions: ranking and fit to pp. 7–14
Ranking criteria: depth of the evidence base, relevance to the Digital Balance Framework, coverage of benefits as well as risks, and page cost.
1. **Mental health and well-being**, with anxiety and depressive symptoms (#2) merged in. This is the core outcome.
2. **Sleep.** It can be treated as a pathway: Kelly et al. 2019 link heavier use to poor sleep.
3. **Body image**, merged with **social comparison** (#4).
4. **Cyberbullying / online harassment.**
5. **Social connection and belonging**, merged with **identity development** and **positive opportunities**. This is the benefit block required by RR-4.
6. **Academic functioning**, with **attention and concentration** folded in. Kept compact because the evidence is thinner (UNVERIFIED; to be confirmed in the search).

The remaining dimensions are not chapters of their own:
- **Active vs passive engagement** and **individual and contextual differences** are cross-cutting lenses applied inside every block.
- **Algorithmic recommendation systems** get one paragraph in pp. 11–14. The full treatment goes to pp. 15–20, where they drive the Framework.

Result: six blocks in pp. 11–14 cover all eight project topic areas, with platform design counted via algorithms.
- AC: each block has ≥1 risk-direction and ≥1 benefit-direction finding, or states explicitly that none exists (RR-4). Each block also applies both lenses at least once.
- VM: red-team checklist per block.

## (c) Research questions and objectives
- **RQ1.** What does the best available evidence (reviews, longitudinal and experimental studies) show about how social-media use relates to the well-being of adolescents aged 13–18 across the six blocks? How large and how consistent are those associations?
- **RQ2.** Which features of the use (type, activity, content, design) and of the adolescent (age, sex, vulnerability) appear to change the balance between risk and benefit?
- **RQ3.** How can a privacy-preserving, non-punitive *conceptual* framework turn this evidence into design principles, and how does it compare with alternative approaches?

Objectives:
- **O1** (answers RQ1): an evidence table giving design, N, age and effect for each key finding.
- **O2** (answers RQ2): a moderator synthesis.
- **O3** (answers RQ3): the Framework plus a weighted decision matrix.
- **O4:** stated limitations.

- AC: each RQ is answered explicitly in the Conclusions, and each answer cites ≥2 verified sources.
- VM: trace from RQ to paragraph to citation.

## (d) Flagship-paper candidates
All three were checked on 2026-11-30:
- Each DOI resolves through doi.org (HTTP 302 to the publisher).
- The Crossref title, authors and year match the details below.
- Crossref lists no `updated-by` (retraction or correction) entry.
- The abstract was read on PubMed.

| # | Paper | Design (from abstract) | Access | Notes |
|---|---|---|---|---|
| F1 ★ | Orben, Przybylski, Blakemore, Kievit, "Windows of developmental sensitivity to social media", *Nat. Commun.* 13, 2022. DOI 10.1038/s41467-022-29296-3 | Two UK datasets: cross-sectional (N = 84,011, aged 10–80) and longitudinal (N = 17,409, aged 10–21). Self-reported use. | abstract · open access (PMC8960761), full text **not yet read** | **Recommended flagship.** It is longitudinal, tests effects in both directions, and has a developmental, sex-specific angle that fits RQ2. Open access makes full-text reading possible. Limit: sample ages fall outside 13–18 at both ends. |
| F2 | Kelly, Zilanawala, Booker, Sacker, "Social Media Use and Adolescent Mental Health: Findings From the UK Millennium Cohort Study", *EClinicalMedicine* 6, 2018/19. DOI 10.1016/j.eclinm.2018.12.005 | 10,904 participants aged 14. Regression and path models. The design is associational. | abstract · PMC6537508 | Its pathways (harassment, sleep, self-esteem, body image) map onto blocks 2–4. Limit: the authors' interpretation calls for regulating hours of use, which goes beyond associational data. That makes it a good case for critical analysis. |
| F3 | Orben, Przybylski, "The association between adolescent well-being and digital technology use", *Nat. Hum. Behav.* 3, 2019. DOI 10.1038/s41562-018-0506-1 | Specification curve analysis across three datasets (N = 355,358). | abstract | Methodological anchor: the association is negative but explains **at most 0.4 %** of variance in well-being. PubMed lists two 2020 comments, which must be read first (RR-6). |

Review-level sources for the literature review, also verified the same way (abstract read):
- Valkenburg, Meier, Beyens, umbrella review, *Curr. Opin. Psychol.* 44, 2022, DOI 10.1016/j.copsyc.2021.08.017
- Odgers and Jensen, annual research review, *J. Child Psychol. Psychiatry* 61(3), 2020, DOI 10.1111/jcpp.13190

None of these is in `references.bib` or `SOURCE_VERIFICATION.md` yet.

Raw Crossref and PubMed responses are stored **temporarily** in this session's scratchpad. DR-1 requires them in `evidence/sources/`, but that folder has no assigned owner. Before they are tracked, author e-mail addresses must be removed (iron law 7).

- AC: the flagship is read in full (`access=fulltext`), and its analysis covers design, sample, measures, findings, the authors' interpretation, the report's critique and relevance to the Framework.
- VM: Detector 100 % DOI re-resolution plus a check of the analysis against the full text.

## (e) Evidence-labelling rules (checkable)
| Rule | Criterion | VM |
|---|---|---|
| L1 Design tag | Every cited claim's source row has one design value: meta-analysis, umbrella, systematic, narrative, RCT, natural experiment, regression discontinuity, instrumental variable, longitudinal, cross-sectional, qualitative or report | Script: no empty design field |
| L2 Causation | Causal verbs (cause, lead to, increase, reduce, effect of, harm) appear only when the design is RCT, natural experiment, regression discontinuity or instrumental variable (T-207 list). Otherwise use "is associated with" or "predicted" | Detector causal-verb lint + negative test |
| L3 Cross-sectional vs longitudinal | Cross-sectional claims say "at one time point" or "associated". Longitudinal claims state the time lag and add "does not establish causation" at least once per block | Lint + red team |
| L4 Experimental vs observational | Each experimental claim states setting, duration and sample | Sample audit |
| L5 Finding vs interpretation | A finding carries a citation and reports only what the source reports. The report's own synthesis is introduced as "This report interprets…" or placed in an insight box | Red team: 100 % of insight boxes checked |
| L6 Design assumption | Statements about the Framework say "proposed" or "assumes" and appear only in the Framework chapters. No citation may be phrased as validating the Framework | Lexicon lint (RR-5) |
| L7 Title wording | The fixed title uses "Impact". The introduction must state that "impact" covers both associations and effects, and that most evidence is associational | One-time check |

## (f) Digital Balance Framework: evidence basis and limits
| Layer | Evidence basis (verified unless marked) | Limits / design assumptions |
|---|---|---|
| Awareness | F3: total time explains very little variance, so awareness should cover *type and context* of use, not only minutes. Gap between self-reported and logged use: **UNVERIFIED**, to be searched | Awareness does not equal behaviour change (assumption). A time-only display risks a false sense of precision. |
| Personalisation | F1: sensitivity differs by age and sex, which supports age-appropriate tailoring. Person-specific effects: **UNVERIFIED** | Tailoring needs data, which conflicts with data minimisation, so it must be on-device and opt-in. Evidence on adolescent recommender systems is scarce (UNVERIFIED). |
| Support | F2: harassment, sleep and body image appear as associated pathways, which supports targeted signposting and sleep routines | No diagnosis. Whether digital signposting works is not established. Wording follows the WHO safe-messaging guideline (RR-8). |

**Alternatives for the weighted matrix:**
- A1: platform-native screen-time tools (status quo)
- A2: hard time limits or lock-outs
- A3: parental monitoring apps
- A4: education or digital-literacy programme only
- A5: regulation or age-appropriate design codes only
- A6: Digital Balance Framework (layered, opt-in, on-device)

**Candidate criteria and weights (to be justified):**
- alignment with evidence 25
- privacy and data minimisation 20
- autonomy and non-punitive design 15
- age-appropriateness 15
- feasibility 15
- equity and accessibility 10

Sensitivity check: shift each weight by ±10 points and report whether the ranking stays stable.

**Rule conflict to resolve:** the scores in this matrix are labelled *author assessment, not empirical*. The master should confirm that the T-207 RR-5 ban on numeric scores applies to the Framework itself, not to scoring the design alternatives.

## (g) Page-allocation verdict (§9)
- **pp. 5–6 (introduction):** OK.
- **pp. 7–10:** OK, split as thematic review 2.5 pages, flagship 1 page, knowledge gap 0.5 page.
- **pp. 11–14:** tight. Six blocks fit only at about 0.45 pages each, plus **one** evidence table (design, N, age, effect) and **one** chart. Recommend a hard cap of about 200 words per block.
- **p. 23:** limitations matter for integrity. Use a compact limitations table.
- **pp. 24–25, bibliography: RISK.** A fixed two pages works like a hidden source-count target, and too few verified sources would leave p. 25 nearly empty. Recommend sizing the bibliography from the verified set and letting the conclusions or appendix absorb the difference. The master decides.
- AC: no near-empty page (handbook rule).
- VM: qa-typeset.

## (h) Source-quality bar (replaces a source-count target)
A source is admitted only if **all** of the following hold:
1. It is peer-reviewed in an indexed journal or comes from an authoritative body such as the WHO or a government.
2. Its DOI or URL has been resolved and the raw response stored (DR-1).
3. At least the abstract has been read, and numbers are taken only from text that was read (DR-2).
4. A Crossref retraction or correction check has been run.
5. Its age, country and design are recorded.
6. It is read first-hand: no citing a primary study through a review.
7. Core evidence dates from 2018 or later, unless it is flagged as foundational.
8. It supports at least one sentence in the report (two-way match).

Preference order: umbrella or meta-analysis > longitudinal or experimental > cross-sectional.
- AC: 0 sources fail any criterion.
- VM: script plus a Detector audit of `SOURCE_VERIFICATION.md`.
