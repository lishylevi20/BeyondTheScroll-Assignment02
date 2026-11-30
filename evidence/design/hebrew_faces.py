"""Are the Hebrew glyphs of the Libertinus faces really distinct designs? Plus visual order in the specimen."""
import os
from pathlib import Path

import pymupdf
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont

DIR = Path(os.environ["LOCALAPPDATA"], "Programs", "MiKTeX", "fonts", "opentype", "public", "libertinus-fonts")
HEB = [chr(c) for c in range(0x05D0, 0x05EB)]


def glyphs(face):
    f = TTFont(DIR / f"Libertinus{face}.otf")
    cmap, gs = f.getBestCmap(), f.getGlyphSet()
    out, ink = [], 0.0
    for ch in HEB:
        rec, area = RecordingPen(), AreaPen(gs)
        gs[cmap[ord(ch)]].draw(rec)
        gs[cmap[ord(ch)]].draw(area)
        out.append(rec.value)
        ink += abs(area.value)
    return out, ink


faces = ["Serif-Regular", "Serif-Bold", "Sans-Regular", "Sans-Bold"]
data = {f: glyphs(f) for f in faces}
for f in faces:
    print(f"{f}: Hebrew ink area={data[f][1]:.0f}")
for a, b in [("Serif-Regular", "Sans-Regular"), ("Serif-Bold", "Sans-Bold"), ("Serif-Regular", "Serif-Bold"),
             ("Sans-Regular", "Sans-Bold")]:
    same = sum(x == y for x, y in zip(data[a][0], data[b][0]))
    print(f"identical outlines {a} vs {b}: {same}/27")

page = pymupdf.open(Path(__file__).with_name("type-specimen.pdf"))[0]
for block in page.get_text("rawdict")["blocks"]:
    for line in block.get("lines", []):
        chars = [c for s in line["spans"] for c in s["chars"]]
        x = {c["c"]: c["origin"][0] for c in chars}
        if "א" in x and "ת" in x and len(chars) >= 27:
            print(f"order y={line['bbox'][1]:.0f} font={line['spans'][0]['font']}: alef x={x['א']:.1f} tav x={x['ת']:.1f} rtl={x['א'] > x['ת']}")
