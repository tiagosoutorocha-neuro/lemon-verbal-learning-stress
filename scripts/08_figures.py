"""Figures, drawn from the result tables (figure 1 also uses the participant data).

figure_1  outcomes by cohort, unadjusted
figure_2  standardised associations within each cohort
figure_3  cohort difference before and after adding predictor blocks
figure_4  partial correlations within each cohort
figure_s1 leave-one-out refits of the cognitive block in the older cohort
graphical_abstract, graphical_abstract_wide  illustrated summary (see graphical_abstract.py)
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from scipy import stats

import graphical_abstract
from common import (BLOCKS, COGNITIVE, FIGURES, LABELS, LEARNING, PSYCHOSOCIAL, STRESS, TABLES,
                    TARGET, load_analysis_data)

COLOUR = {"young": "#0072B2", "older": "#C04E00"}
MARKER = {"young": "o", "older": "s"}
NAME = {"young": "Young (20-35)", "older": "Older (55-80)"}
GREY = "#6B6B6B"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 9,
    "axes.titlelocation": "left",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "legend.frameon": False,
    "savefig.dpi": 400,
})


def letter(ax, text, dx):
    ax.text(dx, 1.04, text, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")


def zero_line(ax):
    ax.axvline(0, color=GREY, lw=1.0, zorder=1.5)


def figure_1():
    data = load_analysis_data()
    rng = np.random.default_rng(1)  # horizontal jitter only
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.2), layout="constrained")
    panels = [(LEARNING, "Words recalled, CVLT trials 1-5 (max. 80)", (20, 82)),
              (STRESS, "Perceived stress, PSQ (0-100)", (-4, 82))]
    for ax, (outcome, ylabel, limits), name in zip(axes, panels, "ab"):
        ticks = []
        for x, cohort in enumerate(["young", "older"]):
            y = data.loc[data["cohort"] == cohort, outcome].dropna().to_numpy()
            ax.scatter(x - 0.1 + rng.uniform(-0.16, 0.16, len(y)), y, s=11, color=COLOUR[cohort],
                       marker=MARKER[cohort], alpha=0.35, lw=0)
            half = stats.t.ppf(0.975, len(y) - 1) * y.std(ddof=1) / np.sqrt(len(y))
            ax.errorbar(x + 0.24, y.mean(), yerr=half, fmt=MARKER[cohort], color=COLOUR[cohort],
                        ms=6, capsize=3, lw=1.4)
            ticks.append(f"{NAME[cohort]}\nn = {len(y)}")
        ax.set(xticks=[0, 1], xticklabels=ticks, xlim=(-0.5, 1.5), ylim=limits, ylabel=ylabel)
        ax.tick_params(axis="x", length=0)
        letter(ax, name, -0.15)
    return fig


def figure_2():
    table = pd.read_csv(TABLES / "within_cohort_coefficients.csv")
    table = table[table["sample"] == "common"]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.3), sharex=True, layout="constrained")
    for ax, outcome, name in zip(axes, [LEARNING, STRESS], "ab"):
        predictors = BLOCKS[TARGET[outcome]]
        for cohort, shift in [("young", -0.14), ("older", 0.14)]:
            rows = table[(table["cohort"] == cohort) & (table["outcome"] == outcome)]
            rows = rows.set_index("predictor").loc[predictors]
            for i, (_, r) in enumerate(rows.iterrows()):
                ax.errorbar(r["estimate"], i + shift,
                            xerr=[[r["estimate"] - r["ci_low"]], [r["ci_high"] - r["estimate"]]],
                            fmt=MARKER[cohort], color=COLOUR[cohort], ms=5.5, capsize=2.5, lw=1.2,
                            mfc=COLOUR[cohort] if r["q"] < 0.05 else "white")
        zero_line(ax)
        ax.set(yticks=range(len(predictors)), yticklabels=[LABELS[p] for p in predictors],
               ylim=(len(predictors) - 0.5, -0.5), title=LABELS[outcome],
               xlabel="Standardised coefficient (95% CI)")
        ax.grid(axis="x", color="#E6E6E6", lw=0.6)
        ax.set_axisbelow(True)
        letter(ax, name, -0.42)
    axes[0].set_xlim(-0.66, 0.66)
    n = table.groupby("cohort")["n"].first()
    handles = [Line2D([], [], color=COLOUR[c], marker=MARKER[c], ms=5.5, lw=1.2,
                      label=f"{NAME[c]}, n = {n[c]}") for c in ["young", "older"]]
    handles += [Line2D([], [], color=GREY, marker="o", ms=5.5, lw=0, label="q < .05"),
                Line2D([], [], color=GREY, marker="o", mfc="white", ms=5.5, lw=0, label="q ≥ .05")]
    fig.legend(handles=handles, loc="outside lower center", ncols=4)
    return fig


def figure_3():
    table = pd.read_csv(TABLES / "attenuation.csv")
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.7), sharey=True, layout="constrained")
    for ax, outcome, name in zip(axes, [LEARNING, STRESS], "ab"):
        rows = table[table["outcome"] == outcome].set_index("added")
        order = ["none", "target block", "cross block", "both blocks"]
        if TARGET[outcome] == "psychosocial":  # same row order in both panels
            order = ["none", "cross block", "target block", "both blocks"]
        rows = rows.loc[order]
        y = np.arange(len(rows))
        ax.errorbar(rows["estimate"], y, xerr=[rows["estimate"] - rows["ci_low"],
                                              rows["ci_high"] - rows["estimate"]],
                    fmt="o", color="black", ms=5.5, capsize=2.5, lw=1.2)
        zero_line(ax)
        ax.set(yticks=y, ylim=(len(rows) - 0.5, -0.5), title=LABELS[outcome], xlim=(-21, 1.5),
               yticklabels=["Covariates only", "+ cognitive block", "+ psychosocial block",
                            "+ both blocks"],
               xlabel="Older minus young, in points (95% CI)")
        ax.grid(axis="x", color="#E6E6E6", lw=0.6)
        ax.set_axisbelow(True)
        letter(ax, name, -0.48 if name == "a" else -0.06)
    return fig


def figure_4():
    edges = pd.read_csv(TABLES / "network_edges.csv")
    # Clockwise from the top: stress, psychosocial block, learning, cognitive block.
    order = [STRESS] + PSYCHOSOCIAL + [LEARNING] + COGNITIVE[::-1]
    angle = np.pi / 2 - 2 * np.pi * np.arange(len(order)) / len(order)
    place = {v: np.array([np.cos(a), np.sin(a)]) for v, a in zip(order, angle)}
    short = {STRESS: "Perceived stress", LEARNING: "Verbal learning", "TMT_5": "Trail Making B\n(time)",
             "COPE_positiveReframing": "Positive\nreframing", "LOT_Optimism": "Optimism",
             "MSPSS_total": "Social\nsupport", "RWT_8": "Phonemic\nfluency",
             "RWT_20": "Semantic\nfluency", "TAP_WM_6": "Working\nmemory"}
    fill = {**dict.fromkeys(COGNITIVE, "#9ECAE1"), **dict.fromkeys(PSYCHOSOCIAL, "#FDD0A2"),
            LEARNING: "#2171B5", STRESS: "#D95F0E"}
    sign = {True: "#08519C", False: "#A63603"}

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.7), layout="constrained")
    for ax, cohort, name in zip(axes, ["young", "older"], "ab"):
        rows = edges[edges["cohort"] == cohort]
        for _, r in rows[rows["p"] < 0.05].iterrows():
            a, b = place[r["node1"]], place[r["node2"]]
            kept = r["q"] < 0.05
            colour = sign[r["partial_r"] > 0]
            ax.plot(*zip(a, b), color=colour, lw=1 + 5 * abs(r["partial_r"]) if kept else 0.9,
                    ls="-" if kept else (0, (4, 3)), zorder=1)
            if kept:
                middle = (a + b) / 2
                middle = middle * (1.2 if np.hypot(*middle) > 0.9 else 1)  # beside short lines
                ax.text(*middle, f"{r['partial_r']:+.2f}".replace("0.", ".").replace("-", "\u2212"),
                        ha="center", va="center", fontsize=8, color=colour, zorder=2,
                        bbox={"fc": "white", "ec": "none", "pad": 1})
        for v, (x, y) in place.items():
            ax.scatter(x, y, s=120, color=fill[v], edgecolor="black", lw=0.8, zorder=3,
                       marker="s" if v in (LEARNING, STRESS) else "o")
            side = "center" if abs(x) < 0.1 else ("left" if x > 0 else "right")
            ax.text(x * 1.13 + 0.06 * np.sign(x) * (abs(x) >= 0.1), y * 1.15, short.get(v, LABELS[v]), ha=side, fontsize=8,
                    va="center" if side != "center" else ("bottom" if y > 0 else "top"))
        ax.set(xlim=(-1.75, 1.75), ylim=(-1.35, 1.35), aspect="equal",
               title=f"{NAME[cohort]}, n = {rows['n'].iloc[0]}")
        ax.axis("off")
        letter(ax, name, -0.04)
    handles = [Line2D([], [], color=sign[True], lw=2, label="positive, q < .05"),
               Line2D([], [], color=sign[False], lw=2, label="negative, q < .05"),
               Line2D([], [], color=GREY, lw=0.9, ls=(0, (4, 3)), label="p < .05, q ≥ .05"),
               Line2D([], [], color="white", mec="black", marker="s", ms=7, lw=0, label="outcome"),
               Line2D([], [], color="white", mec="black", marker="o", ms=7, lw=0, label="predictor")]
    fig.legend(handles=handles, loc="outside lower center", ncols=5, columnspacing=1.4)
    return fig


def figure_s1():
    table = pd.read_csv(TABLES / "older_cognitive_leave_one_out.csv").sort_values("p")
    blocks = pd.read_csv(TABLES / "within_cohort_blocks.csv")
    full = blocks[(blocks["sample"] == "outcome-specific") & (blocks["cohort"] == "older")
                  & (blocks["block"] == "cognitive")].iloc[0]
    fig, ax = plt.subplots(figsize=(5.2, 2.9), layout="constrained")
    ax.scatter(np.arange(1, len(table) + 1), table["p"], s=14, color=COLOUR["older"], marker="s", lw=0)
    ax.axhline(0.05, color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.axhline(full["p"], color="black", lw=0.8)
    ax.set(xlim=(-1, 76), ylim=(0, 0.2), yticks=[0, 0.05, 0.10, 0.15, 0.20],
           xlabel="Refits leaving out one person, sorted by p",
           ylabel="p, cognitive block")
    handles = [Line2D([], [], color=GREY, lw=0.8, ls=(0, (4, 3)), label="p = .05"),
               Line2D([], [], color="black", lw=0.8,
                      label=f"All {full['n']} participants, p = {full['p']:.3f}".replace("0.", "."))]
    ax.legend(handles=handles, loc="upper left")
    return fig


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    for name, draw in [("figure_1", figure_1), ("figure_2", figure_2), ("figure_3", figure_3),
                       ("figure_4", figure_4), ("figure_s1", figure_s1), ("graphical_abstract", graphical_abstract.tall),
                       ("graphical_abstract_wide", graphical_abstract.wide)]:
        fig = draw()
        # 600 dpi keeps the small graphical abstract above the usual minimum size in pixels.
        fig.savefig(FIGURES / f"{name}.png", dpi=600 if name.startswith("graphical") else 400)
        plt.close(fig)
        print(f"results/figures/{name}.png")


if __name__ == "__main__":
    main()
