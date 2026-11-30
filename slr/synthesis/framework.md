# Preliminary comparative framework of SDD approaches (P7, O1, RQ1)

Status: AI draft from the SLR only, to be checked by the author. Counts come from `coding-rq1.csv` joined with `studies.csv` (246 studies), computed with Python. "PR" means peer-reviewed. The 0.5 quality threshold is a convention (protocol §7).

## 1. Purpose and scope

The framework places SDD approaches for coding agents on common dimensions. It has three uses. First, it characterises each approach in the same terms, so differences are visible. Second, it gives criteria to select the approaches for the experiment. Third, it feeds the decision guide (O5), which needs to know which approach fits which context.

This version is preliminary. It rests on the SLR only. The protocol plans a merge of the SLR with a documentary analysis of tool documentation (protocol §7). That analysis (5W) is deferred to M6. Tools and agents supported by each approach are not extracted from studies (protocol §6), so they are left to M6. Every cell marked "no evidence (to fill from documentation, M6)" is a gap for that step.

The dimensions start from the six of Macedo (2026) and the three levels of Böckeler (2025). Macedo (2026) is not among the 246 coded studies, so its own scores of the tools do not enter the tables.

## 2. Dimensions

Macedo scores each of the six dimensions 0 (absent), 1 (partial) or 2 (strong) from documentation. The definitions below paraphrase the dimension names for this framework. Values here are categories, not scores.

| # | Dimension | Definition | Values | Source |
|---|---|---|---|---|
| D1 | Specification | What must be written before code, and in what form | none; free Markdown; template with fixed sections; structured requirements (RFC 2119, Given/When/Then); formal or executable spec | Macedo (Specification); protocol §6 (artefacts prescribed) |
| D2 | Unit of specification | What one specification covers | per task; per feature; per change; per capability (living); per architectural node; per program entity | Emerged from the SLR [rayyan-800485926; rayyan-800485919; rayyan-800486416; rayyan-800498237] |
| D3 | Phases and execution | The flow from spec to code and who drives it | no flow; fixed phases run by user commands; orchestrated pipeline or state machine; autonomous loop | Macedo (Execution); protocol §6 (phases of the flow) |
| D4 | Human review points | Where a human must approve before the flow goes on | none; after specification; per phase; before merge; graduated by risk | Protocol §6 (human review points) |
| D5 | Validation | How output is checked against the spec without a human | none; checklists; tests and CI; drift check; proofs | Macedo (Validation) |
| D6 | Context | How project knowledge reaches the agent | spec only; context file loaded at start; skills loaded on demand; memory across sessions; deterministic context assembly | Macedo (Context) |
| D7 | Roles | Who does what, human or agent | single agent; named human roles; several agent roles | Macedo (Roles) |
| D8 | Portability and coupling | Whether the approach and its artefacts work across agents | bound to one agent environment; workflow layered on several agents; artefacts reused by other agents | Macedo (Portability); coupling emerged from the SLR [rayyan-800485925; rayyan-800486773] |
| D9 | Specification lifecycle (SDD level) | What happens to the spec after the code exists | spec-first; spec-anchored; spec-as-source; not classifiable | Böckeler (levels); protocol §6 |
| D10 | Scope | The kind of code base the approach targets | greenfield; existing code base; both | Protocol §6 (task type); emerged from the SLR [rayyan-800485926] |
| D11 | Direction | Whether specs drive code or are recovered from it | forward (spec to code); reverse (code to spec); round trip (code to spec to code) | Emerged from the SLR [rayyan-800498237; rayyan-800485925; rayyan-800485926] |
| D12 | Evidence depth | What part of the approach a study exercised | full workflow; specification format only; single artefact; not run | Protocol §6 (parts exercised) |

Overlaps merged: "artefacts prescribed" sits in D1; "phases" sits in D3 with Execution; Böckeler's levels form D9. Retention practices observed in practice map onto D9: discard after implementation is spec-first, a living spec is spec-anchored [rayyan-800485926]. D12 describes the evidence, not the approach. It is kept because it shows which cells rest on runs.

