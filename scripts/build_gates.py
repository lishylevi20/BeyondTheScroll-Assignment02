"""Post-build gates (PRD §14, §24.2): log cleanliness, page geometry, fonts, placeholders."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pymupdf

ALLOWED_FONT_PREFIXES = ("Libertinus",)
LOG_RULES = [
    ("TeX error", r"^! .*"),
    ("undefined reference/citation", r"(?:LaTeX|Package \w+) Warning: (?:Reference|Citation) .*undefined.*"),
    ("undefined references remain", r"There were undefined references.*"),
    ("rerun required", r".*(?:Label\(s\) may have changed|Rerun to get|Please \(re\)run).*"),
    ("missing glyph", r"Missing character:.*"),
    ("duplicate label", r".*multiply[- ]defined.*"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", type=Path, required=True)
    ap.add_argument("--pdf", type=Path, required=True)
    ap.add_argument("--blg", type=Path)
    ap.add_argument("--expect-pages", type=int)
    ap.add_argument("--final", action="store_true", help="submission gates: no placeholders")
    a = ap.parse_args()
    log = a.log.read_text(encoding="utf-8", errors="replace")
    errors = []
    for name, pattern in LOG_RULES:
        hits = re.findall(pattern, log, re.M)
        errors += [f"{name}: {h.strip()[:140]}" for h in hits[:5]]
    for kind, amount in re.findall(r"Overfull \\([hv])box \(([\d.]+)pt too", log):
        if float(amount) > 1.0:
            errors.append(f"overfull {kind}box {amount}pt")
    if a.blg and a.blg.is_file():
        blg = a.blg.read_text(encoding="utf-8", errors="replace")
        errors += [f"biber: {l.strip()[:140]}" for l in blg.splitlines() if re.search(r"> (ERROR|WARN) ", l)]
    placeholders = len(re.findall(r"^bsc-placeholder:", log, re.M))

    doc = pymupdf.open(a.pdf)
    for i, page in enumerate(doc, 1):
        w, h = page.rect.width, page.rect.height
        if abs(w - 595.28) > 1 or abs(h - 841.89) > 1:
            errors.append(f"page {i} is not A4: {w:.1f}x{h:.1f}")
    fonts = {}
    for i in range(len(doc)):
        for f in doc.get_page_fonts(i, full=True):
            fonts[f[3]] = f[1]
    for name, ext in sorted(fonts.items()):
        bare = name.split("+", 1)[-1]
        if ext in ("", "n/a"):
            errors.append(f"font not embedded: {name}")
        # David CLM supplies only the shekel sign, and only in documents that load the BiDi layer
        allowed = ALLOWED_FONT_PREFIXES + (("DavidCLM",) if "bsc-bidi.sty" in log else ())
        if not bare.startswith(allowed):
            errors.append(f"font outside the design system: {bare}")
    if a.expect_pages and len(doc) != a.expect_pages:
        errors.append(f"page count {len(doc)} != {a.expect_pages}")
    if a.final and placeholders:
        errors.append(f"{placeholders} placeholder(s) remain (submission build)")

    for e in errors[:60]:
        print(f"FAIL gate: {e}")
    print(f"pages={len(doc)} fonts={len(fonts)} placeholders={placeholders} gates={'FAIL' if errors else 'PASS'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
