"""Build the preliminary schedule (P12) from the WBS: MS Project XML (MSPDI) plus a Markdown/Mermaid view.

The TASKS list below is the source. Run: python planning/build_schedule.py
Writes planning/dissertation-schedule.xml (File > Open in MS Project) and planning/dissertation-schedule.md.
Durations are PERT estimates (O + 4M + P) / 6 in working days of 6 h, rounded to whole days.
Two calendars: PREPD (every day, as in the plan of 27 Nov) and Dissertation (Mon-Fri).
"""
from datetime import date, timedelta
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "planning/dissertation-schedule.xml"
MD = ROOT / "planning/dissertation-schedule.md"
PROJECT_START = date(2026, 11, 2)
STATUS_DATE = date(2026, 12, 3)
HOURS_PER_DAY = 6
D = date.fromisoformat

# Calendar 1 = PREPD, 7 days a week; 2 = Dissertation, Mon-Fri. Non-working exceptions per calendar.
CALENDARS = {
    1: ("PREPD (every day, 6 h)", {0, 1, 2, 3, 4, 5, 6},
        [("Author unavailable", D("2026-12-07"), D("2026-12-10")), ("Christmas break", D("2026-12-24"), D("2026-12-26"))]),
    2: ("Dissertation (Mon-Fri, 6 h)", {0, 1, 2, 3, 4},
        [("Good Friday", D("2027-03-26"), D("2027-03-26")), ("Corpus Christi", D("2027-05-27"), D("2027-05-27")),
         ("Portugal Day", D("2027-06-10"), D("2027-06-10"))]),
}

