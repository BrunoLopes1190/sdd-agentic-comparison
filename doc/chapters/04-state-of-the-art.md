<!--
Outline agreed with the author on 3 December 2026 (plan session). Sources: slr/protocol.md, slr/search-log.md,
slr/synthesis/synthesis.md, slr/synthesis/framework.md. Numbers come from the synthesis; nothing is recounted.

Decisions:
- Dates always written in full ("18 November 2026").
- Method summarised but explicit in the text; appendices are an extra (strings, quality checklist, extraction form),
  each named where it is used, with one sentence on what it holds; no repetition between text and appendix.
- Scopus not mentioned anywhere in the chapter (open question Q7 for the supervisor).
- Figures and tables before numbers in prose; easy reading.
- Section titles carry no RQ codes; the first sentence of each section names the review question.
- Groups a/b/c: one table in "Search and selection results"; they are defined in IC1, and the synthesis fixed one main group per study.

Sections and target length:
1. Review method (~700): summary; appendices A strings, B quality checklist, C extraction form.
2. Search and selection results (~400): PRISMA figure, AI filters as results, profile of the corpus, groups table.
3. SDD approaches (~600): what exists and how much evidence; charts (studies per approach by role; comparison matrix; SDD levels).
   Prescriptions are NOT here, they are in the framework section. Context mechanisms in one paragraph.
4. Measuring cost and quality (~700): charts; ends with the full candidate-metrics table with implications.
   Chapter 5 cites that table and gives the final choice and definitions.
5. Making conditions comparable (~600): design-elements table; funnel figure ending at "0 SDD studies"; the 9 design principles in full.
   SDD-specific comparisons go to the gap section.
6. Reported effects (~700): diverging bar chart (quality and cost by group); key-findings table (~6 rows); limitations chart; 2-3 numbers in text.
7. Preliminary comparative framework (~600): 10 dimensions table; 6 SDD tools x 10 dimensions with short cells, "—" for no evidence
   (legend: completed from documentation in the dissertation); 4 axes of difference; 5 selection criteria, no tool-by-tool reading.
8. Research gap (~500): chain diagram; closest-studies table (author-year citations); gap sentence as accepted on 2 December;
   link gap -> sub-questions -> contributions in running prose, no table. Update if the supervisor cuts the sub-questions (Q13).
9. Threats to validity of the review (~300): table threat / possible effect / how controlled.
To do before the build is clean (author, weekend of 5-6 December 2026): add to Zotero and export. Keys below are the
predicted Better BibTeX keys used in the text; if Zotero generates a different key, change it in the text.
- wohlinGuidelinesSnowballingSystematic2014: Wohlin (2014), Guidelines for snowballing in systematic literature studies and a replication in software engineering, EASE 2014
- chatlatanagulchaiAgentREADMEsEmpirical2026: rayyan-800485903, Chatlatanagulchai 2026, Agent READMEs: An Empirical Study of Context Files for Agentic Coding
- weinbergerTokenReductionNot2026: rayyan-800486358, Weinberger 2026, Token Reduction Is Not Cost Reduction
- weinbergerPromptInducedWasteCoding2026: rayyan-800486386, Weinberger 2026, Prompt-Induced Waste in Coding Agents
- tranVibeCodeBench2026: rayyan-800486795, Tran 2026, Vibe Code Bench
- aditiaComparativeEvaluationAgentic2026: sb-01847, Aditia 2026, Comparative Evaluation of Agentic Workflow Capabilities in AI IDE Agents
- zergetaevMeasuringWrongNumber2026: rayyan-800486809, Zergetaev 2026, Measuring the Wrong Number
- arinodelarubiaIdenticalRunsDifferent2026: rayyan-800486462, Arino de la Rubia 2026, Identical Runs, Different Results
- chenEmpiricalCostAttribution2026: rayyan-800486408, Chen 2026, An Empirical Cost Attribution of Context-Compression Gateways
- mohammadiWorkingSetCoding2026: sb-00860, Mohammadi 2026, The Working Set of a Coding Agent
- khatriContextFilesHelp2026: rayyan-800485921, Khatri 2026, Do Context Files Help Coding Agents?
- madirajuRigorBenchBenchmarkingEngineering2026: rayyan-800486313, Madiraju 2026, RigorBench
- liuGenerativeFileSystems2026: rayyan-800486798, Liu 2026, Generative File Systems
- chenSpecFirstBehavioralSpecification2026: rayyan-800486380, Chen 2026, SpecFirst
- cannavaleSpecificationDrivenGovernanceFairnessbyDesign2026: rayyan-800485935, Cannavale 2026, Specification-Driven Governance for Fairness-by-Design
- zhuPrecedentIntent2026: rayyan-800498271, Zhu 2026, Precedent or Intent?
- hanSWESkillsBenchAgentSkills2026: sb-00435, Han 2026, SWE-Skills-Bench
- yangSignalNoise2026: rayyan-800486413, Yang 2026, Signal or Noise?
- pengLoLBenchEvaluatingCoding2026: rayyan-800486471, Peng 2026, LoLBench
- fengBenchmarkingCodingAgents2026: rayyan-800486546, Feng 2026, Benchmarking Coding Agents under Evolving Requirements
- zengBenchmarkingStudyingLLMbased2025: rayyan-800486055, Zeng 2025, Benchmarking and Studying the LLM-based Agent System in End-to-End Software Development
- tianSWEBenchMobileCan2026: rayyan-800498007, Tian 2026, SWE-Bench Mobile
Appendices A (strings), B (quality checklist) and C (extraction form) are in doc/chapters/a1-appendices.md (3 December 2026).
Figures: python slr/synthesis/sota_figures.py (numbers copied from the synthesis).
-->

