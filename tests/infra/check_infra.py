"""qa-infra: project structure, git tracking, repository privacy, placeholders, TeX package provenance.

Usage:
  python -I tests/infra/check_infra.py [--mode dev|release] [--root DIR] [--miktex-log-dir DIR]
  python -I tests/infra/check_infra.py --selftest
Requirements: SK-07, TEC-03..09, SUB-02..05, WF-05, REP-P3 (ENV-001), D-032, D-036, PRD §21 (RT-21).
"""
from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import INSTALL_RE, ROOT, Report, git_files, is_text_file, miktex_log_dir, run, selftest  # noqa: E402

SKILLS = ["qa-super", "qa-bidi", "qa-table", "qa-code", "qa-img", "qa-typeset", "qa-infra", "qa-cls-version"]
ALWAYS = ["PRD.md", "PLAN.md", "TODO.md", "CLAUDE.md", ".gitignore", "requirements.txt"]
PRODUCT = ["README.md", "main.tex", "beyondscroll.cls", "references.bib",
           "docs/SKILLS_INVENTORY.md", "docs/CLS_CHANGELOG.md", "config/tex-packages.txt",
           "config/page-budget.json"]
PRODUCT_DIRS = ["chapters", "frontmatter"]
FORBIDDEN = [r"^lecturer-docs/", r"^\.venv/", r"^build/", r"(^|/)\.claude/settings\.local\.json$",
             r"(^|/)\.env(\..*)?$", r"\.(pem|key|pfx|p12)$"]

