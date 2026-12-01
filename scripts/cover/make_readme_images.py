"""README images: page previews from the committed release PDFs and an original 1600x400 banner.

Usage: python scripts/cover/make_readme_images.py   (writes evidence/design/readme/)
The banner reuses the seeded network of the cover and the palette of bsc-colors.sty; its only text is
the report title. Deterministic: the same release files give the same images.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "charts")]
sys.dont_write_bytecode = True
import bsc_style  # noqa: E402  (palette from the CLS, Libertinus fonts)
import make_cover  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import Arc, Circle  # noqa: E402

ROOT = bsc_style.ROOT
OUT = ROOT / "evidence" / "design" / "readme"
REPORT = ROOT / "release" / "Beyond_the_Scroll_Final_Report.pdf"
BIDI = ROOT / "release" / "bidi-validation.pdf"
DPI = 110


def page(pdf: Path, number: int) -> Image.Image:
    pix = pymupdf.open(pdf)[number - 1].get_pixmap(dpi=DPI)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def banner(target: Path) -> None:
    c = bsc_style.C
    rng = random.Random(make_cover.SEED)
    fig = plt.figure(figsize=(16, 4), dpi=100)
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, 1600)
    ax.set_ylim(400, 0)
    ax.axis("off")
    fig.patch.set_facecolor(c["bsMidnight"])
    focus = (1290, 200)
    points = [focus]
    while len(points) < 70:  # network on the right half, clear of the title
        p = (rng.uniform(860, 1580), rng.uniform(20, 380))
        if all(math.dist(p, q) >= (80 if q == focus else 42) for q in points):
            points.append(p)
    for i, p in enumerate(points):
        near = sorted((j for j in range(len(points)) if j != i), key=lambda j: math.dist(p, points[j]))
        for j in near[: 6 if i == 0 else rng.choice((1, 2, 2, 3))]:
            ax.plot(*zip(p, points[j]), color=c["bsViolet"], linewidth=0.8, alpha=0.4)
    for k, radius in enumerate((42, 70, 104, 146)):
        start = rng.uniform(0, 360)
        for part in range(3):
            a0 = start + 120 * part
            ax.add_patch(Arc(focus, 2 * radius, 2 * radius, theta1=a0, theta2=a0 + rng.uniform(55, 95),
                             color=c["bsMagenta"], linewidth=2.6 - 0.45 * k, alpha=0.95 - 0.18 * k))
    for p in points[1:]:
        ax.add_patch(Circle(p, rng.choice((3.5, 4.5, 6, 8, 11)),
                            color=c[rng.choice(("bsViolet", "bsViolet", "bsCyan", "bsLavender"))]))
    ax.add_patch(Circle(focus, 20, color=c["bsMagenta"]))
    ax.add_patch(Circle(focus, 8, color=c["bsMidnight"]))
    bold = font_manager.FontProperties(fname=str(bsc_style.FONT_FILES[1]), size=64)
    ax.text(90, 185, "BEYOND", color="white", fontproperties=bold, va="baseline")
    ax.text(90, 285, "THE SCROLL", color="white", fontproperties=bold, va="baseline")
    ax.plot((94, 270), (325, 325), color=c["bsMagenta"], linewidth=4)
    fig.savefig(target, dpi=100, facecolor=c["bsMidnight"], metadata={"Software": None})
    plt.close(fig)


def main() -> None:
    bsc_style.apply()
    OUT.mkdir(parents=True, exist_ok=True)
    page(REPORT, 1).save(OUT / "01-cover-report-p01.png")
    left, right = page(REPORT, 3), page(REPORT, 7)
    pair = Image.new("RGB", (left.width + right.width + 24, left.height), bsc_style.C["bsViolet"])
    pair.paste(left, (0, 0))
    pair.paste(right, (left.width + 24, 0))
    pair.save(OUT / "02-contents-p03-and-literature-p07.png")
    page(REPORT, 21).save(OUT / "03-framework-architecture-report-p21.png")
    page(REPORT, 22).save(OUT / "04-roadmap-gantt-raci-report-p22.png")
    page(BIDI, 3).save(OUT / "05-bidi-mixed-numerics-bidi-p03.png")
    banner(OUT / "banner-1600x400.png")
    for image in sorted(OUT.glob("*.png")):
        print(image.name, Image.open(image).size)


if __name__ == "__main__":
    main()
