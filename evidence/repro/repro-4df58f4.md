# Reproducibility record

Revision: `4df58f4877461fe3a66394f02fc06ddc12494205`. Uncommitted paths in the working tree at the time (not part of the clones): 0.
Two clones in different folders, each built by its own `scripts/build.ps1`; figures were regenerated from data in each clone.

| Document | Field | Clone 1 | Clone 2 | Equal |
|---|---|---|---|---|
| main.tex | sha256 | 3ce400a401fc3cd043974be13d72b089d2e4835dfde3745facd627b2e129bc27 | 3ce400a401fc3cd043974be13d72b089d2e4835dfde3745facd627b2e129bc27 | yes |
| main.tex | pages | 25 | 25 | yes |
| main.tex | text | 1c9746af012e1f830c5eb362c928a3d24dd5e389224f40b448b6d12aae19e112 | 1c9746af012e1f830c5eb362c928a3d24dd5e389224f40b448b6d12aae19e112 | yes |
| main.tex | pixels | 986f4e1e8cce23a9c24a2c3cc2614a337eb22ad2db0e0c38117bbff2106ae30d | 986f4e1e8cce23a9c24a2c3cc2614a337eb22ad2db0e0c38117bbff2106ae30d | yes |
| main.tex | bbl | ff470b6d59006cb976f814b5da2662ef9ed9f1616f46e7b199925965e216ee8f | ff470b6d59006cb976f814b5da2662ef9ed9f1616f46e7b199925965e216ee8f | yes |
| supplementary/bidi-validation.tex | sha256 | a6176d4882160153238829d95d4324c9b52a99b21e478501f744e38194343331 | a6176d4882160153238829d95d4324c9b52a99b21e478501f744e38194343331 | yes |
| supplementary/bidi-validation.tex | pages | 29 | 29 | yes |
| supplementary/bidi-validation.tex | text | e92f6a4848da8b6077f3f0980f55a0cb3f0a821a120d96ffda4b0167d47291ea | e92f6a4848da8b6077f3f0980f55a0cb3f0a821a120d96ffda4b0167d47291ea | yes |
| supplementary/bidi-validation.tex | pixels | fa3dba69e7ae4de776c91d3baf33fcffc067021420b731b68f44d3f659fe2e3a | fa3dba69e7ae4de776c91d3baf33fcffc067021420b731b68f44d3f659fe2e3a | yes |
| supplementary/bidi-validation.tex | bbl | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | yes |

Figure files equal between clones: yes. Tracked figure files changed by regeneration: 0 and 0.

Result: IDENTICAL.

## Notes (L05-production)
- Both clone hashes equal the committed release files: release/Beyond_the_Scroll_Final_Report.pdf = 3ce400a4...bc27, release/bidi-validation.pdf = a6176d48...3331 (Get-FileHash after the run).
- bbl `e3b0c442...b855` for the validation document is the SHA-256 of an empty file: it cites nothing.
- Same machine, same MiKTeX tree and Python environment. Not tested: another machine or a checkout with other Git settings.
- Binding for T-705 only if the detector's review requires no source change.
