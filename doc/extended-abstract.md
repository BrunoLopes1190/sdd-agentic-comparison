---
title: "Spec-Driven for Agentic Software Development: A Characterisation and Comparison of Existing Approaches"
subtitle: "Extended abstract (draft)"
author: "Bruno de Abreu Lopes (1240441), MEI, ISEP. Supervisor: Paulo Gandra de Sousa"
---

<!--
Draft of 2026-11-30, cut to the published length (course-materials/general/extended-abstract-structure.txt: 8 sections, about 4–5 pages, 10–20 references).
Language still to confirm with the supervisor (plan §6 Q4).
Sentences under 30 words, except three quotations of the approved formalisation (problem, research question, main objective).
[TODO] marks what depends on products not yet done. About 300 words are left for 4.2 and 4.3.
-->

# 1 Provisional title

Spec-Driven for Agentic Software Development: A Characterisation and Comparison of Existing Approaches

# 2 Introduction and problem

AI coding agents now carry out complete development tasks, from analysing a repository to running its tests.
Spec-Driven Development (SDD) makes the specification the central artefact, giving the agent persistent and structured context.
Approaches such as GitHub Spec Kit [@githubSpecKit2025], OpenSpec, Kiro and the BMAD Method appeared within a year.
They differ in artefacts, phases and human review points [@macedoPromptProcessProcess2026].

The choice matters because structure is not free: model-generated context files raised agent cost by about 20% without improving success [@gloaguenEvaluatingAGENTSmdAre2026].
Comparisons are almost all grey literature, and none measures cost and quality on the same project [@macedoPromptProcessProcess2026; @pandaCitationDisciplineSpecDriven2026].
The problem, as stated in the approved formalisation, is:

> The lack of a comparison of the results of the existing SDD standards when applied to the same project, supported by an up-to-date common characterisation of them.

The object of comparison is the SDD method; the agent and the model are recorded factors, and no new approach is created.
The main stakeholders are the student, the supervisor, the course head and panel, and the teams adopting SDD, for whom a poor choice costs agent usage and rework.

# 3 Research questions and objectives

The main research question comes from the approved formalisation:

> Which Spec-Driven Development approaches exist for development with agents, how do they differ, and how do they affect the total cost and the quality of development when applied to the same project?

<!-- BEGIN sub-questions: swap this block with variant A or B of planning/rq-reduction-contingency.md -->
It is broken down into five sub-questions, each typed with Shaw's classification and linked to an objective.

| | Sub-question | Obj. | Answered in |
|---|---|---|---|
| SRQ1 | Which SDD approaches for development with agents exist, and what does each one prescribe (artefacts, phases, human review points)? | O1 | PREPD |
| SRQ2 | How do these approaches differ from one another? | O1 | PREPD |
| SRQ3 | How can the total cost and the quality of developing the same project with different SDD approaches be measured in a reproducible way? | O2 | PREPD (design) |
| SRQ4 | How do the selected approaches compare with each other, and with a baseline without a structured specification, in total cost and quality on the same reference project? | O3, O4 | Dissertation |
| SRQ5 | Which approach should be used in which situation? | O5 | Dissertation |
<!-- END sub-questions -->

The main objective is "to identify and characterise the existing Spec-Driven Development standards for development with agents, and to compare their effect on the total cost and the quality of development when applied to the same project".
The specific objectives are to characterise the approaches in a common comparative framework (O1) and design a reproducible evaluation protocol, with a reference project and metrics fixed in advance (O2).
Then each approach and a no-specification baseline are applied to that project (O3), their results compared (O4), and a decision guide produced (O5).
Each objective yields one contribution.

# 4 State of the art (systematised)

## 4.1 Search process

