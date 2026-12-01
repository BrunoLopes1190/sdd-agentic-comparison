"""PRISMA 2020 flow (databases + citation searching), counted from the decision files (protocol §4.2).

  python slr/prisma.py   -> prints the counts (Markdown) and writes doc/figures/prisma.svg
  PNG for the document (Edge headless, no extra packages):
  msedge --headless --disable-gpu --hide-scrollbars --window-size=1420,673 --screenshot=doc/figures/prisma.png doc/figures/prisma.svg
"""
import csv, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SB = os.path.join(HERE, "snowball")


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def last(path, key):
    return {r[key]: r for r in rows(path)}


def codes(c):
    return ", ".join(f"{k} {n}" for k, n in sorted(c.items(), key=lambda x: (-x[1], x[0])))


# Databases (identification and deduplication counts from slr/search-log.md, "Final search")
DB_SOURCES = {"arXiv": 1605, "IEEE Xplore": 167, "Web of Science": 133, "ACM DL": 226}
DB_DUPLICATES = 273
db_screened = len(rows(os.path.join(HERE, "rayyan-after-dedup-2026-11-18.csv")))
dbft = last(os.path.join(HERE, "ft-decisions.csv"), "key")
db_sought = len(dbft)
db_not_retrieved = sum(r["final"] == "IC4" for r in dbft.values())
db_excl = Counter(r["final"] for r in dbft.values() if r["final"] not in ("Include", "IC4"))
db_incl = sum(r["final"] == "Include" for r in dbft.values())
assert sum(DB_SOURCES.values()) - DB_DUPLICATES == db_screened

# Citation searching (snowballing, one iteration)
cand = rows(os.path.join(SB, "candidates.csv"))
pre2023 = sum(r["date"] < "2023-01-01" for r in cand)
pf = last(os.path.join(SB, "prefilter.csv"), "id")
pf_excl = Counter(r["majority"] for r in pf.values() if r["majority"] != "Include")
sample50 = {r["id"] for r in rows(os.path.join(SB, "sample-50.csv"))}
ta = last(os.path.join(SB, "decisions.csv"), "id")
s50_incl = sum(ta[i]["final"] in ("Include", "Maybe") for i in sample50)
sb_screened = len(ta) - len(sample50)
ta_excl = Counter(d["final"] for i, d in ta.items() if i not in sample50 and d["final"] not in ("Include", "Maybe"))
kept = {i for i, d in ta.items() if d["final"] in ("Include", "Maybe")}
votes = last(os.path.join(SB, "ft-votes.csv"), "id")
sample30 = {r["id"] for r in rows(os.path.join(SB, "ft-sample-30.csv"))}
ftd = last(os.path.join(SB, "ft-decisions.csv"), "id")
ai_only = Counter(v["majority"] for i, v in votes.items() if v["majority"] != "Include" and i not in sample30)
by_author = Counter(d["final"] for d in ftd.values() if d["final"] != "Include")
s30_incl = sum(ftd[i]["final"] == "Include" for i in sample30)
sb_incl = sum(d["final"] == "Include" for d in ftd.values())
assert len(cand) - pre2023 == len(pf) and len(pf) - sum(pf_excl.values()) == sb_screened
assert set(votes) <= kept and not set(ftd) - set(votes)
sb_assessed = len(votes)
sb_excl = ai_only + by_author

print(f"""| PRISMA 2020 | Databases | Citation searching |
|---|---|---|
| Records identified | {sum(DB_SOURCES.values())} ({", ".join(f"{k} {n}" for k, n in DB_SOURCES.items())}) | {len(cand)} new records (backward and forward, one iteration from the {db_incl} included) |
| Removed before screening | duplicates {DB_DUPLICATES} | published before 2023 (IC2, by script) {pre2023}; excluded by the AI pre-filter (majority of 3 runs) {sum(pf_excl.values())} ({codes(pf_excl)}); blind sample of {len(sample50)}: {s50_incl} included by the author |
| Records screened | {db_screened} | {sb_screened} |
| Records excluded | {db_screened - db_sought} | {sum(ta_excl.values())} ({codes(ta_excl)}) |
| Reports sought for retrieval | {db_sought} | {len(kept)} |
| Reports not retrieved | {db_not_retrieved} | {len(kept) - sb_assessed} |
| Reports assessed for eligibility | {db_sought - db_not_retrieved} | {sb_assessed} |
| Reports excluded | {sum(db_excl.values())} ({codes(db_excl)}) | {sum(sb_excl.values())} ({codes(sb_excl)}): by the AI full-text filter {sum(ai_only.values())}, by the author {sum(by_author.values())} (blind sample of {len(sample30)} AI-excluded: {s30_incl} included) |
| Studies included | {db_incl} | {sb_incl} |
| **Total studies included** | **{db_incl + sb_incl}** | |""")

# ---- figure (PRISMA 2020 flow diagram, new reviews with databases and other methods) ----
W, X = 300, {"db": 90, "dbx": 420, "om": 770, "omx": 1100}
LH, PAD = 17, 10


def box(x, y, lines, h=None, bold=False):
    h = h or len(lines) * LH + 2 * PAD
    t = "".join(f'<tspan x="{x + PAD}" dy="{LH if i else LH - 3}">{l}</tspan>' for i, l in enumerate(lines))
    w = "bold" if bold else "normal"
    return h, f'<rect x="{x}" y="{y}" width="{W}" height="{h}" fill="#fff" stroke="#333"/><text x="{x + PAD}" y="{y + PAD}" font-weight="{w}">{t}</text>'


