"""Shared chart style. The palette is read from bsc-colors.sty; the typeface is the CLS sans face.

Every chart is a module chart_<name>.py with:
    NAME        output file stem (figures/<NAME>.pdf)
    PROVENANCE  one of PROVENANCE_VALUES (required, no default)
    SOURCE      where the numbers come from, in words
    INPUTS      project-relative data files it reads
    draw()      returns a matplotlib Figure
Figures are made at the size they are printed (never rescaled), so the 8.5 pt floor holds.
"""
from __future__ import annotations

import csv
import os
import re
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
COLORS_STY = ROOT / "bsc-colors.sty"
FIGURES = ROOT / "figures"
PROVENANCE_VALUES = ("data", "illustrative", "author_assessment")
TEXT_WIDTH_IN = 160 / 25.4
FONT_DIR = Path(os.environ["LOCALAPPDATA"], "Programs", "MiKTeX", "fonts", "opentype", "public", "libertinus-fonts")
FONT_FILES = [FONT_DIR / "LibertinusSans-Regular.otf", FONT_DIR / "LibertinusSans-Bold.otf"]


def palette() -> dict[str, str]:
    found = re.findall(r"\\definecolor\{(bs\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}", COLORS_STY.read_text(encoding="utf-8"))
    if len(found) < 6:
        raise SystemExit("bsc-colors.sty: palette not found")
    return {name: "#" + value for name, value in found}


C = palette()


def apply() -> None:
    for font in FONT_FILES:
        if not font.is_file():
            raise SystemExit(f"font missing: {font.name} (package libertinus-fonts)")
        font_manager.fontManager.addfont(str(font))
    plt.rcParams.update({
        "font.family": font_manager.FontProperties(fname=str(FONT_FILES[0])).get_name(),
        "font.size": 9.5, "axes.titlesize": 10, "axes.labelsize": 9.5,
        "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 9,
        "text.color": C["bsCharcoal"], "axes.labelcolor": C["bsCharcoal"], "axes.edgecolor": C["bsCharcoal"],
        "xtick.color": C["bsCharcoal"], "ytick.color": C["bsCharcoal"], "axes.titlecolor": C["bsIndigo"],
        "axes.titleweight": "bold", "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.8, "legend.frameon": False, "pdf.fonttype": 42,
        "axes.unicode_minus": True, "savefig.bbox": None, "figure.constrained_layout.use": True,
    })


def figure(height_in: float, width_in: float = TEXT_WIDTH_IN, **kwargs):
    return plt.subplots(figsize=(width_in, height_in), **kwargs)


# The report is written in British English. Data files keep the wording of their sources, so every
# label read from them is normalised here, once, for all charts. Stems only (never "size" and the like).
BRITISH_STEMS = {"internaliz": "internalis", "externaliz": "externalis", "personaliz": "personalis",
                 "organiz": "organis", "prioritiz": "prioritis", "summariz": "summaris", "minimiz": "minimis",
                 "standardiz": "standardis", "behavior": "behaviour"}


def british(text: str) -> str:
    for american, own in BRITISH_STEMS.items():
        text = re.sub(american, lambda m: own[0].upper() + own[1:] if m.group()[0].isupper() else own,
                      text, flags=re.IGNORECASE)
    return text


def read_csv(relative: str) -> list[dict[str, str]]:
    with (ROOT / relative).open(encoding="utf-8-sig", newline="") as fh:
        return [{k: british(v) for k, v in row.items()} for row in csv.DictReader(fh)]


def save(fig, name: str) -> Path:
    FIGURES.mkdir(exist_ok=True)
    target = FIGURES / f"{name}.pdf"
    fig.savefig(target, metadata={"CreationDate": None, "Creator": None, "Producer": None})
    plt.close(fig)
    return target
