"""FP-1 Table 1: social media use predicting later life satisfaction, by age, one panel per sex."""
from bsc_style import C, figure, read_csv

NAME = "fp1-windows"
PROVENANCE = "data"
SOURCE = "data/fp1_crosslagged.csv: Orben et al. 2022, Table 1, values as printed"
INPUTS = ["data/fp1_crosslagged.csv"]


def draw():
    rows = read_csv(INPUTS[0])
    fig, axes = figure(2.5, ncols=2, sharey=True)
    for ax, sex, title in zip(axes, ("female", "male"), ("Girls and young women", "Boys and young men")):
        for r in (r for r in rows if r["sex"] == sex):
            age, b = int(r["age"]), float(r["b"])
            low, high = float(r["ci_low"]), float(r["ci_high"])
            excludes_zero = low > 0 or high < 0
            ax.vlines(age, low, high, color=C["bsIndigo"], linewidth=1.4)
            # filled diamond against hollow circle: readable without colour
            ax.plot(age, b, "D" if excludes_zero else "o", ms=5.5, mec=C["bsIndigo"], mew=1.1,
                    mfc=C["bsIndigo"] if excludes_zero else "white")
        ax.axhline(0, color=C["bsCharcoal"], linewidth=0.8, linestyle="--")
        ax.set_title(title, loc="left", fontsize=9.5)
        ax.set_xticks(range(10, 21, 2))
        ax.set_xlabel("Age (years)")
    axes[0].set_ylabel("Cross-lagged coefficient b (95 % CI)")
    axes[0].plot([], [], "D", color=C["bsIndigo"], ls="none", label="interval excludes zero")
    axes[0].plot([], [], "o", mfc="white", mec=C["bsIndigo"], ls="none", label="interval includes zero")
    axes[0].set_ylim(-0.31, 0.2)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=2, fontsize=8.5)
    return fig
