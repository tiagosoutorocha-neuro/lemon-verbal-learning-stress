"""Graphical abstract, drawn with basic shapes and the values in the result tables.

Called by 08_figures.py. tall() goes in the README, wide() is for journal submission.
Numbers, sample sizes and the marks under each trait come from the tables. Titles, icons
and the grouping of traits are fixed and must be checked if the results change.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Arc, Circle, Ellipse, FancyBboxPatch, Polygon, Wedge

from common import LEARNING, STRESS, TABLES

COLOUR = {"young": "#0072B2", "older": "#C04E00"}
MARKER = {"young": "o", "older": "s"}
Y, O = COLOUR["young"], COLOUR["older"]
INK, SKIN = "#2B2B2B", "#E8B894"
W = 5.2  # width in inches; drawing units are inches


def results():
    within = pd.read_csv(TABLES / "within_cohort_coefficients.csv")
    within = within[within["sample"] == "common"].set_index(["cohort", "predictor"])
    differences = pd.read_csv(TABLES / "cohort_differences.csv").set_index("variable")
    flow = pd.read_csv(TABLES / "sample_flow.csv").set_index("sample").loc["In one of the two cohorts"]
    return within, differences, flow


def canvas(height):
    fig = plt.figure(figsize=(W, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, W), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def box(ax, x, y, bw, bh, fc, ec="none", r=0.05, lw=0.8, z=1):
    ax.add_patch(FancyBboxPatch((x + r, y + r), bw - 2 * r, bh - 2 * r, boxstyle=f"round,pad={r}", fc=fc, ec=ec, lw=lw, zorder=z))


def person(ax, x, y, s, shirt, older):
    """Bust-to-feet figure; (x, y) is the middle of the feet, s the height."""
    P = lambda *a: np.column_stack([x + s * np.array(a[0::2]), y + s * np.array(a[1::2])])
    hair = "#BDBDBD" if older else "#4A2F1D"
    for d in (-1, 1):
        ax.add_patch(Polygon(P(d * .015, .36, d * .115, .36, d * .10, .03, d * .03, .03), fc="#3C4A5A", zorder=3))
        ax.add_patch(Ellipse((x + d * s * .075, y + s * .02), s * .11, s * .045, fc=INK, zorder=3))
        ax.plot(*P(d * .125, .63, d * .185, .40).T, color=shirt, lw=s * 4.6, solid_capstyle="round", zorder=2)
        ax.add_patch(Circle((x + d * s * .19, y + s * .375), s * .028, fc=SKIN, zorder=3))
    ax.add_patch(Polygon(P(-.10, .68, .10, .68, .145, .64, .125, .34, -.125, .34, -.145, .64), fc=shirt, ec=shirt, lw=1.5, joinstyle="round", zorder=4))
    ax.add_patch(Polygon(P(-.035, .73, .035, .73, .035, .67, -.035, .67), fc=SKIN, zorder=5))
    c = (x, y + s * .84)
    ax.add_patch(Circle((c[0], c[1] + s * .018), s * .132, fc=hair, zorder=5))
    ax.add_patch(Ellipse((c[0], c[1] - s * .012), s * .212, s * .235, fc=SKIN, zorder=6))
    ax.add_patch(Wedge((c[0], c[1] + s * .035), s * .118, 15, 165, fc=hair, zorder=7))
    for d in (-1, 1):
        ax.add_patch(Circle((c[0] + d * s * .042, c[1] - s * .005), s * .011, fc=INK, zorder=8))
        if older:
            ax.add_patch(Circle((c[0] + d * s * .045, c[1] - s * .005), s * .033, fc="none", ec=INK, lw=.7, zorder=9))
    if older: ax.plot([c[0] - s * .012, c[0] + s * .012], [c[1] - s * .003] * 2, color=INK, lw=.7, zorder=9)
    ax.add_patch(Arc((c[0], c[1] - s * .05), s * .075, s * .05, theta1=200, theta2=340, color=INK, lw=.9, zorder=8))


def notepad(ax, x, y, s):
    box(ax, x - .36 * s, y - .5 * s, .76 * s, s, "#9DB7CF", r=.05 * s, z=2); box(ax, x - .40 * s, y - .46 * s, .76 * s, s, "white", INK, r=.05 * s, z=3)
    for k in range(5): ax.plot([x - .28 * s + k * .13 * s] * 2, [y + .48 * s, y + .60 * s], color=INK, lw=1, zorder=4)
    for k, (length, ok) in enumerate([(.34, 1), (.26, 1), (.38, 1), (.30, 0)]):
        yy = y + (.30 - .2 * k) * s
        if ok: ax.plot([x - .32 * s, x - .27 * s, x - .18 * s], [yy, yy - .05 * s, yy + .06 * s], color="#2E7D4F", lw=1.3, zorder=5)
        else: ax.plot([x - .31 * s, x - .19 * s], [yy, yy], color="#B5B5B5", lw=1.1, zorder=5)
        ax.plot([x - .10 * s, x + (-.10 + length) * s], [yy, yy], color=INK if ok else "#B5B5B5", lw=1.6, zorder=5)


def face(ax, x, y, r, mood, lw=.9):
    ax.add_patch(Circle((x, y), r, fc="#FFE08A", ec=INK, lw=lw, zorder=4))
    for d in (-1, 1): ax.add_patch(Circle((x + d * .36 * r, y + .18 * r), .11 * r, fc=INK, zorder=5))
    if mood > 0: ax.add_patch(Arc((x, y - .12 * r), r, .8 * r, theta1=200, theta2=340, color=INK, lw=lw + .2, zorder=5))
    else: ax.add_patch(Arc((x, y - .62 * r), .9 * r, .7 * r, theta1=25, theta2=155, color=INK, lw=lw + .2, zorder=5))


def stressed(ax, x, y, s):
    face(ax, x, y - .18 * s, .32 * s, -1, 1)
    for d in (-1, 1): ax.plot([x + d * .07 * s, x + d * .18 * s], [y + .005 * s, y - .035 * s], color=INK, lw=1.1, zorder=6)
    t = np.linspace(0, 2 * np.pi, 500)
    ax.plot(x + s * (.25 * np.sin(5 * t + .4) + .06 * np.sin(11 * t)), y + s * (.38 + .12 * np.cos(7 * t) + .05 * np.sin(4 * t)), color="#B23A2E", lw=.9, zorder=6)


def bubble(ax, x, y, s, text="S…"):
    ax.add_patch(Polygon([(x - .2 * s, y - .2 * s), (x - .32 * s, y - .5 * s), (x + .02 * s, y - .25 * s)], fc="white", ec=INK, lw=.9, zorder=3))
    box(ax, x - .48 * s, y - .28 * s, .96 * s, .66 * s, "white", INK, r=.12 * s, lw=.9, z=4); ax.add_patch(Polygon([(x - .19 * s, y - .24 * s), (x - .25 * s, y - .33 * s), (x, y - .24 * s)], fc="white", zorder=5))
    ax.text(x, y + .035 * s, text, fontsize=9, fontweight="bold", ha="center", va="center", zorder=6)


def sun(ax, x, y, s):
    for a in np.arange(0, 2 * np.pi, np.pi / 4): ax.plot([x + .31 * s * np.cos(a), x + .46 * s * np.cos(a)], [y + .31 * s * np.sin(a), y + .46 * s * np.sin(a)], color="#E5A100", lw=1.6, solid_capstyle="round", zorder=4)
    ax.add_patch(Circle((x, y), .23 * s, fc="#FFC93C", ec="#E5A100", lw=1, zorder=5))


def support(ax, x, y, s):
    for dx, c, z, k in [(-.27, "#7BA893", 3, .85), (.27, "#C98F6B", 3, .85), (0, "#6C7FA6", 5, 1)]:
        ax.add_patch(Wedge((x + dx * s, y - .36 * s), .27 * s * k, 0, 180, fc=c, ec="white", lw=.8, zorder=z))
        ax.add_patch(Circle((x + dx * s, y + (.10 if k == 1 else .02) * s), .145 * s * k, fc=SKIN, ec="white", lw=.8, zorder=z + 1))


def reframe(ax, x, y, s):
    face(ax, x - .28 * s, y - .12 * s, .2 * s, -1, .8); face(ax, x + .28 * s, y - .12 * s, .2 * s, 1, .8)
    ax.annotate("", (x + .25 * s, y + .14 * s), (x - .25 * s, y + .14 * s), arrowprops={"arrowstyle": "-|>", "lw": 1, "color": INK, "connectionstyle": "arc3,rad=-.55", "mutation_scale": 7, "shrinkA": 0, "shrinkB": 0}, zorder=6)


def spiral(ax, x, y, s):
    t = np.linspace(.6, 6.6 * np.pi, 400); r = .42 * s * t / t.max()
    ax.plot(x + r * np.cos(t), y + r * np.sin(t), color="#6A4C93", lw=1.5, solid_capstyle="round", zorder=4)


def animal(ax, x, y, s):
    bubble(ax, x, y, s, text="")
    c = (x, y + .03 * s)
    ax.add_patch(Circle(c, .17 * s, fc="#C79A6B", ec=INK, lw=.8, zorder=7))
    for d in (-1, 1):
        ax.add_patch(Polygon([(c[0] + d * .17 * s, c[1] + .03 * s), (c[0] + d * .155 * s, c[1] + .25 * s), (c[0] + d * .04 * s, c[1] + .155 * s)], fc="#C79A6B", ec=INK, lw=.8, zorder=6))
        ax.add_patch(Circle((c[0] + d * .065 * s, c[1] + .03 * s), .02 * s, fc=INK, zorder=8))
        for k in (-.02, -.07): ax.plot([c[0] + d * .07 * s, c[0] + d * .24 * s], [c[1] - .05 * s, c[1] + k * s], color=INK, lw=.5, zorder=8)
    ax.add_patch(Circle((c[0], c[1] - .035 * s), .02 * s, fc="#8C3B2E", zorder=8))


def trail(ax, x, y, s):
    p = [(-.36, .22, "1"), (.02, -.22, "A"), (.10, .28, "2"), (.40, -.08, "B")]
    ax.plot([x + a * s for a, _, _ in p], [y + b * s for _, b, _ in p], color="#777777", lw=1.1, zorder=3)
    for a, b, t in p:
        ax.add_patch(Circle((x + a * s, y + b * s), .155 * s, fc="white", ec=INK, lw=.9, zorder=4))
        ax.text(x + a * s, y + b * s - .004, t, fontsize=7, ha="center", va="center", zorder=5)


def cards(ax, x, y, s):
    for k, (c, t) in enumerate([("#6C7FA6", "7"), ("#D8DCE4", "2"), ("#6C7FA6", "7")]):
        box(ax, x + (-.50 + .35 * k) * s, y - .24 * s, .30 * s, .44 * s, c, INK, r=.04 * s, z=4)
        ax.text(x + (-.35 + .35 * k) * s, y - .02 * s, t, fontsize=7, color="white" if k != 1 else INK, ha="center", va="center", fontweight="bold", zorder=5)
    ax.add_patch(Arc((x, y + .21 * s), .70 * s, .36 * s, theta1=0, theta2=180, color=INK, lw=.9, zorder=4))


def tags(ax, w, x, y, predictor):
    groups = [c for c in ("young", "older") if w.loc[(c, predictor), "q"] < .05]
    for k, c in enumerate(groups):
        ax.scatter(x + (k - (len(groups) - 1) / 2) * .13, y, s=20, color=COLOUR[c], marker=MARKER[c], lw=0, zorder=6)


def mark(ax, w, x, y, predictor):
    if any(w.loc[(c, predictor), "q"] < .05 for c in ("young", "older")): tags(ax, w, x, y, predictor)
    else: ax.plot([x - .04, x + .04], [y, y], color="#8A8A8A", lw=1.3)


def wide():
    """13 x 5.2 cm, the 500:200 ratio some publishers ask for."""
    w, diff, flow = results()
    words, points = (abs(diff.loc[v, "estimate"]) for v in (LEARNING, STRESS))
    fig, ax = canvas(2.08)
    ax.text(W / 2, 1.975, "Older adults recall fewer words and report less stress", ha="center", va="center", fontsize=9.5, fontweight="bold")
    box(ax, .04, .05, 1.28, 1.79, "#F3F3F1"); box(ax, 1.38, .975, 3.78, .865, "#E6EFF7"); box(ax, 1.38, .05, 3.78, .865, "#FCEDE3")
    person(ax, .39, .50, 1.20, Y, False); person(ax, .97, .50, 1.20, O, True)
    for x, name, band, n, c, m in [(.39, "Young", "20-35", flow["n_young"], Y, "o"), (.97, "Older", "55-80", flow["n_older"], O, "s")]:
        ax.scatter(x - .24, .385, s=20, color=c, marker=m, lw=0); ax.text(x + .03, .38, name, fontsize=7.5, fontweight="bold", color=c, ha="center", va="center")
        ax.text(x, .26, band, fontsize=7, ha="center", va="center"); ax.text(x, .15, f"n = {n:.0f}", fontsize=7, ha="center", va="center")
    notepad(ax, 1.68, 1.35, .52); stressed(ax, 1.68, .44, .62)
    for y, head, num, a in [(1.735, "Word learning", words, "fewer words in\nolder adults"), (.81, "Perceived stress", points, "points less in\nolder adults")]:
        ax.text(2.02, y, head, fontsize=7.5, fontweight="bold", va="center"); ax.text(2.02, y - .29, f"{num:.1f}", fontsize=15, fontweight="bold", color=O, va="center")
        ax.text(2.02, y - .585, a, fontsize=7, va="center", linespacing=1.05)
        ax.plot([2.93, 2.93], [y - .68, y + .03], color="white", lw=1.5, zorder=2)
    ax.plot([4.58, 4.58], [.13, .84], color="white", lw=1.5, zorder=2)
    for x, y, t in [(3.02, 1.735, "Goes along with more words"), (3.02, .81, "Goes along with less stress"), (4.87, .81, "More")]:
        ax.text(x, y, t, fontsize=7, color="#444444", va="center", ha="center" if t == "More" else "left")
    bubble(ax, 3.27, 1.40, .42); ax.text(3.27, 1.085, "Word fluency", fontsize=7, ha="center", va="center"); tags(ax, w, 3.80, 1.45, "RWT_8")
    ax.text(3.89, 1.45, "Young adults", fontsize=7, color=Y, va="center"); ax.text(3.77, 1.29, "Older adults: inconclusive", fontsize=7, color=O, va="center")
    for x, draw, lab, p in [(3.24, sun, "Optimism", "LOT_Optimism"), (3.78, support, "Support", "MSPSS_total"), (4.32, reframe, "Reframing", "COPE_positiveReframing"), (4.87, spiral, "Rumination", "CERQ_Rumination")]:
        draw(ax, x, .52, .42); ax.text(x, .245, lab, fontsize=7, ha="center", va="center"); tags(ax, w, x, .135, p)
    return fig


def tall():
    """13 x 9.75 cm, used in the README."""
    w, diff, flow = results()
    words, points = (abs(diff.loc[v, "estimate"]) for v in (LEARNING, STRESS))
    fig, ax = canvas(3.9)
    T = lambda x, y, t, **k: ax.text(x, y, t, **{"fontsize": 7, "va": "center", "linespacing": 1.08, **k})
    T(W / 2, 3.77, "Older adults recall fewer words and report less stress", fontsize=10, fontweight="bold", ha="center")
    box(ax, .04, .66, 1.28, 2.96, "#F3F3F1"); box(ax, 1.38, 2.17, 3.78, 1.45, "#E6EFF7"); box(ax, 1.38, .66, 3.78, 1.45, "#FCEDE3"); box(ax, .04, .05, 5.12, .55, "#EDEDED")
    # who
    T(.12, 3.49, "Who took part", fontsize=7.5, fontweight="bold"); T(.12, 3.38, "Healthy volunteers,\nLeipzig, Germany", va="top")
    person(ax, .37, 1.40, 1.33, Y, False); person(ax, .98, 1.40, 1.33, O, True)
    for x, name, band, n, c, m in [(.39, "Young", "20-35 years", flow["n_young"], Y, "o"), (.99, "Older", "55-80 years", flow["n_older"], O, "s")]:
        ax.scatter(x - .24, 1.195, s=20, color=c, marker=m, lw=0); T(x + .03, 1.19, name, fontsize=7.5, fontweight="bold", color=c, ha="center")
        T(x, 1.03, band, ha="center"); T(x, .88, f"n = {n:.0f}", ha="center")
    # outcomes
    notepad(ax, 1.70, 2.70, .60); stressed(ax, 1.70, 1.17, .66)
    for top, outcome, head, how, num, a in [(3.49, LEARNING, "Word learning", "Total over five hearings of a 16-word list (0 to 80)", words, "fewer words in\nolder adults"),
                                            (1.98, STRESS, "Perceived stress", "Questionnaire about the last two years (0 to 100)", points, "points less in\nolder adults")]:
        T(1.46, top, head, fontsize=8, fontweight="bold"); T(1.46, top - .15, how, color="#444444")
        T(2.06, top - .50, f"{num:.1f}", fontsize=16, fontweight="bold", color=O); T(2.06, top - .80, a)
        r = diff.loc[outcome]; T(2.06, top - 1.10, f"95% CI {-r['ci_high']:.1f} to {-r['ci_low']:.1f}", color="#555555")
    # traits
    for top, split, xs, left, right, items in [
        (3.49, 3.53, (3.24, 3.80, 4.34, 4.87), "More words", "Not detected on their own", [(bubble, "Letter\nfluency", "RWT_8"), (animal, "Animal\nfluency", "RWT_20"), (trail, "Task\nswitching", "TMT_5"), (cards, "Working\nmemory", "TAP_WM_6")]),
        (1.98, 4.56, (3.24, 3.78, 4.32, 4.87), "Less stress", "More stress", [(sun, "Optimism", "LOT_Optimism"), (support, "Social\nsupport", "MSPSS_total"), (reframe, "Positive\nreframing", "COPE_positiveReframing"), (spiral, "Rumination", "CERQ_Rumination")])]:
        ax.plot([2.94, 2.94], [top - 1.22, top - .27], color="white", lw=1.6, zorder=2); ax.plot([split] * 2, [top - 1.22, top - .27], color="white", lw=1.6, zorder=2)
        lo, hi = 2.94, 5.14
        T((lo + split) / 2, top - .33, left, ha="center", color="#444444"); T((split + hi) / 2, top - .33, right, ha="center", color="#444444")
        for x, (draw, lab, p) in zip(xs, items):
            draw(ax, x, top - .62, .44); T(x, top - .865, lab, ha="center", va="top"); mark(ax, w, x, top - 1.185, p)
        T(3.72, top, "What goes along with it", fontsize=7.5, fontweight="bold")
    # take-home
    T(3.72, 3.34, "Older adults: inconclusive", color=O)
    T(.12, .46, "Learning and stress go along with partly different traits", fontsize=8.5, fontweight="bold")
    T(.12, .29, "No direct link between the two was detected."); T(.12, .15, "One point in time: associations, not causes.")
    ax.scatter(2.84, .29, s=20, color=Y, marker="o", lw=0); ax.scatter(2.97, .29, s=20, color=O, marker="s", lw=0); T(3.06, .29, "association passes correction (young, older)")
    ax.plot([2.865, 2.945], [.15, .15], color="#8A8A8A", lw=1.3); T(3.06, .15, "not detected in either group")
    return fig
