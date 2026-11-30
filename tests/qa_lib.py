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


def strip_tex_comments(text: str) -> str:
    """Remove TeX comments (unescaped %) line by line, keeping line count."""
    return "\n".join(re.split(r"(?<!\\)%", l, 1)[0] for l in text.splitlines())


def tex_args(text: str, pos: int, n: int) -> tuple[list[str], int] | None:
    """Read n brace-delimited arguments starting at text[pos] (skipping whitespace and one optional [..]).
    Returns (args, end position) or None if malformed."""
    args = []
    i = pos
    while len(args) < n:
        while i < len(text) and text[i] in " \t\n":
            i += 1
        if i < len(text) and text[i] == "[" and not args:
            depth = 0
            while i < len(text):
                depth += text[i] == "["
                depth -= text[i] == "]"
                i += 1
                if depth == 0:
                    break
            continue
        if i >= len(text) or text[i] != "{":
            return None
        depth, start = 0, i
        while i < len(text):
            if text[i] == "\\":
                i += 2
                continue
            depth += text[i] == "{"
            depth -= text[i] == "}"
            i += 1
            if depth == 0:
                break
        args.append(text[start + 1:i - 1])
    return args, i


def find_cmd(text: str, name: str, n: int) -> list[tuple[int, list[str], int]]:
    """All occurrences of \\name (or \\begin{name}) with n args: [(line, args, end)]."""
    out = []
    rx = re.compile(r"\\begin\{" + re.escape(name) + r"\}" if not name.startswith("\\") else re.escape(name) + r"(?![A-Za-z@])")
    for m in rx.finditer(text):
        got = tex_args(text, m.end(), n)
        line = text.count("\n", 0, m.start()) + 1
        out.append((line, got[0] if got else None, got[1] if got else m.end()))
    return out


def tex_sources(root: pathlib.Path, dirs=("chapters", "frontmatter"), extra=("main.tex",)) -> list[pathlib.Path]:
    files = [root / e for e in extra if (root / e).is_file()]
    for d in dirs:
        files += sorted((root / d).glob("*.tex"))
    return files


def included_tex(root: pathlib.Path, main: str = "main.tex") -> list[pathlib.Path]:
    """main.tex plus every file it \\input/\\include/\\subfile's, recursively (comments ignored)."""
    seen, order = set(), []

    def visit(p: pathlib.Path):
        if p in seen or not p.is_file():
            return
        seen.add(p)
        order.append(p)
        for m in re.finditer(r"\\(?:input|include|subfile)\{([^}]+)\}", strip_tex_comments(p.read_text(encoding="utf-8", errors="replace"))):
            name = m.group(1).strip()
            cand = root / name
            visit(cand if cand.suffix == ".tex" else cand.with_suffix(".tex"))
    visit(root / main)
    return order


def referenced_labels(texts: list[str]) -> set[str]:
    refs = set()
    for t in texts:
        for m in re.finditer(r"\\(?:ref|autoref|cref|Cref|pageref|nameref|eqref)\*?\{([^}]+)\}", t):
            refs.update(x.strip() for x in m.group(1).split(","))
    return refs


# Matches every MiKTeX install record, whatever the logger: "kpsewhich - installing package X triggered by …",
# "miktex.packagemanager - installing package X" (explicit `miktex packages install`, mpm, console) and
# "<engine>.packagemanager - installing package X". The capitalised "Installing package X..." progress line
# is deliberately not matched (case-sensitive) to avoid double counting. Fix of detector defect QA-I9-01:
# the first version required "triggered by" and missed non-kpsewhich install records.
INSTALL_RE = re.compile(r"^(\S+ \S+)\S*\s+INFO\s+\S+ - installing package (\S+)", re.M)
