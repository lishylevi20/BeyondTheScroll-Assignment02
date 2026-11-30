"""WCAG 2.x contrast ratios for the Beyond the Scroll palette (detector-owned check, C-04).

Palette is hard-coded from CLAUDE.md / prompts/03 §6 because the CLS does not exist yet.
TODO (CLS stage 1): parse the colour tokens from the CLS so the CLS stays the single source.

Thresholds: AA normal text 4.5:1, AA large text (>=18 pt or >=14 pt bold) 3:1,
non-text UI/graphics (WCAG 1.4.11) 3:1.
Negative control: #767676 on white is the textbook 4.54 pass and #777777 the 4.48 fail;
the script exits 1 if its own maths does not reproduce that boundary.
Usage: .venv\\Scripts\\python.exe -I tests/a11y/palette_contrast.py
"""
import itertools
import sys

PALETTE = {
    "MidnightNavy": "#102135",
    "DeepTeal": "#0D9488",
    "BrightTeal": "#45C9BC",
    "WarmCoral": "#F5AE83",
    "Ivory": "#F5F2EC",
    "Charcoal": "#253341",
    "White": "#FFFFFF",
}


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
    # Negative control on the known WCAG boundary.
    if not (ratio("#767676", "#FFFFFF") >= 4.5 > ratio("#777777", "#FFFFFF")):
        print("NEGATIVE CONTROL FAILED: contrast maths does not reproduce the 4.5:1 boundary")
        return 1
    print("negative control: #767676/#FFFFFF = %.2f (pass), #777777/#FFFFFF = %.2f (fail): OK"
          % (ratio("#767676", "#FFFFFF"), ratio("#777777", "#FFFFFF")))
    print("%-13s %-13s %6s  %s" % ("colour A", "colour B", "ratio", "verdict"))
    for a, b in itertools.combinations(PALETTE, 2):
        r = ratio(PALETTE[a], PALETTE[b])
        print("%-13s %-13s %6.2f  %s" % (a, b, r, verdict(r)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
