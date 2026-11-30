"""qa-bidi: visual order of numbers in RTL text, Hebrew text-layer integrity, primary-report purity.

Usage:
  python -I tests/bidi/check_bidi.py --pdf X.pdf [--stress] [--primary-pdf build/main/main.pdf] [--mode dev|release]
  python -I tests/bidi/check_bidi.py --selftest
    --stress  the PDF is tests/bidi-stress-test.tex compiled; every case id must be found and pass.

Checks
  G1 (any PDF)   no private-use (U+E000–F8FF) or Hebrew presentation-form (U+FB1D–FB4F) code points, and no
                 U+FFFD, in the text layer. BIDI-002 class.
  G2 (any PDF)   on every line that contains Hebrew, every VISUAL numeric token (glyphs sorted by x) occurs in
                 the line's LOGICAL text (content-stream order). A reversed decimal ("1.0" drawn as "0.1") fails.
                 BIDI-001 class. Limitation: palindromic tokens ("11", "1.1") cannot fail; c1 covers them.
  C1 (--stress)  each c1 case: the visual numeric tokens on the case's line equal the expected list (whole-
                 token order, %, currency, separators); the logical text contains the source token; brackets are
                 visually "(" … ")".
  C2 (--stress)  c2 cases: all 22 letters and 5 finals present with correct code points; every test word is
                 found by text search in logical order (copy/search), not reversed.
  C5 (--primary-pdf) the primary report contains no Hebrew code point; main.tex/chapters/frontmatter use no
                 Hebrew/RTL command and no "bidi" class option. PRD: primary report fully English LTR.
Requirements: SK-01 (qa-BiDi), BIDI-001, BIDI-002, brief §9/§12, HB-04/handbook §14.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

import pymupdf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, run, selftest  # noqa: E402

HEB = re.compile(r"[\u0590-\u05FF\uFB1D-\uFB4F]")
LETTERS = "אבגדהוזחטיכלמנסעפצקרשת"
FINALS = "ךםןףץ"
NUMCH = set("0123456789.,:/%$₪")
BAD_CP = re.compile(r"[\uE000-\uF8FF\uFB1D-\uFB4F\uFFFD]")
ID_RE = re.compile(r"\[(c\d[-\u00ad\u2010\u2011][0-9a-z\-\u00ad]+)\]")
RANGE_ALT = "range"  # marker: both whole-number orders accepted (reading direction of a range is a style choice)

# id: (logical source token(s), expected visual token lists [alternatives], check brackets)
C1 = {
    "c1-01": (["1.0"], [["1.0"]], False),
    "c1-02": (["3.14"], [["3.14"]], False),
    "c1-03": (["45%"], [["45%"]], False),
    "c1-04": (["12.5%"], [["12.5%"]], False),
    "c1-05": (["30/11/2026"], [["30/11/2026"]], False),
    "c1-06": (["2026-11-30"], [["2026-11-30"], ["2026", "11", "30"]], False),
    "c1-07": (["13–18"], [["13", "18"], ["18", "13"]], False),
    "c1-08": (["2019–2024"], [["2019", "2024"], ["2024", "2019"]], False),
    "c1-09": (["₪1,500"], [["₪1,500"]], False),
    "c1-10": (["$2.5"], [["$2.5"]], False),
    "c1-11": (["1,500"], [["1,500"]], False),
    "c1-12": (["(2026)"], [["2026"]], True),
    "c1-13": (["3:1"], [["3:1"]], False),
    "c1-14": (["1.24"], [["1.24"]], False),
    "c1-15": (["(שלום עולם)"], [[]], True),
    "c1-16": (["2.1.332"], [["2.1.332"]], False),
    "c1-17": (["14:30"], [["14:30"]], False),
}
C2_WORDS = ["שלום", "עולם", "באנגלית", "ספרייה", "מחקר", "נוער", "רשתות", "חברתיות", "אמן"]
C2_INLINE = ["נוער", "ברשת", "באנגלית"]
SOURCE_LINT = re.compile(r"\\texthebrew|\\begin\{hebrew\}|\\setotherlanguage\{hebrew\}|\\HE\{|\\documentclass\[[^\]]*\bbidi\b")


# ---------------------------------------------------------------- geometry helpers
def chars_of(page, clip=None) -> list[dict]:
    out = []
    for b in page.get_text("rawdict", clip=clip)["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                for c in s["chars"]:
                    x0, y0, x1, y1 = c["bbox"]
                    out.append({"c": c["c"], "x0": x0, "x1": x1, "y": round(c["origin"][1], 1),
                                "size": s["size"], "font": s["font"]})
    return out


def lines_by_y(chars: list[dict], tol: float = 2.0) -> list[list[dict]]:
    """Group chars into visual lines by baseline (stream order kept inside each line)."""
    rows: list[list[dict]] = []
    for ch in chars:
        for r in rows:
            if abs(r[0]["y"] - ch["y"]) <= tol:
                r.append(ch)
                break
        else:
            rows.append([ch])
    return sorted(rows, key=lambda r: r[0]["y"])


def visual_tokens(chars: list[dict]) -> list[str]:
    """Numeric tokens as SEEN: glyphs sorted left→right, split at gaps and at non-numeric glyphs."""
    seq = sorted(chars, key=lambda c: c["x0"])
    toks, cur, last = [], "", None
    for ch in seq:
        if ch["c"] in NUMCH and ch["c"].strip():
            if cur and last is not None and ch["x0"] - last["x1"] > 0.25 * ch["size"]:
                toks.append(cur); cur = ""
            cur += ch["c"]; last = ch
        else:
            if cur:
                toks.append(cur); cur = ""
            last = None
    if cur:
        toks.append(cur)
    # Separators belong to a number only BETWEEN digits; at a token edge they are sentence punctuation or a
    # list-label dot, which in RTL correctly sits beside the number (".14:30", ",13"). %, $ and ₪ stay
    # attached: their side of the number is part of the order being tested.
    toks = [t.strip(".,:/") for t in toks]
    return [t for t in toks if re.search(r"\d", t)]


def bracket_shapes(page, chars: list[dict]) -> str:
    """Shape of each bracket glyph, left to right, read from the RENDER (not the code point).

    With correct RTL mirroring the text layer keeps the LOGICAL code point, so a glyph drawn as "(" may carry
    U+0029; code points cannot reveal a missing mirror. Here: rasterise the glyph box; a "(" has its ink at
    mid-height on the LEFT of the box centre, a ")" on the right. (CLS-independent; verified on renders.)
    """
    out = []
    for ch in sorted((c for c in chars if c["c"] in "()"), key=lambda c: c["x0"]):
        r = pymupdf.Rect(ch["x0"], ch["y"] - 0.75 * ch["size"], ch["x1"], ch["y"] + 0.25 * ch["size"])
        pix = page.get_pixmap(dpi=600, clip=r, colorspace=pymupdf.csGRAY)
        w, h = pix.width, pix.height
        rows = range(int(h * 0.4), int(h * 0.6) + 1)
        xs = [x for y in rows for x in range(w) if pix.samples[y * w + x] < 128]
        if not xs:
            out.append("?")
            continue
        out.append("(" if sum(xs) / len(xs) < (w - 1) / 2 else ")")
    return "".join(out)


def logical_text(chars: list[dict]) -> str:
    return re.sub(r"\s+", "", "".join(c["c"] for c in chars)).replace("\u00ad", "-")


# ---------------------------------------------------------------- checks
def check_generic(rep: Report, doc) -> None:
    bad, reversed_, mirror = [], [], []
    for pno, page in enumerate(doc, 1):
        chars = chars_of(page)
        for ch in chars:
            if BAD_CP.match(ch["c"]):
                bad.append((pno, f"U+{ord(ch['c']):04X}", ch["font"]))
        for line in lines_by_y(chars):
            if not any(HEB.match(c["c"]) for c in line):
                continue
            logical = logical_text(line)
            for tok in visual_tokens(line):
                if tok not in logical:
                    reversed_.append((pno, tok, logical[:40]))
            if logical.count("(") == logical.count(")") > 0:
                shapes = bracket_shapes(page, line)
                red = shapes
                while "()" in red:
                    red = red.replace("()", "")
                if red:
                    mirror.append((pno, shapes))
    rep.add("G1-text-layer-codepoints", "BLOCKING", not bad,
            f"{len(bad)} private-use / presentation-form / U+FFFD glyph(s)"
            + (": " + "; ".join(f"p.{p} {u} ({f})" for p, u, f in bad[:6]) if bad else ""),
            page=bad[0][0] if bad else None, rule="BIDI-002, brief §9 (correct code points, copy/search)")
    rep.add("G2-visual-numeric-order", "BLOCKING", not reversed_,
            f"{len(reversed_)} numeric token(s) on Hebrew lines drawn in an order absent from the logical text"
            + (": " + "; ".join(f"p.{p} seen '{t}'" for p, t, _ in reversed_[:8]) if reversed_ else ""),
            page=reversed_[0][0] if reversed_ else None, rule="BIDI-001, brief §9 c1")
    rep.add("G3-bracket-mirroring", "BLOCKING", not mirror,
            f"{len(mirror)} Hebrew line(s) whose bracket glyph SHAPES do not pair as ( … ) left→right"
            + (": " + "; ".join(f"p.{p} '{sh}'" for p, sh in mirror[:6]) if mirror else ""),
            page=mirror[0][0] if mirror else None, rule="brief §9 parentheses (mirroring)")


def find_cases(doc) -> dict[str, tuple[int, pymupdf.Rect]]:
    found = {}
    for pno, page in enumerate(doc):
        for b in page.get_text("rawdict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    txt = "".join(c["c"] for c in s["chars"])
                    for m in ID_RE.finditer(txt):
                        cid = re.sub(r"[\u00ad\u2010\u2011]", "-", m.group(1))
                        chs = s["chars"][m.start():m.end()]
                        r = pymupdf.Rect(chs[0]["bbox"][0], min(c["bbox"][1] for c in chs),
                                         chs[-1]["bbox"][2], max(c["bbox"][3] for c in chs))
                        found[cid] = (pno, r)
    return found


def case_chars(doc, cases, cid) -> list[dict]:
    pno, r = cases[cid]
    page = doc[pno]
    if cid.endswith("p") or cid in ("c2-letters", "c2-finals", "c2-words"):
        nxt = [rr.y0 for c, (pp, rr) in cases.items() if pp == pno and rr.y0 > r.y1 + 1]
        bottom = min(nxt) - 0.5 if nxt else page.rect.height - 60
        clip = pymupdf.Rect(0, r.y1 + 0.5, page.rect.width, bottom)
        # Only the FIRST visual line containing Hebrew belongs to the case: a heading that follows the last
        # case of a group (e.g. "c2: …" after c1-17p) must not leak into it.
        for line in lines_by_y(chars_of(page, clip)):
            if any(HEB.match(c["c"]) for c in line):
                return line
        return []
    else:
        clip = pymupdf.Rect(r.x1 + 0.5, r.y0 - 1, page.rect.width, r.y1 + 1)
    return chars_of(page, clip)


def check_stress(rep: Report, doc) -> None:
    cases = find_cases(doc)
    expected_ids = [f"{k}{s}" for k in C1 for s in ("i", "p")] + ["c2-letters", "c2-finals", "c2-words", "c2-inline"]
    missing = [c for c in expected_ids if c not in cases]
    rep.add("S0-cases-found", "BLOCKING", not missing, f"{len(expected_ids) - len(missing)}/{len(expected_ids)} case ids found"
            + (f"; missing: {', '.join(missing[:10])}" if missing else ""), rule="tests/bidi-stress-test.tex")
    for key, (logical_toks, alts, brackets) in C1.items():
        for sfx in ("i", "p"):
            cid = key + sfx
            if cid not in cases:
                continue
            chs = case_chars(doc, cases, cid)
            seen = visual_tokens(chs)
            logical = logical_text(chs)
            ok = seen in alts
            rep.add("C1-visual-order", "BLOCKING", ok, f"[{cid}] seen {seen or '[]'}; expected "
                    + " or ".join(str(a) for a in alts), page=cases[cid][0] + 1, location=cid,
                    rule="BIDI-001, brief §9 c1 whole-token order")
            lok = all(re.sub(r"\s+", "", t) in logical for t in logical_toks)
            rep.add("C1-logical-text", "MAJOR", lok, f"[{cid}] copy/extract contains {logical_toks}: {lok}",
                    page=cases[cid][0] + 1, location=cid, rule="brief §9 copy/search")
            if brackets:
                br = bracket_shapes(doc[cases[cid][0]], chs)
                rep.add("C1-brackets", "BLOCKING", br == "()", f"[{cid}] bracket SHAPES seen left→right '{br}'",
                        page=cases[cid][0] + 1, location=cid, rule="brief §9 parentheses (mirroring)")
    for cid, need in (("c2-letters", LETTERS), ("c2-finals", FINALS)):
        if cid in cases:
            got = set(logical_text(case_chars(doc, cases, cid)))
            miss = [c for c in need if c not in got]
            rep.add("C2-letters", "BLOCKING", not miss, f"[{cid}] {len(need) - len(miss)}/{len(need)} code points present"
                    + (f"; missing U+{', U+'.join(f'{ord(c):04X}' for c in miss)}" if miss else ""),
                    page=cases[cid][0] + 1, location=cid, rule="BIDI-002 (22 letters + 5 finals)")
    for cid, words in (("c2-words", C2_WORDS), ("c2-inline", C2_INLINE)):
        if cid not in cases:
            continue
        logical = logical_text(case_chars(doc, cases, cid))
        page = doc[cases[cid][0]]
        for w in words:
            if w in logical:
                hit = bool(page.search_for(w))
                rep.add("C2-word-search", "MAJOR", hit, f"[{cid}] '{w}' in text layer; search_for hit: {hit}",
                        page=cases[cid][0] + 1, location=cid, rule="brief §9 searchability")
            else:
                state = "REVERSED in text layer" if w[::-1] in logical else "absent/corrupted in text layer"
                rep.add("C2-word-search", "BLOCKING", False, f"[{cid}] '{w}' {state}",
                        page=cases[cid][0] + 1, location=cid, rule="BIDI-002, brief §9 copy/search")


def check_primary(rep: Report, pdf: pathlib.Path, root: pathlib.Path) -> None:
    doc = pymupdf.open(pdf)
    heb = [(i + 1, len(HEB.findall(p.get_text()))) for i, p in enumerate(doc)]
    heb = [(p, n) for p, n in heb if n]
    rep.add("C5-primary-no-hebrew", "BLOCKING", not heb, f"Hebrew code points in {pdf.name}: "
            + (", ".join(f"p.{p}×{n}" for p, n in heb) if heb else "none"),
            page=heb[0][0] if heb else None, rule="brief §10 'primary report fully English LTR', c5")
    hits = []
    for p in [root / "main.tex"] + sorted((root / "chapters").glob("*.tex")) + sorted((root / "frontmatter").glob("*.tex")):
        if p.is_file():
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if SOURCE_LINT.search(re.split(r"(?<!\\)%", line, 1)[0]):
                    hits.append(f"{p.relative_to(root)}:{n}")
    rep.add("C5-primary-source", "MAJOR", not hits, f"RTL/Hebrew commands in primary sources: {hits or 'none'}",
            rule="c5 primary purity")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf")
    ap.add_argument("--stress", action="store_true")
    ap.add_argument("--primary-pdf")
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    if not a.pdf and not a.primary_pdf:
        ap.error("--pdf and/or --primary-pdf required")
    rep = Report("qa-bidi", a.mode, a.pdf or a.primary_pdf, pathlib.Path(a.out) if a.out else None)
    if a.pdf:
        doc = pymupdf.open(a.pdf)
        check_generic(rep, doc)
        if a.stress:
            check_stress(rep, doc)
    if a.primary_pdf:
        check_primary(rep, pathlib.Path(a.primary_pdf), pathlib.Path(a.root))
    return rep.finish()


# ---------------------------------------------------------------- self-test
def build_legacy(out: pathlib.Path) -> pathlib.Path | None:
    out.mkdir(parents=True, exist_ok=True)
    rc, log = run(["lualatex", "--disable-installer", "--disable-write18", "-interaction=nonstopmode",
                   "-halt-on-error", "-jobname=stress-legacy", f"-output-directory={out}",
                   r"\def\bsStressLegacy{}\input{bidi-stress-test}"], cwd=ROOT / "tests", timeout=300)
    pdf = out / "stress-legacy.pdf"
    return pdf if rc == 0 and pdf.is_file() else None


def _synthetic(path: pathlib.Path, font: str, reverse_digits: bool, pua: bool, brackets: str = "",
               period: bool = False) -> None:
    """A one-line RTL fixture written glyph by glyph in LOGICAL stream order with VISUAL x positions:
    Hebrew right→left, the number left→right (correct) — or right→left when reverse_digits (BIDI-001)."""
    doc = pymupdf.open(); pg = doc.new_page()
    f = pymupdf.Font(fontfile=font)
    words = ["גרסה", "1.0", "של", "באנגלית"]       # logical order
    if pua:
        words[3] = words[3].replace("נ", "\uF8FF")
    tw = pymupdf.TextWriter(pg.rect)
    x = 500.0
    for w in words:
        width = f.text_length(w, fontsize=14)
        left = x - width
        if re.fullmatch(r"[\d.]+", w) and not reverse_digits:
            cx = left
            for ch in w:                            # LTR inside the number
                tw.append((cx, 200), ch, font=f, fontsize=14); cx += f.text_length(ch, fontsize=14)
            if period:                              # logically after the number → visually LEFT of it in RTL
                dw = f.text_length(".", fontsize=14)
                tw.append((left - dw, 200), ".", font=f, fontsize=14)
                left -= dw
        else:
            cx = x
            for ch in w:                            # RTL glyph progression
                cw = f.text_length(ch, fontsize=14); cx -= cw
                tw.append((cx, 200), ch, font=f, fontsize=14)
        x = left - f.text_length(" ", fontsize=14)
    if brackets:  # draw two bracket glyphs in the given SHAPE order, left→right, with logical code points
        bx = 120.0
        for shape, logical in zip(brackets, ")("):
            # the glyph drawn is `shape`; the text layer must still say `logical` (as a mirroring engine does)
            tw.append((bx, 200), shape, font=f, fontsize=14); bx += 40
    tw.write_text(pg)
    doc.save(path)


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-bidi"
    base.mkdir(parents=True, exist_ok=True)
    s = pathlib.Path(__file__).resolve()
    cases = []
    orig = ROOT / "evidence" / "bidi" / "BIDI-001-output.pdf"
    cases.append(("original BIDI-001 output fails (reversed 1.0)", ["--pdf", str(orig), "--out", str(base / "o1")], 1, "G2"))
    cases.append(("original BIDI-001 output fails (nun as U+F8FF)", ["--pdf", str(orig), "--out", str(base / "o2")], 1, "G1"))
    legacy = build_legacy(base / "legacy")
    if legacy is None:
        print("selftest: could not build the legacy stress test")
        return 2
    cases.append(("legacy stress test fails c1", ["--pdf", str(legacy), "--stress", "--out", str(base / "o3")], 1, "C1-visual-order"))
    # Not david.ttf: its cmap maps U+F8FF and U+05E0 to the same glyph (BIDI-002 root cause), so even a
    # "correct" synthetic line would extract a PUA code. Culmus David CLM (MiKTeX package culmus) is clean.
    import os
    hits = sorted(pathlib.Path(os.environ.get("LOCALAPPDATA", ""), "Programs", "MiKTeX", "fonts").glob("**/DavidCLM-Medium.otf"))
    font = str(hits[0]) if hits else ""
    if font:
        good, rev, pua = base / "synthetic-good.pdf", base / "synthetic-reversed.pdf", base / "synthetic-pua.pdf"
        _synthetic(good, font, False, False); _synthetic(rev, font, True, False); _synthetic(pua, font, False, True)
        cases.append(("synthetic correct RTL line passes", ["--pdf", str(good), "--out", str(base / "o4")], 0))
        cases.append(("synthetic reversed decimal fails", ["--pdf", str(rev), "--out", str(base / "o5")], 1, "G2"))
        cases.append(("synthetic PUA nun fails", ["--pdf", str(pua), "--out", str(base / "o6")], 1, "G1"))
        bok, bbad = base / "synthetic-brackets-ok.pdf", base / "synthetic-brackets-unmirrored.pdf"
        _synthetic(bok, font, False, False, "()"); _synthetic(bbad, font, False, False, ")(")
        per = base / "synthetic-period.pdf"
        _synthetic(per, font, False, False, period=True)
        cases.append(("RTL sentence period left of a number passes (G2 edge punctuation)",
                      ["--pdf", str(per), "--out", str(base / "o12")], 0))
        perr = base / "synthetic-period-reversed.pdf"
        _synthetic(perr, font, True, False, period=True)
        cases.append(("reversed decimal with period still fails", ["--pdf", str(perr), "--out", str(base / "o13")], 1, "G2"))
        cases.append(("synthetic mirrored brackets pass", ["--pdf", str(bok), "--out", str(base / "o10")], 0))
        cases.append(("synthetic unmirrored brackets fail", ["--pdf", str(bbad), "--out", str(base / "o11")], 1, "G3"))
    # c5: the current primary report must pass; a planted Hebrew source line must fail.
    main_pdf = ROOT / "build" / "main" / "main.pdf"
    if main_pdf.is_file():
        cases.append(("primary report passes c5", ["--primary-pdf", str(main_pdf), "--out", str(base / "o7")], 0))
        planted = base / "c5root"
        (planted / "chapters").mkdir(parents=True, exist_ok=True)
        (planted / "main.tex").write_text("\\documentclass{beyondscroll}\n", encoding="utf-8")
        (planted / "chapters" / "ch1.tex").write_text("Text \\texthebrew{שלום}.\n", encoding="utf-8")
        cases.append(("Hebrew command in a chapter fails c5", ["--primary-pdf", str(main_pdf), "--root", str(planted),
                                                               "--out", str(base / "o8")], 1, "C5"))
        cases.append(("Hebrew PDF as primary fails c5", ["--primary-pdf", str(legacy), "--out", str(base / "o9")], 1, "C5"))
    return selftest(cases, s)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
