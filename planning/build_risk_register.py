"""Build the risk register (week 12 template) and its Markdown summary.

The RISKS list below is the source. Run: python planning/build_risk_register.py
Writes planning/risk-register.xlsx (copy of the course template, filled) and planning/risk-register.md.
"""
import copy
import warnings
from pathlib import Path

import openpyxl
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "course-materials/week-12/risk-register-template-v01.xlsx"
XLSX = ROOT / "planning/risk-register.xlsx"
MD = ROOT / "planning/risk-register.md"
OWNER = "Bruno Lopes (student)"
STATUS_DATE = "2026-12-03"

# id, description, cause, effect, P, I, expected result with no action, response type,
# response, trigger, contingency / fallback, link (charter K/A/R, validity threats T), status
RISKS = [
    ("R01", "Supervisor does not reply to the milestone emails",
     "Supervisor's availability; no reply to emails 1 and 2", "Open decisions stall (Q1-Q13); feedback arrives late",
     4, 3, "Work built on assumptions he later rejects; rework close to a deadline",
     "Mitigate", "Each email states the student's assumption per question; work goes on with them",
     "No reply to email 3 by 11 Dec; in general, no reply 5 working days after a milestone email",
     "Send M4 with the author's own review and ask again in the M4 email; talk to him in person after class; late feedback applied as a logged change", "K6, A5", "Occurring (no reply to emails 1 and 2; 3 Dec meeting did not take place)"),
    ("R02", "Single reviewer for the systematic review",
     "Individual work; no second reviewer found by 20 Nov", "Lower reliability of screening, quality and extraction",
     5, 3, "Selection bias questioned at the exam and in the dissertation",
     "Accept", "Active acceptance: stated as a threat to validity; AI checks used as flags only, never as a reviewer; random samples of AI-excluded records screened by the author",
     "Occurred 20 Nov (protocol section 4.1 dropped)",
     "If the supervisor or a colleague becomes available, screen a random sample and report agreement (kappa)", "D2a, review validity threats", "Occurred; accepted"),
    ("R03", "An SDD approach changes a lot, or is abandoned, before or during the runs",
     "Young tools with weekly releases (Spec Kit, OpenSpec, Kiro, BMAD, Tessl)", "The characterised version differs from the one run; results date quickly",
     4, 3, "Framework and results describe versions no longer available; runs not comparable",
     "Mitigate", "Pin the version and access date at selection (1.3.1); run all approaches in one short window; record the version per run",
     "New major release, licence change or archived repository between selection and the last run",
     "Keep the pinned version if still installable; else substitute and log it as a protocol change", "K1, A1, T7", "Open"),
    ("R04", "The provider updates or retires a model during the runs",
     "Model release cycle of the vendors", "Runs of one approach use a different model than the others",
     3, 4, "Differences between approaches confounded with the model change",
     "Mitigate", "Fixed model identifiers; all runs in a short window; model recorded per run as a factor",
     "Deprecation notice or a changed model identifier reported by the agent",
     "Rerun the affected repetitions with the new model; if not possible, report the substitution", "K2, A2, T7", "Open"),
    ("R05", "Plan usage limits (tokens) slow the runs and the schedule slips",
     "Personal Claude Pro plan (R2); session and weekly caps", "Fewer runs per day; experiment window grows",
     4, 4, "Runs not finished by the date set in the protocol; analysis and writing compressed",
     "Mitigate", "Measure usage per pilot run before freezing the protocol; schedule runs at night as in the SLR rounds; slack in the schedule after 1.4.2",
     "Pilot run above 15% of the weekly limit, or weekly usage above 80% before half of the runs are done",
     "Fewer repetitions or features, as set in the protocol; local models for extra repetitions", "K3, R2, A4", "Open"),
    ("R06", "Model nondeterminism hides the differences between approaches",
     "The same prompt gives different code and cost across runs; the review found three-run comparisons misrank 28-44% of the time", "Large spread inside one approach",
     4, 4, "No difference between approaches can be claimed",
     "Mitigate", "Pilot variance study of the baseline sets the number of runs (design principle 5 of the state of the art); fewer approaches with more runs; fixed prompts and seeds where available; spread reported, not only means",
     "The pilot shows that the runs needed do not fit the usage budget",
     "Reduce the number of approaches before reducing repetitions; narrow the claim to what the spread supports", "T (conclusion validity), R05", "Open"),
    ("R07", "The reference project is too large to run, or too small to tell the approaches apart",
     "Scope of the briefing (8-10 features) chosen before any run", "Runs fail to finish, or every approach passes every test",
     3, 5, "Experiment gives no usable comparison",
     "Mitigate", "Adaptive design phase: pilot runs with the baseline until the run time and test pass rate fall in the target band; then freeze",
     "Pilot run exceeds the time limit set in the protocol, or the baseline passes all acceptance tests",
     "Add or remove features and re-pilot; last resort: two projects of different size", "K4, A4", "Open"),
    ("R08", "Fewer than two approaches meet the inclusion criteria",
     "Approaches without a public, pinnable version or with terms that forbid research use", "Comparison narrowed",
     1, 4, "Comparison of one approach against the baseline only",
     "Accept", "Passive acceptance: the SLR already found several candidates; the limitation is stated if it happens",
     "Selection (1.3.1) ends with fewer than two approaches",
     "Compare one approach with the baseline and widen the qualitative framework", "A3", "Open"),
    ("R09", "Terms of use or pricing of the plan or of an approach change",
     "Vendor decisions", "Runs cost more or an approach can no longer be used for research",
     2, 4, "Budget exceeded or an approach dropped mid-experiment",
     "Avoid", "Exclude at selection any approach whose terms forbid research use; check the plan terms before the run window",
     "Terms or price change notice from the vendor",
     "Use local models for that approach, or drop it and log the change", "R2, A2", "Open"),
    ("R10", "The student has less time than planned",
     "Individual work (R3); other commitments", "Tasks finish later than the schedule",
     3, 4, "Milestones missed; dissertation not submitted on the fixed date",
     "Mitigate", "Weekly review (action B1) against the baseline; committed milestones with slack; WBS marks what is cut first",
     "Two weekly reviews in a row with more than 25% deviation from the baseline",
     "Cut in order: repetitions, features, tool-documentation depth; move the submission to the later season", "K7, R3", "Open"),
    ("R11", "Author unavailable 7-10 Dec 2026",
     "Stated by the author on 26 Nov", "Four of the planned M4 days lost",
     5, 3, "Extended abstract draft (M4) late or incomplete",
     "Avoid", "Plan redone on 27 Nov: 6 h a day including weekends to 6 Dec; Gantt and risk register 28-30 Nov; draft shown on 3 Dec; slack on 13 Dec",
     "Work planned up to 6 Dec not done by 6 Dec",
     "Send the M4 draft with the unfinished sections marked; use 14-15 Dec", "K7", "Response in place"),
    ("R12", "Snowballing larger than planned",
     "521 candidates kept after title/abstract, against an estimate of 50-100", "Synthesis and framework start late",
     5, 3, "Section 4 of the extended abstract rushed; synthesis late",
     "Mitigate", "Full-text AI filter by majority (author reads only the kept ones plus a sample of 30 excluded); one iteration; firm limit 2 Dec",
     "More than 120 candidates pass title/abstract (occurred 28 Nov)",
     "What is not done on 2 Dec is stated as a limitation; synthesis starts 3 Dec", "K5", "Closed 1 Dec (snowballing done within the limit)"),
    ("R13", "AI usage limits stop the AI work on the SLR or on the synthesis",
     "Three runs per suggestion and two checks per draft use many tokens", "Drafts unverified when the author needs them",
     3, 3, "Author checks unverified material by hand; days lost",
     "Mitigate", "Runs at night with stop rules (session 85%, week 90%); resumable state files; snowballing first, synthesis after the weekly reset (3 Dec)",
     "Weekly usage above 80% before the planned rounds end",
     "Author checks the material without the AI verification and states it", "R2", "Closed 2 Dec (synthesis done and checked)"),
    ("R14", "A deliverable is judged insufficient (extended abstract, PREPD document, dissertation)",
     "Gate to the final exam; first extended abstract draft about 9 pages against 4-5", "Rework; exam not scheduled",
     2, 5, "No final exam scheduled for PREPD",
     "Mitigate", "Follow the published structure; draft sent with email 3 on 2 Dec; cut to 4-5 pages in the final review (12 Dec); sent 13 Dec for review to 15 Dec",
     "Supervisor's comments on the draft (email 3) or after M4 (13 Dec) ask for structural changes",
     "Use 14-15 Dec for the changes; for the dissertation, chapters sent as they are drafted", "K8, R1", "Open"),
    ("R15", "The supervisor asks for fewer research questions",
     "Week 3 activity asks for 1-2 questions; the dissertation has a main question and SRQ1-SRQ5", "Rework of the method, WBS dictionary and abstract section 3",
     3, 2, "Late rework close to M4",
     "Accept", "Active acceptance with contingency: variants A and B prepared (planning/rq-reduction-contingency.md)",
     "Supervisor asks for it by email or in person",
     "Apply variant A or B on 11 Dec (about 2-3 h)", "Plan section 6 Q13", "Open"),
    ("R16", "State of the art goes stale",
     "New preprints and tool versions every week", "New approaches missing from the framework",
     5, 2, "Framework incomplete at the dissertation's submission",
     "Accept", "Explicit cut-off date (18 Nov 2026); update search at the start of the dissertation",
     "A widely used approach appears after the cut-off",
     "Add it to the framework from its documentation, marked as after the cut-off", "T7", "Open"),
    ("R17", "Over-reliance on AI assistance",
     "Heavy use of AI to draft, filter and check", "Misconduct claims; weak oral defence",
     3, 5, "Work rejected or penalised; author cannot defend it",
     "Avoid", "Author decides every inclusion, checks every extraction against the full text, and rereads each study cited in the document before submission (Gantt 1.1.7.8); every AI contribution logged in doc/ai-usage.md and declared",
     "A claim in the document the author cannot trace to a source the author read",
     "Remove the claim or read the source before submission", "P.PORTO code art. 10", "Open"),
    ("R18", "Data or working files lost",
     "Single computer runs the AI rounds; full texts are git-ignored (copyright)", "Days of work redone",
     2, 4, "Full texts and run outputs fetched and rerun again",
     "Mitigate", "Small commits pushed daily; the full-text list is reproducible from slr/fulltext-access.csv; run outputs committed",
     "Disk or computer failure; uncommitted work older than one day",
     "Restore from GitHub; fetch the full texts again", "R3", "Open"),
    ("R19", "Single vendor for the runs and for the writing assistant",
     "Personal Claude plan (D7) also used to assist this work", "Perceived conflict of interest; agent choice constrained",
     3, 2, "Results questioned as biased",
     "Mitigate", "Declared in the ethics chapter; the agent and model are a recorded factor; local open models as a second agent where possible",
     "Reviewer or supervisor raises the point",
     "Add runs with a second agent if the plan allows", "R2, ethics", "Open"),
    ("R20", "Dissertation dates (submission, defence) not yet known",
     "Not yet published by the course", "Schedule built on an assumed 30 Jun 2027 submission",
     3, 3, "Slack smaller than shown; last tasks compressed",
     "Accept", "Active acceptance: schedule rebaselined when the dates are published",
     "Dates published by the course",
     "Rebaseline; cut list of R10 if the date is earlier", "R1", "Open"),
    ("R21", "Less supervisor feedback over the Christmas break",
     "Break between 16 Dec and 6 Jan", "PREPD document draft (M6) reviewed late",
     4, 2, "Comments on the full draft arrive after the submission",
     "Mitigate", "Main feedback taken on 3 Dec and on the M4 draft; M6 draft sent 2 Jan",
     "No reply to the M6 draft by 5 Jan",
     "Submit with the earlier feedback applied", "K6", "Open"),
    # Positive risk (opportunity), as the template allows.
    ("O01", "Local open models good enough to run the approaches (opportunity)",
     "Fast progress of open-weight coding models", "A second agent and model at no cost",
     3, 3, "Single-vendor results only",
     "Exploit", "Include one local model in the pilot runs; if it passes the pilot, add it as a second agent",
     "A local model passes the baseline pilot within the time limit",
     "None needed", "R2, A2", "Open"),
]


