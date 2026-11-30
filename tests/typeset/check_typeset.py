"""qa-typeset: compilation log, pagination, page budget, fill, headings, boxes, spacing hacks,
span sizes, contrast, fonts, overflow, missing glyphs, bookmarks, metadata and PDF privacy.

Usage:
  python -I tests/typeset/check_typeset.py --pdf X.pdf [--log X.log] [--mode dev|release]
         [--doc report|showcase|bidi] [--budget config/page-budget.json] [--root DIR]
         [--font-allow REGEX] [--lang en] [--cover-pages 1] [--bib-deviation]
  python -I tests/typeset/check_typeset.py --selftest
Requirements: SK-06, DOC-01, DOC-P1, HB-05, HB-12, DOC-P7 (A1, A3, A4), REP-P1, PRD §10/§14/§21/§24, D-033.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import statistics
import sys

import pymupdf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, run, selftest  # noqa: E402

A4 = (595.28, 841.89)
BAND = 0.075  # running header/footer band (fraction of page height); body text starts below it
FONT_ALLOW_DEFAULT = r"^(?:[A-Z]{6}\+)?Libertinus"
LINT_PATTERNS = {
    r"\\vspace\*?\s*\{": "MAJOR", r"\\vskip\b": "MAJOR", r"\\newpage\b": "MAJOR",
    r"\\pagebreak\b": "MAJOR", r"\\enlargethispage\b": "MAJOR", r"\\clearpage\b": "MINOR",
    r"\\definecolor\b": "MAJOR", r"\\setmainfont\b": "MAJOR", r"\\setsansfont\b": "MAJOR",
    r"\\fontsize\s*\{": "MAJOR", r"\\(?:text)?color\s*\[\s*(?:HTML|RGB|rgb)\s*\]": "MAJOR",
}
PRIVACY_RX = [
    (re.compile(rb"[A-Za-z]:(?:\\\\|\\|/)+Users"), "Windows user path"),
    (re.compile(rb"/(?:Users|home)/[A-Za-z0-9._-]+/"), "user home path"),
    (re.compile(rb"PTEX\.(?:FileName|InfoDict|PageNumber)"), "PTEX key"),
    (re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.-]*[A-Za-z]{2,}"), "e-mail"),
]


# ---------------------------------------------------------------- helpers
def rgb_of(c) -> tuple[float, float, float]:
    if isinstance(c, int):
        return ((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255
    if c is None:
        return (1.0, 1.0, 1.0)
    c = tuple(c)
    if len(c) == 1:
        return (c[0],) * 3
    if len(c) == 4:  # CMYK approximation
        k = c[3]
        return tuple((1 - x) * (1 - k) for x in c[:3])
    return c[:3]


def lum(rgb) -> float:
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b) -> float:
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def unwrap_log(text: str) -> str:
    out, buf = [], ""
    for line in text.splitlines():
        buf += line
        if len(line) != 79:
            out.append(buf)
            buf = ""
    if buf:
        out.append(buf)
    return "\n".join(out)


def lines_of(page) -> list[dict]:
    res = []
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            spans = [s for s in ln["spans"] if s["text"].strip()]
            if not spans:
                continue
            x0 = min(s["bbox"][0] for s in spans); y0 = min(s["bbox"][1] for s in spans)
            x1 = max(s["bbox"][2] for s in spans); y1 = max(s["bbox"][3] for s in spans)
            res.append({"bbox": (x0, y0, x1, y1), "text": "".join(s["text"] for s in spans), "spans": spans})
    return res


class Geometry:
    """Infers running header/footer bands and the text block from the rendered pages."""

    def __init__(self, doc, cover_pages: int):
        self.doc = doc
        self.cover = cover_pages
        self.pages = [lines_of(p) for p in doc]
        body = [i for i in range(len(doc)) if i >= cover_pages] or list(range(len(doc)))
        self.body = body
        h = doc[0].rect.height if len(doc) else A4[1]
        self.h = h
        # Running headers/footers: the SAME text (digits masked) at the same y on >= 2 pages, inside
        # the top/bottom 12 % band. Body lines also recur at a fixed y but their text differs.
        # A second rule covers running headers whose TEXT changes per page (chapter title, page number):
        # a SHORT line (< 50 % of page width) at the same y on >= max(3, 50 %) of body pages.
        self.w = doc[0].rect.width if len(doc) else A4[0]
        buckets = collections.defaultdict(set)
        ybuckets = collections.defaultdict(set)
        for i in body:
            for ln in self.pages[i]:
                y = ln["bbox"][1]
                if y < BAND * h or y > (1 - BAND) * h:
                    buckets[self._key(ln)].add(i)
                    if ln["bbox"][2] - ln["bbox"][0] < 0.5 * self.w:
                        ybuckets[round(y / 3)].add(i)
        self.furn_keys = {k for k, v in buckets.items() if len(v) >= 2}
        need = max(3, (len(body) + 1) // 2)
        self.furn_y = {k for k, v in ybuckets.items() if len(v) >= need}
        top_f = [ln["bbox"][3] for i in body for ln in self.pages[i]
                 if self.is_furniture(ln) and ln["bbox"][1] < 0.5 * h]
        bot_f = [ln["bbox"][1] for i in body for ln in self.pages[i]
                 if self.is_furniture(ln) and ln["bbox"][1] >= 0.5 * h]
        self.header_limit = max(top_f) if top_f else 0.0
        self.footer_limit = min(bot_f) if bot_f else h
        mins, maxs = [], []
        for i in body:
            c = self.content_lines(i)
            if c:
                mins.append(min(l["bbox"][1] for l in c)); maxs.append(max(l["bbox"][3] for l in c))
        # Top: the highest first content line on any body page (a page that starts with plain text marks
        # the block top; chapter banners start lower). Bottom: the observed lowest line, or — on short
        # draft pages that never fill — the footer mirrored from the header gap, whichever is lower.
        self.top = min(mins) if mins else 0.1 * h
        mirrored = self.footer_limit - max(0.0, self.top - self.header_limit) if top_f and bot_f else 0.0
        self.bottom = max(max(maxs) if maxs else 0.9 * h, mirrored)
        self.source = "inferred"
        # Text-block edges: 5th / 95th percentile of wide content lines. Not the mode: a dense page of
        # TOC dot leaders ending short of the margin out-votes sparse justified text (CLS-0.1.1 O2 false
        # positive, right edge 501 vs true 524). Overflowing lines are rare, so they stay above p95.
        lefts, rights = [], []
        w = self.w
        for i in body:
            for l in self.content_lines(i):
                x0, _, x1, _ = l["bbox"]
                if x1 - x0 > 0.45 * w:
                    lefts.append(x0); rights.append(x1)
        lefts.sort(); rights.sort()
        self.left = round(lefts[int(0.05 * (len(lefts) - 1))]) if lefts else round(0.1 * w)
        self.right = round(rights[int(0.95 * (len(rights) - 1))]) if rights else round(0.9 * w)

    @staticmethod
    def _key(ln) -> tuple:
        return round(ln["bbox"][1] / 3), re.sub(r"\d+", "#", ln["text"].strip())[:60]

    def is_furniture(self, ln) -> bool:
        y = ln["bbox"][1]
        if not (y < BAND * self.h or y > (1 - BAND) * self.h):
            return False
        return self._key(ln) in self.furn_keys or (
            round(y / 3) in self.furn_y and ln["bbox"][2] - ln["bbox"][0] < 0.5 * self.w)

    def content_lines(self, i):
        return [l for l in self.pages[i] if not self.is_furniture(l)]

    def content_bottom(self, i) -> float:
        page = self.doc[i]
        area = page.rect.width * page.rect.height
        ys = [l["bbox"][3] for l in self.content_lines(i)]
        for d in page.get_drawings():
            r = d["rect"]
            if r.width * r.height > 0.8 * area or r.y1 <= self.header_limit + 3 or r.y0 >= self.footer_limit - 3:
                continue
            ys.append(r.y1)
        for im in page.get_image_info():
            r = pymupdf.Rect(im["bbox"])
            if r.width * r.height <= 0.8 * area and r.y0 < self.footer_limit - 3:
                ys.append(r.y1)
        return max(ys) if ys else self.top

    def fill(self, i) -> float:
        span = max(self.bottom - self.top, 1.0)
        return max(0.0, min(1.0, (self.content_bottom(i) - self.top) / span))


# ---------------------------------------------------------------- checks
def check_log(rep: Report, log: pathlib.Path | None, release: bool) -> None:
    if log is None:
        rep.add("L0-log", "MAJOR" if release else "INFO", False, "no --log given; log checks skipped")
        return
    if not log.is_file():
        rep.add("L0-log", "MAJOR", False, f"log not found: {log}")
        return
    text = unwrap_log(log.read_text(encoding="utf-8", errors="replace"))
    errs = [l for l in text.splitlines() if l.startswith("!")]
    rep.add("L1-errors", "BLOCKING", not errs, f"{len(errs)} line(s) starting with '!'"
            + (f": {errs[0][:120]}" if errs else ""), location=log.name, rule="B ch.13, PRD §14")
    miss = re.findall(r"Missing character: There is no (.+?) in font (\S+)", text)
    rep.add("L2-missing-character", "BLOCKING", not miss, f"{len(miss)} missing character(s)"
            + (f": {miss[0][0]} in {miss[0][1]}" if miss else ""), location=log.name, rule="PRD §14 (RV-P-04)")
    undef = re.findall(r"(?:Reference|Citation) [`'‘]?([^'’ ]+)['’]? (?:on page \d+ )?undefined", text)
    undef += ["(summary)"] if re.search(r"There were undefined (?:references|citations)", text) and not undef else []
    rep.add("L3-undefined", "BLOCKING", not undef, f"{len(undef)} undefined reference/citation(s)"
            + (f": {', '.join(sorted(set(undef))[:8])}" if undef else ""), location=log.name, rule="DOC-04, PRD §14")
    rerun = re.findall(r"(Label\(s\) may have changed|Rerun to get|Please \(?re\)?run (?:Biber|LaTeX)|"
                       r"rerun LaTeX|Please rerun)", text)
    rep.add("L4-rerun", "BLOCKING", not rerun, f"{len(rerun)} rerun warning(s)"
            + (f": {rerun[0]}" if rerun else ""), location=log.name, rule="PRD §14 (RV-P-04)")
    dup = re.findall(r"Label [`'‘]?([^'’ ]+)['’]? multiply defined", text)
    rep.add("L5-duplicate-labels", "MAJOR", not dup, f"{len(dup)} multiply defined label(s)"
            + (f": {', '.join(sorted(set(dup))[:8])}" if dup else ""), location=log.name, rule="brief §12")
    over = [(float(m.group(2)), m.group(1), m.group(3)) for m in
            re.finditer(r"Overfull \\([hv])box \((\d+(?:\.\d+)?)pt too (?:wide|high)\)[^\n]*?(?:lines? (\d+))?", text)]
    big = [o for o in over if o[0] > 1.0]
    rep.add("L6-overfull", "BLOCKING" if release else "MAJOR", not big,
            f"{len(big)} overfull box(es) > 1 pt" + (f"; worst {max(big)[0]:.1f} pt" if big else
                                                     f" ({len(over)} total ≤ 1 pt)"),
            location=log.name, rule="PRD §14")
    fonts = re.findall(r"(Font shape [`'‘][^'’]+['’] undefined|font [^\n]*? not (?:found|loadable)|"
                       r"Some font shapes were not available)", text, re.I)
    rep.add("L7-font-warnings", "MAJOR", not fonts, f"{len(fonts)} font warning(s)"
            + (f": {fonts[0][:100]}" if fonts else ""), location=log.name, rule="DOC-P7, D-013")
    under = len(re.findall(r"Underfull \\[hv]box", text))
    rep.ok("L8-underfull", f"{under} underfull box warning(s) (reported only)")


def check_pages(rep: Report, doc, geo: Geometry, a) -> dict:
    release = a.mode == "release"
    bad = [i + 1 for i, p in enumerate(doc) if abs(p.rect.width - A4[0]) > 1 or abs(p.rect.height - A4[1]) > 1]
    rep.add("P1-a4", "MAJOR", not bad, f"{len(doc)} page(s); non-A4: {bad or 'none'}", rule="DOC-01")
    toc = doc.get_toc()
    rep.add("P2-bookmarks", "MAJOR", bool(toc), f"{len(toc)} bookmark(s)", rule="DOC-P7 A4 (MUST)")
    chapters = [(t[1], t[2]) for t in toc if t[0] == 1 and t[2] > 0]
    spans = {}
    for k, (title, start) in enumerate(chapters):
        end = (chapters[k + 1][1] - 1) if k + 1 < len(chapters) else len(doc)
        spans[title] = (start, end)
    if a.doc == "report":
        budget = json.loads(pathlib.Path(a.budget).read_text(encoding="utf-8"))
        total = budget["total"]
        rep.add("P3-page-count", "BLOCKING" if release else "INFO", len(doc) == total,
                f"{len(doc)} pages; budget total {total}", rule="DOC-01, DOC-P1, D-006")
        for part in budget["parts"]:
            match = next((t for t in spans if norm(t).startswith(norm(part["title"])[:18])
                          or norm(part["title"]).startswith(norm(t)[:18])), None)
            if match is None:
                if part["id"] not in ("cover",):
                    rep.add("P4-span", "BLOCKING" if release else "INFO", False,
                            f"part '{part['title']}' has no level-1 bookmark", rule="PRD §24.1")
                continue
            s, e = spans[match]
            want = (part["first"], part["first"] + part["pages"] - 1)
            rep.add("P4-span", "BLOCKING" if release else "INFO", (s, e) == want,
                    f"'{part['title']}' spans pp. {s}–{e}; budget pp. {want[0]}–{want[1]}", page=s,
                    rule="PRD §10, §24.1, config/page-budget.json")
            if part["id"].startswith("ch") and release:
                for pg in range(s, e + 1):
                    f = geo.fill(pg - 1)
                    need = 0.60 if pg == e else 0.75
                    rep.add("F1-fill", "MAJOR", f >= need, f"fill {f:.0%} (needs ≥ {need:.0%})", page=pg,
                            rule="PRD §10 fill rule")
            if part["id"] == "bib":
                f = geo.fill(e - 1)
                rep.add("F2-bib-fill", "MINOR" if a.bib_deviation else ("MAJOR" if release else "INFO"),
                        f >= 0.50, f"last bibliography page fill {f:.0%} (needs ≥ 50 % or recorded HB-12 deviation)",
                        page=e, rule="D-033 BIB-FIT")
    else:
        rep.ok("P3-page-count", f"{len(doc)} pages ({a.doc}: no page cap)")
    return spans


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"^\s*(chapter\s+)?\d+[.:]?\s*", "", s.lower())).strip()


def check_fill_generic(rep: Report, doc, geo: Geometry, a) -> None:
    sev = "MAJOR" if a.mode == "release" else "MINOR"
    last = len(doc) - 1
    for i in geo.body:
        if a.mode != "release" and i == last:
            continue
        f = geo.fill(i)
        if f < 0.25:
            rep.add("F3-near-empty", sev, False, f"page {f:.0%} filled", page=i + 1,
                    rule="HB-12 'no near-empty pages', brief §12 whitespace")
    rep.ok("F0-geometry", f"[{geo.source}] text block y {geo.top:.0f}–{geo.bottom:.0f} pt, x {geo.left}–{geo.right} pt; "
                          f"header ≤ {geo.header_limit:.0f}, footer ≥ {geo.footer_limit:.0f}")


def check_headings(rep: Report, doc, geo: Geometry) -> None:
    limit = geo.top + 0.75 * (geo.bottom - geo.top)
    flagged = 0
    for lvl, title, pg in doc.get_toc():
        if lvl > 3 or pg < 1:
            continue
        hits = doc[pg - 1].search_for(title[:40]) if title.strip() else []
        if not hits:
            continue
        y = hits[0].y0
        if y > limit:
            flagged += 1
            rep.add("H1-bottom-quarter", "MAJOR", False, f"heading '{title[:50]}' at y={y:.0f} pt (limit {limit:.0f})",
                    page=pg, rule="HB-12, B p.78")
    if not flagged:
        rep.ok("H1-bottom-quarter", "no level-1–3 heading in the bottom quarter")
    check_heading_proximity(rep, doc, geo)


def check_heading_proximity(rep: Report, doc, geo: Geometry) -> None:
    """H2 (CLS-002): a level-2/3 heading must sit closer to the text below it than to the content above.

    Gap above = heading top − bottom of the nearest content line above (same page, not furniture);
    gap below = top of the next content line − heading bottom. Fails when above ≤ below + 1 pt. A heading
    with nothing above it on the page (top of the text block, or after a chapter banner shape) is skipped.
    """
    bad, measured = [], 0
    for lvl, title, pg in doc.get_toc():
        if lvl not in (2, 3) or pg < 1:
            continue
        lines = sorted(geo.content_lines(pg - 1), key=lambda l: l["bbox"][1])
        key = re.sub(r"\s+", "", title)[:30]
        idx = next((k for k, l in enumerate(lines) if re.sub(r"\s+", "", l["text"]).startswith(key[:20])), None)
        if idx is None or idx == 0 or idx + 1 >= len(lines):
            continue
        h = lines[idx]["bbox"]
        above = h[1] - lines[idx - 1]["bbox"][3]
        below = lines[idx + 1]["bbox"][1] - h[3]
        if above > 40:  # the previous "line" is a banner or a float far above: nothing to compare
            continue
        measured += 1
        if above <= below + 1.0:
            bad.append((pg, title[:45], above, below))
    for pg, t, a, b in bad[:12]:
        rep.add("H2-heading-proximity", "MAJOR", False, f"'{t}': {a:.1f} pt above vs {b:.1f} pt below",
                page=pg, rule="CLS-002, brief §12 hierarchy, B p.78")
    if not bad:
        rep.ok("H2-heading-proximity", f"{measured} level-2/3 heading(s) measured; all closer to their own text")


def check_boxes(rep: Report, doc, geo: Geometry, root: pathlib.Path) -> None:
    srcs = [p for p in list(root.glob("*.cls")) + list(root.glob("bsc-*.sty")) + list((root / "chapters").glob("*.tex"))
            if p.is_file()]
    hits = []
    for p in srcs:
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            code = line.split("%", 1)[0]
            if re.search(r"(?<!un)breakable", code):
                hits.append(f"{p.name}:{n}")
    rep.add("S1-breakable-lint", "MAJOR", not hits, f"'breakable' boxes in source: {hits or 'none'}",
            rule="PRD §13 (boxes unbreakable), HB-12")
    width = geo.right - geo.left
    split = []
    for i in range(geo.cover, len(doc) - 1):
        c0, c1 = geo.content_lines(i), geo.content_lines(i + 1)
        if not c0 or not c1:
            continue
        last_y = max(l["bbox"][3] for l in c0)      # this page's last content line
        first_y = min(l["bbox"][1] for l in c1)     # next page's first content line
        # A box that reaches this page's last line and a same-colour box that starts at or above the
        # next page's first line: the box continued across the page break.
        lows = [d for d in doc[i].get_drawings() if d.get("fill") and d["rect"].width > 0.5 * width
                and d["rect"].y1 >= last_y - 6 and d["rect"].y0 < last_y]
        highs = [d for d in doc[i + 1].get_drawings() if d.get("fill") and d["rect"].width > 0.5 * width
                 and d["rect"].y0 <= first_y + 6 and d["rect"].y1 > first_y]
        for lo in lows:
            if any(rgb_of(hi["fill"]) == rgb_of(lo["fill"]) for hi in highs):
                split.append(i + 1)
                break
    rep.add("S2-split-box", "MAJOR", not split, f"possible boxes split across pages: {split or 'none'}",
            rule="HB-12 'no split boxes'")


def check_lint(rep: Report, root: pathlib.Path, dirs: list[str]) -> None:
    found = 0
    for d in dirs:
        for p in sorted((root / d).glob("**/*.tex")):
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                code = re.split(r"(?<!\\)%", line, 1)[0]
                for rx, sev in LINT_PATTERNS.items():
                    if re.search(rx, code):
                        found += 1
                        rep.add("K1-spacing-hack", sev, False, f"{rx.strip(chr(92))} in document source: {code.strip()[:80]}",
                                location=f"{p.relative_to(root)}:{n}", rule="PRD §10/§11, iron law 1")
    if not found:
        rep.ok("K1-spacing-hack", f"no manual spacing/colour/font commands in {', '.join(dirs)}")


def check_spans(rep: Report, doc, geo: Geometry, a) -> None:
    sizes = collections.Counter()
    tiny, low, oob, ooblock, bad_chars, qq = [], [], [], [], [], []
    for i, page in enumerate(doc):
        draws = [d for d in page.get_drawings() if d.get("fill") is not None]
        pr = page.rect
        for ln in geo.pages[i]:
            for s in ln["spans"]:
                t = s["text"].strip()
                sz = round(s["size"], 1)
                if i >= geo.cover:
                    sizes[sz] += len(t)
                if sz < 8.5:
                    tiny.append((i + 1, sz, t[:30]))
                x0, y0, x1, y1 = s["bbox"]
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                under = [d for d in draws if d["rect"].contains(pymupdf.Point(cx, cy))]
                bg = rgb_of(max(under, key=lambda d: d.get("seqno", 0))["fill"]) if under else (1.0, 1.0, 1.0)
                fg = rgb_of(s["color"])
                bold = bool(s["flags"] & 16) or bool(re.search(r"Bold|Semibold|Black|Heavy", s["font"], re.I))
                need = 3.0 if (sz >= 18 or (sz >= 14 and bold)) else 4.5
                r = contrast(fg, bg)
                if r < need:
                    low.append((i + 1, r, need, t[:30]))
                if x0 < pr.x0 - 0.5 or y0 < pr.y0 - 0.5 or x1 > pr.x1 + 0.5 or y1 > pr.y1 + 0.5:
                    oob.append((i + 1, t[:30]))
                elif i >= geo.cover and not geo.is_furniture(ln) and (x1 > geo.right + 3 or x0 < geo.left - 3):
                    ooblock.append((i + 1, round(x0), round(x1), t[:30]))
                if "\ufffd" in t or any(0xE000 <= ord(c) <= 0xF8FF for c in t):
                    bad_chars.append((i + 1, t[:30]))
        if "??" in page.get_text():
            qq.append(i + 1)
    body = max(sizes, key=sizes.get) if sizes else 0
    rep.add("Z1-body-size", "MAJOR", body >= 10, f"body text size {body} pt (≥ 10 pt)", rule="DOC-P7 A3")
    rep.add("Z2-min-size", "MAJOR", not tiny, f"{len(tiny)} span(s) below 8.5 pt"
            + (": " + "; ".join(f"p.{p} {s}pt '{t}'" for p, s, t in tiny[:5]) if tiny else ""),
            page=tiny[0][0] if tiny else None, rule="DOC-P7 A3")
    rep.add("C1-contrast", "MAJOR", not low, f"{len(low)} span(s) below the WCAG threshold"
            + (": " + "; ".join(f"p.{p} {r:.2f}<{n} '{t}'" for p, r, n, t in low[:5]) if low else ""),
            page=low[0][0] if low else None, rule="DOC-P7 A1")
    rep.add("O1-off-page", "BLOCKING", not oob, f"{len(oob)} span(s) outside the page"
            + (": " + "; ".join(f"p.{p} '{t}'" for p, t in oob[:5]) if oob else ""),
            page=oob[0][0] if oob else None, rule="B p.79 'text outside margins'")
    rep.add("O2-outside-text-block", "MAJOR", not ooblock, f"{len(ooblock)} span(s) outside text block "
            f"x {geo.left}–{geo.right}" + (": " + "; ".join(f"p.{p} x{a}–{b} '{t}'" for p, a, b, t in ooblock[:5])
                                           if ooblock else ""), page=ooblock[0][0] if ooblock else None,
            rule="brief §12 overflow/clipping")
    rep.add("G1-bad-codepoints", "MAJOR", not bad_chars, f"{len(bad_chars)} span(s) with U+FFFD or private-use code points"
            + (": " + "; ".join(f"p.{p} '{t}'" for p, t in bad_chars[:5]) if bad_chars else ""),
            page=bad_chars[0][0] if bad_chars else None, rule="brief §12 missing glyphs / Unicode")
    rep.add("R1-question-marks", "MAJOR", not qq, f"'??' (unresolved reference marker) on pages {qq or 'none'}",
            page=qq[0] if qq else None, rule="DOC-04")


def check_fonts(rep: Report, doc, allow: str) -> None:
    seen = {}
    for p in doc:
        for f in p.get_fonts(full=True):
            seen[f[0]] = f
    not_emb = sorted({f[3] for f in seen.values() if f[1] in ("n/a", "")})
    t3 = sorted({f[3] for f in seen.values() if f[2] == "Type3"})
    other = sorted({f[3] for f in seen.values() if not re.search(allow, f[3]) and f[2] != "Type3"})
    rep.add("E1-embedded", "BLOCKING", not not_emb, f"non-embedded fonts: {not_emb or 'none'}", rule="brief §12, PDF/A practice")
    rep.add("E2-type3", "MAJOR", not t3, f"Type3 (bitmap) fonts: {t3 or 'none'}", rule="print quality")
    rep.add("E3-allowed-fonts", "MAJOR", not other, f"fonts outside allow-list /{allow}/: {other or 'none'} "
            f"({len(seen)} font objects)", rule="PRD §13 (Libertinus only), D-022")


def check_metadata(rep: Report, doc, a) -> None:
    md = doc.metadata or {}
    rep.add("M1-title", "MAJOR", bool((md.get("title") or "").strip()), f"title metadata: '{md.get('title') or ''}'",
            rule="DOC-P7 A4")
    kind, val = doc.xref_get_key(doc.pdf_catalog(), "Lang")
    lang = val.strip("()") if kind != "null" else ""
    rep.add("M2-lang", "MAJOR", lang.lower().startswith(a.lang), f"/Lang = '{lang}' (expected {a.lang}…)",
            rule="DOC-P7 A4")
    allow = {l.split("#")[0].strip().lower().encode() for l in
             (ROOT / "tests" / "infra" / "email_allowlist.txt").read_text(encoding="utf-8").splitlines()
             if l.split("#")[0].strip()} if (ROOT / "tests" / "infra" / "email_allowlist.txt").is_file() else set()
    hits = collections.Counter()
    for x in range(1, doc.xref_length()):
        try:
            blobs = [doc.xref_object(x, compressed=False).encode("latin-1", "replace")]
            if doc.xref_is_stream(x):
                if doc.xref_get_key(x, "Subtype")[1] in ("/Type1C", "/CIDFontType0C", "/OpenType") or \
                        doc.xref_get_key(x, "Length1")[0] != "null":
                    pass  # font program: binary, skip
                else:
                    blobs.append(doc.xref_stream(x) or b"")
        except Exception:
            continue
        for blob in blobs:
            for rx, name in PRIVACY_RX:
                for m in rx.finditer(blob):
                    if name == "e-mail" and m.group(0).lower() in allow:
                        continue
                    hits[name] += 1
    rep.add("M3-pdf-privacy", "BLOCKING", not hits, "PDF objects/streams contain: "
            + (", ".join(f"{k} ×{v}" for k, v in hits.items()) if hits else "no paths, PTEX keys or e-mails"),
            rule="REP-P1, iron law 7, PRD §21")
    rep.ok("M4-metadata", "metadata: " + ", ".join(f"{k}={str(v)[:40]!r}" for k, v in md.items() if v))


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf")
    ap.add_argument("--log", default=None)
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--doc", choices=["report", "showcase", "bidi"], default="report")
    ap.add_argument("--budget", default=str(ROOT / "config" / "page-budget.json"))
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--lint-dir", action="append", default=None)
    ap.add_argument("--font-allow", default=FONT_ALLOW_DEFAULT)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--cover-pages", type=int, default=1)
    ap.add_argument("--bib-deviation", action="store_true")
    ap.add_argument("--text-block", default=None,
                    help="x0,y0,x1,y1 in pt (from the CLS geometry); overrides the inferred text block")
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    if not a.pdf:
        ap.error("--pdf is required")
    pdf = pathlib.Path(a.pdf)
    rep = Report("qa-typeset", a.mode, str(pdf), pathlib.Path(a.out) if a.out else None)
    doc = pymupdf.open(pdf)
    geo = Geometry(doc, a.cover_pages)
    if a.text_block:
        geo.left, geo.top, geo.right, geo.bottom = (float(v) for v in a.text_block.split(","))
        geo.source = "--text-block"
    root = pathlib.Path(a.root)
    check_log(rep, pathlib.Path(a.log) if a.log else None, a.mode == "release")
    check_pages(rep, doc, geo, a)
    check_fill_generic(rep, doc, geo, a)
    check_headings(rep, doc, geo)
    check_boxes(rep, doc, geo, root)
    check_lint(rep, root, a.lint_dir or ["chapters", "frontmatter"])
    check_spans(rep, doc, geo, a)
    check_fonts(rep, doc, a.font_allow)
    check_metadata(rep, doc, a)
    return rep.finish()


# ---------------------------------------------------------------- self-test fixtures
LOREM = ("Social media use among adolescents is associated with both risks and benefits, and the size of "
         "these associations varies by person, platform and context. ") * 40


def _font() -> str | None:
    # Never call kpsewhich: under [MPM]AutoInstall=1 a lookup can silently install (ENV-001, D-038).
    import os
    tree = pathlib.Path(os.environ.get("LOCALAPPDATA", ""), "Programs", "MiKTeX", "fonts", "opentype")
    hits = sorted(tree.glob("**/LibertinusSerif-Regular.otf")) if tree.is_dir() else []
    return str(hits[0]) if hits else None


def make_pdf(path: pathlib.Path, *, pages=4, font=None, color=(0, 0, 0), small_page=False, tiny=False,
             overflow=False, meta_path=False, toc=True, last_fill=0.9, heading_bottom=False, qq=False,
             teal_box=False, lang=True, title="Fixture", split=False, realistic=False) -> None:
    """realistic=True: running header whose right part changes per page, and a dense contents-like page
    whose dot-leader lines end 23 pt short of the margin (regression for the CLS-0.1.1 O2/H1 false
    positives: the text block must not be inferred from them)."""
    doc = pymupdf.open()
    kw = {"fontname": "libs", "fontfile": font} if font else {"fontname": "helv"}
    w, h = (420, 595) if small_page else A4
    for n in range(pages):
        pg = doc.new_page(width=w, height=h)
        if n == 0:
            pg.draw_rect(pymupdf.Rect(0, 0, w, h * 0.4), color=None, fill=(0.063, 0.129, 0.208))
            pg.insert_text((72, h * 0.5), "Beyond the Scroll", fontsize=28, **kw)
            continue
        pg.insert_text((72, 45), "Beyond the Scroll · Fixture", fontsize=9, **kw)
        if realistic:
            label = ["Contents", "Introduction", "Literature review", "Conclusions"][n % 4]
            pg.insert_text((w - 72 - 6 * len(label), 45), label, fontsize=9, **kw)
        pg.insert_text((w / 2, h - 30), str(n + 1), fontsize=9, **kw)
        frac = last_fill if n == pages - 1 else 0.97
        if realistic and n != 2:
            frac = 0.30  # skeleton pages: the contents page out-votes them under a "most common edge" rule
        if n == 1:
            pg.insert_text((72, 100), "Chapter One", fontsize=18, **kw)
            top = 115
        else:
            top = 80
        bottom = 72 + (h - 72 - 72) * frac
        body = pymupdf.Rect(72, top, w - 72, bottom)
        # insert_textbox writes nothing when text overflows; TextWriter fills and drops the excess.
        tw = pymupdf.TextWriter(pg.rect, color=color)
        fnt = pymupdf.Font(fontfile=font) if font else pymupdf.Font("helv")
        tw.fill_textbox(body, LOREM, font=fnt, fontsize=11, align=pymupdf.TEXT_ALIGN_JUSTIFY)
        if realistic and n == 2:
            tw = pymupdf.TextWriter(pg.rect, color=color)
            for k in range(1, 48):  # dot-leader lines, right-aligned exactly 23 pt short of the margin
                s = f"{k}.{k % 7} Section heading "
                while fnt.text_length(s + ".", fontsize=11) < (w - 95) - 72:
                    s += "."
                tw.append((w - 95 - fnt.text_length(s, fontsize=11), top + 14 * k), s, font=fnt, fontsize=11)
        tw.write_text(pg)
        if tiny and n == 2:
            pg.insert_text((72, 70), "tiny note", fontsize=6, **kw)
        if overflow and n == 2:
            pg.insert_text((w - 140, 300), "This line runs far beyond the right margin", fontsize=11, **kw)
        if heading_bottom and n == 2:
            pg.draw_rect(pymupdf.Rect(72, 700, w - 72, 760), color=None, fill=(1, 1, 1))
            pg.insert_text((72, 740), "Late Section", fontsize=14, **kw)
        if qq and n == 2:
            pg.draw_rect(pymupdf.Rect(72, 300, w - 72, 320), color=None, fill=(1, 1, 1))
            pg.insert_text((72, 315), "as shown in Figure ?? above", fontsize=11, **kw)
        if teal_box and n == 2:
            pg.draw_rect(pymupdf.Rect(72, 300, w - 72, 340), color=None, fill=(0.051, 0.580, 0.533))
            pg.insert_text((80, 325), "Key finding on teal", fontsize=11, color=(1, 1, 1), **kw)
        if split and n in (1, 2):
            if n == 1:
                pg.draw_rect(pymupdf.Rect(72, bottom - 60, w - 72, bottom), color=None, fill=(0.96, 0.95, 0.93))
            else:
                pg.draw_rect(pymupdf.Rect(72, top, w - 72, top + 60), color=None, fill=(0.96, 0.95, 0.93))
    if toc:
        entries = [[1, "Chapter One", 2]]
        if heading_bottom:
            entries.append([2, "Late Section", 3])
        doc.set_toc(entries)
    md = {"title": title, "author": "", "creator": "fixture", "producer": "fixture"}
    if meta_path:
        md["subject"] = "C:" + "\\" + "Users" + "\\someone\\L05\\main.tex"
    doc.set_metadata(md)
    if lang:
        doc.xref_set_key(doc.pdf_catalog(), "Lang", "(en)")
    doc.save(path, garbage=3, deflate=True)


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-typeset"
    base.mkdir(parents=True, exist_ok=True)
    font = _font()
    if not font:
        print("selftest: cannot locate LibertinusSerif-Regular.otf via kpsewhich (needed for the clean fixture)")
        return 2
    (base / "src" / "chapters").mkdir(parents=True, exist_ok=True)
    (base / "src" / "chapters" / "ch1.tex").write_text("\\chapter{One}\nText.\n", encoding="utf-8")
    hack = base / "hack"
    (hack / "chapters").mkdir(parents=True, exist_ok=True)
    (hack / "chapters" / "ch1.tex").write_text("\\chapter{One}\n\\vspace{2cm}Text.\n", encoding="utf-8")
    budget = base / "budget.json"
    budget.write_text(json.dumps({"total": 4, "parts": [
        {"id": "cover", "title": "Cover", "pages": 1, "first": 1},
        {"id": "ch1", "title": "Chapter One", "pages": 3, "first": 2}]}), encoding="utf-8")
    clean_log = base / "clean.log"
    clean_log.write_text("This is LuaHBTeX\nOutput written on fixture.pdf (4 pages).\n", encoding="utf-8")
    logs = {
        "error": "! Undefined control sequence.\nl.12 \\foo\n",
        "missing": "Missing character: There is no ש (U+05E9) in font LibertinusSerif!\n",
        "undefined": "LaTeX Warning: Reference `fig:x' on page 3 undefined on input line 9.\n",
        "rerun": "LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.\n",
        "dup": "LaTeX Warning: Label `tab:a' multiply defined.\n",
        "overfull": "Overfull \\hbox (5.2pt too wide) in paragraph at lines 10--12\n",
    }
    for k, v in logs.items():
        (base / f"{k}.log").write_text(v, encoding="utf-8")

    def pdf(name, **kw):
        p = base / f"{name}.pdf"
        make_pdf(p, font=font, **kw)
        return p

    common = ["--budget", str(budget), "--root", str(base / "src")]
    clean = pdf("clean")
    cases = [
        ("clean dev passes", ["--pdf", str(clean), "--log", str(clean_log)] + common, 0),
        ("clean release passes", ["--pdf", str(clean), "--log", str(clean_log), "--mode", "release"] + common, 0),
    ]
    log_check = {"error": "L1", "missing": "L2", "undefined": "L3", "rerun": "L4", "dup": "L5", "overfull": "L6"}
    for k in logs:
        cases.append((f"log '{k}' fails", ["--pdf", str(clean), "--log", str(base / f"{k}.log")] + common, 1,
                      log_check[k]))
    plants = {
        "non-A4 page": (dict(small_page=True), "P1"),
        "span < 8.5 pt": (dict(tiny=True), "Z2"),
        "low-contrast grey text": (dict(color=(0.8, 0.8, 0.8)), "C1"),
        "white on Deep Teal 11 pt": (dict(teal_box=True), "C1"),
        "text beyond the margin": (dict(overflow=True), "O2"),
        "local path in metadata": (dict(meta_path=True), "M3"),
        "no bookmarks": (dict(toc=False), "P2"),
        "no /Lang": (dict(lang=False), "M2"),
        "heading in bottom quarter": (dict(heading_bottom=True), "H1"),
        "'??' unresolved marker": (dict(qq=True), "R1"),
        "split box": (dict(split=True), "S2"),
    }
    for name, (kw, chk) in plants.items():
        safe = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")
        cases.append((f"{name} fails", ["--pdf", str(pdf(safe, **kw))] + common, 1, chk))
    cases.append(("non-embedded Base-14 font fails", ["--pdf", str(_base14(base))] + common, 1, "E1"))
    short = pdf("short-last", last_fill=0.30)
    cases.append(("last chapter page 30 % passes in dev", ["--pdf", str(short)] + common, 0))
    cases.append(("last chapter page 30 % fails in release",
                  ["--pdf", str(short), "--log", str(clean_log), "--mode", "release"] + common, 1, "F1"))
    cases.append(("page count != budget fails in release",
                  ["--pdf", str(pdf("five", pages=5)), "--log", str(clean_log), "--mode", "release"] + common, 1, "P3"))
    cases.append(("varying header + contents page passes (no O2/H1 false positive)",
                  ["--pdf", str(pdf("realistic", realistic=True)), "--log", str(clean_log)] + common, 0))
    cases.append(("spacing hack in chapters fails",
                  ["--pdf", str(clean), "--budget", str(budget), "--root", str(hack)], 1, "K1"))
    return selftest(cases, pathlib.Path(__file__).resolve())


def _base14(base: pathlib.Path) -> pathlib.Path:
    p = base / "base14.pdf"
    make_pdf(p, font=None)
    return p


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