def wrap_codes(c, per=4):
    items = [f"{k} {n}" for k, n in sorted(c.items(), key=lambda x: (-x[1], x[0]))]
    return ["  " + ", ".join(items[i:i + per]) for i in range(0, len(items), per)]


grid = [
    ("Identification",
     ["Records identified from databases", f"(n = {sum(DB_SOURCES.values())}):"] + [f"  {k} (n = {n})" for k, n in DB_SOURCES.items()],
     ["Records removed before screening:", f"  Duplicate records (n = {DB_DUPLICATES})"],
     ["Records identified from citation", f"searching (n = {len(cand)}): one iteration,", f"backward and forward, from the {db_incl}", "studies included from databases"],
     ["Records removed before screening:", f"  Published before 2023 (n = {pre2023})", f"  Excluded by AI pre-filter (n = {sum(pf_excl.values())})",
      f"  (majority of 3 runs; blind sample of {len(sample50)}", f"  read by the author: {s50_incl} included)"]),
    ("Screening",
     ["Records screened", f"(n = {db_screened})"],
     ["Records excluded", f"(n = {db_screened - db_sought})"],
     ["Records screened", f"(n = {sb_screened})"],
     ["Records excluded", f"(n = {sum(ta_excl.values())})"]),
    ("",
     ["Reports sought for retrieval", f"(n = {db_sought})"],
     ["Reports not retrieved", f"(n = {db_not_retrieved})"],
     ["Reports sought for retrieval", f"(n = {len(kept)})"],
     ["Reports not retrieved", f"(n = {len(kept) - sb_assessed})"]),
    ("",
     ["Reports assessed for eligibility", f"(n = {db_sought - db_not_retrieved})"],
     [f"Reports excluded (n = {sum(db_excl.values())}):"] + wrap_codes(db_excl),
     ["Reports assessed for eligibility", f"(n = {sb_assessed})"],
     [f"Reports excluded (n = {sum(sb_excl.values())}):"] + wrap_codes(sb_excl)
     + [f"  by AI full-text filter {sum(ai_only.values())}, by author {sum(by_author.values())}", f"  (blind sample of {len(sample30)} AI-excluded:", f"  {s30_incl} included)"]),
]
out, arrows, y, rowy = [], [], 70, []
for label, a, b, c, d in grid:
    h = max(len(l) for l in (a, b, c, d)) * LH + 2 * PAD
    hs = {}
    for k, lines in zip(("db", "dbx", "om", "omx"), (a, b, c, d)):
        hs[k], s = box(X[k], y, lines, h if k in ("db", "om") else None)
        out.append(s)
    for m, e in (("db", "dbx"), ("om", "omx")):
        arrows.append((X[m] + W, y + h / 2, X[e], y + h / 2))
    rowy.append((y, h, label))
    y += h + 40
for (y0, h0, _), (y1, _, _) in zip(rowy, rowy[1:]):
    for m in ("db", "om"):
        arrows.append((X[m] + W / 2, y0 + h0, X[m] + W / 2, y1))
inc = [f"Studies included in the review (n = {db_incl + sb_incl}):", f"  from databases (n = {db_incl})", f"  from citation searching (n = {sb_incl})"]
hi, s = box(X["db"], y, inc, bold=False)
out.append(s.replace(f'width="{W}"', f'width="{X["omx"] + W - X["db"]}"'))
y0, h0, _ = rowy[-1]
for m in ("db", "om"):
    arrows.append((X[m] + W / 2, y0 + h0, X[m] + W / 2, y))
phases = [("Identification", rowy[0][0], rowy[0][1]), ("Screening", rowy[1][0], rowy[3][0] + rowy[3][1] - rowy[1][0]), ("Included", y, hi)]
H = y + hi + 20
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{X["omx"] + W + 20}" height="{H}" font-family="Arial, sans-serif" font-size="13">',
       '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#333"/></marker></defs>',
       f'<rect width="100%" height="100%" fill="#fff"/>',
       f'<rect x="{X["db"]}" y="15" width="{X["dbx"] + W - X["db"]}" height="38" fill="#f4c542" stroke="#333"/>',
       f'<text x="{(X["db"] + X["dbx"] + W) / 2}" y="39" text-anchor="middle" font-weight="bold">Identification of studies via databases</text>',
       f'<rect x="{X["om"]}" y="15" width="{X["omx"] + W - X["om"]}" height="38" fill="#ddd" stroke="#333"/>',
       f'<text x="{(X["om"] + X["omx"] + W) / 2}" y="39" text-anchor="middle" font-weight="bold">Identification of studies via other methods</text>']
for name, py, ph in phases:
    cx, cy = 45, py + ph / 2
    svg.append(f'<rect x="30" y="{py}" width="30" height="{ph}" fill="#a9c9e8" stroke="#333"/>'
               f'<text x="{cx}" y="{cy}" transform="rotate(-90 {cx} {cy})" text-anchor="middle" dominant-baseline="middle" font-weight="bold">{name}</text>')
svg += out
svg += [f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#333" marker-end="url(#a)"/>' for a, b, c, d in arrows]
svg.append("</svg>")
open(os.path.join(HERE, "..", "doc", "figures", "prisma.svg"), "w", encoding="utf-8").write("\n".join(svg))
