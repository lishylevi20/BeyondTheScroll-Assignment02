# Reproducibility record

Revision: `b53d72724784e8bb683311fe1e0af80b7f65d551`. Uncommitted paths in the working tree at the time (not part of the clones): 1.
Two clones in different folders, each built by its own `scripts/build.ps1`; figures were regenerated from data in each clone.

| Document | Field | Clone 1 | Clone 2 | Equal |
|---|---|---|---|---|
| main.tex | sha256 | 341798e89f0e7cce5310ed19a1d2663249c71c413bbd87199ad35736ff1c33b3 | 341798e89f0e7cce5310ed19a1d2663249c71c413bbd87199ad35736ff1c33b3 | yes |
| main.tex | pages | 24 | 24 | yes |
| main.tex | text | 040b1c2ac94aa262095e39f3b82d8268b943ed2f8b8a7055621ca78eb2089989 | 040b1c2ac94aa262095e39f3b82d8268b943ed2f8b8a7055621ca78eb2089989 | yes |
| main.tex | pixels | 5ddbfa346b483d792f1b9ddf7f045bc1d33d32ddcad9d056f48545bd8e74909e | 5ddbfa346b483d792f1b9ddf7f045bc1d33d32ddcad9d056f48545bd8e74909e | yes |
| main.tex | bbl | c8ee3bd29a2d42ae2f544b15c3a6c15d900d6b334561dd6be56182f80cd6ba15 | c8ee3bd29a2d42ae2f544b15c3a6c15d900d6b334561dd6be56182f80cd6ba15 | yes |

Figure files equal between clones: yes. Tracked figure files changed by regeneration: 2 and 2.

Result: IDENTICAL.

## Notes (L05-production)
- Dry run only; the binding T-705 run is on the release commit.
- "Tracked figure files changed by regeneration: 2" = figures/cover-art.tex and figures/manifest.json differ only in line endings: this machine has core.autocrlf=true, the generators write LF, and `git diff --stat` shows no content change (checked in a separate probe clone).
- Not tested: a checkout with core.autocrlf=false, or a second machine.
