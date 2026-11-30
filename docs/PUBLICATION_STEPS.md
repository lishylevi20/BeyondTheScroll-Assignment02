# Publication and access steps (G8, T-710): human-gated

Nothing in this file has been executed. Each step requires explicit approval from the human owner in the master session (CLAUDE.md iron law 8).

## Preconditions
1. The final release commit exists locally, and the detector's compliance report has no FAIL on an [M] item that could be fixed.
2. The human has reviewed `release/Beyond_the_Scroll_Final_Report.pdf` and `release/bidi-validation.pdf`.
3. The human confirms (a) that the lecturer's access address in the prompt archive is the one from the official assignment instructions, and (b) that keeping it in the public prompt archive is acceptable (D-043/D-047). Otherwise publish a redacted prompt copy.
4. Genuine README screenshots are added (see below) or knowingly omitted.

## Steps (run by the human, or by master after explicit approval)
```powershell
gh auth status                                   # account: lishylevi20
gh repo create beyond-the-scroll --public --source . --remote origin --description "Beyond the Scroll - BIU Generative AI Assignment 02"
git push -u origin main
gh repo view --web                               # check README, images and PDFs render
```
Access (pair submission, lecturer access):
```powershell
# Second contributor: the GitHub handle must come from Bar Aluma Savti; it is not known to the project
gh api -X PUT repos/lishylevi20/beyond-the-scroll/collaborators/<HANDLE-OF-SECOND-CONTRIBUTOR> -f permission=push
```
- **Lecturer:** use the lecturer's stated access address, as given verbatim in `prompts/FINAL-master-execution.md` §18 (not repeated here; D-043/D-047). A public repository is readable without an invitation. If the lecturer must be a collaborator, invite the GitHub account linked to that address through Settings → Collaborators. GitHub accepts an e-mail there and sends the invitation.
- **Verification:** (1) open the repository URL in a signed-out browser window and confirm the README, both PDFs and the images load; (2) `gh api repos/lishylevi20/beyond-the-scroll/collaborators --jq '.[].login'` lists the second contributor after acceptance; (3) a fresh `git clone` followed by `pwsh scripts/build.ps1` reproduces the release hash (evidence/repro/).
- Record the outcome in `docs/PROJECT_STATE.md`. Only then may access be described as verified.

## Screenshots still needed (human, genuine captures only)
| File | Content | README location |
|---|---|---|
| `evidence/screenshots/01-four-tabs.png` | Windows Terminal tab bar with L05-master, L05-research, L05-production, L05-detector | "How it was built" |
| `evidence/screenshots/02-task-done.png` | A peer tab showing a received `[TASK]` and its `[DONE]` reply | "How it was built" |
| `evidence/screenshots/03-detector-verify.png` | The L05-detector tab showing a VERIFY verdict | "Detector → Fixer → Detector" |
| `evidence/screenshots/04-master-inbox.png` | The master tab receiving `[DONE]` messages | "How it was built" |
