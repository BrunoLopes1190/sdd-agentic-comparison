# Research method

## Research questions

The main research question comes from the approved formalisation:

> Which Spec-Driven Development approaches exist for development with agents, how do they differ, and how do they affect the total cost and the quality of development when applied to the same project?

It is broken down into five sub-questions (SRQ).
Each one is typed with Shaw's (2002) classification of research questions in software engineering and linked to a specific objective.
They are named SRQ to keep them apart from the review questions RQ1–RQ4 of the systematic literature review.

: Sub-questions, Shaw type, objective and strategy {#tbl:srq}

| Sub-question | Question | Shaw type | Objective | Strategy |
|---|---|---|---|---|
| SRQ1 | Which SDD approaches for development with agents exist, and what does each one prescribe (artefacts, phases, human review points)? | Generalisation or characterisation: what are the varieties of X? | O1 | Systematic literature review and documented analysis of tool documentation |
| SRQ2 | How do these approaches differ from one another? | Generalisation or characterisation: how are the varieties of X related? | O1 | Comparative framework built from the SRQ1 results |
| SRQ3 | How can the total cost and the quality of developing the same project with different SDD approaches be measured in a reproducible way? | Method for analysis: how can I evaluate the quality of X? | O2 | Design and creation: evaluation protocol, reference project and metrics defined in advance |
| SRQ4 | How do the selected approaches compare with each other, and with a baseline without a structured specification, in total cost and quality on the same reference project? | Design, evaluation or analysis of a particular instance: how does X compare to Y? | O3, O4 | Experiment |
| SRQ5 | Which approach should be used in which situation? | Method for analysis: how do I choose between X and Y? | O5 | Synthesis of the SRQ2 and SRQ4 results into a decision guide |

The review questions feed the sub-questions.
RQ1 answers SRQ1 and supports SRQ2.
RQ2 and RQ3 inform the design of the protocol (SRQ3).
RQ4 establishes the research gap.

This preparation phase gives a preliminary answer to SRQ1 and SRQ2, and answers SRQ3 at the design level.
The dissertation completes the comparative framework and the protocol, and then answers SRQ4 and SRQ5 with the experiment.

## Research process

The research process follows the model of @oatesResearchingInformationSystems2005.
The figure below shows the model, with the elements used in this work highlighted.

![Research process, adapted from @oatesResearchingInformationSystems2005. Highlighted boxes are the elements used in this work.](figures/research-process.png){#fig:research-process width=100%}

The starting point is the problem stated in the introduction.
Several SDD approaches for agents appeared in little more than a year, and there is no comparable evidence to choose between them.
A systematic literature review, together with a documented analysis of the tools' documentation, gives the state of the art.
From it comes the conceptual framework: a common comparative framework of the SDD approaches, which answers SRQ2.
The research questions are the main question and SRQ1–SRQ5 above.

Two strategies are combined, which Oates calls a one-to-many relation between questions and strategies.
Design and creation produces the artefacts: the evaluation protocol, the reference project and the metrics (SRQ3), and later the decision guide (SRQ5).
The experiment applies each selected approach, and a baseline without a structured specification, to the same reference project (SRQ4).
An experiment fits this question because it is the strategy that can attribute a difference in cost or quality to the approach.
For that, everything else stays the same: the project, the agent, the model, their versions and the machine.
Chapter 5 gives the full design: the approaches, the number of runs, the metrics and the rules for cutting the plan if resources fall short.

Data are generated in three ways.
Documents are the papers and the tools' documentation and repositories.
Observation covers what the agent does in each run, including every request for human intervention.
Logs and metrics are the session logs, usage records and test and code analysis results of each run; this box was added to the original model.

Analysis is quantitative and qualitative.
The cost and quality metrics are compared across approaches and with the baseline.
The review results, the framework and the observations of the runs are synthesised qualitatively.

In this preparation phase, the process covers the review, the preliminary framework, the research questions and the design of the evaluation protocol.
The experiment and the decision guide belong to the dissertation.

## Threats to validity

The threats below concern the design of the experiment.
They are grouped by the four types of validity used in software engineering experiments [@wohlinExperimentationSoftwareEngineering2012].
Two of them are the sampling and confirmation biases discussed in the course on research ethics.
The threats to the validity of the literature review are discussed with its results.

: Threats to the validity of the experiment and how they are reduced {#tbl:threats}

| # | Type | Threat | Mitigation |
|---|---|---|---|
| T1 | Construct | Cost: the personal Claude Pro plan has a flat price, so there is no real cost per run. An estimate from tokens is not the price paid | Cost is the API-equivalent cost: tokens of each class, from the session logs, multiplied by the public API prices on one fixed date. It is always named as an estimate, and the tokens are reported next to it |
| T2 | Construct | Quality: no single measure covers it, and judgements of quality may differ between assessors | Only objective measures are used. The main one is the percentage of hidden acceptance tests passed; static analysis and regressions complete it. Aspects that these do not capture are stated as a limit |
| T3 | Internal | Language models are not deterministic, so one run may succeed or fail by chance | Each condition is repeated. The feature descriptions, the tests, and the agent and model versions are the same for every run |
| T4 | Internal | The author may intervene during runs or learn from one run to the next | Runs are unattended. Review points and questions get the same answers, written in advance, in every approach and run. Each request is counted as human effort |
| T5 | Internal | Confirmation bias: the author may favour one approach | Acceptance tests and metrics are fixed before any comparison run. Measurement is automatic. Logs and data are published |
| T6 | Internal | The model may have seen the project, or a similar one, during training | The reference project is new and synthetic, and is published only after the runs |
| T7 | Internal | Tools change weekly, and the provider may update a model during the experiment. The order of runs may also affect results | Tool versions, access dates and model identifiers are fixed. All runs take place in a short window, in a random order interleaved across approaches |
| T8 | External | Sampling bias: one reference project, one agent and one model may not represent others | This is stated as a limit. The project's characteristics are described, and the decision guide covers only the conditions tested |
| T9 | Conclusion | Few repetitions give weak statistical power | A minimum number of runs is set so that the corrected tests can reach significance. If resources fall short, an approach is dropped before runs are reduced. Non-parametric tests are used and spread is reported. Claims are kept to what the data support |
| T10 | Conflict of interest | Claude is both the agent used in the experiment and the assistant used for this work | This is declared in the ethics chapter. Every approach runs with the same agent, and tests and metrics are fixed before any comparison run |
| T11 | Conclusion | Ceiling effect: if every condition passes all the tests, quality cannot be compared. This happened in @pandaCitationDisciplineSpecDriven2026, where all conditions passed every test | A pilot checks that the tests separate good from weak results, before any comparison run. If they do not, the project or the tests are made harder |
| T12 | Internal | Run time depends on the machine and on the load of the provider's servers | All runs and tests use one machine, one at a time, with recorded specifications. This does not control the servers, so the order is random, the start time of each run is recorded, and waits for usage limits are left out |
| T13 | Construct | Answers written in advance may understate approaches that rely on human judgement | This is stated as a limit. The number of requests is reported for each approach |

Limited resources make some of these threats worse.
Language models are expensive, and the runs may only use the author's personal Claude Pro plan.
Its usage limits reduce the number of repetitions, which weakens conclusion validity (T9).
They may also interrupt a run, which then differs from the others; an interrupted run is logged and repeated from the start.
A second agent, with a model that runs on the author's hardware, would improve external validity (T8).
It is added only if the budget allows, because it would need its own set of runs.
Such models are also smaller than the leading ones.
