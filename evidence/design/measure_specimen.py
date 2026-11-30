"""Measure the typography specimen: embedding, digit advance widths, Hebrew round-trip, preview PNG."""
import collections
import sys
from pathlib import Path

import pymupdf

pdf = pymupdf.open(sys.argv[1])
page = pdf[0]
for f in pdf.get_page_fonts(0, full=True):
    print(f"font: {f[3].split('+', 1)[-1]} ext={f[1]} subset={'+' in f[3]} tounicode={pdf.xref_get_key(f[0], 'ToUnicode')[0] != 'null'}")

rows = collections.defaultdict(list)
for block in page.get_text("rawdict")["blocks"]:
    for line in block.get("lines", []):
        text = "".join(c["c"] for s in line["spans"] for c in s["chars"]).strip()
        for run in ("1111111111", "8888888888"):
            if run in text:
                chars = [c for s in line["spans"] for c in s["chars"] if c["c"] == run[0]]
                rows[run].append(round(chars[-1]["origin"][0] - chars[0]["origin"][0], 2))
labels = ["serif proportional", "serif tabular", "sans tabular"]
for label, a, b in zip(labels, rows["1111111111"], rows["8888888888"]):
    print(f"digits {label}: span(1x10)={a} span(8x10)={b} equal={abs(a - b) < 0.05}")

text = page.get_text()
alphabet = set("אבגדהוזחטיכךלמםנןסעפףצץקרשת")
counts = collections.Counter(c for c in text if 0x05D0 <= ord(c) <= 0x05EA)
extra_words = collections.Counter(c for c in "מילה באנגלית, נגן, ינשוף; שלום עולם" if c in alphabet)
expected = collections.Counter({c: 4 for c in alphabet}) + extra_words
bad = [hex(ord(c)) for c in text if 0xE000 <= ord(c) <= 0xF8FF or 0xFB1D <= ord(c) <= 0xFB4F]
print(f"hebrew: forms={len(alphabet)} multiset_equal={counts == expected} private_or_presentation={bad}")
page.get_pixmap(dpi=150).save(str(Path(__file__).with_name("type-specimen-150dpi.png")))
