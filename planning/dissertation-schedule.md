# Dissertation schedule (preliminary Gantt, P12)

Status date 2026-12-03. Source: `python planning/build_schedule.py` (edit the task list there).
MS Project: File > Open `planning/dissertation-schedule.xml` (type XML), then save as `.mpp`, check the critical path and set the baseline.

From the WBS (P11, `doc/chapters/07-work-plan.md`): 77 rows, 28 work packages, 26 milestones (0-day tasks) and 2 level-of-effort tasks (1.7.1, 1.7.3), from 02 Nov 2026 to 01 Jul 2027.
Durations are three-point (PERT) estimates, E = (O + 4M + P) / 6, in working days of 6 h, rounded.
Calendars: PREPD every day (the plan of 27 Nov), with 7-10 Dec and 24-26 Dec off; dissertation Mon-Fri, with the Portuguese holidays in the window.
Dissertation submission assumed 30 Jun 2027 (dates not yet published); scheduled finish of the report 25 Jun 2027, so 3 working days of slack.

Critical path (driving chain to the submission): 1.2.4.3 > 1.2.4.4 > 1.3.1 > 1.3.2.1 > 1.3.2.2 > 1.3.3 > 1.4.1 > 1.3.2.3 > 1.3.4.1 > 1.3.4.2 > 1.4.2 > 1.4.3.1 > 1.4.3.2 > 1.5.1 > 1.5.2.1 > 1.5.2.2 > 1.6.1.2 > 1.6.1.3 > 1.6.1.4.

## Tasks

