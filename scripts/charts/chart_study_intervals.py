"""Per-study published estimates. No pooling; one metric and one axis per panel; associations only."""
from bsc_style import C, figure, read_csv

NAME = "study-intervals"
PROVENANCE = "data"
SOURCE = "data/study_estimates.csv: values as stated in each study's abstract, untransformed"
INPUTS = ["data/study_estimates.csv"]

AUTHORS = {"saiphoo2019meta": "Saiphoo & Vahedi 2019", "ivie2020meta": "Ivie et al. 2020",
           "riehm2019associations": "Riehm et al. 2019"}
PANELS = {"A": ("Correlation r (meta-analyses)", 0.0), "B": ("Adjusted relative risk ratio vs no use (1 study)", 1.0)}


def draw():
    rows = read_csv(INPUTS[0])
    groups = {key: [r for r in rows if r["panel"] == key] for key in PANELS}
    fig, axes = figure(1.0 + 0.3 * len(rows) + 0.5, nrows=2,
                       gridspec_kw={"height_ratios": [len(groups[k]) + 0.6 for k in PANELS]})
    for ax, key in zip(axes, PANELS):
        title, null = PANELS[key]
        labels = []
        for y, r in enumerate(groups[key]):
            estimate = float(r["estimate"])
            digits = 3 if key == "A" and r["ci_low"] else 2
            if r["ci_low"] and r["ci_high"]:
                low, high = float(r["ci_low"]), float(r["ci_high"])
                ax.hlines(y, low, high, color=C["bsIndigo"], linewidth=1.6)
                ax.vlines([low, high], y - 0.14, y + 0.14, color=C["bsIndigo"], linewidth=1.2)
                ax.plot(estimate, y, "s", color=C["bsCyan"], mec=C["bsMidnight"], ms=6)
                value = f"{estimate:.{digits}f} [{low:.{digits}f}, {high:.{digits}f}]"
            else:
                ax.plot(estimate, y, "o", mfc="white", mec=C["bsIndigo"], mew=1.4, ms=6.5)
                value = f"{estimate:.{digits}f} (no CI reported)"
            ax.text(1.01, y, value, transform=ax.get_yaxis_transform(), va="center", fontsize=8.5)
            if key == "A":
                labels.append(f"{AUTHORS.get(r['cite_key'], r['cite_key'])}: {r['label'].split(' (')[0].lower()}")
            else:
                labels.append(r["label"])
        ax.axvline(null, color=C["bsCharcoal"], linewidth=0.8, linestyle="--")
        ax.set_yticks(range(len(labels)), labels)
        ax.set_ylim(len(labels) - 0.5, -0.5)
        ax.tick_params(axis="y", length=0)
        ax.set_title(title, loc="left", fontsize=9.5)
    axes[0].set_xlim(-0.02, 0.25)
    axes[1].set_xlim(0.8, 3.6)
    fig.get_layout_engine().set(rect=(0, 0, 0.8, 1))
    return fig
