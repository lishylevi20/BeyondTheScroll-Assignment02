"""qa-code: code shown in the report is real, current, short, referenced and reproducible; project Python is sound.

Usage: python -I tests/code/check_code.py [--root DIR] [--pdf X.pdf] [--mode dev|release] | --selftest
  K1 listings only via the CLS (\\bscodefile / bscode / pythonbox); no raw lstlisting/verbatim/minted   MAJOR
  K2 \\bscodefile: file exists, range valid (1 ≤ first ≤ last ≤ file length), ≤ 30 lines,
     first quoted line not blank; inline bscode ≤ 30 lines                                            MAJOR
  K3 each listing has an `lst:` label referenced in the text                                          MAJOR
  K4 every tracked scripts/**/*.py and tests/**/*.py compiles (py_compile, no execution)              MAJOR
  K5 (--pdf) the listing printed in the PDF equals the quoted source lines (whitespace-normalised)    BLOCKING
  K6 listings contain no local absolute path, e-mail or token-like value                              BLOCKING
  K7 requirements.txt pins every dependency with ==                                                   MAJOR
Requirements: SK-04, A p.3 reproducibility, PRD §13 (listings ≤ 30 lines, real code), iron law 7.
"""
from __future__ import annotations

import argparse
import pathlib
import py_compile
import re
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, find_cmd, included_tex, referenced_labels, selftest, strip_tex_comments  # noqa: E402

RAW = re.compile(r"\\begin\{(lstlisting|verbatim\*?|minted|Verbatim)\}|\\lstinputlisting|\\inputminted")
LEAK = re.compile(r"[A-Za-z]:\\\\?Users|/home/\w|/Users/\w|[\w.+-]+@[\w-]+\.[\w.]+|(?:sk-ant-|ghp_|github_pat_)\w+")


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--pdf")
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    root = pathlib.Path(a.root)
    rep = Report("qa-code", a.mode, str(root), pathlib.Path(a.out) if a.out else None)
    files = included_tex(root)
    texts = {f: strip_tex_comments(f.read_text(encoding="utf-8", errors="replace")) for f in files}
    refs = referenced_labels(list(texts.values()))
    listings = []  # (loc, label, code lines)
    for f, t in texts.items():
        rel = f.relative_to(root)
        for m in RAW.finditer(t):
            rep.add("K1-raw-listing", "MAJOR", False, f"raw {m.group(0)}", location=f"{rel}:{t.count(chr(10), 0, m.start()) + 1}",
                    rule="iron law 1: listings via the CLS component")
        for line, args, end in find_cmd(t, "\\bscodefile", 5):
            loc = f"{rel}:{line}"
            if not args:
                rep.add("K2-range", "MAJOR", False, "malformed \\bscodefile", location=loc)
                continue
            cap, label, path, first, last = (x.strip() for x in args)
            src = root / path
            if not src.is_file():
                rep.add("K2-file", "MAJOR", False, f"{label}: quoted file '{path}' missing", location=loc, rule="real code")
                continue
            lines = src.read_text(encoding="utf-8", errors="replace").splitlines()
            try:
                i0, i1 = int(first), int(last)
            except ValueError:
                rep.add("K2-range", "MAJOR", False, f"{label}: non-numeric range {first}–{last}", location=loc)
                continue
            ok = 1 <= i0 <= i1 <= len(lines)
            rep.add("K2-range", "MAJOR", ok and i1 - i0 + 1 <= 30 and bool(lines[i0 - 1].strip()) if ok else False,
                    f"{label}: {path} lines {i0}–{i1} of {len(lines)} ({i1 - i0 + 1} lines; first line "
                    f"{'blank' if ok and not lines[i0 - 1].strip() else 'non-blank'})", location=loc,
                    rule="PRD §13 ≤ 30 lines, real code")
            if ok:
                listings.append((loc, label, lines[i0 - 1:i1]))
            rep.add("K3-referenced", "MAJOR", label.startswith("lst:") and label in refs,
                    f"{label} lst: prefix and referenced: {label in refs}", location=loc, rule="CLAUDE.md")
        for env in ("bscode", "pythonbox"):
            for line, args, end in find_cmd(t, env, 2):
                loc = f"{rel}:{line}"
                stop = t.find(f"\\end{{{env}}}", end)
                body = [l for l in t[end:stop].splitlines() if l.strip()]
                label = args[1].strip() if args else "?"
                rep.add("K2-inline-length", "MAJOR", len(body) <= 30, f"{label}: {len(body)} inline lines", location=loc)
                rep.add("K3-referenced", "MAJOR", label.startswith("lst:") and label in refs,
                        f"{label} referenced: {label in refs}", location=loc)
                listings.append((loc, label, body))
    for loc, label, code in listings:
        hits = sorted({m.group(0)[:3] + "…" for l in code for m in LEAK.finditer(l)})
        rep.add("K6-no-leak", "BLOCKING", not hits, f"{label}: leak patterns {hits or 'none'}", location=loc, rule="iron law 7")
    rep.ok("K0-inventory", f"{len(listings)} listing(s)")
    # K4: compile project Python without running it.
    bad = []
    pys = sorted([*root.glob("scripts/**/*.py"), *root.glob("tests/**/*.py")])
    with tempfile.TemporaryDirectory() as td:
        for p in pys:
            try:
                py_compile.compile(str(p), cfile=str(pathlib.Path(td) / "x.pyc"), doraise=True)
            except py_compile.PyCompileError as e:
                bad.append(f"{p.relative_to(root)}: {str(e.exc_value)[:80]}")
    rep.add("K4-compiles", "MAJOR", not bad, f"{len(pys)} .py file(s); failures: {bad or 'none'}", rule="reproducibility")
    # K7
    req = root / "requirements.txt"
    if req.is_file():
        loose = [l.strip() for l in req.read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.lstrip().startswith(("#", "-")) and "==" not in l]
        rep.add("K7-pinned", "MAJOR", not loose, f"unpinned: {loose or 'none'}", location="requirements.txt",
                rule="CLAUDE.md: dependencies pinned")
    else:
        rep.add("K7-pinned", "MAJOR", False, "requirements.txt missing")
    # K5: printed listing equals source.
    if a.pdf:
        import pymupdf
        doc = pymupdf.open(a.pdf)
        full = norm("".join(p.get_text() for p in doc))
        full = re.sub(r"↪", "", full)
        for loc, label, code in listings:
            stripped = norm("".join(code))
            # line numbers are printed inside the box; compare against the PDF with digits-at-line-start tolerated
            found = stripped in full or stripped in re.sub(r"(?<=[\):,\]])\d{1,3}", "", full)
            if not found:  # tolerant: every source line (normalised) appears in order
                pos, found = 0, True
                for l in code:
                    n = norm(l)
                    if not n:
                        continue
                    k = full.find(n, pos)
                    if k < 0:
                        found = False
                        break
                    pos = k + len(n)
            rep.add("K5-pdf-matches-source", "BLOCKING", found, f"{label}: printed listing matches source lines: {found}",
                    location=loc, rule="A p.3 reproducibility: shown code is the code that runs")
    return rep.finish()