| WBS | Task | O / M / P (d) | E (d) | Start | Finish | Predecessors |
|---|---|---|---|---|---|---|
| 1 | **SDD dissertation project** | summary |  | 02 Nov 2026 | 01 Jul 2027 |  |
| 1.1 | **Planning (PREPD)** | summary |  | 11 Nov 2026 | 04 Jan 2027 |  |
| 1.1.1 | Project charter (done; sponsor approval pending) | milestone |  | 13 Nov 2026 | 13 Nov 2026 |  |
| 1.1.2 | Research design (done) | milestone |  | 11 Nov 2026 | 11 Nov 2026 |  |
| 1.1.3 | Ethics analysis (done) | milestone |  | 13 Nov 2026 | 13 Nov 2026 |  |
| 1.1.4 | **Work plan** | summary |  | 15 Nov 2026 | 27 Dec 2026 |  |
| 1.1.4.1 | Planning approach, WBS and dictionary (done) | milestone |  | 15 Nov 2026 | 15 Nov 2026 |  |
| 1.1.4.2 | Preliminary Gantt and risk register (drafts 30 Nov; author's review) | 1 / 1 / 2 | 1.2 | 03 Dec 2026 | 03 Dec 2026 |  |
| 1.1.4.3 | Cost from resources, baseline, monitoring and control | 1 / 2 / 3 | 2.0 | 23 Dec 2026 | 27 Dec 2026 | 1.1.4.2, 1.1.7.1 |
| 1.1.5 | Competency development plan (done) | milestone |  | 20 Nov 2026 | 20 Nov 2026 |  |
| 1.1.6 | **Extended abstract** | summary |  | 02 Dec 2026 | 15 Dec 2026 |  |
| 1.1.6.1 | Draft sent with email 3 (done) | milestone |  | 02 Dec 2026 | 02 Dec 2026 |  |
| 1.1.6.2 | Apply the supervisor's feedback if received; otherwise final self-review | 1 / 1 / 2 | 1.2 | 11 Dec 2026 | 11 Dec 2026 | 1.1.6.1, 1.2.4.1, 1.1.4.2 |
| 1.1.6.3 | Final review (length, references, AI use declared) | 1 / 1 / 1 | 1.0 | 12 Dec 2026 | 12 Dec 2026 | 1.1.6.2 |
| 1.1.6.4 | M4 Extended abstract draft sent | milestone |  | 12 Dec 2026 | 12 Dec 2026 | 1.1.6.3 |
| 1.1.6.5 | Apply supervisor feedback | 1 / 2 / 2 | 1.8 | 14 Dec 2026 | 15 Dec 2026 | 1.1.6.4 |
| 1.1.6.6 | M5 Extended abstract submitted | milestone |  | 15 Dec 2026 | 15 Dec 2026 | 1.1.6.5 |
| 1.1.7 | **PREPD document and presentation** | summary |  | 17 Dec 2026 | 04 Jan 2027 |  |
| 1.1.7.1 | Write the full document from the extended abstract | 3 / 4 / 6 | 4.2 | 19 Dec 2026 | 22 Dec 2026 | 1.1.6.6, 1.2.4.2 |
| 1.1.7.2 | Finish document (AI-use section, lists) and slides | 3 / 4 / 5 | 4.0 | 28 Dec 2026 | 31 Dec 2026 | 1.1.7.1, 1.1.4.3, 1.1.7.8 |
| 1.1.7.3 | M6 Draft of document and slides sent | milestone |  | 31 Dec 2026 | 31 Dec 2026 | 1.1.7.2 |
| 1.1.7.4 | Apply feedback, final build | 1 / 2 / 3 | 2.0 | 03 Jan 2027 | 04 Jan 2027 | 1.1.7.3 |
| 1.1.7.5 | M7 PREPD ZIP submitted | milestone |  | 04 Jan 2027 | 04 Jan 2027 | 1.1.7.4 |
| 1.1.7.6 | Rehearse the 10-minute presentation | 1 / 2 / 3 | 2.0 | 03 Jan 2027 | 04 Jan 2027 | 1.1.7.3 |
| 1.1.7.7 | Oral exam (4-9 Jan, date to be announced) | milestone |  | 04 Jan 2027 | 04 Jan 2027 | 1.1.7.6 |
| 1.1.7.8 | Reread the studies cited in the document (about 30; risk R17) | 1 / 2 / 2 | 1.8 | 17 Dec 2026 | 18 Dec 2026 | 1.1.6.6 |
| 1.2 | **State of the art** | summary |  | 11 Nov 2026 | 12 Feb 2027 |  |
| 1.2.1 | Review protocol frozen (done) | milestone |  | 11 Nov 2026 | 11 Nov 2026 |  |
| 1.2.2 | **Selected studies** | summary |  | 26 Nov 2026 | 01 Dec 2026 |  |
| 1.2.2.1 | Final search and screening, 246 included (done) | milestone |  | 26 Nov 2026 | 26 Nov 2026 |  |
| 1.2.2.2 | Snowballing and PRISMA 2020 diagram, 339 included (done) | milestone |  | 01 Dec 2026 | 01 Dec 2026 |  |
| 1.2.3 | **Extraction and synthesis** | summary |  | 26 Nov 2026 | 02 Dec 2026 |  |
| 1.2.3.1 | Quality assessment and extraction of 246 studies (done) | milestone |  | 26 Nov 2026 | 26 Nov 2026 |  |
| 1.2.3.2 | Synthesis RQ1-RQ4, gap, threats of the review (done) | milestone |  | 02 Dec 2026 | 02 Dec 2026 |  |
| 1.2.4 | **Comparative framework** | summary |  | 02 Dec 2026 | 12 Feb 2027 |  |
| 1.2.4.1 | Preliminary framework from the SLR (done) | milestone |  | 02 Dec 2026 | 02 Dec 2026 |  |
| 1.2.4.2 | Tool-documentation analysis (5W matrix) | 2 / 3 / 5 | 3.2 | 16 Dec 2026 | 18 Dec 2026 | 1.2.4.1, 1.1.6.6 |
| 1.2.4.3 | Final comparative framework (SRQ1, SRQ2) | 7 / 10 / 15 | 10.3 | 01 Feb 2027 | 12 Feb 2027 | 1.2.4.2, 1.1.7.5 |
| 1.2.4.4 | Gate: framework done | milestone |  | 12 Feb 2027 | 12 Feb 2027 | 1.2.4.3 |
| 1.3 | **Design (adaptive, pilot runs)** | summary |  | 15 Feb 2027 | 15 Apr 2027 |  |
| 1.3.1 | Selected approaches: versions pinned, terms checked | 2 / 3 / 5 | 3.2 | 15 Feb 2027 | 17 Feb 2027 | 1.2.4.4 |
| 1.3.2 | **Reference project** | summary |  | 18 Feb 2027 | 09 Apr 2027 |  |
| 1.3.2.1 | Neutral briefing, 8-10 features | 5 / 7 / 12 | 7.5 | 18 Feb 2027 | 01 Mar 2027 | 1.3.1 |
| 1.3.2.2 | Acceptance tests via API, architectural constraints | 5 / 8 / 14 | 8.5 | 02 Mar 2027 | 12 Mar 2027 | 1.3.2.1 |
| 1.3.2.3 | Pilot runs with the baseline (iterate scope) | 4 / 7 / 14 | 7.7 | 31 Mar 2027 | 09 Apr 2027 | 1.3.2.2, 1.3.3, 1.4.1 |
| 1.3.3 | Metrics, collection scripts and quality rubric | 5 / 7 / 12 | 7.5 | 15 Mar 2027 | 24 Mar 2027 | 1.3.2.2 |
| 1.3.4 | **Evaluation protocol** | summary |  | 12 Apr 2027 | 15 Apr 2027 |  |
| 1.3.4.1 | Write the protocol (agents, models, prompts, repetitions, order, analysis plan) | 3 / 4 / 7 | 4.3 | 12 Apr 2027 | 15 Apr 2027 | 1.3.2.3 |
| 1.3.4.2 | Gate: evaluation protocol frozen | milestone |  | 15 Apr 2027 | 15 Apr 2027 | 1.3.4.1 |
| 1.4 | **Experiment** | summary |  | 25 Mar 2027 | 12 May 2027 |  |
| 1.4.1 | Run environment: isolated folder, pinned versions, scripted setup | 2 / 3 / 5 | 3.2 | 25 Mar 2027 | 30 Mar 2027 | 1.3.3 |
| 1.4.2 | Runs in random order (usage-limited, mostly at night) | 10 / 15 / 25 | 15.8 | 16 Apr 2027 | 07 May 2027 | 1.3.4.2 |
| 1.4.3 | **Run data set** | summary |  | 07 May 2027 | 12 May 2027 |  |
| 1.4.3.1 | Gate: all runs done | milestone |  | 07 May 2027 | 07 May 2027 | 1.4.2 |
| 1.4.3.2 | Check and store logs, usage records and metrics | 2 / 3 / 5 | 3.2 | 10 May 2027 | 12 May 2027 | 1.4.3.1 |
| 1.5 | **Analysis** | summary |  | 13 May 2027 | 01 Jun 2027 |  |
| 1.5.1 | Comparison of results (analysis plan, spread) | 5 / 8 / 12 | 8.2 | 13 May 2027 | 24 May 2027 | 1.4.3.2 |
| 1.5.2 | **Decision guide** | summary |  | 25 May 2027 | 01 Jun 2027 |  |
| 1.5.2.1 | Write the decision guide (SRQ5) | 3 / 5 / 8 | 5.2 | 25 May 2027 | 01 Jun 2027 | 1.5.1 |
| 1.5.2.2 | Gate: decision guide done | milestone |  | 01 Jun 2027 | 01 Jun 2027 | 1.5.2.1 |
| 1.6 | **Closing** | summary |  | 16 Apr 2027 | 01 Jul 2027 |  |
| 1.6.1 | **Dissertation report** | summary |  | 16 Apr 2027 | 25 Jun 2027 |  |
| 1.6.1.1 | Write state-of-the-art, method and protocol chapters (during the runs) | 7 / 10 / 14 | 10.2 | 16 Apr 2027 | 29 Apr 2027 | 1.3.4.2 |
| 1.6.1.2 | Write results, decision guide and conclusions | 7 / 10 / 15 | 10.3 | 02 Jun 2027 | 16 Jun 2027 | 1.5.2.2, 1.6.1.1 |
| 1.6.1.3 | Supervisor review and revisions | 5 / 7 / 10 | 7.2 | 17 Jun 2027 | 25 Jun 2027 | 1.6.1.2 |
| 1.6.1.4 | Dissertation submitted (date assumed 30 Jun 2027) | milestone |  | 25 Jun 2027 | 25 Jun 2027 | 1.6.1.3, 1.6.3 |
| 1.6.2 | **Presentation and defence** | summary |  | 28 Jun 2027 | 01 Jul 2027 |  |
| 1.6.2.1 | Slides and rehearsal | 3 / 4 / 6 | 4.2 | 28 Jun 2027 | 01 Jul 2027 | 1.6.1.4 |
| 1.6.2.2 | Defence (date to be announced) | milestone |  | 01 Jul 2027 | 01 Jul 2027 | 1.6.2.1 |
| 1.6.3 | Published research data (open repository, DOI) | 1 / 2 / 3 | 2.0 | 17 Jun 2027 | 18 Jun 2027 | 1.6.1.2 |
| 1.7 | **Project management** | summary |  | 02 Nov 2026 | 25 Jun 2027 |  |
| 1.7.1 | Progress and change logs, weekly review (level of effort) | level of effort |  | 02 Nov 2026 | 25 Jun 2027 |  |
| 1.7.2 | **Supervisor emails and meeting notes** | summary |  | 04 Nov 2026 | 02 Dec 2026 |  |
| 1.7.2.1 | M1 Email 1 sent (done) | milestone |  | 04 Nov 2026 | 04 Nov 2026 |  |
| 1.7.2.2 | M2 Email 2 sent (done) | milestone |  | 16 Nov 2026 | 16 Nov 2026 |  |
| 1.7.2.3 | M3 Email 3 sent (done) | milestone |  | 02 Dec 2026 | 02 Dec 2026 |  |
| 1.7.3 | AI usage log, checked at each weekly review (level of effort) | level of effort |  | 02 Nov 2026 | 25 Jun 2027 |  |

## Gantt view

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %b %y
    title SDD dissertation project
    section 1.1 Planning (PREPD)
    1.1.1 Project charter (done, sponsor approval pending) :done, milestone, 2026-11-13, 0d
    1.1.2 Research design (done) :done, milestone, 2026-11-11, 0d
    1.1.3 Ethics analysis (done) :done, milestone, 2026-11-13, 0d
    1.1.4.1 Planning approach, WBS and dictionary (done) :done, milestone, 2026-11-15, 0d
    1.1.4.2 Preliminary Gantt and risk register (drafts 30 Nov, author's review) :2026-12-03, 1d
    1.1.4.3 Cost from resources, baseline, monitoring and control :2026-12-23, 5d
    1.1.5 Competency development plan (done) :done, milestone, 2026-11-20, 0d
    1.1.6.1 Draft sent with email 3 (done) :done, milestone, 2026-12-02, 0d
    1.1.6.2 Apply the supervisor's feedback if received, otherwise final self-review :2026-12-11, 1d
    1.1.6.3 Final review (length, references, AI use declared) :2026-12-12, 1d
    1.1.6.4 M4 Extended abstract draft sent :milestone, 2026-12-12, 0d
    1.1.6.5 Apply supervisor feedback :2026-12-14, 2d
    1.1.6.6 M5 Extended abstract submitted :milestone, 2026-12-15, 0d
    1.1.7.1 Write the full document from the extended abstract :2026-12-19, 4d
    1.1.7.2 Finish document (AI-use section, lists) and slides :2026-12-28, 4d
    1.1.7.3 M6 Draft of document and slides sent :milestone, 2026-12-31, 0d
    1.1.7.4 Apply feedback, final build :2027-01-03, 2d
    1.1.7.5 M7 PREPD ZIP submitted :milestone, 2027-01-04, 0d
    1.1.7.6 Rehearse the 10-minute presentation :2027-01-03, 2d
    1.1.7.7 Oral exam (4-9 Jan, date to be announced) :milestone, 2027-01-04, 0d
    1.1.7.8 Reread the studies cited in the document (about 30, risk R17) :2026-12-17, 2d
    section 1.2 State of the art
    1.2.1 Review protocol frozen (done) :done, milestone, 2026-11-11, 0d
    1.2.2.1 Final search and screening, 246 included (done) :done, milestone, 2026-11-26, 0d
    1.2.2.2 Snowballing and PRISMA 2020 diagram, 339 included (done) :done, milestone, 2026-12-01, 0d
    1.2.3.1 Quality assessment and extraction of 246 studies (done) :done, milestone, 2026-11-26, 0d
    1.2.3.2 Synthesis RQ1-RQ4, gap, threats of the review (done) :done, milestone, 2026-12-02, 0d
    1.2.4.1 Preliminary framework from the SLR (done) :done, milestone, 2026-12-02, 0d
    1.2.4.2 Tool-documentation analysis (5W matrix) :2026-12-16, 3d
    1.2.4.3 Final comparative framework (SRQ1, SRQ2) :crit, 2027-02-01, 12d
    1.2.4.4 Gate - framework done :crit, milestone, 2027-02-12, 0d
    section 1.3 Design (adaptive, pilot runs)
    1.3.1 Selected approaches - versions pinned, terms checked :crit, 2027-02-15, 3d
    1.3.2.1 Neutral briefing, 8-10 features :crit, 2027-02-18, 12d
    1.3.2.2 Acceptance tests via API, architectural constraints :crit, 2027-03-02, 11d
    1.3.2.3 Pilot runs with the baseline (iterate scope) :crit, 2027-03-31, 10d
    1.3.3 Metrics, collection scripts and quality rubric :crit, 2027-03-15, 10d
    1.3.4.1 Write the protocol (agents, models, prompts, repetitions, order, analysis plan) :crit, 2027-04-12, 4d
    1.3.4.2 Gate - evaluation protocol frozen :crit, milestone, 2027-04-15, 0d
    section 1.4 Experiment
    1.4.1 Run environment - isolated folder, pinned versions, scripted setup :crit, 2027-03-25, 6d
    1.4.2 Runs in random order (usage-limited, mostly at night) :crit, 2027-04-16, 22d
    1.4.3.1 Gate - all runs done :crit, milestone, 2027-05-07, 0d
    1.4.3.2 Check and store logs, usage records and metrics :crit, 2027-05-10, 3d
    section 1.5 Analysis
    1.5.1 Comparison of results (analysis plan, spread) :crit, 2027-05-13, 12d
    1.5.2.1 Write the decision guide (SRQ5) :crit, 2027-05-25, 8d
    1.5.2.2 Gate - decision guide done :crit, milestone, 2027-06-01, 0d
    section 1.6 Closing
    1.6.1.1 Write state-of-the-art, method and protocol chapters (during the runs) :2027-04-16, 14d
    1.6.1.2 Write results, decision guide and conclusions :crit, 2027-06-02, 15d
    1.6.1.3 Supervisor review and revisions :crit, 2027-06-17, 9d
    1.6.1.4 Dissertation submitted (date assumed 30 Jun 2027) :crit, milestone, 2027-06-25, 0d
    1.6.2.1 Slides and rehearsal :2027-06-28, 4d
    1.6.2.2 Defence (date to be announced) :milestone, 2027-07-01, 0d
    1.6.3 Published research data (open repository, DOI) :2027-06-17, 2d
    section 1.7 Project management
    1.7.1 Progress and change logs, weekly review (level of effort) :2026-11-02, 236d
    1.7.2.1 M1 Email 1 sent (done) :done, milestone, 2026-11-04, 0d
    1.7.2.2 M2 Email 2 sent (done) :done, milestone, 2026-11-16, 0d
    1.7.2.3 M3 Email 3 sent (done) :done, milestone, 2026-12-02, 0d
    1.7.3 AI usage log, checked at each weekly review (level of effort) :2026-11-02, 236d
```
