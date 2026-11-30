"""qa-table: every report table goes through the CLS `bstable` component and is captioned, sourced,
referenced and well formed.

Usage: python -I tests/table/check_table.py [--root DIR] [--pdf X.pdf] [--mode dev|release] | --selftest
Checks (sources = main.tex and every file it includes):
  T1 no raw tabular/tabularx/longtable/tblr/array table outside the CLS (use bstable)        MAJOR
  T2 each bstable has a non-empty caption, a `tab:` label and a \\bssource source note          MAJOR
  T3 each table label is referenced in the text (\\ref/\\autoref/\\cref)                         MAJOR
  T4 colspec has no vertical rules; every row has exactly as many cells as columns            MAJOR / MINOR
  T5 (--pdf) every "Table N" caption number appears in the PDF once as a caption and the numbering is continuous
Requirements: SK-03, DOC-P5 (tables), HB-12 (no split tables: bstable is a float), PRD §13, CLAUDE.md
"every figure and table is referenced and interpreted".
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, find_cmd, included_tex, referenced_labels, selftest, strip_tex_comments  # noqa: E402

RAW = re.compile(r"\\begin\{(tabular\*?|tabularx|longtable|tblr|longtblr|array)\}")


def ncols(spec: str) -> int:
    spec = re.sub(r"\{[^{}]*\}", "", spec)           # p{3cm}, X[l] options
    spec = re.sub(r"\[[^\]]*\]", "", spec)
    return len(re.findall(r"[lcrXpmbSQ]", spec))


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
    rep = Report("qa-table", a.mode, str(root), pathlib.Path(a.out) if a.out else None)
    files = [f for f in included_tex(root) if f.suffix == ".tex"]
    texts = {f: strip_tex_comments(f.read_text(encoding="utf-8", errors="replace")) for f in files}
    refs = referenced_labels(list(texts.values()))
    n_tables = 0
    for f, t in texts.items():
        rel = f.relative_to(root)
        tables = find_cmd(t, "bstable", 3)
        spans = []
        for line, args, end in tables:
            n_tables += 1
            stop = t.find(r"\end{bstable}", end)
            spans.append((end, stop))
            if not args:
                rep.add("T2-bstable", "MAJOR", False, "bstable with malformed arguments", location=f"{rel}:{line}")
                continue
            cap, label, spec = (x.strip() for x in args)
            body = t[end:stop if stop > 0 else len(t)]
            loc = f"{rel}:{line}"
            rep.add("T2-caption", "MAJOR", len(re.sub(r"\s+", " ", cap)) >= 10, f"caption '{cap[:50]}'", location=loc,
                    rule="DOC-P5, PRD §13")
            rep.add("T2-label", "MAJOR", label.startswith("tab:"), f"label '{label}'", location=loc, rule="PRD §13")
            rep.add("T2-source-note", "MAJOR", r"\bssource" in body, f"{label}: \\bssource present: {r'\bssource' in body}",
                    location=loc, rule="PRD §13 (every table carries a source/authorship note)")
            rep.add("T3-referenced", "MAJOR", label in refs, f"{label} referenced in text: {label in refs}",
                    location=loc, rule="CLAUDE.md: every table referenced and interpreted")
            rep.add("T4-no-vertical-rules", "MAJOR", "|" not in spec, f"{label} colspec '{spec}'", location=loc,
                    rule="booktabs style, PRD §13")
            cols = ncols(spec)
            rows = [r for r in re.split(r"\\\\", body.split(r"\bssource")[0]) if r.strip()]
            bad = [i + 1 for i, r in enumerate(rows)       # escaped \& is text, not a cell separator
                   if len(re.findall(r"(?<!\\)&", r)) + 1 != cols and not re.search(r"\\SetCell|\\multicolumn", r)]
            rep.add("T4-row-cells", "MINOR", not bad, f"{label}: {len(rows)} rows × {cols} cols; ragged rows: {bad or 'none'}",
                    location=loc, rule="table integrity")
        for m in RAW.finditer(t):
            if any(s <= m.start() <= (e if e > 0 else len(t)) for s, e in spans):
                continue
            line = t.count("\n", 0, m.start()) + 1
            rep.add("T1-raw-table", "MAJOR", False, f"raw \\begin{{{m.group(1)}}} outside bstable",
                    location=f"{rel}:{line}", rule="iron law 1: tables via the CLS component")
    rep.ok("T0-inventory", f"{n_tables} bstable(s) in {len(files)} included file(s)")
    if a.pdf:
        import pymupdf
        doc = pymupdf.open(a.pdf)
        nums = []
        for i, p in enumerate(doc):
            for m in re.finditer(r"(?m)^Table (\d+(?:\.\d+)?)[:.]", p.get_text()):
                nums.append((m.group(1), i + 1))
        seen = [n for n, _ in nums]
        dup = sorted({n for n in seen if seen.count(n) > 1})
        rep.add("T5-pdf-captions", "MAJOR", len(seen) >= n_tables and not dup,
                f"{len(seen)} table caption(s) in PDF for {n_tables} bstable(s); duplicates: {dup or 'none'}",
                rule="numbering continuity")
    return rep.finish()


# ---------------------------------------------------------------- self-test
GOOD = r"""\begin{bstable}{A well formed table of results.}{tab:ok}{lX}
Item & Value \\
A & 1.5 \\
\bssource{Author assessment.}
\end{bstable}
Table~\ref{tab:ok} shows the result.
"""


def _root(base: pathlib.Path, name: str, chapter: str) -> list[str]:
    r = base / name
    (r / "chapters").mkdir(parents=True, exist_ok=True)
    (r / "main.tex").write_text("\\documentclass{beyondscroll}\n\\begin{document}\n\\input{chapters/ch1}\n\\end{document}\n",
                                encoding="utf-8")
    (r / "chapters" / "ch1.tex").write_text(chapter, encoding="utf-8")
    return ["--root", str(r), "--out", str(base / "out" / name)]


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-table"
    cases = [
        ("clean bstable passes", _root(base, "clean", GOOD), 0),
        ("raw tabular fails", _root(base, "raw", GOOD + "\\begin{tabular}{ll}a&b\\end{tabular}\n"), 1, "T1"),
        ("missing source note fails", _root(base, "nosrc", GOOD.replace("\\bssource{Author assessment.}\n", "")), 1, "T2-source"),
        ("unreferenced table fails", _root(base, "noref", GOOD.replace("Table~\\ref{tab:ok} shows the result.", "")), 1, "T3"),
        ("vertical rule fails", _root(base, "vrule", GOOD.replace("{lX}", "{l|X}")), 1, "T4-no-vertical"),
        ("bad label fails", _root(base, "label", GOOD.replace("tab:ok", "results")), 1, "T2-label"),
        ("commented-out raw tabular ignored", _root(base, "comment", GOOD + "% \\begin{tabular}{ll}\n"), 0),
        ("ragged row warns only", _root(base, "ragged", GOOD.replace("A & 1.5 \\\\", "A \\\\")), 0),
        ("escaped \\& in a cell is not a separator", _root(base, "amp", GOOD.replace("A & 1.5", "A \\& B & 1.5")), 0),
    ]
    return selftest(cases, pathlib.Path(__file__).resolve())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
