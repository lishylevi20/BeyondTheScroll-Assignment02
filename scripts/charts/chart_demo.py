"""Style demonstration for the showcase document only. The numbers are synthetic and mean nothing."""
from bsc_style import C, figure

NAME = "demo-synthetic"
PROVENANCE = "illustrative"
SOURCE = "synthetic numbers written in this script; used only in tests/template-demo.tex"
INPUTS: list[str] = []


def draw():
    fig, ax = figure(2.3)
    labels = ["Category A", "Category B", "Category C", "Category D"]
    first, second = [3, 5, 2, 4], [4, 3, 3, 2]
    y = range(len(labels))
    ax.barh([v - 0.2 for v in y], first, 0.38, color=C["bsIndigo"], label="Series 1")
    ax.barh([v + 0.2 for v in y], second, 0.38, color=C["bsViolet"], edgecolor=C["bsMidnight"],
            hatch="///", linewidth=0.8, label="Series 2")
    ax.set_yticks(list(y), labels)
    ax.invert_yaxis()
    ax.set_xlabel("Arbitrary units")
    ax.set_title("ILLUSTRATIVE: synthetic data", loc="left")
    ax.legend(loc="lower right")
    return fig
