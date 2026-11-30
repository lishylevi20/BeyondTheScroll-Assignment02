"""D-005: words/page and characters/line for candidate body settings on A4, 25 mm sides, 24 mm top/bottom."""
import statistics
import subprocess
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "L05-production" / "leading"
OUT.mkdir(parents=True, exist_ok=True)
PARA = ("Layout dummy text, not a research finding. Reviews describe associations that differ across "
        "individuals, platforms and measures. Surveys capture a single point in time and cannot establish "
        "direction, while longitudinal and experimental designs offer stronger but bounded evidence. "
        "Interpretation therefore requires attention to effect sizes, sampling frames and the context in "
        "which young people use digital services. ")
CASES = {"11on15 (body, proposed)": (11, 15), "11on15.5 (body, proposed)": (11, 15.5),
         "11on16": (11, 16), "11on20.4 (one-and-a-half spacing)": (11, 20.4), "12on21.75 (handbook upper)": (12, 21.75)}
for i, (label, (size, lead)) in enumerate(CASES.items()):
    (OUT / f"l{i}.tex").write_text(
        "\\documentclass{article}\\usepackage[a4paper,left=25mm,right=25mm,top=24mm,bottom=24mm]{geometry}\n"
        "\\usepackage{fontspec,microtype}\\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular]\n"
        "\\pagestyle{empty}\\setlength{\\parskip}{5pt}\\setlength{\\parindent}{0pt}\\raggedbottom\n"
        f"\\begin{{document}}\\fontsize{{{size}}}{{{lead}}}\\selectfont\n" + "\n\n".join([PARA] * 30) +
        "\n\\end{document}\n", encoding="ascii")
    subprocess.run(["lualatex", "--disable-installer", "-interaction=nonstopmode", "-halt-on-error", f"l{i}.tex"],
                   cwd=OUT, check=True, capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
    page = pymupdf.open(OUT / f"l{i}.pdf")[0]
    lines = [l.strip() for l in page.get_text().splitlines() if len(l.strip()) > 60]
    print(f"{label}: words/page={len(page.get_text().split())} median chars/line={statistics.median(map(len, lines)):.0f}")
