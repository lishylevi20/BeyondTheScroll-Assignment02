"""Dump every text span of a PDF page with its position, font and code points.

Used by BIDI-001 investigation and intended for reuse by the qa-bidi Skill:
the *logical* text order (what search/copy sees) is the span text, while the
*visual* order is revealed by the x-coordinates of individual characters.

Usage:
    python scripts/pdf_spans.py <file.pdf> <page-1-based> <out.txt> [--chars]
"""
import sys

import pymupdf


def main() -> int:
    pdf, page_no, out_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    with_chars = "--chars" in sys.argv
    doc = pymupdf.open(pdf)
    page = doc[page_no - 1]
    raw = page.get_text("rawdict")
    with open(out_path, "w", encoding="utf-8") as out:
        for block in raw["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    text = "".join(c["c"] for c in span["chars"])
                    x0, y0, x1, _ = span["bbox"]
                    odd = [f"U+{ord(c):04X}" for c in text if ord(c) > 0x2000]
                    out.write(
                        f"y={y0:6.1f} x0={x0:7.2f} x1={x1:7.2f} "
                        f"font={span['font']:<24} text={text!r} non-latin={odd}\n"
                    )
                    if with_chars:
                        for c in span["chars"]:
                            out.write(
                                f"    char {c['c']!r} U+{ord(c['c']):04X} "
                                f"x0={c['bbox'][0]:7.2f}\n"
                            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
