# RV-PRD1-P: production review of PRD v1.0

Scope: §10, §11, §13–§17, §20, §24 items 1–2 and 5–7. Desk review only; nothing was built or tested for this review.

| ID | PRD § | Finding | Severity | Proposed fix |
|---|---|---|---|---|
| RV-P-01 | §10 G4, fill rule, §24.1 | A bibliography of more than 1.0 and less than ~1.6 pages cannot pass: it does not fit "p. 25 only", and on two pages the last is < 60 % filled. > 2 pages is not covered. A moved page also breaks the fixed span budget | BLOCKING | Exempt the bibliography from the fill rule. B ≤ 1.0 → one page, the freed page goes to Ch. 2/8; 1.0 < B ≤ 2.0 → two pages; B > 2.0 → shorten content or list. Keep the page budget in one tracked data file that G4 updates and qa-typeset reads |
| RV-P-02 | §10 vs §17 | pp. 17–18 budget one figure; §17 plans two charts (weighted score, sensitivity) | MAJOR | One two-panel figure |
| RV-P-03 | §10 fill rule | "Filled" is undefined (not testable); unclear whether it covers front matter | MAJOR | Fill = (lowest content bottom − text top) / text height, running foot excluded. Applies to Ch. 1–8 only |
| RV-P-04 | §14, §24.2 | A missing glyph only logs `Missing character:` (no `!` line), so the build can pass with dropped text (e.g. Hebrew in Libertinus Mono) | MAJOR | Build and gate also require 0 `Missing character` and 0 "labels may have changed / rerun" warnings |
| RV-P-05 | §17, §11 | Manifest hashes CSV, script and style, but the palette lives in `bsc-colors.sty`: a colour change leaves stale figures that still pass | MAJOR | Hash `bsc-colors.sty`, the font files and the cover generator too |
| RV-P-06 | §16 A2 | Bright Teal (2.0) and Coral (1.86) fail 3:1 as marks on white; Navy vs Charcoal is only 1.26. Few usable series colours; diverging chart cannot use Coral as written | MAJOR | Allow Bright Teal/Coral fills only with a Navy/Charcoal outline ≥ 3:1 plus pattern, marker or direct label; state how the outline satisfies the test |
| RV-P-07 | §15 c1 | Digit x-order alone misses a misplaced sign, %, currency or © | MAJOR | Check x-order of the whole token (symbols included) against the expected visual order per case |
| RV-P-08 | §16 A1, §13 | "Large or bold headings" admits 11.5–13.5 pt bold in Deep Teal, which fails; white text on Deep Teal box titles (3.74) also fails | MINOR | State the threshold only (≥ 14 pt bold or ≥ 18 pt); H2/H3 and box titles in Navy |
| RV-P-09 | §20, §24.5 | Unclear whether a fresh clone regenerates figures and how `.venv` is made; cross-machine identity is not defined | MINOR | `repro.ps1`: clone, create venv from `requirements.txt`, regenerate figures, build; compare figure and PDF hashes. Claim same-machine only |
| RV-P-10 | §24.6 (with §21) | "User names" would match author names on the cover (D-008); private e-mails are forbidden but not scanned | MINOR | Deny list = Windows/OS account names and paths; add an e-mail pattern with an allow-list |
| RV-P-11 | §20, §14 | "TeX package manifest" has no path or check; AutoInstall is a user-wide setting | MINOR | Tracked `tex-packages.txt` (name, version); preflight fails if AutoInstall ≠ 0 or a package is missing |
| RV-P-12 | §10 floats ≤ 2/page; p. 4 | Unclear whether boxes count as floats; the abbreviation list is uncapped on a one-page budget | MINOR | Boxes do not count; p. 4 ≤ 45 lines |
| RV-P-13 | §15 | BiDi engine (polyglossia or babel) has no decision point; `Renderer=Node` mark positioning is untested | MINOR | Decide at CLS stage 2 by the PR-3 matrix document; c2 scope is unpointed Hebrew unless a niqqud case is added |

§11 performance and the rest of §13 and §24.7: none found. §16 A3 is feasible if charts are drawn at final size (no scaling).