# State of the art

This chapter reports the systematic literature review that forms the state of the art of the dissertation.
It first describes how the review was done and what it found.
It then answers the four review questions in turn: which approaches exist, how results are measured, how comparisons are made fair, and which effects are reported.
The chapter closes with a preliminary comparative framework, the research gap and the threats to the validity of the review.

## Review method

The review is a systematic literature review following the guidelines of @kitchenhamGuidelinesPerformingSystematic2007, reported according to PRISMA 2020 [@pagePRISMA2020Statement2021].
A protocol fixed every step before the search.
It was piloted on one database and on three studies, and then frozen on 11 November 2026.
Every later change was logged with its date and reason.

### Review questions

Four review questions turn the research problem into questions the literature can answer.
Each one feeds a specific part of the dissertation, as the table below shows.
They are named RQ1 to RQ4, to keep them apart from the sub-questions of the dissertation.

: Review questions and what each one feeds {#tbl:review-questions}

| Review question | Feeds |
|---|---|
| RQ1. Which SDD approaches for development with agents are described, and what do they prescribe (artefacts, phases, human review points)? | Comparative framework (O1) |
| RQ2. How are the results of SDD approaches and coding agents measured: which cost, quality and human effort metrics are used, and how are they collected? | Metrics of the evaluation protocol (O2) |
| RQ3. How do comparative studies make conditions comparable (project, briefing, tests, baseline, control of agent, model and operator, repetitions)? | Design of the evaluation protocol (O2, O3) |
| RQ4. Which results, limitations and gaps are reported on the effect of SDD, and of related context mechanisms, on cost and quality? | Research gap |

RQ3 is not limited to SDD.
Comparisons of SDD approaches on the same project are almost absent, so RQ3 also draws on comparative evaluations of coding agents in general.

### Search

The search combines five blocks of concepts: SDD terms, context mechanisms such as AGENTS.md, coding agents, comparative evaluation, and cost or quality metrics.
Two strings come from these blocks.
The first finds SDD and context-mechanism studies that involve coding agents.
The second finds evaluations of coding agents that compare configurations or measure cost and quality.
Agent product names were left out of the strings, to avoid favouring any vendor.

The strings were run in IEEE Xplore, the ACM Guide to Computing Literature, Web of Science and arXiv.
arXiv is included because SDD for agents appeared only in 2025, and peer-reviewed work on it is still scarce.
The period runs from 1 January 2023, when the evaluation of autonomous coding agents begins, to 18 November 2026, the day of the final search.
Appendix A gives the terms of each block and the exact string used in each database.

### Selection

Studies were selected against inclusion and exclusion criteria fixed in the protocol, summarised in the table below.
The first inclusion criterion defines three groups of studies, which structure the rest of this chapter.

: Selection criteria (short form) {#tbl:criteria}

| Code | Criterion |
|---|---|
| IC1 | The study addresses (a) SDD with coding agents, (b) related context mechanisms with coding agents, or (c) the evaluation or comparison of coding agents on software development tasks |
| IC2 | Published from 1 January 2023 to the search cut-off date |
| IC3 | Written in English |
| IC4 | Full text accessible |
| EC1 | Only code completion or single-function generation, with no agentic behaviour |
| EC2 | Formal or requirements specification with no coding agents |
| EC3 | Editorial, keynote, poster, abstract only or tutorial |
| EC4 | Earlier or duplicate version of an included study |
| EC5 | Group (c) only: a new agent tested on an existing benchmark, with nothing added to the evaluation method |
| EC6 | Group (c) only: the task is not code development at feature or project level, and the evaluation method is not the contribution |

Duplicates were removed by a script that keeps the published version over the preprint.
Screening then ran in three passes on titles and abstracts, followed by the full text.
The third pass applied EC6, a narrower criterion for group (c), written down before that pass started and applied to every record.
Every exclusion carries the code of the criterion, so the reasons can be counted.

One iteration of backward and forward snowballing then started from the studies included from the databases [@wohlinGuidelinesSnowballingSystematic2014].
Reference lists and citing works came from OpenAlex, and the same criteria applied.

### Quality assessment and extraction

Each included study was assessed with 13 questions on design, evaluation, credibility and feasibility.
Reviews were assessed with the DARE criteria instead [@kitchenhamGuidelinesPerformingSystematic2007].
The score is the share of applicable questions met, from 0 to 1.
Quality does not exclude a study; it weighs the evidence in the synthesis.
Appendix B gives the checklist and the scoring rules.

Data were extracted with one form per study.
Every field of the form answers a review question, and the form was piloted on three studies before the freeze.
Appendix C gives the form.

### Synthesis

The synthesis is narrative and in tables, organised by review question.
No meta-analysis was attempted, because designs and metrics vary too much across studies.
Three rules apply to every claim in the following sections:

- it states how many studies support it;
- it is checked again using only studies with a quality score of at least 0.5, a conventional threshold;
- it is flagged when it rests only on studies that were not peer-reviewed.

How often an approach appears shows how much evidence exists, not which approach is better.

### Role of the reviewer and of AI

The author was the single reviewer at every stage.
AI systems drafted extractions and suggested screening decisions.
Each suggestion was shown only after the author had recorded a decision, and every extraction field was checked by the author against the full text.
Two exceptions applied in snowballing, because of the volume of candidates.
An AI pre-filter and an AI full-text filter excluded candidates, each checked by the author on a blind random sample.
Their results are reported with the selection results below.
All AI use is declared in the chapter on the use of AI-generated content.

## Search and selection results

The four databases returned 2131 records, and 246 studies were included after screening and full-text reading.
Snowballing added 93 studies, so the review includes 339.
The figure below shows the flow and the reasons for exclusion at each stage.

![PRISMA 2020 flow diagram of the review.](figures/prisma.png){width=100%}

In snowballing, the two AI filters removed most candidates before the author read them.
The pre-filter excluded 2776 candidates; in a blind random sample of 50 of them, the author included none.
The full-text filter excluded 318; in a blind random sample of 30, the author again included none.
These samples support the filters, but they do not prove that no relevant study was lost.

The included studies are very recent and mostly not peer-reviewed.
Of the 339, 95% were published in 2026 and 74% are preprints.
Peer review is counted for the version that was read. A check on arXiv on 17 December 2026 found that seven of the 251 preprints have since been accepted or published.
Quality is reasonable on the protocol's scale: 305 studies score at least 0.5, and the mean score is 0.67.

The three groups defined by the first inclusion criterion organise the rest of the chapter.
During the synthesis, each study was assigned one main group, so that every count below adds up across sections.
This assignment organises the evidence; it is not a selection criterion.

: Included studies by main group {#tbl:groups}

| Group | Studies | Score of at least 0.5 | Peer-reviewed | From snowballing |
|---|---|---|---|---|
| (a) SDD with coding agents | 63 | 44 | 18 | 31 |
| (b) Context mechanisms (AGENTS.md, CLAUDE.md, skills, memory) | 117 | 106 | 28 | 32 |
| (c) Evaluations of coding agents in general | 159 | 155 | 42 | 30 |
| Total | 339 | 305 | 88 | 93 |

Group (a) is the core of the review, but it is also the weakest on peer review: only 18 of its 63 studies were peer-reviewed.
Snowballing nearly doubled it, which shows how much of this work circulates outside the indexed databases.

## SDD approaches

This section answers the first review question: which SDD approaches exist, and how much evidence there is about each.
What each approach prescribes is set out in the comparative framework, later in the chapter.

### Third-party tools

Thirteen third-party SDD tools or frameworks are named in the included studies.
Only six appear in two or more studies, and one of them dominates (see the figure below).

![Studies per third-party SDD tool, by the role the study gives it. A study can describe one tool and compare another.](figures/sota-tools.png){width=90%}

GitHub Spec Kit [@githubSpecKit2025] appears in 16 studies, while no other tool appears in more than six.
This shows where the evidence is, not which tool is better.

Most of these tools are described far more often than they are run.
Only six studies ran a third-party SDD workflow themselves, and two of them are peer-reviewed.
BMAD and GSD were never run; they appear only in two document-based comparisons [@macedoPromptProcessProcess2026; @hartmanIntroducingConsortSpecFirst2026].
Comparisons between tools are almost absent, as the table below shows.

: Which tools were compared with which (number of studies; "own" is any approach proposed by the study itself) {#tbl:tool-pairs}

| | Kiro | OpenSpec | BMAD | GSD | Superpowers | Own |
|---|---|---|---|---|---|---|
| GitHub Spec Kit | 1 | 1 | 2 | 2 | 1 | 6 |
| Kiro | | 0 | 0 | 0 | 0 | 1 |
| OpenSpec | | | 1 | 1 | 0 | 2 |
| BMAD | | | | 2 | 1 | 2 |
| GSD | | | | | 1 | 2 |
| Superpowers | | | | | | 2 |

Only two studies compare two third-party tools by running them [@grynetsSpecificationPortabilityLLM2026; @madirajuRigorBenchBenchmarkingEngineering2026], and both are preprints.

### Approaches proposed by the studies

Most SDD studies do not study a public tool.
Of the 63 group (a) studies, 58 propose an approach of their own, with 55 distinct names.
In 46 studies the authors evaluate or compare their own approach, so the author is also the vendor.
When such a study "compares", it usually sets its approach against an agent without SDD, not against another SDD approach.

### A common core and three levels

The approaches share a common core.
A specification, often with acceptance criteria, leads to a plan, then a task list, then the implementation.
They differ mainly in how long the specification lives.
@bockelerUnderstandingSpecDrivenDevelopmentKiro2025 names three levels:

- **spec-first**: the specification is written before the code and then left behind;
- **spec-anchored**: the specification is kept and updated as the project evolves;
- **spec-as-source**: the specification is the only source, and the code is generated from it.

![SDD level of the group (a) studies, for all studies and for those with a quality score of at least 0.5.](figures/sota-levels.png){width=90%}

Spec-first is the most frequent level, and the order holds among the higher-quality studies.
Spec-as-source rests mostly on lower-scored studies and appears only in approaches proposed by the studies, often with formal specifications [@liuGenerativeFileSystems2026].
Most levels are the reviewer's reading, because only 7 studies use the level names themselves.

### Context mechanisms are not SDD

Group (b) covers context files such as AGENTS.md and CLAUDE.md, skills and memory stores.
A context file is one Markdown document at the root of the repository, loaded when each session starts [@chatlatanagulchaiAgentREADMEsEmpirical2026].
These mechanisms prescribe no phases, no review points and no specification level.
Some authors call context files "specifications", but none treats them as SDD.
They matter for this dissertation in two ways.
They are how an SDD approach keeps project knowledge.
They can also change the result of an agent without SDD, so the baseline of the experiment uses none, like the no-context condition of @gloaguenEvaluatingAGENTSmdAre2026.

## Measuring cost and quality

This section answers the second review question: how studies measure cost, quality and human effort, and how they collect the data.
Of the 339 studies, 277 report at least one such metric.

![Studies per metric category (left) and the most used metrics (right). A study counts once in each category and metric it reports.](figures/sota-metrics.png){width=100%}

Functional quality is measured most, almost always by running tests.
Cost follows closely, usually as tokens, time or money, and it is collected automatically from logs.
Internal quality and human effort are measured far less often.
Cost and quality appear together in 197 studies, but all four categories appear together in only 9.

Five weaknesses recur across the studies:

1. **No shared cost unit.** Tokens are not dollars: in one study, output was 2.7% of the tokens but 51.1% of the cost [@smekalCanYourAI2026]. Cutting tokens did not cut the bill in another [@weinbergerTokenReductionNot2026].
2. **Partial cost.** Cost is often reported for some configurations only, or without the calls of judges and simulators. Human time is almost never added to machine cost.
3. **Rare internal quality.** When it is measured, tools and rules differ from study to study.
4. **Unvalidated judges.** Of the 53 studies that judge task success with an LLM, an agent or a human, only 24 check the judge.
5. **Variance ignored.** Only 24 studies report how much a metric varies between identical runs.

The table below lists the candidate metrics for the evaluation protocol of this dissertation, with what the evidence implies for each.
Frequency shows that a metric is established, not that it is the best.
The final selection and the definition of each metric are given in the chapter on the proposed solution.

: Candidate metrics for the evaluation protocol {#tbl:candidate-metrics}

| Metric | Category | Studies | What the evidence implies |
|---|---|---|---|
| Tokens by class (uncached input, cache read, cache write, output, reasoning) | Cost | 129; split by class in at least 32 | Collect from provider logs; keep the classes, since each is priced differently |
| Money, computed from tokens with a dated price table, plus the billed cost where available | Cost | 95 | Report it with tokens, because the two diverge; state the date of the prices [@zergetaevMeasuringWrongNumber2026] |
| Wall-clock time of the agent run | Cost | 109 | Separate active time from idle time |
| Turns and tool calls | Cost (process) | 88 | Secondary measure of how the agent worked |
| Human time and interventions | Human effort | 44 | Define the counting rules before any run [@aditiaComparativeEvaluationAgentic2026]; adds the operator to total cost |
| Cost per successful task | Cost | Few, all preprints | Useful normalisation, but weakly supported [@weinbergerPromptInducedWasteCoding2026] |
| Hidden acceptance tests: resolve rate (all tests pass) and tests pass rate (partial credit) | Functional quality | 175 use test-based metrics | Tests written before the runs and external to every approach |
| Regressions (earlier tests broken) | Functional quality | 16 | Rerun earlier tests after each feature |
| Build success | Functional quality | 32 | A gate before other quality measures |
| Requirement coverage per specification item | Functional quality | 22 | Fits SDD; needs a map from requirements to tests |
| Static analysis with a fixed, versioned tool and rule set (complexity, duplication, issue density, maintainability) | Internal quality | 35 | Fix tool and rule versions; tests miss structural problems |
| LLM judge | Quality | 53 judge task success | Secondary measure only, validated against human labels [@tranVibeCodeBench2026] |
| Run-to-run variability of every metric | All | 24 | Report the spread of every metric, not only its mean |

## Making conditions comparable

This section answers the third review question: how comparative studies make a comparison fair.
Comparison is common: 257 of the 339 studies run two or more configurations under the same conditions.
Most of them compare as a by-product of a new benchmark or tool, not as their main goal.

The table below summarises the design elements found and the threat to validity each one controls.

: Design elements of the 257 comparative studies and the threat each one controls {#tbl:design-elements}

| Element | Options found (studies) | Threat controlled |
|---|---|---|
| Task source | New benchmark by the authors (133); own project (62); public benchmark (53); tasks mined from repositories (22) | Contamination, comparability or realism, depending on the option |
| Baseline | Agent without the treatment (105); another approach (86); human work (14); none, ranking only (92) | Attributing the effect to the treatment |
| Held constant | Tasks (240); briefing (212); agent (127); model (120); all four together (72); operator (11) | Confounding by any factor left free |
| Acceptance | Hidden executable tests (154); expert or LLM judge (72, alone in 31); other objective checks (67); none (10) | Gaming of visible tests; subjective grading |
| Repetitions | One run (124); not reported (43); two or more (90); five or more (31); ten or more (9) | Run-to-run non-determinism |
| Statistics | Test or interval on differences (99); descriptive only (156) | Reading chance differences as effects |
| Human intervention | Autonomous runs (199); human in the loop with stated rules (27); rules not stated (20) | Unequal help across arms |

Each control on its own is common, but few studies combine them.
The figure below shows how the comparative studies thin out as controls are added.

![Comparative studies that meet each control. The strict design combines a baseline; agent, model and tasks fixed; hidden tests; at least three runs; and a test on differences.](figures/sota-controls.png){width=95%}

Only 19 studies meet the strict design, and all were read as preprints; one has since appeared in a workshop [@khatriContextFilesHelp2026].
One of them involves SDD, but it varies the template of a single tool [@smekalCanYourAI2026].
None compares SDD approaches.

Repetition is the least met control, and it matters most.
Where studies repeated runs, they exposed noise rather than sharper rankings.
Three runs per configuration misranked agents between 28% and 44% of the time [@arinodelarubiaIdenticalRunsDifferent2026].
Single runs of the same comparison reversed sign [@chenEmpiricalCostAttribution2026], and a positive result was withdrawn after a rerun with 20 trials [@mohammadiWorkingSetCoding2026].
One power analysis found that detecting a 10-point difference would need 120 to 200 tasks [@khatriContextFilesHelp2026].

From these findings, the review draws nine design principles for the evaluation protocol of this dissertation:

1. Freeze the reference project and its tasks before any run, with a new-project task and a change to existing code.
2. Include a baseline without a specification, with the same briefing, next to each SDD approach.
3. Fix agent, model and their versions within each comparison, and treat agent and model as explicit factors when they vary.
4. Accept work with hidden executable tests, written in advance and independent of every approach, plus static quality measures.
5. Repeat each configuration, with the number of runs set from a pilot; prefer fewer approaches with more runs.
6. Specify the analysis in advance: paired design, randomised run order, and tests or intervals on differences.
7. State the rules for human intervention, prefer autonomous runs, and log every intervention.
8. Pilot task difficulty, to avoid ceiling and floor effects, and measure cost and quality on the same runs.
9. Isolate the runs: no network access to solutions, tests kept out of the workspace, and checks for leakage.

How each principle is applied is set out in the chapter on the proposed solution.
The closest SDD comparisons are examined with the research gap, at the end of the chapter.

## Reported effects

This section answers the fourth review question: what the studies report about the effect of SDD, and of context mechanisms, on cost and quality.
Only 138 studies compare an SDD approach or a context mechanism with a comparator.
The figure below shows the direction of the effect they report, against each study's own comparator.

![Direction of the reported effect on quality (left) and cost (right), studies with a comparator, by group. For cost, "better" means lower cost.](figures/sota-effects.png){width=100%}

For SDD, the picture looks positive at first: quality improves in 18 of 33 comparisons and never gets worse.
The approach tested, however, is the authors' own in 26 of the 33.
When the approach is not the authors' own, the effects are smaller or mixed.
The closest case to a test of a public tool compares GitHub Spec Kit with the agent alone.
Spec Kit scored 3.51 against 3.46, on an LLM judge's scale of 1 to 5 [@taghaviSpecKitAgents2026].
In real pull requests, those with specification artefacts did not have fewer defects [@hillSpecificationArtifactsOpenSource2026]. That study observes past work and does not run any tool.

Cost results diverge further, and 10 of the 33 SDD comparisons do not measure cost at all.
The table below summarises the main findings and how strong the evidence for each one is.

: Main findings on the effects of SDD and context mechanisms {#tbl:findings}

| Finding | Evidence | Strength |
|---|---|---|
| SDD approaches built by the authors report better quality | 18 of 33 comparisons better, none worse; the authors' own approach in 26 of 33 [@chenSpecFirstBehavioralSpecification2026] | Many studies, but 21 of 33 are preprints and only 11 test significance (7 find a significant effect) |
| When the approach is not the authors' own, effects are mostly small, null or mixed | 7 comparisons, for example Spec Kit against an agent alone [@taghaviSpecKitAgents2026], sections removed from the Spec Kit template [@smekalCanYourAI2026], fairness elements added to its specifications [@cannavaleSpecificationDrivenGovernanceFairnessbyDesign2026] and specification artefacts in pull requests [@hillSpecificationArtifactsOpenSource2026] | Few studies, and most test a part of a tool or a format, not the tool against an alternative |
| SDD often buys quality at a higher cost | Cost better in 11, worse in 7, not measured in 10 of 33; Spec Kit raised time from 14.4 to 24.0 minutes [@taghaviSpecKitAgents2026] | Weak: mostly single runs or single cases |
| Context files change what the agent does more than whether it succeeds | A rule in the file followed in 59 of 60 runs, against 0 of 60 without it [@zhuPrecedentIntent2026]; task success changed by -0.5 to +2.4 points, not significant [@gloaguenEvaluatingAGENTSmdAre2026] | 73 comparisons, 64 of them preprints |
| Public skills rarely help | 92 of 98 public skills had no effect [@hanSWESkillsBenchAgentSkills2026]; others raised tokens by 72% to 394% [@yangSignalNoise2026] | Five studies, all with a score of at least 0.5 |
| Specification content helps, but heavier specification processes do not reliably help | A proposal rewritten as a specification raised the resolve rate by 16 to 22 points [@pengLoLBenchEvaluatingCoding2026]; a full specification upfront and a design-document workflow both did worse [@fengBenchmarkingCodingAgents2026; @zengBenchmarkingStudyingLLMbased2025] | Agent evaluations in group (c), almost all preprints |
| The harness and run-to-run variance can outweigh the effects measured | A 6-fold success gap between harnesses with the same model [@tianSWEBenchMobileCan2026]; three-run comparisons misrank 28% to 44% of the time [@arinodelarubiaIdenticalRunsDifferent2026] | Agent evaluations in group (c), high-scoring |

The authors themselves name the reasons to doubt these results.
The figure below counts the limitations they state, and marks those the design of this dissertation addresses.

![Limitations stated by the authors of the 339 studies. A study can state several.](figures/sota-limitations.png){width=95%}

The most frequent limitation is that authors evaluate their own approach.
Single runs, missing statistical tests, one agent or one model, and missing cost follow.
The dissertation addresses most of these by design: it compares approaches it did not build, repeats runs, tests differences and measures cost.
It does not address the use of one agent and one model.
Together with the single project, this remains a limitation of the dissertation itself.

## Preliminary comparative framework

The comparative framework is the first result for the first objective (O1): a common grid to describe and compare SDD approaches.
It is preliminary, because it rests only on the review.
In the dissertation it is completed from the documentation of each tool and used to select the approaches for the experiment.

### Dimensions

The framework uses ten dimensions.
Six come from the dimensions of @macedoPromptProcessProcess2026, some merged with fields of the extraction form or split where the review separates them.
The specification level comes from @bockelerUnderstandingSpecDrivenDevelopmentKiro2025, and three dimensions emerged from the review itself.

: Dimensions of the comparative framework {#tbl:dimensions}

| Dimension | What it describes | Origin |
|---|---|---|
| Specification | Which artefacts the approach prescribes and how structured they are | Macedo, merged with the extraction form |
| Unit of specification | What one specification covers: project, feature, change or task | Review |
| Phases and execution | The chain of phases and how the agent moves through it | Macedo, merged with the extraction form |
| Human review points | Where a human must approve or answer before the flow continues | Extraction form |
| Validation | Automated or agent-run checks of artefacts and code | Macedo, split from human review |
| Context | How project knowledge persists across sessions | Macedo |
| Roles | Whether the approach assigns specialised agent roles | Macedo |
| Portability and coupling | Which agents can run it, and whether it is tied to one | Macedo, merged with the review |
| Specification level | Spec-first, spec-anchored or spec-as-source | Böckeler |
| Starting point and direction | New or existing code base; specification to code, or code to specification | Review |

Human review and validation stay apart, because they cost different things: operator time against tokens.

### The tools on the dimensions

The table below places the six tools that appear in two or more studies on the ten dimensions.
Each cell comes from the extractions of the studies; the sources are listed in the review's framework file.

: Preliminary framework: six third-party SDD tools on ten dimensions ("—": no evidence in the review; completed from the tool documentation in the dissertation) {#tbl:framework}

| Dimension | Spec Kit | Kiro | OpenSpec | Superpowers | BMAD Method | GSD |
|---|---|---|---|---|---|---|
| Specification | Constitution, spec, plan, tasks, checklists | Requirements, design, tasks | Living capability specs and change specs | Brainstorming spec, skills | Brief, PRD, architecture, epics, stories | Specs, executable steps, state files |
| Unit | Feature | Feature | Change | — | Project, split into stories | Request |
| Phases and execution | Specify, clarify, plan, tasks, analyse, implement; step by step or autopilot | Requirements, design, tasks | Proposal, apply, archive; few phases | — | Analysis, planning, solution, implementation; quick flow | Context assembly, spec, steps |
| Human review | User runs each step; answers clarification questions | Approval between phases | None required | Brainstorming gate; staged review | PRD review, readiness check, code review | None named |
| Validation | Consistency analysis; checklists | — | None named | Test-first rule | Gates | None named |
| Context | Constitution kept across features | Steering files | Living specs | Context and prompt management | Sharded stories | Context assembly; state files |
| Roles | — | — | None | Subagents | Analyst, PM, architect, developer and others | None |
| Portability | Run with several agents | Its own environment | Rated portable | Portable as skills | Partial | Coupled to Claude Code |
| Level | Spec-first (sources differ) | Spec-first or spec-anchored (sources differ) | Spec-anchored | Spec-first | Spec-anchored | Spec-anchored |
| Start and direction | Forward; new and existing code | Forward; new project | Forward; new project | Forward; existing code | Forward; new project | Forward; new project |
| Studies | 16 | 6 | 6 | 4 | 3 | 2 |

The empty cells are a result in themselves.
Roles are unknown for Spec Kit and Kiro, and most of Superpowers rests on a single preprint [@hartmanIntroducingConsortSpecFirst2026].
Context mechanisms are not rows of the table: they fill the Context dimension of each tool.

### How the tools differ

Four axes separate the tools:

- **Depth of process.** BMAD prescribes the longest chain of artefacts, with role agents and gates; OpenSpec and GSD prescribe few phases and no named checks [@macedoPromptProcessProcess2026]. Spec Kit and Kiro sit between them.
- **Life of the specification.** Spec Kit and Kiro write one specification set per feature, while OpenSpec keeps living specifications [@agarwalSpecDrivenDevelopmentPrescribed2026]. In practice, 81.5% of observed specification files had a single commit, so the level a tool allows may differ from the level users reach.
- **Who checks.** Kiro asks for approval between phases; OpenSpec requires none. Prescribed review is often skipped, because runs auto-approve it or practitioners read specifications only in part.
- **Coupling to one agent.** GSD is tied to Claude Code, while Spec Kit has been run with several agents [@tkachukSpecificationDrivenDevelopmentStructured2026; @taghaviSpecKitAgents2026]. Coupling matters, because every condition of the experiment must run with the same agent.

No public tool reaches spec-as-source, and every tool with evidence runs forward, from specification to code.

### Criteria for selecting approaches

The approaches for the experiment are selected in the dissertation, after the tool documentation has completed the framework.
Five criteria, fixed now, guide that choice:

1. **Evidence base**: at least two studies, preferably one that ran the full workflow.
2. **Contrast**: the selected set differs on the axes above (process depth, life of the specification, review gates).
3. **Runnable with the experiment's agents**: low coupling, or coupling the design can hold constant.
4. **Fit to the reference project**: forward direction, and the starting point the project offers.
5. **Value for the gap**: an approach never run before adds more evidence than another Spec Kit run. Spec Kit is not excluded, because it has the most evidence and links the results to earlier studies.

## Research gap

The review leads from evidence to a research gap in five steps, shown in the figure below.

![From evidence to opportunity: the chain behind the research gap.](figures/sota-chain.png){width=100%}

Every included study was checked for one kind of comparison.
It would set two or more independent SDD approaches on the same project, with cost and quality both measured.
None meets this criterion fully.
The table below lists the closest studies and why each falls short.

: Closest studies to a comparison of several SDD approaches {#tbl:closest}

| Study | Approaches compared | Same project or tasks | Quality | Cost | Why it falls short |
|---|---|---|---|---|---|
| @grynetsSpecificationPortabilityLLM2026 | Kiro; Spec Kit with Copilot; Antigravity | Yes, one migration utility | Yes | No | The agent changes with the approach; no tests; no cost |
| @takedaExecutionControlHarness2026 | Own harness against Spec Kit | Yes, one function | Yes | Yes | Single run; own approach; Spec Kit baseline barely tuned |
| @taghaviSpecKitAgents2026 | Spec Kit, its own extension, and a baseline | Yes, task set | LLM judge; blinded humans prefer the opposite | Time only | Own extension; one agent and model; no repetitions |
| @madirajuRigorBenchBenchmarkingEngineering2026 | Own harness against Superpowers and Agent-Skills | Yes, 100 tasks | LLM judge | Tokens for two arms only | Own approach; process harnesses rather than SDD tools |
| @chenSpecFirstBehavioralSpecification2026 | Specification formats, including OpenSpec's | Yes, 50 instances | Yes | Not for formats | Format comparison not tested; one model |
| @macedoPromptProcessProcess2026 | Spec Kit, OpenSpec, BMAD, GSD and others | No runs | Rubric | No | Documentation only; the author built one of the frameworks |
| @hartmanIntroducingConsortSpecFirst2026 | Own framework against Spec Kit, Superpowers, BMAD, GSD | No runs | Analytic | No | Documentation only; own approach |
| @hillSpecificationArtifactsOpenSource2026 | Specification artefacts against none, in pull requests | Matched pull requests | Yes | No | No comparison between approaches |

The gap is therefore narrower, and firmer, than "no comparisons exist":

> No study compares two or more existing, independent SDD approaches on the same project, under the same agent and model, with repetitions, measuring both cost and quality.

Each part of this gap maps to a sub-question of the dissertation.
The words "existing, independent SDD approaches" call for knowing which approaches exist and how they differ.
The first two sub-questions answer this, through the review and the comparative framework above, which the documentation of each tool completes.

"Measuring both cost and quality" on "the same project" calls for a method of measurement that others can repeat.
The third sub-question answers this with the evaluation protocol: a reference project, metrics fixed in advance and the design principles of this review.
This protocol is the first contribution of the dissertation, reusable beyond the approaches tested here.

"Under the same agent and model, with repetitions" is what the fourth sub-question requires of the experiment.
Several approaches and a baseline without a specification run on the same project, under the same conditions, repeated.
Its results are the second contribution: the first controlled comparison of independent SDD approaches on cost and quality.

Finally, the gap matters because teams must choose between approaches now, with no comparable evidence.
The fifth sub-question turns the framework and the results into a decision guide on which approach to use in which situation.
That guide is the third contribution, aimed at the teams that adopt SDD.

## Threats to validity of the review

Several factors may limit the conclusions of this review.
The table below lists each threat, its possible effect and how it was controlled.

: Threats to the validity of the review {#tbl:review-threats}

| Threat | Possible effect | How it was controlled |
|---|---|---|
| Single reviewer at every stage | Selection and coding reflect one person's judgement | Protocol frozen before the search; criteria coded for every exclusion; AI suggestions shown after each decision as a consistency check |
| Most studies are preprints (74%) | Conclusions rest on work not checked by peers | Peer review scored in quality; every conclusion that rests only on preprints is flagged |
| Young field, unstable terminology | The strings may miss studies that use other terms | Strings piloted and refined before the freeze; snowballing in both directions; English only, stated |
| The strings require an agent term | SDD studies that mention only language models are missed, such as @pandaCitationDisciplineSpecDriven2026 | A check on arXiv without the agent term found 34 further records; three were eligible and none closes the research gap. They are not among the 339 and enter the next search update |
| Group (c) narrowed after the records were seen | Relevant agent evaluations may have been excluded | The narrower criterion was written down before the third pass and applied to every record |
| Snowballing limited to one iteration, with AI filters | Studies reachable only through later iterations, or wrongly excluded by the filters, are missed | Blind random samples of the AI exclusions (50 and 30), with no study included; 63 candidates without a full text reported |
| Learning effect in screening | Author and AI agreement rose from 84% to 99%; this shows consistency, not validity | Agreement reported as a consistency check, never as a second reviewer |
| Synthesis coded by AI | Counts may carry coding errors | Every open coding point decided by the author against full-text quotes; group boundaries fixed once per study |

The search will be updated before the dissertation is written, so that work published after 18 November 2026 is covered.
