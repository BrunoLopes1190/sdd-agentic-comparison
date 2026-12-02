# Preliminary comparative framework of SDD approaches (P7, O1, RQ1)

Draft from the SLR only (339 included studies: 246 from databases, keys `rayyan-*`; 93 from snowballing, keys `sb-*`; updated on the evening of 1 Dec to the author's decisions in `slr/search-log.md`, and on 2 Dec to the author's decisions in the check tool, `slr/synthesis/check/decisions.csv`). Sources: `coding-rq1.csv`, `studies.csv`, `groups.csv` and the RQ1 extraction fields. All counts were computed with Python from the CSVs. "Score >= 0.5" is the sensitivity set of protocol §7 (a convention). "PR" means peer-reviewed. To be checked by the author.

## 1. Purpose and scope

The framework characterises SDD approaches for coding agents on a common set of dimensions. It serves three uses. First, it answers RQ1 and gives objective O1 its comparative table. Second, it gives criteria to select the approaches for the experiment (M6 onwards). Third, its dimensions become the axes of the decision guide (O5).

It is preliminary. It rests on the SLR alone. Protocol §7 asks for a table that merges the SLR with a documentary analysis of tool documentation (5W). That analysis is deferred to M6. Cells marked "no evidence (to fill from documentation, M6)" are its work list. Supported tools and agents are not extracted from studies (protocol §6), so portability is the dimension most likely to change.

The rows cover the named third-party approaches with evidence in 2 or more studies. The most-studied context mechanisms form a separate block. Study-proposed approaches (58 studies in group a) are not rows. They inform the dimensions and the axes in section 4.

## 2. Dimensions

Origin codes: **M** = Macedo (2026), one of six dimensions, each scored 0 (absent), 1 (partial) or 2 (strong). **B** = Böckeler (2025), the three SDD levels. **P6** = an RQ1 field of the extraction form (protocol §6). **E** = emerged from the SLR evidence.

| # | Dimension | Definition | Values | Origin |
|---|---|---|---|---|
| D1 | Specification | Which artefacts the approach prescribes and how structured they are | artefact list (constitution, requirements, design, plan, tasks, tests as spec, checklists); structure: free text, template, RFC 2119 or Given/When/Then, formal | M (Specification) merged with P6 (artefacts prescribed) |
| D2 | Unit of specification | What one specification covers | project; feature; change; task or request | E [rayyan-800485926; sb-00012; sb-00016] |
| D3 | Phases and execution | The phase chain and how the agent moves through it | phase list; step by step by the user, gated, autopilot or autonomous; light flow for small tasks | M (Execution) merged with P6 (phases) |
| D4 | Human review points | Where a human must approve or answer before the flow continues | spec review; clarification; plan or tasks review; code review; final acceptance; risk-based gates; none | P6 |
| D5 | Validation | Automated or agent-run checks of artefacts and code | consistency analysis; checklists; tests and quality gates; drift checks; none | M (Validation); split from D4 because the SLR separates human from automated checks [sb-00012; rayyan-800486641] |
| D6 | Context | How project knowledge persists across sessions and is loaded | constitution; steering or rule files; living specs; memory or state files; context assembly; none | M (Context) |
| D7 | Roles | Whether the approach assigns specialised agent roles | named role agents; single agent | M (Roles) |
| D8 | Portability and coupling | Which agents can run it; whether it is tied to one agent | agent-neutral; several agents shown; coupled to one agent | M (Portability) merged with E (coupling) [sb-00012; sb-00733; rayyan-800485925] |
| D9 | SDD level and spec life | Whether the spec is discarded, kept and maintained, or is the source | spec-first; spec-anchored (living spec); spec-as-source; not classifiable | B, refined by E on retention practice [rayyan-800485926]. In section 3, keys marked * use the level terms themselves; the other levels are the extractor's reading |
| D10 | Starting point and direction | The kind of code base the approach targets, and whether specs drive code or are recovered from code | greenfield; existing code base; both; small tasks excluded; forward (spec to code), reverse (code to spec) or both | E, also P6 context of application; direction merged in on 2 Dec because every named tool runs forward [sb-00012; sb-00016; sb-00387; rayyan-800485926; rayyan-800498237; rayyan-800485925] |