# wbs, name, cal, (O, M, P) days or None for milestone/summary, predecessors (wbs), constraint, extra
# constraint: ("SNET"|"MSO", date) ; extra: dict(done=True, deadline=date, note=str)
# A row is a summary when the next row's wbs starts with its wbs + "."
TASKS = [
    ("1", "SDD dissertation project", 1, None, [], None, {}),
    ("1.1", "Planning (PREPD)", 1, None, [], None, {}),
    ("1.1.1", "Project charter (done; sponsor approval pending)", 1, None, [], ("MSO", D("2026-11-13")), {"done": True}),
    ("1.1.2", "Research design (done)", 1, None, [], ("MSO", D("2026-11-11")), {"done": True}),
    ("1.1.3", "Ethics analysis (done)", 1, None, [], ("MSO", D("2026-11-13")), {"done": True}),
    ("1.1.4", "Work plan", 1, None, [], None, {}),
    ("1.1.4.1", "Planning approach, WBS and dictionary (done)", 1, None, [], ("MSO", D("2026-11-15")), {"done": True}),
    ("1.1.4.2", "Preliminary Gantt and risk register (drafts 30 Nov; author's review)", 1, (1, 1, 2), [], ("SNET", STATUS_DATE), {}),
    ("1.1.4.3", "Cost from resources, baseline, monitoring and control", 1, (1, 2, 3), ["1.1.4.2", "1.1.7.1"], None, {}),
    ("1.1.5", "Competency development plan (done)", 1, None, [], ("MSO", D("2026-11-20")), {"done": True}),
    ("1.1.6", "Extended abstract", 1, None, [], None, {}),
    ("1.1.6.1", "Draft sent with email 3 (done)", 1, None, [], ("MSO", D("2026-12-02")), {"done": True}),
    ("1.1.6.2", "Apply the supervisor's feedback if received; otherwise final self-review", 1, (1, 1, 2), ["1.1.6.1", "1.2.4.1", "1.1.4.2"], ("SNET", D("2026-12-11")), {}),
    ("1.1.6.3", "Final review (length, references, AI use declared)", 1, (1, 1, 1), ["1.1.6.2"], None, {}),
    ("1.1.6.4", "M4 Extended abstract draft sent", 1, None, ["1.1.6.3"], None, {"deadline": D("2026-12-13")}),
    ("1.1.6.5", "Apply supervisor feedback", 1, (1, 2, 2), ["1.1.6.4"], ("SNET", D("2026-12-14")), {}),
    ("1.1.6.6", "M5 Extended abstract submitted", 1, None, ["1.1.6.5"], None, {"deadline": D("2026-12-16")}),
    ("1.1.7", "PREPD document and presentation", 1, None, [], None, {}),
    ("1.1.7.1", "Write the full document from the extended abstract", 1, (3, 4, 6), ["1.1.6.6", "1.2.4.2"], None, {}),
    ("1.1.7.2", "Finish document (AI-use section, lists) and slides", 1, (3, 4, 5), ["1.1.7.1", "1.1.4.3", "1.1.7.8"], None, {}),
    ("1.1.7.3", "M6 Draft of document and slides sent", 1, None, ["1.1.7.2"], None, {"deadline": D("2027-01-02")}),
    ("1.1.7.4", "Apply feedback, final build", 1, (1, 2, 3), ["1.1.7.3"], ("SNET", D("2027-01-03")), {}),
    ("1.1.7.5", "M7 PREPD ZIP submitted", 1, None, ["1.1.7.4"], None, {"deadline": D("2027-01-06")}),
    ("1.1.7.6", "Rehearse the 10-minute presentation", 1, (1, 2, 3), ["1.1.7.3"], ("SNET", D("2027-01-03")), {}),
    ("1.1.7.7", "Oral exam (4-9 Jan, date to be announced)", 1, None, ["1.1.7.6"], ("SNET", D("2027-01-04")), {"deadline": D("2027-01-09")}),
    ("1.1.7.8", "Reread the studies cited in the document (about 30; risk R17)", 1, (1, 2, 2), ["1.1.6.6"], ("SNET", D("2026-12-17")), {}),
    ("1.2", "State of the art", 1, None, [], None, {}),
    ("1.2.1", "Review protocol frozen (done)", 1, None, [], ("MSO", D("2026-11-11")), {"done": True}),
    ("1.2.2", "Selected studies", 1, None, [], None, {}),
    ("1.2.2.1", "Final search and screening, 246 included (done)", 1, None, [], ("MSO", D("2026-11-26")), {"done": True}),
    ("1.2.2.2", "Snowballing and PRISMA 2020 diagram, 339 included (done)", 1, None, [], ("MSO", D("2026-12-01")), {"done": True}),
    ("1.2.3", "Extraction and synthesis", 1, None, [], None, {}),
    ("1.2.3.1", "Quality assessment and extraction of 246 studies (done)", 1, None, [], ("MSO", D("2026-11-26")), {"done": True}),
    ("1.2.3.2", "Synthesis RQ1-RQ4, gap, threats of the review (done)", 1, None, [], ("MSO", D("2026-12-02")), {"done": True}),
    ("1.2.4", "Comparative framework", 1, None, [], None, {}),
    ("1.2.4.1", "Preliminary framework from the SLR (done)", 1, None, [], ("MSO", D("2026-12-02")), {"done": True}),
    ("1.2.4.2", "Tool-documentation analysis (5W matrix)", 1, (2, 3, 5), ["1.2.4.1", "1.1.6.6"], None, {}),
    ("1.2.4.3", "Final comparative framework (SRQ1, SRQ2)", 2, (7, 10, 15), ["1.2.4.2", "1.1.7.5"], ("SNET", D("2027-02-01")), {}),
    ("1.2.4.4", "Gate: framework done", 2, None, ["1.2.4.3"], None, {}),
    ("1.3", "Design (adaptive, pilot runs)", 2, None, [], None, {}),
    ("1.3.1", "Selected approaches: versions pinned, terms checked", 2, (2, 3, 5), ["1.2.4.4"], None, {}),
    ("1.3.2", "Reference project", 2, None, [], None, {}),
    ("1.3.2.1", "Neutral briefing, 8-10 features", 2, (5, 7, 12), ["1.3.1"], None, {}),
    ("1.3.2.2", "Acceptance tests via API, architectural constraints", 2, (5, 8, 14), ["1.3.2.1"], None, {}),
    ("1.3.2.3", "Pilot runs with the baseline (iterate scope)", 2, (4, 7, 14), ["1.3.2.2", "1.3.3", "1.4.1"], None, {}),
    ("1.3.3", "Metrics, collection scripts and quality rubric", 2, (5, 7, 12), ["1.3.2.2"], None, {}),
    ("1.3.4", "Evaluation protocol", 2, None, [], None, {}),
    ("1.3.4.1", "Write the protocol (agents, models, prompts, repetitions, order, analysis plan)", 2, (3, 4, 7), ["1.3.2.3"], None, {}),
    ("1.3.4.2", "Gate: evaluation protocol frozen", 2, None, ["1.3.4.1"], None, {}),
    ("1.4", "Experiment", 2, None, [], None, {}),
    ("1.4.1", "Run environment: isolated folder, pinned versions, scripted setup", 2, (2, 3, 5), ["1.3.3"], None, {}),
    ("1.4.2", "Runs in random order (usage-limited, mostly at night)", 2, (10, 15, 25), ["1.3.4.2"], None, {}),
    ("1.4.3", "Run data set", 2, None, [], None, {}),
    ("1.4.3.1", "Gate: all runs done", 2, None, ["1.4.2"], None, {}),
    ("1.4.3.2", "Check and store logs, usage records and metrics", 2, (2, 3, 5), ["1.4.3.1"], None, {}),
    ("1.5", "Analysis", 2, None, [], None, {}),
    ("1.5.1", "Comparison of results (analysis plan, spread)", 2, (5, 8, 12), ["1.4.3.2"], None, {}),
    ("1.5.2", "Decision guide", 2, None, [], None, {}),
    ("1.5.2.1", "Write the decision guide (SRQ5)", 2, (3, 5, 8), ["1.5.1"], None, {}),
    ("1.5.2.2", "Gate: decision guide done", 2, None, ["1.5.2.1"], None, {}),
    ("1.6", "Closing", 2, None, [], None, {}),
    ("1.6.1", "Dissertation report", 2, None, [], None, {}),
    ("1.6.1.1", "Write state-of-the-art, method and protocol chapters (during the runs)", 2, (7, 10, 14), ["1.3.4.2"], None, {}),
    ("1.6.1.2", "Write results, decision guide and conclusions", 2, (7, 10, 15), ["1.5.2.2", "1.6.1.1"], None, {}),
    ("1.6.1.3", "Supervisor review and revisions", 2, (5, 7, 10), ["1.6.1.2"], None, {}),
    ("1.6.1.4", "Dissertation submitted (date assumed 30 Jun 2027)", 2, None, ["1.6.1.3", "1.6.3"], None, {"deadline": D("2027-06-30")}),
    ("1.6.2", "Presentation and defence", 2, None, [], None, {}),
    ("1.6.2.1", "Slides and rehearsal", 2, (3, 4, 6), ["1.6.1.4"], None, {}),
    ("1.6.2.2", "Defence (date to be announced)", 2, None, ["1.6.2.1"], None, {}),
    ("1.6.3", "Published research data (open repository, DOI)", 2, (1, 2, 3), ["1.6.1.2"], None, {}),
    ("1.7", "Project management", 1, None, [], None, {}),
    ("1.7.1", "Progress and change logs, weekly review (level of effort)", 1, None, [], None, {"loe": True}),
    ("1.7.2", "Supervisor emails and meeting notes", 1, None, [], None, {}),
    ("1.7.2.1", "M1 Email 1 sent (done)", 1, None, [], ("MSO", D("2026-11-04")), {"done": True}),
    ("1.7.2.2", "M2 Email 2 sent (done)", 1, None, [], ("MSO", D("2026-11-16")), {"done": True}),
    ("1.7.2.3", "M3 Email 3 sent (done)", 1, None, [], ("MSO", D("2026-12-02")), {"done": True}),
    ("1.7.3", "AI usage log, checked at each weekly review (level of effort)", 1, None, [], None, {"loe": True}),
]