The state of the art is a systematic literature review [TODO: cite Kitchenham and Charters (2007)], reported with PRISMA 2020 [TODO: cite Page et al. (2021)].
The protocol was piloted and frozen on 11 Nov 2026; the author is the single reviewer, and AI never decided eligibility.
The review questions ask which SDD approaches are described (RQ1), how cost, quality and effort are measured (RQ2), how conditions are made comparable (RQ3), and what effects are reported (RQ4).
The strings combine SDD or context-file terms ("spec-driven", OpenSpec, "AGENTS.md") with coding-agent terms, and these with evaluation and metric terms (benchmark\*, "token usage").
IEEE Xplore, Web of Science, the ACM Guide and arXiv were searched from 2023 to 18 Nov 2026; arXiv is needed because peer-reviewed SDD work is scarce.
Included are studies on SDD or context files with coding agents, or on project-level agent evaluation; single-function generation and agent-free formal specification are excluded.

Of 2131 records, 1858 remained after deduplication, 328 reached full text and 246 were included, each quality-assessed and extracted.
One snowballing iteration is in progress: of 4364 candidates, 521 were kept at title and abstract, and full-text filtering is under way.
[TODO: snowballing includes and final PRISMA 2020 diagram, by 2 Dec.]

## 4.2 Approaches compared

[TODO: main SDD approaches compared on common dimensions (artefacts, phases, human review points), not as a list of authors; from the synthesis by review question and the comparative framework (P7).]

## 4.3 Research gap

[TODO: explicit gap from the RQ4 synthesis (Evidence → Limitation → Gap → Contribution).]

# 5 Proposed method

The research follows @oatesResearchingInformationSystems2006 and combines two strategies.
Design and creation produces the evaluation protocol, the reference project, the metrics and the decision guide.
An experiment applies each selected approach, and a no-specification baseline adapted from @gloaguenEvaluatingAGENTSmdAre2026, to the same reference project.
The project is new and synthetic, with 8 to 10 features and external acceptance tests; metrics, tests and prompts are fixed before any run, and each condition is repeated.
Data come from documents and from the logs and metrics of each run, compared with spread and non-parametric tests [@wohlinExperimentationSoftwareEngineering2012].
Runs use the author's Claude Pro plan and local models, in isolated copies, so the design fits the available resources.

# 6 Work plan

**Up to the PREPD document.**
Snowballing and PRISMA close on 2 Dec, the synthesis on 5 Dec and the preliminary comparative framework on 6 Dec.
This abstract is submitted on 16 Dec; the PREPD document and slides on 6 Jan 2027.

**Up to the dissertation (Feb–Jun 2027).**
The work breakdown structure follows the research method; each phase closes with a gate, and only design iterates.

| Phase | Main deliverables | Gate |
|---|---|---|
| Planning | Charter, research design, PREPD document | PREPD submitted |
| State of the art | Selected studies, synthesis, comparative framework | Framework done |
| Design | Selected approaches, reference project, metrics, protocol | Protocol frozen |
| Experiment | Run environment, runs, run data set | All runs done |
| Analysis | Comparison of results, decision guide | Guide done |
| Closing | Dissertation, defence, open research data | Defence held |

[TODO: dissertation milestones and preliminary Gantt chart, Feb–Jun 2027 (P12, MS Project).]

# 7 Ethical and professional considerations

The work follows the ACM Code of Ethics [@associationforcomputingmachineryACMCodeEthics2018] and the ALLEA principles [@allea-alleuropeanacademiesEuropeanCodeConduct2023].
Metrics and tests are fixed before any run, all results are reported, and all approaches run under the same conditions.
There are no human participants, personal data or confidential information.
P.PORTO requires ethics review of autonomous AI research only "as required by law" [@institutopolitecnicodoportoRegulamentoCodigoBoas2020]; isolated runs on synthetic material raise no such requirement.
Research data are published openly under the FAIR principles [@wilkinsonFAIRGuidingPrinciples2016].
One conflict is declared: Claude is both an agent under study and the assistant for this work, so every AI use is logged.

Professional competence is ensured by a development plan: a self-assessment, checked by a colleague, chose critical thinking, time management and written communication, each with actions and targets reviewed weekly.

# 8 References

[TODO: 10–20 essential references, chosen with the synthesis (P6). Add to Zotero and re-export: Kitchenham and Charters (2007), Page et al. (2021), Shaw (2002).]

::: {#refs}
:::
