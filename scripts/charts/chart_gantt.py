"""Roadmap Gantt chart with WBS codes (a plan, not a record of work done)."""
from bsc_style import C, figure, read_csv

NAME = "gantt"
PROVENANCE = "author_assessment"
SOURCE = "data/wbs.csv: planned schedule proposed by the authors"
INPUTS = ["data/wbs.csv"]


def draw():
    rows = read_csv(INPUTS[0])
    fig, ax = figure(0.45 + 0.22 * len(rows))
    for y, row in enumerate(rows):
        start, length = float(row["start_week"]), float(row["duration_weeks"])
        if row.get("milestone", "0").strip() == "1":
            ax.plot(start, y, marker="D", ms=7, color=C["bsMagenta"], mec=C["bsMidnight"], mew=0.9, ls="none")
        else:
            ax.barh(y, length, left=start, height=0.62, color=C["bsViolet"], edgecolor=C["bsIndigo"], linewidth=0.7)
        ax.text(1.01, y, row["role"], transform=ax.get_yaxis_transform(), va="center", fontsize=8.5)
    ax.set_yticks(range(len(rows)), [f"{r['wbs']}  {r['task']}" for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 45)
    ax.set_xticks(range(0, 43, 6))
    ax.set_xlabel("Planned week")
    ax.grid(axis="x", color=C["bsLavender"], linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.text(1.01, 1.01, "Lead role", transform=ax.transAxes, va="bottom", fontsize=9, weight="bold", color=C["bsIndigo"])
    fig.get_layout_engine().set(rect=(0, 0, 0.86, 1))
    return fig