## 3. Approaches on the dimensions

Rows are the five named third-party approaches with evidence in two or more studies, then the most-studied context mechanisms. Evidence is "studies / score >= 0.5 / PR". Levels are mostly the extractor's reading, not the authors' (see rq1.md).

**SDD approaches**

| Approach | D1 Specification | D3 Phases and execution | D4 Review points | D5 Validation | D6 Context | D7 Roles | D8 Portability and coupling | D9 Level | D10/D11 Scope, direction | Evidence | Keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GitHub Spec Kit | spec.md on a template (user story, Given/When/Then, FR-xxx MUST, success criteria); plan.md with data model, research, contracts; tasks.md [rayyan-800485935; rayyan-800486416]. Unit: numbered feature directory per change [rayyan-800485926] | Specify, Plan, Tasks, Implement as slash commands [rayyan-800485935; rayyan-800485905]. Constitution and clarify not seen in runs [rayyan-800485935] | User runs each step [rayyan-800485926]; review per phase [rayyan-800485905]; none in runs [rayyan-800485910; rayyan-800485935] | Generated checklists [rayyan-800485935] | `.specify/memory` path used as a knowledge-store marker [rayyan-800497945] | No evidence (to fill from documentation, M6) | Run with Claude Code [rayyan-800485910], three agents [rayyan-800485935], Copilot [rayyan-800485925]; its spec reused by other agents [rayyan-800485925] | Spec-first, "aspires to" anchored [rayyan-800485919]; spec used for one task only [rayyan-800486416] | Existing code [rayyan-800485910; rayyan-800486416; rayyan-800486641] and greenfield [rayyan-800485925; rayyan-800485935]; forward | 9 / 8 / 1 | rayyan-800485905; rayyan-800485910; rayyan-800485919; rayyan-800485925; rayyan-800485926; rayyan-800485929; rayyan-800485935; rayyan-800486416; rayyan-800486641 (plus rayyan-800497945 for D6) |
| Kiro | requirements.md, design.md, tasks.md per feature under .kiro/specs/ [rayyan-800485926] | Requirements, Design, Tasks [rayyan-800485926; rayyan-800485905] | Between phases [rayyan-800485926] | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | Is itself the agent environment [rayyan-800485925; rayyan-800486773]; its native spec consumed by other agents [rayyan-800485925] | Spec-first [rayyan-800485919]; specs as "source-of-truth" control artefacts [rayyan-800486773] | Greenfield in the one run [rayyan-800485925]; forward | 5 / 4 / 1 | rayyan-800485905; rayyan-800485919; rayyan-800485925; rayyan-800485926; rayyan-800486773 |
| OpenSpec | Living capability specs plus change specs, archived; separate design file [rayyan-800485926]; RFC 2119 requirements with Given/When/Then [rayyan-800486380]. Unit: per change and per capability | Proposal, apply, archive [rayyan-800485927] | None required [rayyan-800485926] | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | Format reused inside another pipeline [rayyan-800486380] | Not classified by authors; living specs suggest spec-anchored [rayyan-800485926] | Greenfield in the runs [rayyan-800485940; rayyan-800486380]; forward | 5 / 5 / 0 | rayyan-800485926; rayyan-800485927; rayyan-800485929; rayyan-800485940; rayyan-800486380 |
| Superpowers | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | Prompt-native skill pack [rayyan-800486773]; extended context and prompt management [rayyan-800486313] | No evidence (to fill from documentation, M6) | Run with a Gemini model in a benchmark [rayyan-800486313] | Not classifiable [rayyan-800486313] | Mostly existing code in the one run [rayyan-800486313] | 3 / 3 / 1 | rayyan-800485926; rayyan-800486313; rayyan-800486773 |
| Tessl | Spec as source [rayyan-800485905] | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | Spec-anchored or spec-as-source [rayyan-800485905; rayyan-800485919] | No evidence (to fill from documentation, M6) | 2 / 1 / 0 | rayyan-800485905; rayyan-800485919 |