# Patterns are assembled from parts so this file never matches its own scan.
SECRET_PATTERNS = {
    "token-assignment": re.compile(r"_TOKEN\s*[=:]\s*(?!<redacted>)[A-Za-z0-9+/_\-.]{12,}"),
    "github-token": re.compile(r"\b(?:gh" + r"[pousr]_[A-Za-z0-9]{20,}|github_" + r"pat_[A-Za-z0-9_]{20,})"),
    "anthropic-key": re.compile(r"\bsk-" + r"ant-[A-Za-z0-9_\-]{20,}"),
    "private-key-block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE " + r"KEY-----"),
}
EMAIL_RE = re.compile(r"(?<![\w.+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
PLACEHOLDER_RE = re.compile(r"\\bsPlaceholder\s*\{")
PLACEHOLDER_DEF_RE = re.compile(r"\\(?:newcommand|renewcommand|providecommand|NewDocumentCommand|DeclareRobustCommand)\s*\{?\\bsPlaceholder")


def load_allowlist(root: pathlib.Path) -> set[str]:
    p = root / "tests" / "infra" / "email_allowlist.txt"
    if not p.exists():
        p = ROOT / "tests" / "infra" / "email_allowlist.txt"
    if not p.exists():
        return set()
    return {l.split("#")[0].strip().lower() for l in p.read_text(encoding="utf-8").splitlines()
            if l.split("#")[0].strip()}


def load_scoped(root: pathlib.Path) -> list[tuple[str, list[str], bool]]:
    """D-047 scoped allowlist: "[pending ]sha256:<hex> <glob> [<glob> ...]  # reason".

    Only the SHA-256 of the lower-cased address is stored, so no address is copied into another tracked
    file. An entry allows the address ONLY in paths matching its globs; "pending" entries are inactive.
    """
    p = root / "tests" / "infra" / "email_allowlist_scoped.txt"
    if not p.exists():
        p = ROOT / "tests" / "infra" / "email_allowlist_scoped.txt"
    out = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            parts = line.split("#", 1)[0].split()
            if not parts:
                continue
            active = parts[0] != "pending"
            if not active:
                parts = parts[1:]
            if parts and parts[0].startswith("sha256:") and len(parts) > 1:
                out.append((parts[0][7:].lower(), parts[1:], active))
    return out


def scoped_status(addr: str, rel: str, scoped) -> str | None:
    import fnmatch
    import hashlib
    h = hashlib.sha256(addr.encode()).hexdigest()
    for hx, globs, active in scoped:
        if hx == h and any(fnmatch.fnmatch(rel, g) for g in globs):
            return "allowed" if active else "pending"
    return None


def check_structure(rep: Report, root: pathlib.Path, release: bool) -> None:
    for rel in ALWAYS:
        p = root / rel
        rep.add("I1-required-file", "MAJOR", p.is_file(), f"{rel} {'present' if p.is_file() else 'MISSING'}",
                location=rel, rule="TEC-06..08, A p.3")
    for rel in PRODUCT:
        p = root / rel
        if p.is_file():
            rep.ok("I1-product-file", f"{rel} present", location=rel)
        else:
            rep.add("I1-product-file", "BLOCKING" if release else "INFO", False,
                    f"{rel} not present" + ("" if release else " (allowed before its TODO task)"),
                    location=rel, rule="TEC-03..09, SUB-02..05")
    for rel in PRODUCT_DIRS:
        p = root / rel
        have = p.is_dir() and any(p.glob("*.tex"))
        rep.add("I2-product-dir", "BLOCKING" if release else "INFO", have,
                f"{rel}/ {'contains .tex files' if have else 'missing or empty'}", location=rel, rule="TEC-04")


def check_skills(rep: Report, root: pathlib.Path, release: bool) -> None:
    for s in SKILLS:
        p = root / ".claude" / "skills" / s / "SKILL.md"
        if not p.is_file():
            rep.add("I3-skill", "BLOCKING" if release else "INFO", False,
                    f"{s} SKILL.md missing" + ("" if release else " (allowed before its TODO task)"),
                    location=str(p.relative_to(root)), rule="SK-00, WF-02")
            continue
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        name = re.search(r"^name:\s*(\S+)", m.group(1), re.M) if m else None
        desc = re.search(r"^description:\s*\S", m.group(1), re.M) if m else None
        good = bool(m and name and name.group(1) == s and desc)
        rep.add("I3-skill", "MAJOR", good,
                f"{s}: frontmatter {'valid' if good else 'invalid (needs name == directory and description)'}",
                location=str(p.relative_to(root)), rule="SK-00")


def check_tracking(rep: Report, root: pathlib.Path, release: bool) -> list[str]:
    tracked = git_files(root)
    ignored_tracked = git_files(root, "-ci", "--exclude-standard")
    rep.add("I4-tracked-but-ignored", "MAJOR", not ignored_tracked,
            f"{len(ignored_tracked)} tracked file(s) match .gitignore" +
            (f": {', '.join(ignored_tracked[:10])}" if ignored_tracked else ""), rule="WF-05, CLAUDE.md privacy")
    bad = [f for f in tracked if any(re.search(p, f) for p in FORBIDDEN)]
    rep.add("I5-forbidden-tracked", "BLOCKING", not bad,
            f"{len(bad)} forbidden path(s) tracked" + (f": {', '.join(bad[:10])}" if bad else ""),
            rule="iron law 7; lecturer copyright")
    probe = root / "evidence" / "qa" / "__probe__.png"
    rc, _ = run(["git", "check-ignore", "-q", str(probe.relative_to(root))], cwd=root)
    rep.add("I6-evidence-not-ignored", "MAJOR", rc != 0,
            "evidence/qa/*.png is " + ("ignored by .gitignore" if rc == 0 else "trackable"),
            rule="brief §14 (evidence must not be excluded)")
    if release:
        pdfs = [f for f in tracked if f.startswith("release/") and f.endswith(".pdf")]
        rep.add("I6-release-pdf", "BLOCKING", bool(pdfs),
                f"tracked release PDFs: {pdfs or 'none'}", rule="SUB-04, WF-05")
    return tracked


def check_privacy(rep: Report, root: pathlib.Path, tracked: list[str]) -> None:
    allow = load_allowlist(root)
    scoped = load_scoped(root)
    rc, out = run(["git", "-c", "core.quotepath=off", "ls-files", "--others", "--exclude-standard"], cwd=root)
    candidates = sorted(set(tracked) | set(l for l in out.splitlines() if l.strip()))
    hits = 0
    scanned = 0
    for rel in candidates:
        p = root / rel
        if not p.is_file() or p.stat().st_size > 5_000_000 or not is_text_file(p):
            continue
        scanned += 1
        text = p.read_text(encoding="utf-8", errors="replace")
        for name, rx in SECRET_PATTERNS.items():
            for m in rx.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                hits += 1
                rep.add("I7-privacy-secret", "BLOCKING", False,
                        f"{name} pattern at line {line} (value not printed)", location=f"{rel}:{line}",
                        rule="iron law 7, PRD §21")
        for m in EMAIL_RE.finditer(text):
            addr = m.group(0).lower()
            if addr in allow:
                continue
            st = scoped_status(addr, rel.replace("\\", "/"), scoped)
            if st == "allowed":
                continue
            line = text.count("\n", 0, m.start()) + 1
            hits += 1
            masked = addr[0] + "***@" + addr.split("@", 1)[1]
            rep.add("I7-privacy-email", "BLOCKING", False,
                    f"e-mail address not on the allowlist: {masked}"
                    + (" (matches a PENDING scoped entry: awaits human confirmation)" if st == "pending" else ""),
                    location=f"{rel}:{line}", rule="iron law 7, PRD §21, D-047")
    if not hits:
        rep.ok("I7-privacy", f"0 secrets / non-allowlisted e-mails in {scanned} text files")


def check_placeholders(rep: Report, root: pathlib.Path, tracked: list[str], release: bool) -> None:
    found = []
    files = set(f for f in tracked if f.endswith((".tex", ".cls", ".sty")))
    if (root / "config" / "metadata.tex").is_file():
        files.add("config/metadata.tex")
    for rel in sorted(files):
        p = root / rel
        if not p.is_file():
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            code = line.split("%", 1)[0]
            if PLACEHOLDER_RE.search(code) and not PLACEHOLDER_DEF_RE.search(code):
                found.append(f"{rel}:{i}")
    if not found:
        rep.ok("I8-placeholders", "no \\bsPlaceholder in use")
    else:
        rep.add("I8-placeholders", "BLOCKING" if release else "INFO", False,
                f"{len(found)} placeholder(s) still in use: {', '.join(found[:8])}",
                rule="D-036 (release requires real metadata)")


def read_manifest(path: pathlib.Path) -> set[str]:
    names = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            names.add(re.split(r"[\s,;=]", line, 1)[0].lower())
    return names


def check_tex_packages(rep: Report, root: pathlib.Path, logdir: pathlib.Path, release: bool) -> None:
    manifest = root / "config" / "tex-packages.txt"
    cls_exists = (root / "beyondscroll.cls").is_file()
    installs = []
    if logdir.is_dir():
        for log in sorted(logdir.glob("*.log")):
            for m in INSTALL_RE.finditer(log.read_text(encoding="utf-8", errors="replace")):
                installs.append((m.group(1), m.group(2).lower(), log.name))
    rep.ok("I9-install-log", f"{len(installs)} 'installing package' event(s) in {logdir}")
    if not manifest.is_file():
        sev = "BLOCKING" if release else ("MAJOR" if cls_exists else "INFO")
        rep.add("I9-tex-manifest", sev, False,
                "config/tex-packages.txt missing" + ("" if cls_exists or release else " (allowed before T-403)"),
                location="config/tex-packages.txt", rule="REP-P3, ENV-001, D-032")
        return
    listed = read_manifest(manifest)
    unlisted = sorted({pkg for _, pkg, _ in installs if pkg not in listed})
    rep.add("I9-unlisted-install", "BLOCKING" if release else "MAJOR", not unlisted,
            f"{len(unlisted)} installed package(s) (auto or explicit) missing from tex-packages.txt"
            + (f": {', '.join(unlisted)}" if unlisted else f" ({len(listed)} listed)"),
            location="config/tex-packages.txt", rule="REP-P3, D-032")
    if release:
        rc, iso = run(["git", "log", "-1", "--format=%ci", "--", "config/tex-packages.txt"], cwd=root)
        cutoff = iso.strip()[:19]
        late = [f"{t} {p}" for t, p, _ in installs if cutoff and t[:19] > cutoff]
        rep.add("I9-install-after-freeze", "BLOCKING", bool(cutoff) and not late,
                (f"{len(late)} install(s) after the manifest commit {cutoff}: {', '.join(late[:6])}"
                 if cutoff else "tex-packages.txt is not committed"), rule="D-032, WF-06")
    rc, val = run(["initexmf", "--show-config-value=[MPM]AutoInstall"])
    rep.ok("I9-autoinstall", f"MiKTeX [MPM]AutoInstall = {val.strip() or '?'} "
                             "(reported only; D-038: process-scoped --disable-installer + gates, D-028 withdrawn)")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--miktex-log-dir", default=str(miktex_log_dir()))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    root = pathlib.Path(a.root).resolve()
    rep = Report("qa-infra", a.mode, str(root), pathlib.Path(a.out) if a.out else None)
    release = a.mode == "release"
    check_structure(rep, root, release)
    check_skills(rep, root, release)
    tracked = check_tracking(rep, root, release)
    check_privacy(rep, root, tracked)
    check_placeholders(rep, root, tracked, release)
    check_tex_packages(rep, root, pathlib.Path(a.miktex_log_dir), release)
    return rep.finish()


# ---------------------------------------------------------------- self-test fixtures
FIXTURE_EMAIL = "fixture" + "@" + "example.invalid"   # assembled so the repo scan never matches it


def _make_repo(base: pathlib.Path, name: str, release_ready: bool = False) -> pathlib.Path:
    r = base / name
    if r.exists():
        def _force(func, path, _exc):  # git marks object files read-only on Windows
            import os, stat
            os.chmod(path, stat.S_IWRITE)
            func(path)
        shutil.rmtree(r, onexc=_force)
    (r / "chapters").mkdir(parents=True)
    (r / "frontmatter").mkdir()
    (r / "config").mkdir()
    (r / "logs").mkdir()
    (r / "evidence" / "qa").mkdir(parents=True)
    for f in ALWAYS:
        (r / f).write_text("fixture\n", encoding="utf-8")
    (r / ".gitignore").write_text("*.log\nbuild/\n!evidence/\n!evidence/**\n", encoding="utf-8")
    for f in PRODUCT:
        (r / f).parent.mkdir(parents=True, exist_ok=True)
        (r / f).write_text("fixture\n", encoding="utf-8")
    (r / "chapters" / "ch1.tex").write_text("\\chapter{One}\n", encoding="utf-8")
    (r / "frontmatter" / "cover.tex").write_text("cover\n", encoding="utf-8")
    (r / "config" / "tex-packages.txt").write_text("# fixture manifest\ngeometry\n", encoding="utf-8")
    (r / "config" / "metadata.tex").write_text("\\newcommand{\\bsAuthor}{Ada Example}\n", encoding="utf-8")
    for s in SKILLS:
        d = r / ".claude" / "skills" / s
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(f"---\nname: {s}\ndescription: fixture\n---\n# {s}\n", encoding="utf-8")
    (r / "release").mkdir()
    (r / "release" / "report.pdf").write_bytes(b"%PDF-1.7 fixture\n")
    (r / "logs" / "kpsewhich.log").write_text(
        "2026-11-30 09:00:00,000+0200 INFO  kpsewhich - installing package geometry triggered by x\n",
        encoding="utf-8")
    run(["git", "init", "-q"], cwd=r)
    run(["git", "add", "-A"], cwd=r)
    run(["git", "add", "-f", "release/report.pdf"], cwd=r)
    run(["git", "-c", "user.name=fixture", "-c", f"user.email={FIXTURE_EMAIL}",
         "commit", "-q", "-m", "fixture"], cwd=r)
    return r


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-infra"
    base.mkdir(parents=True, exist_ok=True)
    allow = [FIXTURE_EMAIL]
    script = pathlib.Path(__file__).resolve()
    cases = []

    def case(name, repo, mode, expect):
        (repo / "tests" / "infra").mkdir(parents=True, exist_ok=True)
        (repo / "tests" / "infra" / "email_allowlist.txt").write_text("\n".join(allow) + "\n", encoding="utf-8")
        cases.append((name, ["--root", str(repo), "--mode", mode, "--miktex-log-dir", str(repo / "logs"),
                             "--out", str(base / "out" / name)], expect))

    clean = _make_repo(base, "clean")
    case("clean dev passes", clean, "dev", 0)
    case("clean release passes", clean, "release", 0)

    r = _make_repo(base, "no-prd")
    (r / "PRD.md").unlink()
    run(["git", "rm", "-q", "--cached", "PRD.md"], cwd=r)
    case("missing PRD.md fails", r, "dev", 1)

    r = _make_repo(base, "ignored-tracked")
    (r / "build.log").write_text("x\n", encoding="utf-8")
    run(["git", "add", "-f", "build.log"], cwd=r)
    case("tracked ignored file fails", r, "dev", 1)

    r = _make_repo(base, "token")
    secret = "gh" + "p_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4"
    (r / "notes.md").write_text(f"oops {secret}\n", encoding="utf-8")
    run(["git", "add", "notes.md"], cwd=r)
    case("planted token fails", r, "dev", 1)

    r = _make_repo(base, "email")
    (r / "notes.md").write_text("contact: " + "planted.person" + "@" + "example.org" + "\n", encoding="utf-8")
    run(["git", "add", "notes.md"], cwd=r)
    case("planted private e-mail fails", r, "dev", 1)

    r = _make_repo(base, "placeholder")
    (r / "config" / "metadata.tex").write_text("\\newcommand{\\bsAuthor}{\\bsPlaceholder{AUTHOR}}\n",
                                               encoding="utf-8")
    run(["git", "add", "-A"], cwd=r)
    case("placeholder allowed in dev", r, "dev", 0)
    case("placeholder fails in release", r, "release", 1)

    r = _make_repo(base, "unlisted-pkg")
    with open(r / "logs" / "kpsewhich.log", "a", encoding="utf-8") as fh:
        fh.write("2026-11-30 10:00:00,000+0200 INFO  kpsewhich - installing package tikz-cd triggered by y\n")
    case("unlisted auto-install fails", r, "dev", 1)

    # Regression for QA-I9-01: an install recorded by the package manager (no "triggered by").
    r = _make_repo(base, "unlisted-pkg-mgr")
    (r / "logs" / "miktex.log").write_text(
        "2026-11-30 16:16:52,194+0200 INFO  miktex.packagemanager - installing package lipsum\n"
        "2026-11-30 16:16:52,202+0200 INFO  miktex - Installing package lipsum...\n", encoding="utf-8")
    case("unlisted package-manager install fails", r, "dev", 1)

    # D-047: a scoped address is allowed only under prompts/** and docs/PUBLICATION_STEPS.md
    import hashlib
    lect = "lecturer.fixture" + "@" + "example.org"
    hx = hashlib.sha256(lect.encode()).hexdigest()
    for nm, path, expect, pend in (("scoped-ok", "prompts/archive.md", 0, False),
                                   ("scoped-ok-doc", "docs/PUBLICATION_STEPS.md", 0, False),
                                   ("scoped-readme", "README.md", 1, False),
                                   ("scoped-chapter", "chapters/ch1.tex", 1, False),
                                   ("scoped-pending", "prompts/archive.md", 1, True)):
        r = _make_repo(base, nm)
        (r / path).parent.mkdir(parents=True, exist_ok=True)
        (r / path).write_text(f"contact {lect}\n", encoding="utf-8")
        (r / "tests" / "infra").mkdir(parents=True, exist_ok=True)
        (r / "tests" / "infra" / "email_allowlist_scoped.txt").write_text(
            f"{'pending ' if pend else ''}sha256:{hx} prompts/** docs/PUBLICATION_STEPS.md  # fixture\n",
            encoding="utf-8")
        run(["git", "add", "-A"], cwd=r)
        case(f"scoped address {'(pending) ' if pend else ''}in {path} {'passes' if expect == 0 else 'fails'}",
             r, "dev", expect)

    r = _make_repo(base, "skill-frontmatter")
    (r / ".claude" / "skills" / "qa-table" / "SKILL.md").write_text("# no frontmatter\n", encoding="utf-8")
    case("invalid Skill frontmatter fails", r, "dev", 1)

    r = _make_repo(base, "no-release-pdf")
    run(["git", "rm", "-q", "--cached", "release/report.pdf"], cwd=r)
    case("release without tracked PDF fails", r, "release", 1)
    return selftest(cases, script)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
