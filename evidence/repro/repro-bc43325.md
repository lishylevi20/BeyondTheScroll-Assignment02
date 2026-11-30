# Reproducibility record

Revision: `bc43325aaa133921caea871377705c7a3ea6dcd7`. Uncommitted paths in the working tree at the time (not part of the clones): 1.
Two clones in different folders, each built by its own `scripts/build.ps1`; figures were regenerated from data in each clone.

| Document | Field | Clone 1 | Clone 2 | Equal |
|---|---|---|---|---|
| main.tex | sha256 | 34c6bbd49bd8598e5377edd4832fd4974ad58a2cfdb370c27ce3f414d0cc8149 | 34c6bbd49bd8598e5377edd4832fd4974ad58a2cfdb370c27ce3f414d0cc8149 | yes |
| main.tex | pages | 25 | 25 | yes |
| main.tex | text | d10df3329a4d677d849505bd079d62ff4057efa7378dd18592ea0b29ebcaccc7 | d10df3329a4d677d849505bd079d62ff4057efa7378dd18592ea0b29ebcaccc7 | yes |
| main.tex | pixels | ed20e10ff5930b9cdca28d76fdc64101e995135d7c3affaa2475890fcfd3d649 | ed20e10ff5930b9cdca28d76fdc64101e995135d7c3affaa2475890fcfd3d649 | yes |
| main.tex | bbl | ff470b6d59006cb976f814b5da2662ef9ed9f1616f46e7b199925965e216ee8f | ff470b6d59006cb976f814b5da2662ef9ed9f1616f46e7b199925965e216ee8f | yes |
| supplementary/bidi-validation.tex | sha256 | ced94a462f60146652355d15eb6f6fc9aac3e34a3dbe0cb8d10b00a72e47129c | ced94a462f60146652355d15eb6f6fc9aac3e34a3dbe0cb8d10b00a72e47129c | yes |
| supplementary/bidi-validation.tex | pages | 10 | 10 | yes |
| supplementary/bidi-validation.tex | text | e893728f684d640906be0752df5b7b86b249e1123a519b1762d5f90a73b953e4 | e893728f684d640906be0752df5b7b86b249e1123a519b1762d5f90a73b953e4 | yes |
| supplementary/bidi-validation.tex | pixels | 8faed55eb77a8ea9d88b86872701cf7ccb0cf0757f670530510aaac70b583a14 | 8faed55eb77a8ea9d88b86872701cf7ccb0cf0757f670530510aaac70b583a14 | yes |
| supplementary/bidi-validation.tex | bbl | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | yes |

Figure files equal between clones: yes. Tracked figure files changed by regeneration: 0 and 0.

Result: IDENTICAL.

## Notes (L05-production)
- Binding T-705 run on the RC5 commit; supersedes repro-43eebaa.md (RC4) for the release.
- Both clone hashes equal the files in release/: report 34c6bbd4...8149, bidi-validation ced94a46...129c (Get-FileHash after the run; no change under release/).
- The one uncommitted path at the time was evidence/agents/logs/L05-production.md (a message log, not a build input).
- bbl `e3b0c442...b855` for the validation document is the SHA-256 of an empty file: it cites nothing.
- Same machine, same MiKTeX tree and Python environment. Not tested: another machine or user account, or a checkout with other Git settings.