def build_xlsx():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # template has an Office extension openpyxl drops
        wb = openpyxl.load_workbook(TEMPLATE)
    ws = wb.active
    ws["A1"] = "SDD agentic comparison (MSc dissertation) Risk Register"
    ws["A6"] = f"Status date: {STATUS_DATE}. Scales 1-5 (1 = very low, 5 = very high). Score = P x I: 15-25 high, 10-14 medium, below 10 low."
    extra = ["Trigger", "Contingency / fallback plan", "Link (charter, threats)", "Status"]
    for j, h in enumerate(extra):
        col = 12 + j  # L..O
        for row, text in ((8, h), (9, "")):
            c = ws.cell(row, col, text or None)
            c._style = copy.copy(ws.cell(row, 11)._style)
    ws.cell(9, 12, "How you know it is time to put the response into play")
    ws.cell(9, 11, "What will be done (see response options above)")
    ws.cell(9, 15, f"State on {STATUS_DATE}")
    style_row = [copy.copy(ws.cell(10, c)._style) for c in range(1, 12)]
    for i, r in enumerate(RISKS):
        row = 10 + i
        rid, desc, cause, effect, p, imp, noact, rtype, resp, trig, cont, link, status = r
        vals = [rid, desc, cause, effect, OWNER, p, imp, f"=F{row}*G{row}", noact, rtype, resp, trig, cont, link, status]
        for col, v in enumerate(vals, 1):
            c = ws.cell(row, col, v)
            c._style = copy.copy(style_row[min(col, 11) - 1])
    last = 10 + len(RISKS) - 1
    for row in range(last + 1, 25):  # clear unused template rows
        for col in range(1, 16):
            ws.cell(row, col).value = None
    # Replace the template's overlapping colour rules with three bands.
    ws.conditional_formatting = type(ws.conditional_formatting)()
    rng = f"H10:H{last}"
    for op, f, colour in (("greaterThanOrEqual", ["15"], "FFFF7C80"), ("between", ["10", "14"], "FFFFC000"), ("lessThan", ["10"], "FF92D050")):
        ws.conditional_formatting.add(rng, CellIsRule(operator=op, formula=f, fill=PatternFill("solid", start_color=colour, end_color=colour)))
    for col, w in zip("BCDIKLM", (34, 28, 28, 28, 45, 32, 32)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "C10"
    wb.save(XLSX)


def build_md():
    ranked = sorted(RISKS, key=lambda r: (-r[4] * r[5], r[0]))
    lines = [
        "# Risk register (summary)",
        "",
        f"Status date {STATUS_DATE}. Full register: `planning/risk-register.xlsx` (course template of week 12, `risk-management-v01.md`).",
        "Generated by `python planning/build_risk_register.py`; edit the list in that script, not this file.",
        "",
        "Method (week 12): risks identified from the charter (K1-K8), the plan's risk table (section 7) and the validity threats;",
        "probability (P) and impact (I) rated 1-5; score = P x I (15-25 high, 10-14 medium, below 10 low);",
        "response type avoid, transfer, mitigate or accept (exploit for the opportunity); each risk has a trigger and a contingency plan.",
        f"Owner of every risk: {OWNER}, the only team member; the supervisor is informed at each milestone email.",
        "",
        "| ID | Risk | P | I | Score | Response | Trigger | Status |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in ranked:
        lines.append(f"| {r[0]} | {r[1]} | {r[4]} | {r[5]} | {r[4] * r[5]} | {r[7]} | {r[9]} | {r[12]} |")
    high = [r for r in ranked if r[4] * r[5] >= 15]
    lines += [
        "",
        f"{len(RISKS)} entries: {len(RISKS) - 1} threats and 1 opportunity; {len(high)} high, "
        f"{sum(10 <= r[4] * r[5] < 15 for r in RISKS)} medium, {sum(r[4] * r[5] < 10 for r in RISKS)} low; "
        f"closed: {', '.join(r[0] for r in RISKS if r[12].startswith('Closed')) or 'none'}.",
        "Monitoring: the register is reviewed at each weekly review (action B1) and at each milestone; a risk whose trigger fires becomes an issue and its contingency plan starts; changes are logged in the plan's progress log.",
        "",
    ]
    MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    assert len({r[0] for r in RISKS}) == len(RISKS)
    assert all(1 <= r[4] <= 5 and 1 <= r[5] <= 5 and len(r) == 13 for r in RISKS)
    build_xlsx()
    build_md()
    print(f"{len(RISKS)} risks -> {XLSX.name}, {MD.name}")
