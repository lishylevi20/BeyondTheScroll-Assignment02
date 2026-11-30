# Direct human authorization: FINAL-D (received in the L05-detector session)

- Received: 2026-11-30, typed or pasted by the project owner directly in the L05-detector Claude Code session. It is not a relay. Earlier relays by L05-master, msgs "HUMAN AUTHORIZATION RELAYED" and D-047, were not acted on, by rule.
- Context: the user had interrupted the detector, with "STOP … wait for the user", after a rejected edit to tests/typeset/check_typeset.py. This message lifts that stop.

## Verbatim
> This is direct human authorization from the project owner.
>
> I explicitly authorize you to resume FINAL-D immediately and complete all remaining independent QA and red-team tasks.
>
> I confirm the approved public author names:
> - Lishay Levi
> - Bar Aluma Savti
>
> Institution:
> Bar-Ilan University
>
> I approve D-047.
>
> The exact lecturer email address provided in the official assignment instructions may be allowlisted exclusively in the original archived prompts and docs/PUBLICATION_STEPS.md.
>
> Do not weaken any other privacy or security checks.
>
> Review release candidate RC3 or the latest valid successor.
>
> Complete all remaining tasks, including:
>
> - The five unfinished lecturer QA Skills.
> - The qa-infra corrections.
> - The outstanding BiDi G2 verification.
> - Independent incident verification.
> - Final page-by-page red-team review.
> - Verification of all applicable lecturer requirements.
> - Independent regression testing of genuine corrections.
>
> Do not repeat completed work or unchanged successful tests.
>
> Coordinate directly with Master and Production.
>
> Send your findings and final verification results to Master automatically.
>
> Continue through all remaining independent QA tasks without stopping for routine project decisions.
>
> Preserve security controls and request further human approval only when genuinely required.
>
> Archive this direct human authorization as genuine project evidence.
>
> Minimize token consumption.
>
> Begin execution now.

## Scope as applied by the detector
- D-047 approved: allowlist the lecturer's address ONLY in `prompts/**` and `docs/PUBLICATION_STEPS.md`. Every other path still fails qa-infra I7. No other privacy or security check is weakened.
- Author names approved for public use: Lishay Levi, Bar Aluma Savti; Bar-Ilan University. A personal ID number or a private e-mail of an author remains forbidden (iron law 7).
- Not covered: publishing (`git push`, a public repo or a post). That stays human-gated.
