<!--
Drafted on 17 December 2026 from the author's decisions of 16 December (experiment/protocol.md), the extended abstract as
submitted, and the metrics, principles and criteria of chapter 4. The author agreed the six sections.
Numbers of the experiment live only here; chapter 3 refers to this chapter.
The points proposed in the draft (listed in planning/prepd-work-plan.md, progress log) were confirmed by the author the same day.
-->

# Proposed solution and evaluation design

The review found no study that compares independent SDD approaches on the same project with both cost and quality measured.
This chapter describes what the dissertation will build to close that gap, and how it will be evaluated.
The design is complete at the level of this preparation phase.
The details that depend on a pilot are fixed in the dissertation, before any comparison run.

## Overview of the solution

The solution has three artefacts, and an experiment that connects them.

: Artefacts of the solution {#tbl:artefacts}

| Artefact | What it is | Sub-question | Who can reuse it |
|---|---|---|---|
| Evaluation protocol | The rules, metrics and scripts to run and measure an SDD approach | SRQ3 | Researchers who want to test other approaches, agents or models |
| Reference project | A small software project, described feature by feature, with hidden acceptance tests | SRQ3 | The same researchers, as a common task |
| Decision guide | Recommendations on which approach to use in which situation | SRQ5 | Teams that adopt SDD |

The figure below shows how they fit together.
The comparative framework of the previous chapter selects the approaches.
Each approach, and a baseline, then builds the same reference project under the same protocol.
The results and the framework feed the decision guide.

![Design of the evaluation, from the framework to the decision guide. Only the approach changes between conditions.](figures/evaluation-design.png){#fig:evaluation-design width=100%}

## Approaches and baseline

The experiment compares three SDD approaches and one baseline.
Each of these four is called a condition.

The three approaches proposed are Spec Kit, OpenSpec and BMAD.
They follow the five criteria set in the previous chapter, and the final choice is confirmed when the documentation of the tools completes the framework.

: Conditions of the experiment {#tbl:conditions}

| Condition | Specification level | Why it is included |
|---|---|---|
| Spec Kit | Spec-first | It has the most evidence, so it links the results to earlier studies |
| OpenSpec | Spec-anchored | It is a light process with living specifications, in contrast with Spec Kit |
| BMAD | Spec-anchored | It has the longest process, with role agents and gates |
| Baseline | None | It shows what is gained or lost by using SDD at all |

The set covers two of the axes on which the tools differ: the depth of the process and the life of the specification.
At least one approach is spec-first and one is spec-anchored, whatever the final choice.

The baseline is the same agent without any SDD tool, specification file or prescribed phase.
It receives the same feature descriptions as plain prompts.

Every condition uses the same agent, the same model and the same versions.
The planned agent is Claude Code, which the author's subscription covers.
Approaches tied to their own agent, such as Kiro, are described in the framework but not run, because their agent would change together with the approach.

## Reference project

The reference project is new and synthetic, and it is published only after the runs.
No model can therefore have seen it during training.
Its content is designed in the dissertation, within the requirements below.

: Requirements of the reference project {#tbl:project-requirements}

| Requirement | Reason |
|---|---|
| 8 to 10 features, delivered one after the other | The project starts empty and then grows, so the later features change existing code |
| One or two features change earlier requirements | Spec-first and spec-anchored approaches should differ most when requirements change |
| Feature descriptions written in neutral language | No approach gets a description already in its own format |
| Behaviour that can be tested from outside, through an interface fixed in the description | The same tests run on every result, whatever its internal structure |
| Hidden acceptance tests, written before the runs and kept out of the workspace | The agent cannot see the tests or write code only to pass them |
| A difficulty set by the pilot | If every condition passes every test, quality cannot be compared |
| A size that fits the usage limits | One complete run must be affordable many times |

Every condition receives the same features and changes, with the same text, in the same order and at the same moment.
The figure below shows the sequence of one run.

![Sequence of one run. The number of features and the position of the changes are examples; the pilot fixes both.](figures/evaluation-run.png){#fig:evaluation-run width=100%}

The acceptance tests run after each feature.
The results are reported before and after the requirement changes, so that their effect can be seen.

## Metrics

Three metrics are primary: the main conclusions and the statistical tests rest only on them.
They were chosen from the candidate metrics of the previous chapter.

: Primary metrics {#tbl:primary-metrics}

| Metric | Dimension | Definition | Source |
|---|---|---|---|
| API-equivalent cost | Cost | Tokens of each class in the run, multiplied by the public API prices on one fixed date | Session logs and a dated price table |
| Run time | Cost | Time from the first prompt to the end of the last feature, without the waits for usage limits | Session logs |
| Acceptance tests passed | Quality | Percentage of the hidden acceptance tests that pass at the end of the run | Test reports |

In this work, total cost means the API-equivalent cost and the run time of a complete run, including every phase that the approach prescribes.
The two are reported side by side and not added, because they have different units.
The API-equivalent cost is an estimate, since the runs use a subscription with a flat price.

Keeping few primary metrics is a deliberate choice.
Each added metric would add statistical tests, and more runs would be needed to support them.

The secondary metrics help to explain the results.
They are described with their spread, without statistical tests.

: Secondary metrics {#tbl:secondary-metrics}

| Metric | What it adds |
|---|---|
| Tokens by class | Shows where the cost comes from |
| Requests for human intervention | Shows how much human effort the approach would ask for |
| All acceptance tests passed (yes or no) | Shows whether the project is complete |
| Regressions | Shows whether a new feature breaks an earlier one |
| Static analysis, with a fixed tool and rule set | Shows structural problems that tests do not see |
| Results before and after the requirement changes | Shows how the approach handles change |

Two candidate metrics are left out.
A language model is not used as a judge, because it would need validation against human ratings.
Cost per successful task is not used, because its evidence is weak and each run has only one project.

Human effort is counted in requests, not in hours.
The runs are unattended, so no real human time exists to be measured.

## Execution

### Pilot

A pilot comes first, with the baseline and one SDD approach.
BMAD is proposed for this role, because it is expected to consume the most.
The pilot answers three questions:

1. How much does a run consume, and how many runs fit in the time and the usage limits?
2. Do the tests separate good results from weak ones, without every condition passing everything?
3. Do the scripts for running, answering and measuring work without help?

The project, the tests and the scripts may still change during the pilot.
The protocol is frozen after it, and the pilot runs are excluded from the results.

### Number of runs

Each condition is repeated, because a single run of a coding agent can give a misleading result.
Ten runs per condition are the target, eight are acceptable and five are the minimum.
The minimum comes from the statistical test.
With four conditions there are six pairs to compare, and with fewer than five runs no difference could be significant after the correction.
Even with five, only very large differences can be detected.

If the pilot shows that the target does not fit, the plan is cut in a fixed order.

: Order of the cuts {#tbl:cuts}

| Step | Conditions | Runs per condition | Total runs |
|---|---|---|---|
| Target | 4 | 10 | 40 |
| First cut: BMAD is dropped | 3 | 10 | 30 |
| Second cut: fewer runs | 3 | 8 | 24 |
| Minimum | 3 | 5 | 15 |

BMAD is the first to go, so that Spec Kit and OpenSpec keep the contrast between spec-first and spec-anchored.
The cut is decided before the comparison runs, and only from what the pilot consumed, never from its results.

### Conditions of each run

: Rules for every run {#tbl:run-rules}

| Rule | How it is applied |
|---|---|
| Isolation | Each run starts in a new folder, outside the dissertation repository, from the same clean copy of the project |
| No leaks | The tests stay outside the workspace, web search is disabled, and the logs are checked for access to files outside it |
| Same machine | All runs and tests use one machine, one at a time, with no other heavy work; its specifications are recorded before the pilot |
| Fixed versions | Agent, model and tools keep the same version until the last run |
| Random order | Runs are organised in blocks; each block has one run of every condition, in random order |
| No human help | Review points and questions get the same answers, written in advance, and each request is counted |
| Interrupted runs | A run stopped by a usage limit or a technical fault that prevents it from continuing is logged and repeated from the start |
| Failed runs | A run in which the agent fails to finish the project is a result; it is kept and not repeated |

The blocks have a practical advantage.
If the time ends early, the blocks already complete still hold the same number of runs for every condition.

For each run, the record holds the condition, the versions, the model, the start time, the logs, the code produced and every metric.

## Analysis and decision guide

### Comparison of results

The analysis is fixed in the protocol, before the comparison runs.

1. **Description.** For each condition and metric, the median and the spread are reported, and every run is shown in the charts.
2. **Tests.** For each primary metric, every pair of conditions is compared with the Mann-Whitney test, in its exact two-sided form, with the Holm correction for the number of pairs.
3. **Size of the difference.** Each comparison comes with an effect size and an interval, because a significant difference may still be too small to matter.
4. **Explanation.** The secondary metrics and the logs are used to understand why the conditions differ.

These tests do not assume a normal distribution, which suits few runs [@wohlinExperimentationSoftwareEngineering2012].
Each primary metric is corrected on its own, because each one answers a separate question.
A result that is not significant is reported as "no difference detected", never as "no difference".

Cost and quality are then read together.
An approach that costs less and passes more tests than another is clearly better under these conditions.
When one costs more and also passes more tests, the result is a trade-off, and the guide describes it as such.

### Decision guide

The decision guide answers the last sub-question: which approach to use in which situation.
It combines the results of the experiment with the comparative framework.
Each recommendation has four parts: the situation, the approach, the reason and the strength of the evidence.

: Strength of the evidence behind each recommendation {#tbl:evidence}

| Level | Source of the recommendation |
|---|---|
| Tested | A difference found in the experiment, for projects similar to the reference project |
| Observed | A pattern in the secondary metrics or in the logs, not tested |
| From the literature | A finding of the review or of the tools' documentation, not tested here |

The guide is limited to the conditions tested: one project, one agent and one model.
It does not claim that an approach is the best in general.
If the experiment finds no difference, the guide says so, and cost and fit with the team become the reasons to choose.

### How the design applies the principles of the review

The review ended its third question with nine design principles.
The table below shows where each one is applied.

: Design principles of the review and their use in this design {#tbl:principles-applied}

| Principle | Application |
|---|---|
| 1. Project and tasks frozen, with new work and changes | Reference project that starts empty, grows and changes; frozen after the pilot |
| 2. Baseline without a specification | Fourth condition, with the same feature descriptions |
| 3. Agent, model and versions fixed | One agent and one model for every condition |
| 4. Hidden tests and static measures | Primary quality metric and static analysis |
| 5. Repetition sized by a pilot | 10, 8 or 5 runs; fewer approaches before fewer runs |
| 6. Analysis specified in advance | Tests, correction and random order fixed in the protocol |
| 7. Rules for human intervention | Unattended runs, answers written in advance, requests counted |
| 8. Pilot of the difficulty; cost and quality on the same runs | Second question of the pilot; all metrics come from each run |
| 9. Isolated runs | New folder, tests outside the workspace, no web search, logs checked |

One part of the sixth principle is not followed.
The review recommends a paired design, in which every approach does the same set of many tasks.
Here there is a single project, so the runs of two conditions cannot be matched one to one, and they are compared as independent groups.

The threats that remain, and how each one is reduced, are listed in the research method chapter.
