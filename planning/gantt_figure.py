"""Summary Gantt figure for the extended abstract, from planning/dissertation-schedule.md (build_schedule.py output).

  python planning/gantt_figure.py   -> doc/figures/gantt.png
Bars: the WBS phases (level 2) and their level-3 summaries; diamonds: phase gates and course milestones.
"""
import datetime as dt, os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as md

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "planning", "dissertation-schedule.md")
OUT = os.path.join(ROOT, "doc", "figures", "gantt.png")
KEEP = ("M5 ", "M7 ", "Gate:", "Dissertation submitted")
d = lambda s: dt.datetime.strptime(s.strip(), "%d %b %Y")

rows = []
for ln in open(SRC, encoding="utf-8"):
    c = [x.strip() for x in ln.strip().strip("|").split("|")]
    if len(c) == 7 and re.fullmatch(r"1(\.\d+)+", c[0]):
        rows.append((c[0], c[1].strip("*"), c[2], d(c[4]), d(c[5])))
bars = [r for r in rows if r[2] == "summary" and r[0].count(".") == 1 and r[0] != "1.7"]
miles = [r for r in rows if r[2] == "milestone" and r[1].startswith(KEEP)]
assert bars and miles, "schedule table not found"

fig, ax = plt.subplots(figsize=(9, 3.4), dpi=200)
for i, (_, name, _, a, b) in enumerate(bars):
    ax.barh(i, (b - a).days + 1, left=a, height=0.5, color="#4C72B0")
ax.set_yticks(range(len(bars)), [re.sub(r" \(.*\)", "", r[1]) for r in bars], fontsize=8)
for _, name, _, a, _ in miles:
    phase = next(i for i, r in enumerate(bars) if r[3] <= a <= r[4] + dt.timedelta(days=1))
    label = {"M5 ": "Extended Abstract", "M7 ": "Final Document", "Dissertation": "Submission"}.get(name[:3] if name[0] == "M" else name.split()[0])
    label = label or name
    ax.plot(a, phase, marker="D", color="#C44E52", markersize=5)
    ax.annotate(label, (a, phase), xytext=(3, -12 if label.startswith("Extended") else 6), textcoords="offset points", fontsize=6.5)
ax.invert_yaxis()
ax.xaxis.set_major_locator(md.MonthLocator())
ax.xaxis.set_major_formatter(md.DateFormatter("%b %Y"))
ax.tick_params(axis="x", labelsize=7)
ax.grid(axis="x", alpha=0.3)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(OUT)
print("wrote", OUT)
