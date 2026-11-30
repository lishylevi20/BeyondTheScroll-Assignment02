# qa-env001: PASS

mode=dev target=ENV-001 / D-038 generated=2026-11-30T18:45:04+02:00

| Status | Severity | Check | Page | Location | Message | Rule |
|---|---|---|---|---|---|---|
| PASS | BLOCKING | E1-flag |  | scripts/build.ps1 | build.ps1 $latexArgs contains --disable-installer | D-038 |
| PASS | MAJOR | E1-stdin |  | scripts/build.ps1 | every step runs with stdin closed (no prompt) | D-038 |
| PASS | BLOCKING | E1-gates |  | scripts/build.ps1 | preflight before and verify --since after every build | D-038 |
| PASS | MAJOR | E1-provision-logged |  | scripts/tex_env.py | explicit Provision writes evidence/build/provision.log | D-038 |
| PASS | BLOCKING | E2-no-install |  | probe_12many.tex | 12many: lualatex exit 1, install records 93->93, installed afterwards: False | D-038 (prevented) |
| PASS | BLOCKING | E2-no-install |  | probe_aboensis.tex | aboensis: lualatex exit 1, install records 93->93, installed afterwards: False | D-038 (prevented) |
| PASS | BLOCKING | E3-verify-positive |  |  | verify on a log dir with no install: exit 0 | D-038 |
| PASS | BLOCKING | E3-verify-negative |  |  | verify on a planted package-manager install after --since: exit 1 | D-038 |
| PASS | MAJOR | E4-biber-residual |  |  | biber spawned plain kpsewhich 10x (no installer switch exists for it): install via a .bib/biber.conf name owned by an uninstalled package is NOT prevented; build verify runs after biber and fails the build on it: True | D-038 accepted residual |
| PASS | MAJOR | E6-biber-configfile |  | scripts/build.ps1 | biber is called with --configfile config/biber.conf | D-041 |
| PASS | MAJOR | E6-bibresource-preflight |  | scripts/tex_env.py/build.ps1 | a preflight inspects \addbibresource targets | D-041 |
| PASS | BLOCKING | E5-i9-detects |  |  | qa-infra selftest: selftest: PASS (12/12) | D-038 (detected afterwards) |
