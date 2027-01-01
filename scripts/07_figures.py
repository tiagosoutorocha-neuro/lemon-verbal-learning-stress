"""Figures, drawn from the result tables (figure 1 also uses the participant data).

figure_1  outcomes by cohort, unadjusted
figure_2  standardised associations within each cohort
figure_3  cohort difference before and after adding predictor blocks
figure_s1 leave-one-out refits of the cognitive block in the older cohort
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from scipy import stats

from common import (BLOCKS, FIGURES, LABELS, LEARNING, STRESS, TABLES, TARGET, load_analysis_data)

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
                       ("figure_s1", figure_s1)]:
        fig = draw()
        fig.savefig(FIGURES / f"{name}.png")
        plt.close(fig)
        print(f"results/figures/{name}.png")


if __name__ == "__main__":
    main()