# ---------------------------------------------------------------- self-test
SCRIPT = "def score(w, s):\n    total = sum(w)\n    return sum(a * b for a, b in zip(w, s)) / total\n"


def _root(base: pathlib.Path, name: str, chapter: str, script: str = SCRIPT, req: str = "pymupdf==1.24.0\n") -> list[str]:
    r = base / name
    for d in ("chapters", "scripts"):
        (r / d).mkdir(parents=True, exist_ok=True)
    (r / "main.tex").write_text("\\begin{document}\n\\input{chapters/ch1}\n\\end{document}\n", encoding="utf-8")
    (r / "chapters" / "ch1.tex").write_text(chapter, encoding="utf-8")
    (r / "scripts" / "s.py").write_text(script, encoding="utf-8")
    (r / "requirements.txt").write_text(req, encoding="utf-8")
    return ["--root", str(r), "--out", str(base / "out" / name)]


GOOD = "\\bscodefile{Score function.}{lst:s}{scripts/s.py}{1}{3}\nListing~\\ref{lst:s} computes it.\n"


def _pdf(base: pathlib.Path, name: str, code: str) -> str:
    import pymupdf
    doc = pymupdf.open(); pg = doc.new_page()
    y = 100
    for i, l in enumerate(code.splitlines(), 1):
        pg.insert_text((60, y), f"{i} {l}", fontname="cour", fontsize=9); y += 12
    p = base / f"{name}.pdf"; doc.save(p)
    return str(p)


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-code"
    base.mkdir(parents=True, exist_ok=True)
    cases = [
        ("clean listing passes", _root(base, "clean", GOOD), 0),
        ("raw lstlisting fails", _root(base, "raw", GOOD + "\\begin{lstlisting}\nx\n\\end{lstlisting}\n"), 1, "K1"),
        ("range beyond file fails", _root(base, "range", GOOD.replace("{1}{3}", "{1}{9}")), 1, "K2-range"),
        ("over 30 lines fails", _root(base, "long", GOOD.replace("{1}{3}", "{1}{31}"), SCRIPT * 11), 1, "K2-range"),
        ("missing file fails", _root(base, "nofile", GOOD.replace("scripts/s.py", "scripts/gone.py")), 1, "K2-file"),
        ("unreferenced listing fails", _root(base, "noref", GOOD.replace("Listing~\\ref{lst:s} computes it.", "")), 1, "K3"),
        ("syntax error in script fails", _root(base, "syntax", GOOD, SCRIPT + "def broken(:\n"), 1, "K4"),
        ("local path in listing fails", _root(base, "leak", GOOD, "p = r'C:\\Users\\someone\\x'\n" + SCRIPT, ), 1, "K6"),
        ("unpinned requirement fails", _root(base, "pin", GOOD, req="pymupdf>=1.24\n"), 1, "K7"),
        ("PDF listing equals source passes", _root(base, "pdfok", GOOD) + ["--pdf", _pdf(base, "ok", SCRIPT)], 0),
        ("PDF listing stale vs source fails",
         _root(base, "pdfbad", GOOD) + ["--pdf", _pdf(base, "bad", SCRIPT.replace("/ total", "/ len(w)"))], 1, "K5"),
    ]
    return selftest(cases, pathlib.Path(__file__).resolve())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
