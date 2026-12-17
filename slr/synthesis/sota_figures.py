"""Figures for the state-of-the-art chapter (doc/chapters/04-state-of-the-art.md).

  python slr/synthesis/sota_figures.py   -> doc/figures/sota-*.png

Every number is copied from slr/synthesis/synthesis.md (checked by the author on 2 December 2026); nothing is recounted here.
Colours: reference categorical palette of the dataviz method (validated light mode); values are printed on the marks
because three slots are below 3:1 contrast on white.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "doc", "figures")
S1, S2, S3, S4 = "#257de0", "#f47230", "#00b894", "#f2a600"
RED, GREY_L, GREY_M, INK, INK2 = "#ec4647", "#dcdcdc", "#a6a6a6", "#191919", "#666666"
plt.rcParams.update({"font.size": 8, "font.family": "Arial", "axes.edgecolor": INK2, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK})


def clean(ax, grid="x"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid, color="#e6e6e6", linewidth=0.6)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.tight_layout()
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=200)
    plt.close(fig)
    print("wrote", path)


def stacked(ax, labels, series, colours, names, min_label=1):
    """Horizontal stacked bars, 2px-like white gaps, counts printed inside."""
    left = [0] * len(labels)
    for vals, col, name in zip(series, colours, names):
        ax.barh(labels, vals, left=left, color=col, edgecolor="white", linewidth=1, height=0.6, label=name)
        for i, v in enumerate(vals):
            if v >= min_label:
                ax.text(left[i] + v / 2, i, str(v), ha="center", va="center", fontsize=7, color=INK)
        left = [a + b for a, b in zip(left, vals)]
    return left


# 1. Studies per third-party SDD tool, by role (RQ1, Table 3)
tools = ["GitHub Spec Kit", "Kiro", "OpenSpec", "Superpowers", "BMAD Method", "GSD"]
desc, eva, comp = [5, 4, 2, 2, 1, 0], [5, 1, 2, 0, 0, 0], [6, 1, 2, 2, 2, 2]
fig, ax = plt.subplots(figsize=(6, 2.6))
tot = stacked(ax, tools, [desc, eva, comp], [S1, S2, S3], ["Describes", "Evaluates", "Compares"])
for i, t in enumerate(tot):
    ax.text(t + 0.2, i, f"{t} studies", va="center", fontsize=7, color=INK2)
ax.invert_yaxis()
ax.set_xlabel("Included studies")
ax.set_xlim(0, 19)
ax.set_xticks(range(0, 19, 2))
ax.legend(frameon=False, ncol=3, loc="lower right", fontsize=7)
clean(ax)
save(fig, "sota-tools.png")

# 2. SDD level of the group (a) studies (RQ1, section 2)
levels = ["Spec-first", "Spec-anchored", "Spec-as-source", "Not classifiable"]
allv, hq = [28, 22, 10, 10], [21, 13, 5, 10]
fig, ax = plt.subplots(figsize=(6, 2.2))
y = range(len(levels))
ax.barh([i - 0.18 for i in y], allv, height=0.34, color="#84b9f3", edgecolor="white", label="All group (a) studies")
ax.barh([i + 0.18 for i in y], hq, height=0.34, color="#1b64be", edgecolor="white", label="Quality score of at least 0.5")
for i in y:
    ax.text(allv[i] + 0.3, i - 0.18, str(allv[i]), va="center", fontsize=7)
    ax.text(hq[i] + 0.3, i + 0.18, str(hq[i]), va="center", fontsize=7)
ax.set_yticks(list(y), levels)
ax.invert_yaxis()
ax.set_xlabel("Studies (a study may span several levels)")
ax.legend(frameon=False, loc="lower right", fontsize=7)
clean(ax)
save(fig, "sota-levels.png")

# 3. Metric categories and most used metrics (RQ2, Tables 1 and 2)
cats = {"Cost": S1, "Functional quality": S2, "Internal quality": S3, "Human effort": S4}
cat_n = [203, 263, 77, 44]
metrics = [("Tokens", "Cost", 129), ("Wall-clock time", "Cost", 109), ("Tests pass rate", "Functional quality", 104),
           ("Resolve rate", "Functional quality", 102), ("Money (USD)", "Cost", 95), ("Agent steps or tool calls", "Cost", 88),
           ("Task success judged by LLM or human", "Functional quality", 53), ("pass@k", "Functional quality", 35),
           ("Build success", "Functional quality", 32), ("Developer time", "Human effort", 24),
           ("Static analysis issues", "Internal quality", 23), ("Requirement coverage", "Functional quality", 22),
           ("Interventions or prompts", "Human effort", 20)]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw={"width_ratios": [1, 1.6]})
a1.barh(list(cats), cat_n, color=list(cats.values()), edgecolor="white", height=0.6)
for i, v in enumerate(cat_n):
    a1.text(v + 4, i, str(v), va="center", fontsize=7)
a1.invert_yaxis()
a1.set_xlim(0, 310)
a1.set_title("Studies per category (of 339)", fontsize=8, loc="left")
clean(a1)
a2.barh([m[0] for m in metrics], [m[2] for m in metrics], color=[cats[m[1]] for m in metrics], edgecolor="white", height=0.65)
for i, m in enumerate(metrics):
    a2.text(m[2] + 2, i, str(m[2]), va="center", fontsize=7)
a2.invert_yaxis()
a2.set_xlim(0, 150)
a2.set_title("Most used metrics (studies)", fontsize=8, loc="left")
clean(a2)
a2.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in cats.values()], labels=list(cats), frameon=False,
          fontsize=7, loc="lower right")
save(fig, "sota-metrics.png")

# 4. Controls met by the 257 comparative studies (RQ3, sections 1 and 2)
steps = [("Comparative studies", 257), ("Hidden executable tests", 154), ("Baseline or reference condition", 154),
         ("Test or interval on differences", 99), ("Two or more runs per configuration", 90),
         ("Agent, model, briefing and tasks all fixed", 72), ("All controls together (strict design)", 19),
         ("Strict design comparing SDD approaches", 0)]
fig, ax = plt.subplots(figsize=(6.4, 2.9))
cols = [GREY_M] + [S1] * 5 + ["#1b64be", RED]
ax.barh([s[0] for s in steps], [s[1] for s in steps], color=cols, edgecolor="white", height=0.62)
for i, (_, v) in enumerate(steps):
    ax.text(v + 3, i, str(v), va="center", fontsize=7, fontweight="bold" if i >= 6 else "normal")
ax.invert_yaxis()
ax.set_xlim(0, 290)
ax.set_xlabel("Comparative studies meeting the control")
clean(ax)
save(fig, "sota-controls.png")

# 5. Direction of reported effects, studies with a comparator (RQ4, Table 1)
groups = ["(a) SDD approaches\n33 comparisons", "(b) Context mechanisms\n73 comparisons", "(c) Spec or context conditions\nin agent evaluations, 32"]
quality = {"Worse": [0, 2, 4], "No difference": [3, 8, 5], "Mixed": [7, 23, 12], "Better": [18, 39, 10], "Not measured": [5, 1, 1]}
cost = {"Worse": [7, 13, 3], "No difference": [1, 8, 0], "Mixed": [4, 20, 5], "Better": [11, 13, 4], "Not measured": [10, 19, 20]}
fill = {"Worse": RED, "No difference": GREY_M, "Mixed": GREY_L, "Better": S1, "Not measured": "white"}
fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.6), sharey=True)
for ax, (title, data) in zip(axes, [("Quality", quality), ("Cost (better = lower cost)", cost)]):
    left = [0, 0, 0]
    for k, vals in data.items():
        ax.barh(groups, vals, left=left, color=fill[k], edgecolor=INK2 if k == "Not measured" else "white",
                linewidth=0.6 if k == "Not measured" else 1, hatch="///" if k == "Not measured" else None, height=0.6,
                label=k)
        for i, v in enumerate(vals):
            if v >= 3:
                ax.text(left[i] + v / 2, i, str(v), ha="center", va="center", fontsize=7,
                        color="white" if k in ("Better", "Worse") else INK)
        left = [a + b for a, b in zip(left, vals)]
    ax.set_title(title, fontsize=8, loc="left")
    ax.set_xlabel("Comparisons")
    clean(ax)
axes[0].invert_yaxis()
axes[1].legend(frameon=False, fontsize=7, loc="center left", bbox_to_anchor=(1.0, 0.5))
save(fig, "sota-effects.png")

# 6. Limitations stated by the authors, all 339 studies (RQ4, Table 2)
lims = [("Authors evaluate their own approach", 102, True), ("Construct validity", 97, False),
        ("Generalisability", 96, False), ("No statistical test", 74, True), ("Single run", 65, True),
        ("Benchmark only", 64, False), ("Few tasks", 62, False), ("Small sample", 59, False),
        ("One agent", 59, False), ("No cost measured", 56, True), ("LLM judge", 56, True),
        ("Single project", 50, False), ("One model", 44, False)]
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.barh([l[0] for l in lims], [l[1] for l in lims], color=[S1 if l[2] else GREY_L for l in lims], edgecolor="white", height=0.65)
for i, l in enumerate(lims):
    ax.text(l[1] + 1.5, i, str(l[1]), va="center", fontsize=7)
ax.invert_yaxis()
ax.set_xlim(0, 120)
ax.set_xlabel("Studies stating the limitation (of 339)")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=S1), plt.Rectangle((0, 0), 1, 1, color=GREY_L)],
          labels=["Addressed by the design of this dissertation", "Not addressed"], frameon=False, fontsize=7, ncol=2,
          loc="upper center", bbox_to_anchor=(0.4, -0.16))
clean(ax)
save(fig, "sota-limitations.png")

# 7. Evidence -> Observation -> Limitation -> Gap -> Opportunity chain (RQ4, section 5)
chain = [("Evidence", "63 SDD studies, 33 with a comparison; 9 involve a public tool"),
         ("Observation", "Own approaches report better quality; independent tests find small, null or mixed effects; cost diverges"),
         ("Limitation", "Own approach evaluated; one run, one project, one agent and model; cost often missing; mostly preprints"),
         ("Gap", "No comparison of independent SDD approaches on one project, same agent and model, repeated, cost and quality"),
         ("Opportunity", "Controlled comparison of several approaches and a baseline on one reference project")]
fig, ax = plt.subplots(figsize=(7.4, 1.6))
ax.set_xlim(0, 5)
ax.set_ylim(0, 1)
ax.axis("off")
import textwrap
for i, (head, body) in enumerate(chain):
    col = "#1b64be" if head == "Gap" else S1
    ax.add_patch(FancyBboxPatch((i + 0.05, 0.05), 0.8, 0.9, boxstyle="round,pad=0.01,rounding_size=0.04",
                                facecolor="white", edgecolor=col, linewidth=1.4 if head == "Gap" else 1))
    ax.text(i + 0.45, 0.85, head, ha="center", va="center", fontsize=8.5, fontweight="bold", color=col)
    ax.text(i + 0.45, 0.45, textwrap.fill(body, 22), ha="center", va="center", fontsize=6.8, color=INK)
    if i < 4:
        ax.annotate("", xy=(i + 1.05, 0.5), xytext=(i + 0.86, 0.5), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1))
save(fig, "sota-chain.png")