**Context mechanisms (not SDD; in scope for RQ2 to RQ4)**

| Mechanism | D1 Specification | D3 Phases | D4 Review points | D5 Validation | D6 Context | D7 Roles | D8 Portability | D9 Level | D10 Scope | Evidence | Keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Context files (AGENTS.md 35 studies, CLAUDE.md 34, others) | No spec. One Markdown file at the repository root: build and test commands, architecture, conventions [rayyan-800485902; rayyan-800485903; rayyan-800486638] | None; loaded at session start [rayyan-800485902; rayyan-800485903] | None in 35 of 45 studies; review of changes recommended [rayyan-800485903] | No evidence (to fill from documentation, M6) | The mechanism itself | No evidence (to fill from documentation, M6) | AGENTS.md as an open format [rayyan-800485904]; CLAUDE.md often a pointer to AGENTS.md [rayyan-800485916; rayyan-800485930] | Not classifiable in 41 of 45 | Existing code [rayyan-800485903; rayyan-800485904; rayyan-800486638] | 45 / 39 / 18 | rayyan-800485902; rayyan-800485903; rayyan-800485904; rayyan-800485916; rayyan-800485930; rayyan-800486638 |
| Skills | No spec. SKILL.md with YAML front matter and a body, optional scripts and references [rayyan-800486326; rayyan-800498226; rayyan-800486413] | None; loaded on demand [rayyan-800486326; rayyan-800498226] | None in 28 of 33; approval of skill changes in learning loops, e.g. [rayyan-800485931; rayyan-800486544] | No evidence (to fill from documentation, M6) | The mechanism itself | No evidence (to fill from documentation, M6) | Portable folders under a shared standard [rayyan-800486202] | Not classifiable in 30 of 33 | Existing code [rayyan-800498226] and new projects [rayyan-800486413] | 33 / 31 / 7 | rayyan-800485931; rayyan-800486544; rayyan-800486202; rayyan-800486326; rayyan-800486413; rayyan-800498226 |
| Memory | No spec. Records written by the agent, read in later sessions [rayyan-800486620; rayyan-800486772; rayyan-800498082] | None | None in 15 of 19; approval of memory changes in some, e.g. [rayyan-800485922; rayyan-800486230] | No evidence (to fill from documentation, M6) | The mechanism itself | No evidence (to fill from documentation, M6) | No evidence (to fill from documentation, M6) | Not classifiable in 18 of 19 | Existing code [rayyan-800486620; rayyan-800486772; rayyan-800498082] | 19 / 16 / 4 | rayyan-800485922; rayyan-800486230; rayyan-800486620; rayyan-800486772; rayyan-800498082 |
| Rule files (incl. Cursor rules) | No spec. Tool-specific rule files [rayyan-800486079; rayyan-800486638] | None | None in 12 of 13; context file review on triggers [rayyan-800485934] | No evidence (to fill from documentation, M6) | The mechanism itself | No evidence (to fill from documentation, M6) | Cursor-specific .mdc files [rayyan-800486079] | Not classifiable in 13 of 13 | Existing code [rayyan-800486079; rayyan-800486638] | 13 / 12 / 5 | rayyan-800485934; rayyan-800486079; rayyan-800486638 |

Five more tools are named in a single study each: BMAD Method, MoAI-ADK, Conductor and spec-kitty [rayyan-800485926], and Google Antigravity [rayyan-800485925]. They are left out of the table. For Conductor, the study reports change "tracks" with spec and plan, and review of spec, plan and each phase [rayyan-800485926]. For MoAI-ADK it reports a spec per change and review before implementation [rayyan-800485926].

## 4. How the approaches differ