def working(day, cal):
    _, weekdays, exceptions = CALENDARS[cal]
    return day.weekday() in weekdays and not any(a <= day <= b for _, a, b in exceptions)


def next_working(day, cal):
    while not working(day, cal):
        day += timedelta(days=1)
    return day


def pert(omp):
    o, m, p = omp
    return (o + 4 * m + p) / 6, (p - o) / 6


def schedule():
    """Forward pass at day granularity. Returns {wbs: dict(start, finish, dur, ...)}; summaries roll up."""
    rows = {t[0]: t for t in TASKS}
    summary = {t[0] for t in TASKS if any(u[0].startswith(t[0] + ".") for u in TASKS)}
    out = {}

    def calc(w):
        if w in out:
            return out[w]
        _, name, cal, omp, preds, cons, extra = rows[w]
        pred_finish = max((calc(p)["finish"] for p in preds), default=None)
        if extra.get("loe"):  # spans the project up to the submission
            end = calc("1.6.1.4")["finish"]
            n = sum(working(PROJECT_START + timedelta(days=k), cal) for k in range((end - PROJECT_START).days + 1))
            res = dict(start=PROJECT_START, finish=end, dur=n)
        elif omp is None:  # milestone
            day = pred_finish or PROJECT_START
            if cons:
                day = cons[1] if cons[0] == "MSO" else max(day, cons[1])
            res = dict(start=day, finish=day, dur=0)
        else:
            e, _ = pert(omp)
            dur = max(1, int(e + 0.5))
            start = pred_finish + timedelta(days=1) if pred_finish else PROJECT_START
            if cons:
                start = max(start, cons[1])
            start = day = next_working(start, cal)
            for _ in range(dur - 1):
                day = next_working(day + timedelta(days=1), cal)
            res = dict(start=start, finish=day, dur=dur)
        out[w] = res
        return res

    for w in rows:
        if w not in summary:
            calc(w)
    for w in sorted(summary, key=len, reverse=True):
        kids = [out[k] for k in out if k.startswith(w + ".")]
        out[w] = dict(start=min(k["start"] for k in kids), finish=max(k["finish"] for k in kids), dur=None)
    return out, summary


