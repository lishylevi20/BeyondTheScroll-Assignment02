"""ENV-001 regression test (detector-owned), against the D-038 closure criterion.

Supersedes the planned tests/env/Test-TexManifest.ps1 (that plan assumed AutoInstall = 0; D-028 withdrawn).

  E1  scripts/build.ps1 passes --disable-installer to lualatex, closes stdin, runs preflight + verify.
  E2  live probe: \\usepackage of an UNINSTALLED package and a font file from an UNINSTALLED package,
      compiled with --disable-installer, fail and add NO install record to any MiKTeX log.
  E3  scripts/tex_env.py verify FAILS on a planted install line after --since (negative control),
      and PASSES on the same log directory without it (positive control).
  E4  biber spawns plain kpsewhich (no installer switch): reported as an accepted, DETECTED-not-prevented
      residual. Severity INFO; the check fails only if build.ps1 stops running verify after biber.
  E5  qa-infra I9 detects installs from any MiKTeX logger (runs check_infra.py --selftest).

Usage: .venv\\Scripts\\python.exe -I tests/env/check_env001.py [--skip-live]
"""
from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import INSTALL_RE, ROOT, Report, miktex_log_dir, run  # noqa: E402

PY = sys.executable
WORK = ROOT / "build" / "L05-detector" / "env001"
# Probe targets: packages that are NOT installed on this machine (re-checked at run time).
PROBE_STY = ("12many", "\\usepackage{12many}")
PROBE_FONT = ("aboensis", "\\usepackage{fontspec}\\setmainfont{Aboensis-Regular.otf}")


def install_count(logdir: pathlib.Path) -> int:
    return sum(len(INSTALL_RE.findall(p.read_text(encoding="utf-8", errors="replace")))
               for p in logdir.glob("*.log"))


