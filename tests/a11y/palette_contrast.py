"""WCAG 2.x contrast ratios for the Beyond the Scroll palette (detector-owned check, C-04).

Reads colour tokens directly from bsc-colors.sty so the CLS stays the single source of truth.

Thresholds: AA normal text 4.5:1, AA large text (>=18 pt or >=14 pt bold) 3:1,
non-text UI/graphics (WCAG 1.4.11) 3:1.
Negative control: #767676 on white is the textbook 4.54 pass and #777777 the 4.48 fail;
the script exits 1 if its own maths does not reproduce that boundary.
Usage: .venv\\Scripts\\python.exe -I tests/a11y/palette_contrast.py
"""
import itertools
import pathlib
import re
import sys

COLORS_STY = pathlib.Path(__file__).resolve().parents[2] / "bsc-colors.sty"


def load_palette() -> dict[str, str]:
    found = re.findall(r"\\definecolor\{(bs\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}",
                       COLORS_STY.read_text(encoding="utf-8"))
    if len(found) < 6:
        raise SystemExit("bsc-colors.sty: palette not found")
    pal = {name: "#" + value.upper() for name, value in found}
    if "#FFFFFF" not in pal.values():
        pal["bsWhite"] = "#FFFFFF"
    return pal


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def verdict(r: float) -> str:
    if r >= 7.0:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3.0:
        return "AA-large/graphics only"
    return "FAIL"


def main() -> int:
    palette = load_palette()
    # Negative control on the known WCAG boundary.
    if not (ratio("#767676", "#FFFFFF") >= 4.5 > ratio("#777777", "#FFFFFF")):
        print("NEGATIVE CONTROL FAILED: contrast maths does not reproduce the 4.5:1 boundary")
        return 1
    print("negative control: #767676/#FFFFFF = %.2f (pass), #777777/#FFFFFF = %.2f (fail): OK"
          % (ratio("#767676", "#FFFFFF"), ratio("#777777", "#FFFFFF")))
    print("%-13s %-13s %6s  %s" % ("colour A", "colour B", "ratio", "verdict"))
    for a, b in itertools.combinations(palette, 2):
        r = ratio(palette[a], palette[b])
        print("%-13s %-13s %6.2f  %s" % (a, b, r, verdict(r)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
