"""qa-cls-version: CLS and module versions vs docs/CLS_CHANGELOG.md head; one master copy; built-with version.

Usage:
  python -I tests/cls-version/check_cls_version.py [--mode dev|release] [--root DIR] [--log build.log ...]
  python -I tests/cls-version/check_cls_version.py --selftest
Requirements: SK-08, DOC-06/TEC-02/TEC-05 (PRD §7 AC), HB-09, HB-15, D-035.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, selftest  # noqa: E402

CLASS = "beyondscroll"
# \ProvidesClass{name}[YYYY/MM/DD vX.Y.Z text]  or  \ProvidesExplClass{name}{date}{version}{text}
PROVIDES_RE = re.compile(
    r"\\Provides(Class|Package|File)\s*\{([^}]+)\}\s*\[\s*(\d{4}[/-]\d{2}[/-]\d{2})\s+v?([0-9][^\s\]]*)")
PROVIDES_EXPL_RE = re.compile(
    r"\\ProvidesExpl(Class|Package|File)\s*\{([^}]+)\}\s*\{(\d{4}[/-]\d{2}[/-]\d{2})\}\s*\{v?([^}]+)\}")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
CHANGELOG_HEAD_RE = re.compile(r"^#{2,3}\s*\[?v?(\d+\.\d+\.\d+[^\]\s]*)\]?\s*(?:[-–—(]\s*)?(\d{4}-\d{2}-\d{2})?", re.M)
LOG_CLASS_RE = re.compile(r"Document Class:\s*" + CLASS + r"\s+(\d{4}/\d{2}/\d{2})\s+v?(\S+)")
SKIP_DIRS = {".git", ".venv", "build", "lecturer-docs", "node_modules"}


def norm_date(d: str) -> str:
    return d.replace("/", "-")


def find_sources(root: pathlib.Path) -> tuple[list[pathlib.Path], list[pathlib.Path]]:
    """Return (master files at root, other copies anywhere else)."""
    master, copies = [], []
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.relative_to(root).parts):
            continue
        if p.is_file() and (p.name == f"{CLASS}.cls" or (p.suffix == ".sty" and p.name.startswith("bsc-"))):
            (master if p.parent == root else copies).append(p)
    return sorted(master), sorted(copies)


def parse_provides(p: pathlib.Path) -> tuple[str, str, str] | None:
    text = p.read_text(encoding="utf-8", errors="replace")
    m = PROVIDES_RE.search(text) or PROVIDES_EXPL_RE.search(text)
    if not m:
        return None
    return m.group(2).strip(), norm_date(m.group(3)), m.group(4).strip()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--log", action="append", default=[], help="LaTeX .log of a document built with the CLS")
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    root = pathlib.Path(a.root).resolve()
    rep = Report("qa-cls-version", a.mode, str(root), pathlib.Path(a.out) if a.out else None)
    release = a.mode == "release"

    master, copies = find_sources(root)
    cls = root / f"{CLASS}.cls"
    if not cls.is_file():
        # Before CLS stage 1 there is nothing to compare: INFO in dev (as qa-infra I1), BLOCKING in release.
        rep.add("V1-class-present", "BLOCKING" if release else "INFO", False,
                f"{CLASS}.cls not found at the repository root (expected before CLS stage 1)",
                rule="DOC-06, TEC-05")
        return rep.finish()
    rep.ok("V1-class-present", f"{CLASS}.cls present; {len(master) - 1} bsc-*.sty module(s) at root")

    rep.add("V2-single-master-copy", "MAJOR", not copies,
            "no forked copies" if not copies else
            "forked copies outside the root: " + ", ".join(str(c.relative_to(root)) for c in copies),
            rule="B ch.15 'one master copy', HB-09")

    versions = {}
    for p in master:
        info = parse_provides(p)
        if not info:
            rep.add("V3-provides", "MAJOR", False, f"no \\Provides… line with [date vX.Y.Z]",
                    location=p.name, rule="HB-09")
            continue
        name, date, ver = info
        versions[p.name] = (date, ver)
        expected = p.stem
        rep.add("V3-provides", "MAJOR", name == expected,
                f"declares '{name}'" + ("" if name == expected else f", file name says '{expected}'"),
                location=p.name, rule="HB-09")
        rep.add("V4-semver", "MAJOR", bool(SEMVER_RE.match(ver)), f"version '{ver}'",
                location=p.name, rule="D-035 / PRD §14 SemVer")
    if not versions:
        return rep.finish()

    cls_date, cls_ver = versions.get(cls.name, (None, None))
    mism = {n: dv for n, dv in versions.items() if dv != (cls_date, cls_ver)}
    rep.add("V5-modules-match-class", "MAJOR", not mism,
            f"all {len(versions)} files at {cls_ver} ({cls_date})" if not mism else
            "differ from the class: " + ", ".join(f"{n} {v} ({d})" for n, (d, v) in mism.items()),
            rule="PRD §7 DOC-06: every \\Provides… version and date equal")

    cl = root / "docs" / "CLS_CHANGELOG.md"
    if not cl.is_file():
        rep.add("V6-changelog", "BLOCKING" if release else "MAJOR", False,
                "docs/CLS_CHANGELOG.md missing", rule="D-035, HB-09")
    else:
        m = CHANGELOG_HEAD_RE.search(cl.read_text(encoding="utf-8"))
        if not m:
            rep.add("V6-changelog", "MAJOR", False, "no '## [X.Y.Z] - YYYY-MM-DD' heading found",
                    location="docs/CLS_CHANGELOG.md", rule="D-035")
        else:
            head_ver, head_date = m.group(1), m.group(2)
            rep.add("V6-changelog-version", "MAJOR", head_ver == cls_ver,
                    f"changelog head {head_ver}, class {cls_ver}", location="docs/CLS_CHANGELOG.md",
                    rule="SK-08, D-035")
            if head_date:
                rep.add("V6-changelog-date", "MINOR", head_date == cls_date,
                        f"changelog head date {head_date}, class date {cls_date}",
                        location="docs/CLS_CHANGELOG.md", rule="SK-08")
    if release:
        major = int(cls_ver.split(".")[0]) if SEMVER_RE.match(cls_ver or "") else 0
        rep.add("V7-frozen", "BLOCKING", major >= 1 and "-" not in cls_ver,
                f"release requires a frozen class >= 1.0.0 without pre-release tag; found {cls_ver}",
                rule="PRD §14 (1.0.0 at freeze)")

    built = []
    for lg in a.log:
        p = pathlib.Path(lg)
        if not p.is_file():
            rep.add("V8-built-with", "MAJOR", False, f"log not found: {lg}")
            continue
        m = LOG_CLASS_RE.search(p.read_text(encoding="utf-8", errors="replace"))
        if not m:
            rep.add("V8-built-with", "MAJOR", False, f"{p.name}: no 'Document Class: {CLASS}' line",
                    location=p.name, rule="HB-15")
            continue
        d, v = norm_date(m.group(1)), m.group(2)
        built.append((p.name, v))
        rep.add("V8-built-with", "MAJOR", (d, v) == (cls_date, cls_ver),
                f"{p.name} built with {v} ({d}); source is {cls_ver} ({cls_date})",
                location=p.name, rule="stale build / HB-15")
    if len(built) >= 2:
        same = len({v for _, v in built}) == 1
        rep.add("V9-same-class-all-docs", "MAJOR", same,
                "documents built with: " + ", ".join(f"{n}={v}" for n, v in built),
                rule="HB-15: two document types compile from one template")
    return rep.finish()


# ---------------------------------------------------------------- self-test
def _fixture(base: pathlib.Path, name: str, cls_v="0.1.0", sty_v="0.1.0", cl_v="0.1.0",
             date="2026/11/30", copy=False, log_v=None) -> list[str]:
    import shutil
    r = base / name
    if r.exists():
        shutil.rmtree(r)
    (r / "docs").mkdir(parents=True)
    (r / f"{CLASS}.cls").write_text(
        f"\\NeedsTeXFormat{{LaTeX2e}}\n\\ProvidesClass{{{CLASS}}}[{date} v{cls_v} Beyond the Scroll]\n", encoding="utf-8")
    (r / "bsc-colors.sty").write_text(
        f"\\ProvidesPackage{{bsc-colors}}[{date} v{sty_v} colours]\n", encoding="utf-8")
    (r / "docs" / "CLS_CHANGELOG.md").write_text(
        f"# CLS changelog\n\n## [{cl_v}] - {date.replace('/', '-')}\n- stage 1\n", encoding="utf-8")
    if copy:
        (r / "tests").mkdir()
        (r / "tests" / f"{CLASS}.cls").write_text("% fork\n", encoding="utf-8")
    args = ["--root", str(r), "--out", str(base / "out" / name)]
    if log_v:
        (r / "main.log").write_text(f"Document Class: {CLASS} {date} v{log_v} Beyond the Scroll\n", encoding="utf-8")
        args += ["--log", str(r / "main.log")]
    return args


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-cls-version"
    base.mkdir(parents=True, exist_ok=True)
    s = pathlib.Path(__file__).resolve()
    cases = [
        ("clean passes", _fixture(base, "clean", log_v="0.1.0"), 0),
        ("class != changelog fails", _fixture(base, "cl-mismatch", cl_v="0.2.0"), 1, "V6"),
        ("module != class fails", _fixture(base, "sty-mismatch", sty_v="0.0.9"), 1, "V5"),
        ("forked copy fails", _fixture(base, "fork", copy=True), 1, "V2"),
        ("non-semver fails", _fixture(base, "semver", cls_v="1.0", sty_v="1.0", cl_v="1.0"), 1, "V4"),
        ("stale build log fails", _fixture(base, "stale", log_v="0.0.9"), 1, "V8"),
        ("release with 0.x fails", _fixture(base, "rel0", log_v="0.1.0") + ["--mode", "release"], 1, "V7"),
        ("release 1.0.0 passes", _fixture(base, "rel1", "1.0.0", "1.0.0", "1.0.0", log_v="1.0.0")
         + ["--mode", "release"], 0),
    ]
    return selftest(cases, s)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
