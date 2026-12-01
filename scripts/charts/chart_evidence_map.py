"""Evidence map: number of cited sources by study design and topic (this report's evidence base only)."""
from collections import Counter

from matplotlib.patches import Rectangle

from bsc_style import C, figure, read_csv

NAME = "evidence-map"
PROVENANCE = "data"
SOURCE = "data/evidence_map.csv: one row per cited source; topic assigned by the authors"
INPUTS = ["data/evidence_map.csv"]

DESIGN_ORDER = ["meta-analysis", "umbrella review", "systematic review", "scoping review", "narrative review",
                "institutional report", "experiment", "natural experiment", "experience sampling",
                "longitudinal", "cross-sectional"]


def draw():
    rows = read_csv(INPUTS[0])
    counts = Counter((r["topic"], r["design"]) for r in rows)
    topics = sorted({r["topic"] for r in rows}, key=lambda t: (-sum(v for (a, _), v in counts.items() if a == t), t))
    present = {r["design"] for r in rows}
    designs = [d for d in DESIGN_ORDER if d in present] + sorted(present - set(DESIGN_ORDER))
    fig, ax = figure(1.25 + 0.27 * len(topics))
    for y, topic in enumerate(topics):
        for x, design in enumerate(designs):
            n = counts[(topic, design)]
            # fill darkness repeats the printed number, so nothing depends on colour
            fill = "white" if n == 0 else (C["bsIce"] if n == 1 else (C["bsSky"] if n == 2 else C["bsOcean"]))
            ax.add_patch(Rectangle((x - 0.5, y - 0.5), 1, 1, facecolor=fill, edgecolor=C["bsCharcoal"], linewidth=0.5))
            if n:
                ax.text(x, y, str(n), ha="center", va="center", fontsize=9.5, weight="bold",
                        color="white" if n >= 3 else (C["bsCharcoal"] if n == 2 else C["bsOcean"]))
        total = sum(counts[(topic, d)] for d in designs)
        ax.text(len(designs) - 0.3, y, str(total), ha="center", va="center", fontsize=9.5)
    ax.text(len(designs) - 0.3, -0.75, "All", ha="center", va="bottom", fontsize=9, weight="bold")
    ax.set_xlim(-0.5, len(designs) + 0.1)
    ax.set_ylim(len(topics) - 0.5, -0.5)
    ax.set_xticks(range(len(designs)), designs, rotation=35, ha="right", rotation_mode="anchor")
    ax.set_yticks(range(len(topics)), topics)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    return fig