Merges and splits. Macedo's Specification and the protocol's "artefacts prescribed" describe the same thing, so D1 joins them. Macedo's Execution and the protocol's "phases" also overlap (D3). Macedo's Validation is split into human review (D4) and automated validation (D5). Macedo scores BMAD's PRD review and readiness checks as validation [sb-00012], but the RQ1 coding treats review points separately. Coupling to one agent joins Portability (D8). Direction joins Starting point (D10), since every named tool runs forward. Parts exercised describes the evidence, not the approach, so it is reported in section 5. Adoption cost (learning, setup) is out of scope: the dissertation measures execution cost only (author, 2 Dec).

## 3. Approaches on the dimensions

Cells come from the extraction fields of the cited studies. The last column gives the keys of every study coded with the approach, then n (score >= 0.5 / PR / both). Parts exercised is in section 5.

| Approach | D1 Specification | D2 Unit | D3 Phases and execution | D4 Human review | D5 Validation | D6 Context | D7 Roles | D8 Portability | D9 Level | D10 Start and direction | Keys; n (>=0.5 / PR / both) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GitHub Spec Kit | constitution; spec.md (user stories, acceptance scenarios, FR-xxx MUST, success criteria); plan.md with data model, research, contracts; tasks.md; checklists [sb-00016; rayyan-800485935; rayyan-800486416] | feature, numbered as a change request, with its own directory and git branch [rayyan-800485926; sb-00016] | constitution, specify, clarify, plan, tasks, analyze, implement; slash commands step by step or autopilot [sb-00016; sb-00012] | user runs each step [rayyan-800485926]; answers clarify questions [sb-00016]; none in autonomous runs [rayyan-800485935; rayyan-800485910] | analyze (cross-artefact consistency) and checklist commands [sb-00387; sb-00012] | constitution persists across features [sb-00387]; specs kept in repository [sb-00016] | no evidence (to fill from documentation, M6) | GitHub Copilot [sb-00016; rayyan-800485925]; authors' orchestrator [rayyan-800485910]; template given to mini-swe-agent [rayyan-800486416]; scored most portable [sb-00012] | spec-first [rayyan-800485919*; sb-00013*; sb-00387]; spec as source of truth, closer to anchored [sb-00012] | forward; greenfield [rayyan-800485935; sb-00016] and existing code [rayyan-800485910; rayyan-800486416; sb-00387]; brownfield may need a modified procedure [sb-00016] | rayyan-800485905; rayyan-800485910; rayyan-800485925; rayyan-800485926; rayyan-800485929; rayyan-800485935; rayyan-800486416; rayyan-800486641; sb-00012; sb-00013; sb-00016; sb-00024; sb-00029; sb-00115; sb-00387; sb-00531; n = 16 (15 / 4 / 4) |
| Kiro | requirements.md, design.md, tasks.md under .kiro/specs/ [rayyan-800485926]; requirements, acceptance criteria, architecture, technology choices [sb-00029] | per feature [rayyan-800485926] | requirements, design, tasks [rayyan-800485905; rayyan-800485926] | between phases [rayyan-800485926]; spec review in the native run [rayyan-800485925] | no evidence (to fill from documentation, M6) | steering files [sb-00740]; specs as source-of-truth control artefacts [rayyan-800486773] | no evidence (to fill from documentation, M6) | runs as its own environment [rayyan-800485925]; host-mediated family [rayyan-800486773] | sources diverge: spec-first [rayyan-800485919*]; living spec updated per feature, so spec-anchored [rayyan-800485926]; closer to anchored (reviewer's reading) [rayyan-800486773] | forward; the one run builds a new Oracle-to-PostgreSQL migration utility from a functional request [rayyan-800485925] | rayyan-800485905; rayyan-800485925; rayyan-800485926; rayyan-800486773; sb-00029; sb-00332; n = 6 (4 / 2 / 2) |
| OpenSpec | living capability specs plus change specs; design in a separate file [rayyan-800485926]; RFC 2119 requirement blocks with Given/When/Then [rayyan-800486380] | per change, archived after use [rayyan-800485926; sb-00012] | change proposal, specification, implementation, archive; lean flow, few phases [sb-00012; rayyan-800485926] | none required [rayyan-800485926]; none named [sb-00012] | none named, scored 0 [sb-00012] | living capability specs [rayyan-800485926] | none, scored 0 [sb-00012] | scored most portable [sb-00012] | spec-anchored (living spec) [rayyan-800485926] | forward; greenfield [sb-00012] | rayyan-800485926; rayyan-800485929; rayyan-800485940; rayyan-800486380; sb-00012; sb-00024; n = 6 (6 / 1 / 1) |
| Superpowers | brainstorming spec [sb-00013]; skill pack [rayyan-800486773] | no evidence (to fill from documentation, M6) | no evidence (to fill from documentation, M6) | brainstorming specification gate and staged review [sb-00013]; not stated in the run [rayyan-800486313] | strong test-first rule [sb-00013] | extended context and prompt management [rayyan-800486313] | subagent-driven development [sb-00013] | portable across agent harnesses as auto-triggering skills [sb-00013]; prompt-native pack [rayyan-800486773]; run with a Gemini model [rayyan-800486313] | spec-first [sb-00013*] | forward; existing code in the run [rayyan-800486313] | rayyan-800486313; rayyan-800486773; sb-00013; sb-02836; n = 4 (3 / 1 / 1) |
| BMAD Method | product brief, PRD, architecture, epics, stories [sb-00012]; sharded stories, gate files [sb-00013] | project, broken into stories [sb-00012; sb-00013] | analysis, planning, solution, implementation; quick flow for small tasks [sb-00012] | PRD review, readiness checks, code review as gates [sb-00012]; developer corrects the PRD [sb-00024] | gates, scored 2 [sb-00012] | sharded stories [sb-00013]; modules, workflows, skills [sb-00012] | analyst, PM, architect, developer, UX, tech writer agents [sb-00012] | partial, scored 1 [sb-00012] | spec-anchored [sb-00013*] | forward; greenfield [sb-00012] | sb-00012; sb-00013; sb-00024; n = 3 (3 / 1 / 1) |
| GSD | specifications and executable steps [sb-00012]; STATE and CONTEXT files [sb-00013] | request [sb-00012] | context assembly, specification, executable steps [sb-00012] | none named [sb-00012] | none named, scored 0 [sb-00012] | context assembly, scored 2 [sb-00012]; STATE and CONTEXT files [sb-00013] | none, scored 0 [sb-00012] | coupled to Claude Code [sb-00012] | spec-anchored [sb-00013*] | forward; greenfield [sb-00012] | sb-00012; sb-00013; n = 2 (2 / 0 / 0) |
| **Context mechanisms** | | | | | | | | | | | |
| AGENTS.md | one Markdown file at the repository root: build and test commands, architecture, conventions, testing rules [rayyan-800485903; sb-00733] | repository | none; loaded at session start [rayyan-800485903] | none in 34 of 43 studies; approval rules inside files [rayyan-800485932; sb-00752] | no evidence (to fill from documentation, M6) | persistent, loaded each session [rayyan-800485903] | single agent; subagents in some setups [sb-00812] | open tool-agnostic convention [sb-00733] | not classifiable (43 of 43) | n/a; existing code bases [rayyan-800485903] | 43 studies (39 / 16 / 16), keys in `coding-rq1.csv` |
| CLAUDE.md | as AGENTS.md; manifest of project context and rules [rayyan-800485902] | repository | none; loaded at session start [rayyan-800485902] | none in 35 of 43 studies | no evidence (to fill from documentation, M6) | persistent, loaded each session [rayyan-800485902] | single agent; subagents in some setups [sb-00812] | coupled to Claude Code [rayyan-800485902; rayyan-800485903] | not classifiable (43 of 43) | n/a; existing code bases [rayyan-800485902] | 43 studies (37 / 17 / 15), keys in `coding-rq1.csv` |
| SKILL.md (skills) | folder with frontmatter (name, description) and a body, scripts and resources [rayyan-800486202; sb-00819] | task procedure | none; body loaded on demand [rayyan-800498226; sb-00819] | none in 31 of 34 studies | no evidence (to fill from documentation, M6) | loaded on demand [rayyan-800486202] | single agent | portable folders under an open standard [rayyan-800486202; sb-00738] | not classifiable (34 of 34) | n/a | 34 studies (32 / 8 / 8), keys in `coding-rq1.csv` |
| copilot-instructions.md | as AGENTS.md [rayyan-800485903] | repository | none | none in 9 of 11 studies | no evidence (to fill from documentation, M6) | persistent [rayyan-800485903] | no evidence (to fill from documentation, M6) | coupled to GitHub Copilot [rayyan-800485903] | not classifiable (11 of 11) | n/a | 11 studies (11 / 5 / 5), keys in `coding-rq1.csv` |
| Cursor rules | rule files in .cursor/rules/ [sb-00740] | repository or scoped rule | none | none in 10 of 11 studies | no evidence (to fill from documentation, M6) | persistent rules [sb-00740] | no evidence (to fill from documentation, M6) | coupled to Cursor [sb-00740] | not classifiable (11 of 11) | n/a | 11 studies (11 / 5 / 5), keys in `coding-rq1.csv` |

"Scored" refers to the 0/1/2 rubric of [sb-00012], judged from documentation by a single rater. The "none in x of y studies" counts are studies whose review field is only "none" or "none stated". Kiro steering files rest on one Cursor-rules study [sb-00740], which is not in the Kiro row's count.

## 4. How the approaches differ

**Depth of process against weight of setup.** BMAD prescribes the longest artefact chain, from product brief to stories, with role agents and gates [sb-00012]. OpenSpec and GSD prescribe few phases and no named review or validation [sb-00012]. Spec Kit and Kiro sit between, with a fixed specify, plan, tasks chain [rayyan-800485926; sb-00016]. The one rubric study finds that roles and validation separate the frameworks most, and specification least [sb-00012].

**Unit and life of the specification.** Spec Kit and Kiro write one spec set per feature [rayyan-800485926; sb-00016]. OpenSpec keeps living capability specs and archives each change spec [rayyan-800485926]. This maps onto Böckeler's levels: per-feature specs are mostly spec-first, living specs are spec-anchored [rayyan-800485926; sb-00013]. In practice, 81.5% of observed spec files have a single commit [rayyan-800485926]. So the level an approach allows may differ from the level users reach.

**Spec-as-source is absent among third-party rows.** No named tool in the table is coded spec-as-source. A rigor-ladder comparison places none there [sb-00013], and practitioners report none [sb-00024]. Spec-as-source appears only in study-proposed approaches, often with formal specs [rayyan-800486798; rayyan-800486151; sb-00457].

**Who checks.** Approaches differ on whether a human must approve. Kiro asks for approval between phases; OpenSpec requires none [rayyan-800485926]. BMAD names three gates [sb-00012]. Yet prescribed review is often skipped. Runs auto-approve or omit it [rayyan-800485910; rayyan-800485935], and practitioners read specs partially or delegate review to agents [rayyan-800485926]. D4 should therefore record both "prescribed" and "exercised".

**Coupling to one agent.** GSD is tied to Claude Code [sb-00012]. Spec Kit has been run with GitHub Copilot and with other harnesses [sb-00016; rayyan-800485910; rayyan-800486416]. Among context mechanisms, CLAUDE.md, copilot-instructions.md and Cursor rules each belong to one agent, while AGENTS.md is described as tool-agnostic [sb-00733; rayyan-800485903]. One study tests whether a spec written by one agent can be implemented by another [rayyan-800485925]. Coupling matters for the experiment, where agent and model are variables (`experiment/protocol.md`).

**Direction.** The named tools with evidence on direction all run forward, from spec to code [sb-00012]. Reverse direction appears in a study-proposed framework that recovers specs from legacy code [sb-00012]. Practitioners also reverse-engineer specs in brownfield projects [rayyan-800485926]. Code-to-spec reconstruction [rayyan-800498237] and a code-text-code migration pipeline [rayyan-800485925] complete the evidence.

**Starting point.** The tool comparisons frame the named tools as greenfield methods [sb-00012]. Spec Kit has nonetheless been run on existing code [rayyan-800485910; rayyan-800486416], and one author warns that brownfield use may need a modified procedure [sb-00016]. Practitioners skip SDD for small tasks, bugs and hotfixes [rayyan-800485926]. BMAD offers a quick flow for small tasks [sb-00012], and one governance model sets the spec level by task scope and failure cost [sb-00387].

**Context mechanisms are not workflows.** Context files and skills prescribe no phases, no review points and no level [rayyan-800485903; sb-00819]. Their review concerns changes to the context itself [rayyan-800485931; sb-00756]. Several authors call context files specifications [rayyan-800485908; sb-00812], but none treats them as SDD. In the framework they fill D6 (Context) for the SDD rows and serve as a baseline condition.

## 5. Evidence behind each approach

Counts from `coding-rq1.csv` joined with `studies.csv`. Roles are per approach within each study (a study can describe one approach and compare another). "Both" means score >= 0.5 and peer-reviewed.

| Approach | Studies | Describe | Evaluate | Compare | Score >= 0.5 | PR | Both | Snowballing |
|---|---|---|---|---|---|---|---|---|
| GitHub Spec Kit | 16 | 5 | 5 | 6 | 15 | 4 | 4 | 8 |
| Kiro | 6 | 4 | 1 | 1 | 4 | 2 | 2 | 2 |
| OpenSpec | 6 | 2 | 2 | 2 | 6 | 1 | 1 | 2 |
| Superpowers | 4 | 2 | 0 | 2 | 3 | 1 | 1 | 2 |
| BMAD Method | 3 | 1 | 0 | 2 | 3 | 1 | 1 | 3 |
| GSD | 2 | 0 | 0 | 2 | 2 | 0 | 0 | 2 |
| Study-proposed (group a) | 58 | 13* | 22* | 24* | 39 | 16 | 14 | |
| AGENTS.md | 43 | 4 | 22 | 17 | 39 | 16 | 16 | 9 |
| CLAUDE.md | 43 | 4 | 25 | 14 | 37 | 17 | 15 | 10 |
| SKILL.md | 34 | 1 | 14 | 19 | 32 | 8 | 8 | 11 |
| copilot-instructions.md | 11 | 1 | 10 | 0 | 11 | 5 | 5 | 3 |
| Cursor rules | 11 | 0 | 9 | 2 | 11 | 5 | 5 | 4 |

\* Approach-study pairs (59 pairs in 58 studies), not studies.

"Compare" for BMAD and GSD means document-based comparison only [sb-00012; sb-00013]. Neither study is peer-reviewed. Each includes the author's own framework. So every BMAD and GSD cell rests on documentation-style descriptions. No study ran either tool.

"Evaluate" for Spec Kit is mixed. It includes observed practice [rayyan-800485926], a pilot of the spec steps [sb-00387] and a template study [rayyan-800486416]. A pull-request mining study tests the vendors' claims through specification artefacts, not tool output, and is coded as describing Spec Kit and Kiro [sb-00029]. Five studies ran the Spec Kit workflow (table below). Two of the six studies that ran any third-party workflow are peer-reviewed [rayyan-800486641; sb-00016].

OpenSpec has never been run as a workflow. Its cells rest on documentation reading [rayyan-800485926; sb-00012] and on its spec format used inside other pipelines [rayyan-800486380; rayyan-800485940]. Kiro and Superpowers were each run once, in preprints [rayyan-800485925; rayyan-800486313]. The Superpowers run is a group c study since the author's regrouping of 1 Dec; it still counts here, as rows cover every group.

The context mechanisms have the strongest evidence by count and quality. AGENTS.md and CLAUDE.md each have 43 studies, most with score >= 0.5. But they answer a different question: what a single artefact does, not what a workflow prescribes.

**Parts exercised (evidence status).** Read from the extraction text for each approach, not the study-level code: full workflow, specification format only, single artefact, or not run (document-based).

| Approach | Parts exercised |
|---|---|
| GitHub Spec Kit | full workflow 5 [rayyan-800485910; rayyan-800485925; rayyan-800485935; rayyan-800486641; sb-00016]; unclear 1 [sb-00531]; spec format 5 [rayyan-800485929; rayyan-800486416; sb-00029; sb-00115; sb-00387]; not run 5 |
| Kiro | full workflow 1 [rayyan-800485925]; spec format 1 [sb-00029]; adapted into an own workflow 1 [sb-00332]; not run 3 |
| OpenSpec | full workflow 0; spec format 3 [rayyan-800485929; rayyan-800485940; rayyan-800486380]; not run 3 |
| Superpowers | full workflow 1 [rayyan-800486313]; base of an own harness 1 [sb-02836]; not run 2 |
| BMAD Method | not run 3 |
| GSD | not run 2 |
| AGENTS.md | single artefact 29; full workflow 5; not run 9 |
| CLAUDE.md | single artefact 27; full workflow 8; not run 8 |
| SKILL.md (skills) | single artefact 20; full workflow 5; not run 9 |
| copilot-instructions.md | single artefact 7; full workflow 1; not run 3 |
| Cursor rules | single artefact 9; not run 2 |

## 6. Open points for the author and for M6

**Gaps for the documentary analysis (M6).**
- D7 Roles is empty for Spec Kit and Kiro. D5 Validation is empty for Kiro. Superpowers cells for review, validation, roles and portability rest on one preprint [sb-00013].
- D8 Portability rests on runs and one rubric. The supported agents of each tool must come from documentation (protocol §6).
- Superpowers has no evidence on unit or phases.
- Versions are missing in almost all studies, e.g. [sb-00012; sb-00013; rayyan-800485926]. M6 should fix the version for each row.
- Spec Kitty, Spec-Flow, Tessl, Conductor and MoAI-ADK: check in M6 whether any becomes a candidate.
- A cell or row that the documentation cannot support is removed (author, 2 Dec).

**Dimensions (decided by the author, 2 Dec).**
- D4 Human review and D5 Validation stay apart: human gates and automated checks cost different things (operator time against tokens).
- D2 Unit stays: it separates feature (Spec Kit, Kiro), change (OpenSpec) and request (GSD), and it shapes how the reference project's tasks are cut.
- Direction is merged into D10 Starting point and direction.
- D9 stays; section 3 marks the studies that state the level themselves.
- Parts exercised moved to section 5.
- No row for Spec Kitty, Spec-Flow, Tessl, Conductor or MoAI-ADK (one study each); they are listed for the documentary analysis in M6.
- No adoption-cost dimension: only execution cost is in scope.

**Criteria for selecting approaches for the experiment (accepted by the author on 2 Dec; the selection itself is made in M6).**
1. Evidence base: at least two studies, preferably one that ran the full workflow.
2. Contrast: the selected set should differ on the axes of section 4 (process depth, spec life, review gates).
3. Runnable with the experiment's agents: low coupling (D8), or coupling the design can hold constant.
4. Fit to the reference project: forward direction, and the starting point the project offers (D10).
5. Gap value: an approach with no prior run adds more evidence than another Spec Kit run. Spec Kit is not excluded: it has the most evidence and links the results to earlier studies.
6. A no-SDD baseline, with or without a context file, since most comparisons use one [rayyan-800485910; rayyan-800486380; sb-00531]. Whether the baseline has an AGENTS.md (more realistic) or nothing is decided in M6.
7. Stable version and documentation, to be checked in M6.