def critical(out, summary):
    """Driving chain to the submission: walk back through the predecessors that finish last.
    ponytail: day-granularity driving path, not MS Project's total-slack calculation; MS Project shows the real one."""
    on_path = set()
    stack = ["1.6.1.4"]
    while stack:  # walk back along driving predecessors
        w = stack.pop()
        on_path.add(w)
        _, _, cal, _, preds, cons, _ = TASKS[[t[0] for t in TASKS].index(w)]
        if cons and preds and out[w]["start"] > next_working(max(out[p]["finish"] for p in preds) + timedelta(days=1), cal):
            continue  # driven by its date constraint, not by its predecessors
        if preds:
            latest = max(out[p]["finish"] for p in preds)
            stack += [p for p in preds if out[p]["finish"] == latest]
    return on_path


def h(days):
    return f"PT{days * HOURS_PER_DAY}H0M0S"


def build_xml(out, summary):
    uid = {t[0]: i + 1 for i, t in enumerate(TASKS)}
    x = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
         '<Project xmlns="http://schemas.microsoft.com/project">',
         "<Name>dissertation-schedule.xml</Name><Title>SDD dissertation project schedule</Title>",
         "<ScheduleFromStart>1</ScheduleFromStart>",
         f"<StartDate>{PROJECT_START}T09:00:00</StartDate>",
         "<CalendarUID>2</CalendarUID><DefaultStartTime>09:00:00</DefaultStartTime><DefaultFinishTime>16:00:00</DefaultFinishTime>",
         f"<MinutesPerDay>{HOURS_PER_DAY * 60}</MinutesPerDay><MinutesPerWeek>{HOURS_PER_DAY * 300}</MinutesPerWeek><DaysPerMonth>20</DaysPerMonth>",
         "<DurationFormat>7</DurationFormat><WorkFormat>2</WorkFormat><NewTasksEstimated>0</NewTasksEstimated>",
         f"<StatusDate>{STATUS_DATE}T16:00:00</StatusDate>",
         "<Calendars>"]
    for cid, (name, weekdays, exceptions) in CALENDARS.items():
        x.append(f"<Calendar><UID>{cid}</UID><Name>{escape(name)}</Name><IsBaseCalendar>1</IsBaseCalendar><BaseCalendarUID>-1</BaseCalendarUID><WeekDays>")
        for ms_day in range(1, 8):  # MSPDI: 1 = Sunday ... 7 = Saturday
            py_day = (ms_day + 5) % 7
            if py_day in weekdays:
                x.append(f"<WeekDay><DayType>{ms_day}</DayType><DayWorking>1</DayWorking><WorkingTimes>"
                         "<WorkingTime><FromTime>09:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
                         "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>16:00:00</ToTime></WorkingTime></WorkingTimes></WeekDay>")
            else:
                x.append(f"<WeekDay><DayType>{ms_day}</DayType><DayWorking>0</DayWorking></WeekDay>")
        for _, a, b in exceptions:
            x.append(f"<WeekDay><DayType>0</DayType><DayWorking>0</DayWorking><TimePeriod><FromDate>{a}T00:00:00</FromDate><ToDate>{b}T23:59:00</ToDate></TimePeriod></WeekDay>")
        x.append("</WeekDays></Calendar>")
    x.append("</Calendars><Tasks>")
    x.append("<Task><UID>0</UID><ID>0</ID><Name>SDD dissertation project</Name><OutlineLevel>0</OutlineLevel><Summary>1</Summary></Task>")
    for i, (w, name, cal, omp, preds, cons, extra) in enumerate(TASKS, 1):
        r = out[w]
        is_sum = w in summary
        ms = not is_sum and omp is None and not extra.get("loe")
        start = f"{r['start']}T{'16' if ms and preds and not cons else '09'}:00:00"
        finish = f"{r['finish']}T16:00:00" if not ms else start
        # Elements in the order of the MSPDI schema (xsd:sequence).
        t = [f"<Task><UID>{uid[w]}</UID><ID>{i}</ID><Name>{escape(name)}</Name>",
             f"<WBS>{w}</WBS><OutlineNumber>{w}</OutlineNumber><OutlineLevel>{w.count('.') + 1}</OutlineLevel>",
             f"<Start>{start}</Start><Finish>{finish}</Finish>"]
        if not is_sum:
            t.append(f"<Duration>{h(r['dur'])}</Duration><DurationFormat>7</DurationFormat>")
        t.append(f"<Estimated>0</Estimated><Milestone>{int(ms)}</Milestone><Summary>{int(is_sum)}</Summary>")
        if extra.get("done"):
            t.append(f"<PercentComplete>100</PercentComplete><ActualStart>{start}</ActualStart><ActualFinish>{finish}</ActualFinish>")
        if cons:
            t.append(f"<ConstraintType>{2 if cons[0] == 'MSO' else 4}</ConstraintType>")
        if not is_sum:
            t.append(f"<CalendarUID>{cal}</CalendarUID>")
        if cons:
            t.append(f"<ConstraintDate>{cons[1]}T09:00:00</ConstraintDate>")
        if extra.get("deadline"):
            t.append(f"<Deadline>{extra['deadline']}T16:00:00</Deadline>")
        if omp:
            e, sd = pert(omp)
            t.append(f"<Notes>PERT (days of {HOURS_PER_DAY} h): O={omp[0]} M={omp[1]} P={omp[2]}; E=(O+4M+P)/6={e:.2f}; SD=(P-O)/6={sd:.2f}</Notes>")
        for p in preds:
            t.append(f"<PredecessorLink><PredecessorUID>{uid[p]}</PredecessorUID><Type>1</Type><CrossProject>0</CrossProject><LinkLag>0</LinkLag><LagFormat>7</LagFormat></PredecessorLink>")
        t.append("</Task>")
        x.append("".join(t))
    x.append("</Tasks></Project>")
    XML.write_text("\n".join(x), encoding="utf-8")


