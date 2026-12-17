"""Figures of chapter 5 (doc/chapters/05-proposed-solution.md): python doc/evaluation_figures.py -> doc/figures/evaluation-*.png"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
BLUE, ORANGE, GREEN, GREY, INK, INK2 = "#dcebfb", "#fde3d5", "#d5f3ea", "#efefef", "#191919", "#666666"
plt.rcParams.update({"font.size": 8, "font.family": "Arial", "text.color": INK})


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def box(ax, x, y, w, h, title, sub="", fill=GREY):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06", fc=fill, ec=INK2, lw=0.8))
    ax.text(x + w / 2, y + h / 2 + (0.13 if sub else 0), title, ha="center", va="center", weight="bold")
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.12, sub, ha="center", va="center", fontsize=7, color=INK2)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, shrinkA=0, shrinkB=0))


def design():
    fig, ax = canvas(6.7, 3.0)
    box(ax, 0.05, 1.45, 1.15, 0.7, "Framework", "selects", GREEN)
    for i, (n, s) in enumerate([("Spec Kit", "spec-first"), ("OpenSpec", "spec-anchored"), ("BMAD", "spec-anchored"), ("Baseline", "no specification")]):
        y = 2.4 - i * 0.6
        box(ax, 1.6, y, 1.2, 0.5, n, s, ORANGE if n == "Baseline" else BLUE)
        if n != "Baseline":
            arrow(ax, 1.2, 1.8, 1.6, y + 0.25)
        arrow(ax, 2.8, y + 0.25, 3.2, 1.8)
    box(ax, 3.2, 1.35, 1.3, 0.9, "Repeated runs", "same project, agent,\nmodel and rules")
    ax.texts[-1].set_position((3.85, 1.63)); ax.texts[-2].set_position((3.85, 2.03))
    box(ax, 4.85, 2.05, 1.62, 0.5, "Cost", "API-equivalent cost, run time")
    box(ax, 4.85, 1.2, 1.62, 0.5, "Quality", "hidden acceptance tests")
    arrow(ax, 4.5, 1.9, 4.85, 2.3); arrow(ax, 4.5, 1.7, 4.85, 1.45)
    box(ax, 4.85, 0.15, 1.62, 0.6, "Decision guide", "which approach, when", GREEN)
    arrow(ax, 5.66, 1.2, 5.66, 0.75)
    ax.plot([6.47, 6.6, 6.6], [2.3, 2.3, 0.45], color=INK2, lw=0.9); arrow(ax, 6.6, 0.45, 6.47, 0.45)
    ax.plot([0.62, 0.62], [1.45, 0.28], color=INK2, lw=0.9); arrow(ax, 0.62, 0.28, 4.85, 0.28)
    fig.savefig(os.path.join(OUT, "evaluation-design.png"), dpi=200); plt.close(fig)


def run():
    fig, ax = canvas(6.7, 1.55)
    steps = ["F1", "F2", "F3", "F4", "F5", "F6", "C1", "F7", "C2", "F8"]
    w, gap = 0.5, 0.155
    for i, s in enumerate(steps):
        x = 0.1 + i * (w + gap)
        box(ax, x, 0.75, w, 0.42, s, fill=ORANGE if s[0] == "C" else BLUE)
        arrow(ax, x + w / 2, 0.75, x + w / 2, 0.5)
        if i:
            arrow(ax, x - gap, 0.96, x, 0.96)
    box(ax, 0.1, 0.18, 10 * w + 9 * gap, 0.32, "Hidden acceptance tests after every step")
    cut = 0.1 + 6 * (w + gap) - gap / 2
    ax.plot([cut, cut], [1.2, 1.5], color=INK2, lw=0.9, ls="--")
    ax.text(cut - 0.08, 1.36, "before the changes", ha="right", va="center", color=INK2)
    ax.text(cut + 0.08, 1.36, "from the first change", ha="left", va="center", color=INK2)
    ax.text(0.1, 0.06, "F: new feature     C: feature that changes an earlier requirement", fontsize=7, color=INK2, va="center")
    fig.savefig(os.path.join(OUT, "evaluation-run.png"), dpi=200); plt.close(fig)


if __name__ == "__main__":
    design(); run()