**Where the approach lives (D8).** Kiro is itself an agent environment [rayyan-800485925; rayyan-800486773]. Spec Kit is a workflow layered on an agent; it has been run with Claude Code [rayyan-800485910], with Copilot [rayyan-800485925] and with three agents in one study [rayyan-800485935]. Superpowers is a prompt-native skill pack [rayyan-800486773]. For the experiment this matters most: the protocol treats the agent as a variable, and a coupled approach fixes it.

**What happens to the spec (D9, D2).** Spec Kit and Kiro produce a spec per feature and are read as spec-first [rayyan-800485919]. OpenSpec keeps living capability specs and archives change specs, which points to spec-anchored [rayyan-800485926]. Tessl is placed at spec-anchored or spec-as-source [rayyan-800485905; rayyan-800485919]. Practice may flatten these differences: 81.5% of observed spec files have a single commit [rayyan-800485926].

**How strict the gating is (D4).** Kiro gates between phases, and Spec Kit has the user run each step [rayyan-800485926]. OpenSpec requires no review [rayyan-800485926]. In every experimental Spec Kit run, review was absent or auto-approved [rayyan-800485910; rayyan-800485935]. Practitioners often read specs only partly or delegate review to agents [rayyan-800485926]. So prescribed gates and exercised gates differ.

**How the spec is written (D1).** Spec Kit uses a template with fixed sections and FR-xxx MUST requirements [rayyan-800486416]. OpenSpec uses RFC 2119 requirements with Given/When/Then scenarios [rayyan-800486380]. Kiro splits requirements, design and tasks into three files [rayyan-800485926]. Cutting the template to a bare user story raised cost by 29.7%, with no credible change in solve rate [rayyan-800486416]. So the format itself is a variable.

**SDD versus context mechanisms (D1, D3).** Context files, skills, memory and rule files prescribe no spec and no phases [rayyan-800485902; rayyan-800485903; rayyan-800486326]. They differ in when they load: at session start, on demand, or across sessions [rayyan-800485902; rayyan-800498226; rayyan-800486620]. They are far better studied than SDD tools (Section 5).

**Direction and scope (D10, D11).** All named third-party approaches appear in forward use only. Reverse direction appears in study-proposed approaches: specs recovered from code [rayyan-800498237] and a code-to-spec-to-code migration [rayyan-800485925]. Practitioners also reverse-engineer specs in brownfield projects, and skip SDD for small tasks, bugs and hotfixes [rayyan-800485926]. Spec Kit is the only named tool run on both greenfield and existing code [rayyan-800485925; rayyan-800485935; rayyan-800485910; rayyan-800486416].

**Roles, Context and Validation (D5 to D7).** These dimensions barely separate third-party tools, because the SLR has almost no evidence on them. They separate study-proposed approaches instead, e.g. multi-agent roles [rayyan-800485910; rayyan-800485913] or drift checks [rayyan-800485919].

## 5. Evidence behind each approach

Role is coded once per study, not per approach. Parts exercised (D12) is also per study: [rayyan-800486641] counts as a full workflow for its own harness, while Spec Kit got one specification input there.

| Approach | Studies | Describes | Evaluates | Compares | Full workflow | Spec format only | Single artefact | Not run | Score >= 0.5 | PR |
|---|---|---|---|---|---|---|---|---|---|---|
| GitHub Spec Kit | 9 | 2 | 3 | 4 | 4 | 2 | 0 | 3 | 8 | 1 |
| Kiro | 5 | 3 | 1 | 1 | 1 | 0 | 0 | 4 | 4 | 1 |
| OpenSpec | 5 | 1 | 3 | 1 | 1 | 2 | 0 | 2 | 5 | 0 |
| Superpowers | 3 | 1 | 1 | 1 | 1 | 0 | 0 | 2 | 3 | 1 |
| Tessl | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 |
| Context files | 45 | 1 | 27 | 17 | 7 | 0 | 19 | 19 | 39 | 18 |
| Skills | 33 | 2 | 13 | 18 | 6 | 0 | 18 | 9 | 31 | 7 |
| Memory | 19 | 3 | 7 | 9 | 4 | 0 | 11 | 4 | 16 | 4 |
| Rule files | 13 | 0 | 8 | 5 | 1 | 0 | 4 | 8 | 12 | 5 |