def build_md(out, summary, crit):
    leaves = [t for t in TASKS if t[0] not in summary]
    fmt = lambda d: d.strftime("%d %b %Y")
    sub = dict(rows=len(TASKS), leaves=sum(1 for t in leaves if t[3]), ms=sum(1 for t in leaves if not t[3] and not t[6].get("loe")))
    lines = [
        "# Dissertation schedule (preliminary Gantt, P12)",
        "",
        f"Status date {STATUS_DATE}. Source: `python planning/build_schedule.py` (edit the task list there).",
        "MS Project: File > Open `planning/dissertation-schedule.xml` (type XML), then save as `.mpp`, check the critical path and set the baseline.",
        "",
        f"From the WBS (P11, `doc/chapters/07-work-plan.md`): {sub['rows']} rows, {sub['leaves']} work packages, {sub['ms']} milestones (0-day tasks) and "
        f"2 level-of-effort tasks (1.7.1, 1.7.3), from {fmt(out['1']['start'])} to {fmt(out['1']['finish'])}.",
        f"Durations are three-point (PERT) estimates, E = (O + 4M + P) / 6, in working days of {HOURS_PER_DAY} h, rounded.",
        "Calendars: PREPD every day (the plan of 27 Nov), with 7-10 Dec and 24-26 Dec off; dissertation Mon-Fri, with the Portuguese holidays in the window.",
        f"Dissertation submission assumed 30 Jun 2027 (dates not yet published); scheduled finish of the report {fmt(out['1.6.1.4']['finish'])}, "
        f"so {sum(1 for d in range((D('2027-06-30') - out['1.6.1.4']['finish']).days) if working(out['1.6.1.4']['finish'] + timedelta(days=d + 1), 2))} working days of slack.",
        "",
        "Critical path (driving chain to the submission): " + " > ".join(sorted((w for w in crit if w not in summary), key=lambda w: (out[w]["start"], out[w]["finish"]))) + ".",
        "",
        "## Tasks",
        "",
        "| WBS | Task | O / M / P (d) | E (d) | Start | Finish | Predecessors |",
        "|---|---|---|---|---|---|---|",
    ]
    for w, name, cal, omp, preds, cons, extra in TASKS:
        r = out[w]
        est = f"{omp[0]} / {omp[1]} / {omp[2]}" if omp else ("summary" if w in summary else "level of effort" if extra.get("loe") else "milestone")
        e = f"{pert(omp)[0]:.1f}" if omp else ""
        nm = f"**{name}**" if w in summary else name
        lines.append(f"| {w} | {nm} | {est} | {e} | {fmt(r['start'])} | {fmt(r['finish'])} | {', '.join(preds)} |")
    lines += ["", "## Gantt view", "", "```mermaid", "gantt", "    dateFormat YYYY-MM-DD", "    axisFormat %b %y",
              "    title SDD dissertation project"]
    for w, name, cal, omp, preds, cons, extra in TASKS:
        if w.count(".") == 1:
            lines.append(f"    section {w} {name}")
        if w in summary:
            continue
        r = out[w]
        tags = []
        if w in crit:
            tags.append("crit")
        if extra.get("done"):
            tags.append("done")
        if not omp and not extra.get("loe"):
            tags.append("milestone")
        label = name.replace(":", " -").replace(";", ",")
        tag = ", ".join(tags) + ", " if tags else ""
        days = (r["finish"] - r["start"]).days + 1 if r["dur"] else 0
        lines.append(f"    {w} {label} :{tag}{r['start']}, {days}d")
    lines += ["```", ""]
    MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    out, summary = schedule()
    # self-checks: every predecessor exists, no task starts before its predecessors finish
    names = {t[0] for t in TASKS}
    for w, _, _, omp, preds, _, _ in TASKS:
        assert set(preds) <= names, w
        for p in preds:
            assert out[w]["start"] >= out[p]["finish"], (w, p)
    crit = critical(out, summary)
    build_xml(out, summary)
    build_md(out, summary, crit)
    print(f"{len(TASKS)} rows, {out['1']['start']} to {out['1']['finish']}; submission {out['1.6.1.4']['finish']}")
