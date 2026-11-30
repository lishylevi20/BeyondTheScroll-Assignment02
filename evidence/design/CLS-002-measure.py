"""Gap above and below every heading (line bounding boxes, as the detector measures) and coral shapes."""
import sys

import pymupdf

HEADING_SIZES = {13.45, 11.46}
doc = pymupdf.open(sys.argv[1])
for pno, page in enumerate(doc, 1):
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(s["text"] for s in line["spans"]).strip()
            if text:
                lines.append((line["bbox"][1], line["bbox"][3], round(line["spans"][-1]["size"], 1), text))
    lines.sort()
    for i, (y0, y1, size, text) in enumerate(lines):
        if any(abs(size - h) <= .1 for h in HEADING_SIZES) and text[0].isdigit() and 0 < i < len(lines) - 1:
            print(f"p{pno} {size:>5} above {y0 - lines[i - 1][1]:5.1f}  below {lines[i + 1][0] - y1:5.1f}  {text[:60]}")
    for d in page.get_drawings():
        fill = d.get("fill")
        if fill and abs(fill[0] - 245 / 255) < .01 and abs(fill[1] - 174 / 255) < .01:
            r = d["rect"]
            print(f"p{pno} coral rect x {r.x0:.1f}-{r.x1:.1f} y {r.y0:.1f}-{r.y1:.1f} (h {r.height:.1f})")
        stroke = d.get("color")
        if stroke and abs(stroke[0] - 245 / 255) < .01 and abs(stroke[1] - 174 / 255) < .01:
            r = d["rect"]
            print(f"p{pno} coral stroke x {r.x0:.1f}-{r.x1:.1f} y {r.y0:.1f}-{r.y1:.1f} (h {r.height:.1f}, w {d.get('width')})")
    for i, (y0, y1, size, text) in enumerate(lines):
        if text.startswith("Placeholder:"):
            print(f"p{pno} placeholder label y0 {y0:.1f}")
