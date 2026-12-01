"""Risk matrix: likelihood by impact, author assessment. Risks are named in the accompanying table."""
from collections import defaultdict

from matplotlib.patches import Rectangle

from bsc_style import C, figure, read_csv

NAME = "risk-matrix"
PROVENANCE = "author_assessment"
SOURCE = "data/risks.csv: likelihood and impact (1-5) assessed by the authors"
INPUTS = ["data/risks.csv"]


def draw():
    cells = defaultdict(list)
    for row in read_csv(INPUTS[0]):
        cells[(int(row["likelihood"]), int(row["impact"]))].append(row["id"])
    fig, ax = figure(2.7, width_in=3.9)
    for x in range(1, 6):
        for y in range(1, 6):
            product = x * y
            # three bands; the number in the corner carries the meaning, the fill only supports it
            fill = C["bsLavender"] if product <= 6 else (C["bsMagenta"] if product >= 15 else "white")
            ax.add_patch(Rectangle((x - 0.5, y - 0.5), 1, 1, facecolor=fill, edgecolor=C["bsIndigo"], linewidth=0.6))
            ax.text(x + 0.45, y - 0.45, str(product), ha="right", va="bottom", fontsize=8.5,
                    color="white" if product >= 15 else C["bsCharcoal"])
    for (x, y), ids in cells.items():
        ax.text(x, y + 0.08, "\n".join(", ".join(ids[i:i + 2]) for i in range(0, len(ids), 2)),
                ha="center", va="center", weight="bold",
                color="white" if x * y >= 15 else C["bsIndigo"], fontsize=9.5)
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_yticks(range(1, 6))
    ax.set_xlabel("Likelihood (1 low, 5 high)")
    ax.set_ylabel("Impact (1 low, 5 high)")
    ax.set_aspect("auto")
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    return fig