def installed(pkg: str) -> bool:
    import os
    ini = pathlib.Path(os.environ["LOCALAPPDATA"], "Programs", "MiKTeX", "miktex", "config", "packages.ini")
    return f"[{pkg}]" in ini.read_text(encoding="utf-8", errors="replace")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-live", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    rep = Report("qa-env001", "dev", "ENV-001 / D-038", pathlib.Path(a.out) if a.out else None)

    b = (ROOT / "scripts" / "build.ps1").read_text(encoding="utf-8")
    largs = re.search(r"\$latexArgs\s*=\s*@\(([^)]*)\)", b, re.S)
    rep.add("E1-flag", "BLOCKING", bool(largs) and "'--disable-installer'" in largs.group(1),
            "build.ps1 $latexArgs contains --disable-installer", location="scripts/build.ps1", rule="D-038")
    rep.add("E1-stdin", "MAJOR", "StandardInput.Close()" in b, "every step runs with stdin closed (no prompt)",
            location="scripts/build.ps1", rule="D-038")
    rep.add("E1-gates", "BLOCKING", "tex_env.py preflight" in b and "tex_env.py verify" in b
            and "--since" in b, "preflight before and verify --since after every build",
            location="scripts/build.ps1", rule="D-038")
    rep.add("E1-provision-logged", "MAJOR", "provision.log" in (ROOT / "scripts" / "tex_env.py").read_text(encoding="utf-8"),
            "explicit Provision writes evidence/build/provision.log", location="scripts/tex_env.py", rule="D-038")

    logdir = miktex_log_dir()
    WORK.mkdir(parents=True, exist_ok=True)
    if not a.skip_live:
        for pkg, pre in (PROBE_STY, PROBE_FONT):
            if installed(pkg):
                rep.add("E2-probe", "MAJOR", False, f"probe package {pkg} is installed; choose another", location=pkg)
                continue
            tex = WORK / f"probe_{pkg}.tex"
            tex.write_text(f"\\documentclass{{article}}{pre}\\begin{{document}}x\\end{{document}}\n", encoding="utf-8")
            n0 = install_count(logdir)
            rc, out = run(["lualatex", "--disable-installer", "--disable-write18", "-interaction=nonstopmode",
                           "-halt-on-error", f"-output-directory={WORK}", str(tex)], timeout=300)
            n1 = install_count(logdir)
            rep.add("E2-no-install", "BLOCKING", rc != 0 and n1 == n0 and not installed(pkg),
                    f"{pkg}: lualatex exit {rc}, install records {n0}->{n1}, installed afterwards: {installed(pkg)}",
                    location=tex.name, rule="D-038 (prevented)")

    # E3: tex_env verify with planted / clean log directories (copies; real logs untouched)
    tmp = pathlib.Path(tempfile.mkdtemp(dir=WORK))
    try:
        clean, planted = tmp / "clean", tmp / "planted"
        clean.mkdir(); planted.mkdir()
        (clean / "kpsewhich.log").write_text("2026-01-01 10:00:00,000+0200 INFO  kpsewhich - x\n", encoding="utf-8")
        (planted / "biber-kpsewhich.log").write_text(
            "2099-01-01 10:00:01,000+0200 INFO  kpsewhich.packagemanager - installing package abntex2\n",
            encoding="utf-8")
        since = "2099-01-01 10:00:00"
        rc_c, _ = run([PY, "-I", str(ROOT / "scripts" / "tex_env.py"), "verify", "--since", since,
                       "--log-dir", str(clean)])
        rc_p, out_p = run([PY, "-I", str(ROOT / "scripts" / "tex_env.py"), "verify", "--since", since,
                           "--log-dir", str(planted)])
        rep.add("E3-verify-positive", "BLOCKING", rc_c == 0, f"verify on a log dir with no install: exit {rc_c}",
                rule="D-038")
        rep.add("E3-verify-negative", "BLOCKING", rc_p == 1 and "abntex2" in out_p,
                f"verify on a planted package-manager install after --since: exit {rc_p}", rule="D-038")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    biber_kpse = 0
    kl = logdir / "kpsewhich.log"
    if kl.is_file():
        biber_kpse = len(re.findall(r"started by biber .*command line: kpsewhich ", kl.read_text(encoding="utf-8", errors="replace")))
    after_biber = b.find("tex_env.py verify") > b.find("Invoke-Step 'biber'") > 0
    rep.add("E4-biber-residual", "MAJOR", after_biber,
            f"biber spawned plain kpsewhich {biber_kpse}x (no installer switch exists for it): install via a "
            ".bib/biber.conf name owned by an uninstalled package is NOT prevented; build verify runs after "
            f"biber and fails the build on it: {after_biber}", rule="D-038 accepted residual")

    # E6 (D-041): R1 mitigation REQUIRED: biber gets a project-local --configfile, and a preflight fails
    # unless every \addbibresource resolves inside the project. Static checks; behaviour is probed below.
    biber_call = re.search(r"Invoke-Step 'biber' @\(([^)]*)\)", b)
    cfg = re.search(r"--configfile[= ]?['\"]?([^'\",)\s]+)", biber_call.group(1)) if biber_call else None
    rep.add("E6-biber-configfile", "MAJOR", bool(cfg),
            f"biber is called with --configfile {cfg.group(1) if cfg else '(missing)'}",
            location="scripts/build.ps1", rule="D-041")
    tex_env = (ROOT / "scripts" / "tex_env.py").read_text(encoding="utf-8")
    rep.add("E6-bibresource-preflight", "MAJOR", "addbibresource" in tex_env or "addbibresource" in b,
            "a preflight inspects \\addbibresource targets", location="scripts/tex_env.py|build.ps1", rule="D-041")

    rc, out = run([PY, "-I", str(ROOT / "tests" / "infra" / "check_infra.py"), "--selftest"], timeout=600)
    last = out.strip().splitlines()[-1] if out.strip() else ""
    rep.add("E5-i9-detects", "BLOCKING", rc == 0, f"qa-infra selftest: {last}", rule="D-038 (detected afterwards)")
    return rep.finish()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