What the counts mean for the table in Section 3:

- **Tessl** rests only on two descriptions, never run [rayyan-800485905; rayyan-800485919]. One of them scores below 0.5 [rayyan-800485905]. Its row is documentation-style throughout.
- **Kiro** is not run in 4 of 5 studies. Its one run is a portability study [rayyan-800485925]. Its D1, D3 and D4 cells come from a reading of tool documentation in a practice study [rayyan-800485926].
- **OpenSpec** is never run as a workflow by itself. The one full-workflow study uses it as a format variant inside another pipeline [rayyan-800486380]. "Evaluates" covers a practice study, rubric scoring of specs and one student team [rayyan-800485926; rayyan-800485929; rayyan-800485940].
- **Superpowers** has one run, in a benchmark of process discipline [rayyan-800486313]. Its cells say little about what it prescribes.
- **Spec Kit** is the only named tool with several runs [rayyan-800485910; rayyan-800485925; rayyan-800485935]. All three are preprints. Its only peer-reviewed study uses it as a baseline with one specification input [rayyan-800486641].
- **Context mechanisms** have the opposite profile: many studies, many run as single artefacts, and a larger peer-reviewed share. They do not inform SDD phases or review points.

No named SDD tool has a peer-reviewed run of its full workflow. Claims on named tools therefore rest on non-peer-reviewed studies and are flagged as such (protocol §7, rule 3).

## 6. Open points for the author and for M6

**Gaps to fill from documentation (M6).**
- Roles (D7) has no evidence for any named tool. Context (D6) has evidence only for Spec Kit and Superpowers [rayyan-800497945; rayyan-800486773]. Validation (D5) has evidence only for Spec Kit [rayyan-800485935].
- Tessl and Superpowers have almost empty rows.
- Spec Kit's constitution and clarify steps are not reported in any run [rayyan-800485935]. M6 should check whether they belong in D1 and D3.
- The five single-study tools (BMAD Method, MoAI-ADK, Conductor, spec-kitty, Google Antigravity) need full rows from documentation if any is a candidate.
- Agents supported per tool (D8) is by design a documentation field (protocol §6).
- Macedo's own documentary scores could serve as a cross-check in M6, kept apart from the SLR evidence.

**Dimensions to confirm.**
- Check the D1 to D8 definitions against Macedo's text; the wording here is a paraphrase.
- Decide whether D4 (human review) and D5 (automated validation) stay separate. Macedo has no review dimension; the protocol has one.
- D2 and D11 emerged from five studies, four of them preprints [rayyan-800485926; rayyan-800485919; rayyan-800485925; rayyan-800486416; rayyan-800498237]. Confirm they are worth keeping.
- D9 is mostly the extractor's reading. Only two studies place their own approach on Böckeler's scale [rayyan-800485919; rayyan-800486739].
- D12 describes evidence, not the approach. It may move to the evidence map instead of the framework.

**Criteria to select approaches for the experiment (no decision here).**
- Evidence in two or more studies, so results connect to the SLR (Spec Kit, Kiro, OpenSpec, Superpowers, Tessl).
- Agent independence (D8): the approach can run with the agent and model chosen as variables (`experiment/protocol.md`).
- A full workflow that can run end to end on the reference project, with artefacts and phases that can be logged (D1, D3).
- Review points (D4) that can be held constant or switched off, given that runs so far auto-approve them [rayyan-800485910].
- Fit to the reference project's scope (D10): greenfield or existing code.
- Contrast on the axes of Section 4, e.g. per-phase gating versus no required review, or per-feature specs versus living specs.
- A control condition: no SDD, or a context file only, since context files are the best-studied mechanism.
- Documentation good enough to fill the row in M6.
