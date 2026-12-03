# Appendix A. Search strings

This appendix gives the full search of the review, summarised in the State of the art chapter.
The strings are built from five blocks of concepts.
Synonyms are joined with OR inside a block, and blocks are joined with AND.

: Concept blocks of the search {#tbl:blocks}

| Block | Concept | Terms |
|---|---|---|
| A1 | Spec-Driven Development | "spec-driven", "specification-driven", "spec-first", "spec kit", OpenSpec, BMAD, Kiro |
| A2 | Related context mechanisms | "AGENTS.md", "context file\*", "repository-level context", "instruction file\*", "rules file\*", "agent manifest\*" |
| B | Coding agents | "coding agent\*", "AI coding agent\*", "software engineering agent\*", "agentic coding", "agentic software", "AI coding assistant\*"; "LLM-based agent\*" or "autonomous agent\*" only together with "software engineering", "software development" or "code generation" |
| C | Comparative evaluation | benchmark\*, "empirical stud\*", "controlled experiment\*", "comparative evaluation", "comparative study" |
| D | Cost, quality and effort metrics | "token usage", "token consumption", "inference cost", "API cost", "pass@k", "resolve rate", "task success", "functional correctness", "code quality", maintainability, "technical debt", "human effort", "developer effort", "human intervention" |

Two strings combine the blocks.
S1, (A1 OR A2) AND B, finds SDD and context-mechanism studies with coding agents.
S2, B AND (C OR D), finds evaluations of coding agents.

Some terms were left out on purpose:

- "specification" alone, because it retrieves formal-methods work outside the scope;
- bare "cost", "quality" and "accuracy", because they appear in too many abstracts;
- agent product names such as Claude Code, Cursor or Copilot, and vendor file names such as CLAUDE.md, to avoid favouring any vendor. AGENTS.md is kept as an open convention shared by several vendors.

The logic is the same in every database; only the syntax changes.
Where a database does not accept wildcards inside phrases, each form is written out.
All searches were run on 18 November 2026.

: Records returned by each database on 18 November 2026 {#tbl:search-runs}

| Database | Fields searched | S1 | S2 | Total |
|---|---|---|---|---|
| arXiv (API) | Title and abstract | 57 | 1548 | 1605 |
| IEEE Xplore | All metadata (Command Search) | 10 | 157 | 167 |
| Web of Science (Core Collection) | Topic: title, abstract, keywords | 5 | 128 | 133 |
| ACM Guide to Computing Literature | Title, abstract, keywords | 10 | 216 | 226 |
| Total | | 82 | 2049 | 2131 |

## IEEE Xplore

The date filter, 2023 to 2026, was set in the results page.

S1:

```
("spec-driven" OR "specification-driven" OR "spec-first" OR "spec kit" OR openspec OR bmad OR kiro OR "AGENTS.md" OR "context file*" OR "repository-level context" OR "instruction file*" OR "rules file*" OR "agent manifest*") AND ("coding agent*" OR "AI coding agent*" OR "software engineering agent*" OR "agentic coding" OR "agentic software" OR "AI coding assistant*" OR (("LLM-based agent*" OR "autonomous agent*") AND ("software engineering" OR "software development" OR "code generation")))
```

S2:

```
("coding agent*" OR "AI coding agent*" OR "software engineering agent*" OR "agentic coding" OR "agentic software" OR "AI coding assistant*" OR (("LLM-based agent*" OR "autonomous agent*") AND ("software engineering" OR "software development" OR "code generation"))) AND (benchmark* OR "empirical stud*" OR "controlled experiment*" OR "comparative evaluation" OR "comparative study" OR "token usage" OR "token consumption" OR "inference cost" OR "API cost" OR "pass@k" OR "resolve rate" OR "task success" OR "functional correctness" OR "code quality" OR maintainability OR "technical debt" OR "human effort" OR "developer effort" OR "human intervention")
```

## Web of Science

S1:

```
TS=(("spec-driven" OR "specification-driven" OR "spec-first" OR "spec kit" OR openspec OR bmad OR kiro OR "AGENTS.md" OR "context file*" OR "repository-level context" OR "instruction file*" OR "rules file*" OR "agent manifest*") AND ("coding agent*" OR "AI coding agent*" OR "software engineering agent*" OR "agentic coding" OR "agentic software" OR "AI coding assistant*" OR (("LLM-based agent*" OR "autonomous agent*") AND ("software engineering" OR "software development" OR "code generation")))) AND PY=(2023-2026)
```

S2:

```
TS=(("coding agent*" OR "AI coding agent*" OR "software engineering agent*" OR "agentic coding" OR "agentic software" OR "AI coding assistant*" OR (("LLM-based agent*" OR "autonomous agent*") AND ("software engineering" OR "software development" OR "code generation"))) AND (benchmark* OR "empirical stud*" OR "controlled experiment*" OR "comparative evaluation" OR "comparative study" OR "token usage" OR "token consumption" OR "inference cost" OR "API cost" OR "pass@k" OR "resolve rate" OR "task success" OR "functional correctness" OR "code quality" OR maintainability OR "technical debt" OR "human effort" OR "developer effort" OR "human intervention")) AND PY=(2023-2026)
```

## ACM Digital Library

The date filter, 2023 to 2026, was set in the results page.

S1:

```
(Title:("spec-driven" OR "specification-driven" OR "spec-first" OR "spec kit" OR "openspec" OR "bmad" OR "kiro" OR "AGENTS.md" OR "context file" OR "context files" OR "repository-level context" OR "instruction file" OR "instruction files" OR "rules file" OR "rules files" OR "agent manifest" OR "agent manifests") OR Abstract:("spec-driven" OR "specification-driven" OR "spec-first" OR "spec kit" OR "openspec" OR "bmad" OR "kiro" OR "AGENTS.md" OR "context file" OR "context files" OR "repository-level context" OR "instruction file" OR "instruction files" OR "rules file" OR "rules files" OR "agent manifest" OR "agent manifests") OR Keyword:("spec-driven" OR "specification-driven" OR "spec-first" OR "spec kit" OR "openspec" OR "bmad" OR "kiro" OR "AGENTS.md" OR "context file" OR "context files" OR "repository-level context" OR "instruction file" OR "instruction files" OR "rules file" OR "rules files" OR "agent manifest" OR "agent manifests")) AND (Title:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR Abstract:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR Keyword:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR ((Title:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents") OR Abstract:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents") OR Keyword:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents")) AND (Title:("software engineering" OR "software development" OR "code generation") OR Abstract:("software engineering" OR "software development" OR "code generation") OR Keyword:("software engineering" OR "software development" OR "code generation"))))
```

S2:

```
(Title:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR Abstract:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR Keyword:("coding agent" OR "coding agents" OR "AI coding agent" OR "AI coding agents" OR "software engineering agent" OR "software engineering agents" OR "agentic coding" OR "agentic software" OR "AI coding assistant" OR "AI coding assistants") OR ((Title:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents") OR Abstract:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents") OR Keyword:("LLM-based agent" OR "LLM-based agents" OR "autonomous agent" OR "autonomous agents")) AND (Title:("software engineering" OR "software development" OR "code generation") OR Abstract:("software engineering" OR "software development" OR "code generation") OR Keyword:("software engineering" OR "software development" OR "code generation")))) AND (Title:("benchmark" OR "benchmarks" OR "benchmarking" OR "empirical study" OR "empirical studies" OR "controlled experiment" OR "controlled experiments" OR "comparative evaluation" OR "comparative study" OR "token usage" OR "token consumption" OR "inference cost" OR "API cost" OR "pass@k" OR "resolve rate" OR "task success" OR "functional correctness" OR "code quality" OR "maintainability" OR "technical debt" OR "human effort" OR "developer effort" OR "human intervention") OR Abstract:("benchmark" OR "benchmarks" OR "benchmarking" OR "empirical study" OR "empirical studies" OR "controlled experiment" OR "controlled experiments" OR "comparative evaluation" OR "comparative study" OR "token usage" OR "token consumption" OR "inference cost" OR "API cost" OR "pass@k" OR "resolve rate" OR "task success" OR "functional correctness" OR "code quality" OR "maintainability" OR "technical debt" OR "human effort" OR "developer effort" OR "human intervention") OR Keyword:("benchmark" OR "benchmarks" OR "benchmarking" OR "empirical study" OR "empirical studies" OR "controlled experiment" OR "controlled experiments" OR "comparative evaluation" OR "comparative study" OR "token usage" OR "token consumption" OR "inference cost" OR "API cost" OR "pass@k" OR "resolve rate" OR "task success" OR "functional correctness" OR "code quality" OR "maintainability" OR "technical debt" OR "human effort" OR "developer effort" OR "human intervention"))
```

## arXiv

The arXiv web search has no nested Boolean operators, so the arXiv API was used, with one query per string.

S1:

```
((ti:"spec-driven" OR abs:"spec-driven" OR ti:"specification-driven" OR abs:"specification-driven" OR ti:"spec-first" OR abs:"spec-first" OR ti:"spec kit" OR abs:"spec kit" OR ti:"openspec" OR abs:"openspec" OR ti:"bmad" OR abs:"bmad" OR ti:"kiro" OR abs:"kiro" OR ti:"AGENTS.md" OR abs:"AGENTS.md" OR ti:"context file" OR abs:"context file" OR ti:"context files" OR abs:"context files" OR ti:"repository-level context" OR abs:"repository-level context" OR ti:"instruction file" OR abs:"instruction file" OR ti:"instruction files" OR abs:"instruction files" OR ti:"rules file" OR abs:"rules file" OR ti:"rules files" OR abs:"rules files" OR ti:"agent manifest" OR abs:"agent manifest" OR ti:"agent manifests" OR abs:"agent manifests") AND (ti:"coding agent" OR abs:"coding agent" OR ti:"coding agents" OR abs:"coding agents" OR ti:"AI coding agent" OR abs:"AI coding agent" OR ti:"AI coding agents" OR abs:"AI coding agents" OR ti:"software engineering agent" OR abs:"software engineering agent" OR ti:"software engineering agents" OR abs:"software engineering agents" OR ti:"agentic coding" OR abs:"agentic coding" OR ti:"agentic software" OR abs:"agentic software" OR ti:"AI coding assistant" OR abs:"AI coding assistant" OR ti:"AI coding assistants" OR abs:"AI coding assistants" OR ((ti:"LLM-based agent" OR abs:"LLM-based agent" OR ti:"LLM-based agents" OR abs:"LLM-based agents" OR ti:"autonomous agent" OR abs:"autonomous agent" OR ti:"autonomous agents" OR abs:"autonomous agents") AND (ti:"software engineering" OR abs:"software engineering" OR ti:"software development" OR abs:"software development" OR ti:"code generation" OR abs:"code generation")))) AND submittedDate:[202301010000 TO 202612312359]
```

S2:

```
((ti:"coding agent" OR abs:"coding agent" OR ti:"coding agents" OR abs:"coding agents" OR ti:"AI coding agent" OR abs:"AI coding agent" OR ti:"AI coding agents" OR abs:"AI coding agents" OR ti:"software engineering agent" OR abs:"software engineering agent" OR ti:"software engineering agents" OR abs:"software engineering agents" OR ti:"agentic coding" OR abs:"agentic coding" OR ti:"agentic software" OR abs:"agentic software" OR ti:"AI coding assistant" OR abs:"AI coding assistant" OR ti:"AI coding assistants" OR abs:"AI coding assistants" OR ((ti:"LLM-based agent" OR abs:"LLM-based agent" OR ti:"LLM-based agents" OR abs:"LLM-based agents" OR ti:"autonomous agent" OR abs:"autonomous agent" OR ti:"autonomous agents" OR abs:"autonomous agents") AND (ti:"software engineering" OR abs:"software engineering" OR ti:"software development" OR abs:"software development" OR ti:"code generation" OR abs:"code generation"))) AND (ti:"benchmark" OR abs:"benchmark" OR ti:"benchmarks" OR abs:"benchmarks" OR ti:"benchmarking" OR abs:"benchmarking" OR ti:"empirical study" OR abs:"empirical study" OR ti:"empirical studies" OR abs:"empirical studies" OR ti:"controlled experiment" OR abs:"controlled experiment" OR ti:"controlled experiments" OR abs:"controlled experiments" OR ti:"comparative evaluation" OR abs:"comparative evaluation" OR ti:"comparative study" OR abs:"comparative study" OR ti:"token usage" OR abs:"token usage" OR ti:"token consumption" OR abs:"token consumption" OR ti:"inference cost" OR abs:"inference cost" OR ti:"API cost" OR abs:"API cost" OR ti:"pass@k" OR abs:"pass@k" OR ti:"resolve rate" OR abs:"resolve rate" OR ti:"task success" OR abs:"task success" OR ti:"functional correctness" OR abs:"functional correctness" OR ti:"code quality" OR abs:"code quality" OR ti:"maintainability" OR abs:"maintainability" OR ti:"technical debt" OR abs:"technical debt" OR ti:"human effort" OR abs:"human effort" OR ti:"developer effort" OR abs:"developer effort" OR ti:"human intervention" OR abs:"human intervention")) AND submittedDate:[202301010000 TO 202612312359]
```

# Appendix B. Quality checklist

Every included study was assessed with the checklist below.
Quality does not exclude a study; it weighs the evidence in the synthesis.

Each question is answered Yes (1), Partly (0.5), No (0), or N/A when it does not apply.
When a study does not give enough information to answer, the answer is No: what is not reported is not counted.
The score is the points divided by the number of applicable questions, so conceptual and empirical studies can be compared.
It is always reported with that number, for example 0.67 (6), because a score on few questions says less.

: Quality checklist for primary and conceptual studies {#tbl:quality}

| Block | Question | Applies to |
|---|---|---|
| Design | Q1. Are the aims or research questions of the study clear? | All |
| | Q2. Is the method described in enough detail to be replicated? | All |
| | Q3. Are the agent, model and tool versions identified? | Empirical |
| | Q4. Are the tasks, project or benchmark described and available? | Empirical |
| Evaluation | Q5. Is effectiveness measured against an independent criterion (acceptance tests, ground truth, expert review), not only the authors' judgement? | Empirical |
| | Q6. Are the metrics defined, and do they cover both cost and quality? | Empirical |
| | Q7. Is there a baseline or an alternative evaluated under the same conditions? | Empirical |
| | Q8. Is variability handled (repetitions, statistical analysis of differences)? | Empirical |
| | Q9. Do the conclusions follow from the results, including negative or mixed ones? | All |
| Credibility | Q10. Are threats to validity and limitations discussed? | All |
| | Q11. Was it peer-reviewed? | All |
| | Q12. Are the authors independent of the vendor of the tool evaluated? | All |
| Feasibility | Q13. Is the proposed approach feasible in practice: are its requirements stated and within reach of a typical development team? | Conceptual studies and studies that propose an approach |

Three rules make the answers consistent:

- Q12 counts an author who created an evaluated approach as its vendor, and is Partly when this applies to only some of the approaches.
- Q13 measures practical feasibility, not rigour: an approach that needs very costly compute is of little use to the teams the decision guide addresses.
- A study counts as a review only when it describes its search; otherwise it is assessed as a conceptual study.

Reviews that describe their search were assessed with the four DARE criteria instead [@kitchenhamGuidelinesPerformingSystematic2007].

: DARE criteria for reviews {#tbl:dare}

| Criterion | Yes | Partly | No |
|---|---|---|---|
| DARE1. Are the inclusion and exclusion criteria described and appropriate? | Described and appropriate | Described vaguely | Not described |
| DARE2. Is the search likely to have covered all relevant studies? | Several databases plus snowballing or manual search | One or two databases | Sources not stated |
| DARE3. Was the quality of the included studies assessed? | Explicit criteria | Implicit assessment | Not assessed |
| DARE4. Are the data of the included studies described? | Each study described | Aggregate summary only | Not described |

# Appendix C. Data extraction form

Data were extracted with one form per study.
Every field answers a review question, and fields that do not apply are marked N/A.
The form was piloted on three studies before the protocol was frozen.

: Data extraction form {#tbl:extraction}

| Group | Fields | Serves |
|---|---|---|
| Identification | Reference; year; publication type (journal, conference, workshop, preprint); author affiliation; main and secondary nature of the study (evaluates, compares, proposes an approach, proposes an evaluation method, conceptual, review) | All questions; quality |
| Approach | Name and version; artefacts prescribed; phases of the flow; human review points; parts exercised in the study (full workflow, specification format only, single artefact, or not run); SDD level, with the authors' own wording | RQ1 |
| Context of application | Task type (new project or existing code base); size; domain; team profile | Decision guide (O5) |
| Measurement | Cost metrics (tokens, time, money); functional quality metrics; internal quality metrics; human effort metrics; other outcome metrics; how they are collected (automatic or manual) | RQ2 |
| Evaluation of each configuration | One entry per configuration (approach or baseline, with one agent and one model), judged on its own: success criterion, metric values, a quality verdict and a cost verdict | RQ4 |
| Comparison: design | Project or tasks; configurations compared; baseline; what is held constant (agent, model, operator, briefing); acceptance tests; repetitions; rules for human intervention | RQ3 |
| Comparison: result | Which configuration is better, on which dimension, by how much, and whether the difference is significant | RQ4 |
| Comparison: did the method work | Whether it distinguished the configurations; whether it was repeatable; limitations of the comparison method stated by the authors | RQ3 |
| Conclusions | Limitations and gaps stated by the authors | RQ4 |
| Notes | Reporting inconsistencies, with the source of each value used; data or replication package; pre-registration; programming language | Quality |
| Quality | Q1 to Q13 score, or DARE for reviews (Appendix B) | Synthesis |

A verdict of quality or cost is recorded only when the authors state a success criterion; otherwise the values are kept without a verdict.
The tools and agents that each approach supports are not extracted from studies: they come from the documentation of each tool, in the dissertation.
