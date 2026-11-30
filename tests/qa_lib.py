"""Shared helpers for the L05 QA Skills (detector-owned).

Every Skill script:
  * collects findings with a severity (BLOCKING / MAJOR / MINOR / INFO);
  * writes qa/out/<skill>/report.json and report.md (regenerable, git-ignored);
  * exits 0 = PASS (no failed BLOCKING/MAJOR check), 1 = FAIL, 2 = could not run.
A failed MINOR check is reported as WARN and does not fail the Skill.

Scripts are run as  .venv\\Scripts\\python.exe -I tests/<x>/check_<x>.py ...
(-I isolates; each script inserts tests/ into sys.path explicitly).
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import pathlib
import re
import subprocess
import sys
from dataclasses import asdict, dataclass, field

ROOT = pathlib.Path(__file__).resolve().parents[1]
for _s in (sys.stdout, sys.stderr):  # Windows consoles default to cp1252; findings contain ≥, Hebrew, etc.
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
SEVERITIES = ("BLOCKING", "MAJOR", "MINOR", "INFO")
FAILING = ("BLOCKING", "MAJOR")


@dataclass
class Finding:
    check: str
    severity: str
    ok: bool
    message: str
    page: int | None = None
    location: str | None = None
    rule: str | None = None

    @property
    def status(self) -> str:
        if self.ok:
            return "PASS"
        if self.severity in FAILING:
            return "FAIL"
        return "WARN" if self.severity == "MINOR" else "INFO"


@dataclass
class Report:
    skill: str
    mode: str = "dev"
    target: str = ""
    out_dir: pathlib.Path | None = None
    findings: list[Finding] = field(default_factory=list)

    def add(self, check: str, severity: str, ok: bool, message: str, **kw) -> Finding:
        assert severity in SEVERITIES, severity
        f = Finding(check, severity, ok, message, **kw)
        self.findings.append(f)
        return f

    def ok(self, check: str, message: str, **kw) -> Finding:
        return self.add(check, "INFO", True, message, **kw)

    @property
    def failed(self) -> list[Finding]:
        return [f for f in self.findings if f.status == "FAIL"]

    def finish(self, quiet: bool = False) -> int:
        verdict = "FAIL" if self.failed else "PASS"
        out = self.out_dir or (ROOT / "qa" / "out" / self.skill)
        out.mkdir(parents=True, exist_ok=True)
        stamp = _dt.datetime.now().astimezone().isoformat(timespec="seconds")
        data = {
            "skill": self.skill, "mode": self.mode, "target": self.target,
            "verdict": verdict, "generated": stamp,
            "counts": {s: sum(1 for f in self.findings if f.status == s)
                       for s in ("PASS", "FAIL", "WARN", "INFO")},
            "findings": [asdict(f) | {"status": f.status} for f in self.findings],
        }
        (out / "report.json").write_text(json.dumps(data, indent=2, ensure_ascii=False),
                                         encoding="utf-8")
        lines = [f"# {self.skill}: {verdict}", "",
                 f"mode={self.mode} target={self.target} generated={stamp}", "",
                 "| Status | Severity | Check | Page | Location | Message | Rule |",
                 "|---|---|---|---|---|---|---|"]
        order = {"FAIL": 0, "WARN": 1, "INFO": 2, "PASS": 3}
        for f in sorted(self.findings, key=lambda f: order[f.status]):
            msg = f.message.replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {f.status} | {f.severity} | {f.check} | {f.page or ''} | "
                         f"{(f.location or '').replace('|', '/')} | {msg} | {f.rule or ''} |")
        (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        if not quiet:
            for f in self.findings:
                if f.status in ("FAIL", "WARN"):
                    where = f" p.{f.page}" if f.page else ""
                    loc = f" [{f.location}]" if f.location else ""
                    print(f"{f.status} {f.severity:8} {f.check}{where}{loc}: {f.message}")
            c = data["counts"]
            print(f"{self.skill}: {verdict} (pass={c['PASS']} fail={c['FAIL']} "
                  f"warn={c['WARN']} info={c['INFO']}) -> {out / 'report.md'}")
        return 1 if self.failed else 0


def run(cmd: list[str], cwd: pathlib.Path | None = None, timeout: int = 120) -> tuple[int, str]:
    """Run a command without a shell; return (exit code, stdout+stderr)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env,
                       encoding="utf-8", errors="replace", timeout=timeout)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def git_files(root: pathlib.Path, *args: str) -> list[str]:
    rc, out = run(["git", "-c", "core.quotepath=off", "ls-files", *args], cwd=root)
    if rc != 0:
        raise RuntimeError(f"git ls-files failed in {root}: {out.strip()}")
    return [l for l in out.splitlines() if l.strip()]


def is_text_file(path: pathlib.Path, limit: int = 4096) -> bool:
    try:
        with open(path, "rb") as fh:
            chunk = fh.read(limit)
    except OSError:
        return False
    return b"\x00" not in chunk


def selftest(cases: list[tuple], script: pathlib.Path) -> int:
    """Run `script` for each case (name, args, expected_exit[, expected_failing_check_prefix]).

    A case passes only if the exit code matches AND the run finished normally (a report line was
    printed, no traceback) AND, when given, a FAIL line names the expected check. This prevents a
    crash from counting as a "detected" planted defect.
    """
    bad = 0
    for case in cases:
        name, args, expected = case[:3]
        want_check = case[3] if len(case) > 3 else None
        rc, out = run([sys.executable, "-I", str(script), *args], timeout=600)
        finished = "Traceback" not in out and re.search(r"^qa-[\w-]+: (PASS|FAIL) ", out, re.M) is not None
        named = want_check is None or re.search(rf"^FAIL \S+\s+{re.escape(want_check)}", out, re.M) is not None
        good = rc == expected and finished and named
        bad += not good
        why = "" if good else (" [crashed]" if not finished else (" [expected check not reported]" if not named else ""))
        tail = out.strip().splitlines()[-1] if out.strip() else ""
        print(f"{'PASS' if good else 'FAIL'} selftest '{name}': exit {rc} "
              f"(expected {expected}{', ' + want_check if want_check else ''}){why} {tail[:140]}")
    print(f"selftest: {'PASS' if not bad else 'FAIL'} ({len(cases) - bad}/{len(cases)})")
    return 1 if bad else 0


def miktex_log_dir() -> pathlib.Path:
    return pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "MiKTeX" / "miktex" / "log"


# Matches every MiKTeX install record, whatever the logger: "kpsewhich - installing package X triggered by …",
# "miktex.packagemanager - installing package X" (explicit `miktex packages install`, mpm, console) and
# "<engine>.packagemanager - installing package X". The capitalised "Installing package X..." progress line
# is deliberately not matched (case-sensitive) to avoid double counting. Fix of detector defect QA-I9-01:
# the first version required "triggered by" and missed non-kpsewhich install records.
INSTALL_RE = re.compile(r"^(\S+ \S+)\S*\s+INFO\s+\S+ - installing package (\S+)", re.M)
