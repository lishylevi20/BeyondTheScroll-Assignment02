# T-206: Detector challenge of the RR and PR risk lists

Author: L05-detector (independent model) · 2026-11-30 · Inputs (not edited): `evidence/agents/collab/research-risks.md`, `evidence/agents/collab/production-risks.md`. Requirement IDs were checked against `docs/REQUIREMENTS_TRACEABILITY.md`. **AGREE** = rating and mitigation stand. **CHALLENGE** = something is wrong in the rating, the requirement ID or the mitigation. **MISSING-MITIGATION** = there is no testable check.

## A. Research risks (L05-research)

| ID | Verdict | Reason |
|---|---|---|
| RR-1 | CHALLENGE | Wrong ID: HB-07 is the third-person style rule, not causality. The "causal-verb list" for the Detector scan does not exist as a file and has no negative test. The rule also allows causal verbs for "quasi-experimental" evidence, which is too loose. The licence needs a named list of designs. |
| RR-2 | CHALLENGE | Wrong ID: SUB-02 means the repo contains the .bib file; it is not about citation integrity. Biber warnings catch only a `\cite` with no entry. They cannot catch misattribution, which is the H/H half of this risk. The "sample" re-check has no size: the Detector requires 100 % DOI resolution plus a stated claim-level sample. |
| RR-3 | CHALLENGE | L=M is low: hand-typed CSV values are the usual failure. The "second check of each value" names no checker and no script, so it is a self-check (iron law 6). It needs an automated CSV↔source-table↔text number match. WF-06 (byte-identical rebuild) is the wrong ID. |
| RR-4 | MISSING-MITIGATION | The "balance checklist" and the "page budget per topic" do not exist, and PLAN.md belongs to the master, not research. Nothing is measurable: there is no benefit/harm claim count per chapter and no threshold. HB-07 is the wrong ID again. |
| RR-5 | CHALLENGE | The grep list misses the actual failure wording ("score indicates", "reliable", "accurate", "predicts", "risk level"). It also false-positives on "evidence-based" in legitimate uses. The equation planned under DOC-03 is itself the trigger: any figure with numeric bands or colour-coded thresholds must also be banned, not just the text. |
| RR-6 | CHALLENGE | I=M is too low. A retracted or corrected paper in the bibliography breaks iron law 3, so the impact is H. "Check for corrections or retractions" names no method; it should name Crossref update metadata or the Retraction Watch database. "Date searched" has no column in `SOURCE_VERIFICATION.md`. |
| RR-7 | MISSING-MITIGATION | "Avoid universal statements" and "note subgroup effects" cannot be tested. Proposed check: for every key finding, a `SOURCE_VERIFICATION.md` row stating sample, country, age, measure and effect size, with the Detector checking chapter claims against that row. |
| RR-8 | CHALLENGE | I=M is too low. Unsafe self-harm or suicide wording in a public PDF is High impact. No safe-messaging guideline is named, so compliance cannot be audited. Wrong ID: HB-02 is the cover-page requirement; the privacy ID is HB-13. |

**Missing research risks**
- **DR-1 Self-attested verification (L=H, I=H).** The agent that cites a source also writes its "abstract read / claim supported" row in `SOURCE_VERIFICATION.md`, with no artefact behind it. That makes it "I checked", which iron law 6 rejects. *Mitigation:* store the raw Crossref/DOI resolution output per source in `evidence/sources/`. The Detector re-resolves 100 % of DOIs by script and compares title, authors and year, with a negative test on one planted wrong DOI. *Req:* HB-06, PROC-P1.
- **DR-2 Abstract-only reading (L=H, I=M).** Paywalled studies are verified from the abstract, but the effect sizes, samples and subgroup results that RR-1 and RR-7 demand often appear only in the full text. *Mitigation:* each row records `access=abstract|fulltext`. A number cited from a study read only at abstract level must appear in that abstract, or it is not used. *Req:* HB-06, DOC-P2.

## B. Production risks (L05-production)

| ID | Verdict | Reason |
|---|---|---|
| PR-1 | CHALLENGE | "Detector owns the test", but `tests/bidi/regression-numerics.tex` does not exist yet (register row BIDI-001), so the gate is untested. Option H1 ("explicit command + bare-digit lint") puts the fix in every number occurrence. It is acceptable under iron laws 1 and 5 only if the lint fails the build; otherwise H1 should be rejected. |
| PR-2 | CHALLENGE | The David and Frank Ruehl candidates are Windows-bundled fonts, which contradicts PR-6's portability goal for group members rebuilding the PDF (WF-06). The private-use code-point gate needs a named extraction tool and a negative control: a PDF with a known U+F8FF must fail. |
| PR-3 | CHALLENGE | `babel-hebrew` is "not installed yet" while MiKTeX AutoInstall=1 (D-002). The first matrix build will therefore install packages on the fly, which contradicts PR-5's "no updates after freeze". The install must be explicit and logged. |
| PR-4 | CHALLENGE | D-006 is still open, so the gate's target (Pages = 25 total, or 25 body pages) is undefined. "Adjust through CLS parameters" is padding or squeezing by another route unless the CLS sets bounds for leading, spacing and float parameters. The proposal has no such bounds. |
| PR-5 | CHALLENGE | A freeze is not enforced while AutoInstall=1. It needs AutoInstall=0 plus a recorded package list (`initexmf --report`/`mpm --list`) at freeze. It is also missing a check that the PDF embeds no absolute paths or build-specific data. Byte-identical across two clean builds is a valid stricter reading of WF-06. |
| PR-6 | CHALLENGE | "Georgia has old-style figures only" has no evidence path. The proposed fallback fonts, Cambria and Calibri, are also Windows-only, so the portability risk the row names is not mitigated. `pdffonts` proves embedding, not lining figures. That needs a render or glyph check. |
| PR-7 | AGREE | The rating stands. Note: the `pdffonts` allow-list verifies font names, not figure style or palette. The palette check must compare the chart module's hex values against the CLS tokens (DOC-P4) by script. |
| PR-8 | CHALLENGE | "Stale only if PID is dead" is unsafe because Windows reuses PIDs. The lock must store PID plus process start time, as `~/.claude/sessions/*.json` already does with `procStart`, and compare both. It also needs a negative test that a stale lock with a reused PID is detected. |

**Missing production risks**
- **DR-3 Privacy leak through PDF internals (L=M, I=H).** LuaTeX writes `/PTEX.FileName` with the path of each included PDF figure, which can expose `C:\Users\user\…`. Hyperref `pdfauthor`/XMP metadata can carry a name or e-mail. This breaks iron law 7 and HB-13. *Mitigation:* the CLS suppresses PTEX info (`\pdfvariable suppressoptionalinfo`) and sets fixed metadata. The release gate scans the decompressed PDF for `Users\`, `@` and the user name, with a negative test on a planted path.
- **DR-4 Stale generated figures (L=M, I=H).** `figures/` is tracked, but nothing ties a figure to the `data/*.csv` and script hash it came from. A data correction can therefore ship with an old chart, so the text and image numbers disagree (HB-10). *Mitigation:* the build writes a manifest (CSV hash + script hash → figure hash) and fails on a mismatch. *Req:* HB-10, WF-06, DOC-P5.

**Cross-list conflict:** RR-3 ("Illustrative" label in the image) and PR-7 (one shared chart style module) do not say who renders that label. It must be a parameter in the chart module, never text added by hand to a figure.
