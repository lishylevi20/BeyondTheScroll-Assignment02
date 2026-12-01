"""Rank robustness: in how many weight sets each design alternative takes each rank (author assessment)."""
import sys
from pathlib import Path

from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from decision_matrix import analyse, ranks  # noqa: E402

from bsc_style import C, figure  # noqa: E402

NAME = "decision-sensitivity"
PROVENANCE = "author_assessment"
SOURCE = "data/decision_matrix.csv via scripts/analysis/decision_matrix.py: author scores and weights"
INPUTS = ["data/decision_matrix.csv", "scripts/analysis/decision_matrix.py"]

# data/decision_matrix.provenance.md
NAMES = {"A1": "A1 screen-time tools", "A2": "A2 hard limits", "A3": "A3 parental monitoring",
         "A4": "A4 digital literacy", "A5": "A5 regulation or design codes", "A6": "A6 Digital Balance Framework"}


def draw():
    results = analyse()
    base = results["baseline"]
    order = sorted(base, key=base.get, reverse=True)
    all_ranks = [ranks(s) for s in results.values()]
    n_ranks = len(order)
    fig, ax = figure(0.62 + 0.25 * len(order))
    for y, name in enumerate(order):
        for rank in range(1, n_ranks + 1):
            count = sum(r[name] == rank for r in all_ranks)
            fill = "white" if count == 0 else (C["bsIndigo"] if count > len(all_ranks) / 2 else C["bsLavender"])
            ax.add_patch(Rectangle((rank - 0.5, y - 0.5), 1, 1, facecolor=fill, edgecolor=C["bsCharcoal"],
                                   linewidth=0.5))
            if count:
                ax.text(rank, y, str(count), ha="center", va="center", fontsize=9.5, weight="bold",
                        color="white" if fill == C["bsIndigo"] else C["bsIndigo"])
        ax.text(1.02, y, f"{base[name]:.2f}", transform=ax.get_yaxis_transform(), va="center", fontsize=9)
    ax.text(1.02, 1.02, "Score", transform=ax.transAxes, fontsize=9, weight="bold", color=C["bsIndigo"], va="bottom")
    ax.set_xlim(0.5, n_ranks + 0.5)
    ax.set_ylim(len(order) - 0.5, -0.5)
    ax.set_xticks(range(1, n_ranks + 1), [f"Rank {i}" for i in range(1, n_ranks + 1)])
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(order)), [NAMES.get(n, n) for n in order])
    ax.set_xlabel(f"Number of weight sets, out of {len(all_ranks)}, giving that rank (ties share a rank)")
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.get_layout_engine().set(rect=(0, 0, 0.93, 1))
    return fig
