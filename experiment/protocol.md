# Experiment protocol

Skeleton only. To be completed after the state of the art.

## Decisions of 16 December 2026 (author; to be detailed before the freeze)

- One agent, one model and fixed versions for every approach in the comparison. A second pair with a local model only if the budget allows.
- Approaches tied to their own agent (Kiro) are characterised but not run.
- Three approaches plus the baseline. Runs per condition: target 10, acceptable 8, minimum 5. If the budget falls short, drop one approach first, then reduce runs.
- Planned agent: Claude Code. At least one approach is spec-first and one spec-anchored.
- Baseline: the same feature descriptions as plain prompts, with no SDD tool, specification files or prescribed phases.
- The pilot runs the baseline and one SDD approach; pilot runs are excluded from the results. The same cuts apply if time, not only budget, falls short.
- Money is estimated from public API prices; wall-clock time excludes waits for usage limits.
- To decide before the freeze: which approach is dropped first, and one primary cost and one primary quality metric.
- 8 to 10 features delivered in sequence; one or two of them change earlier requirements. Same text, order and moment for every approach; results reported before and after the changes.
- Unattended runs: review points and questions get the same scripted answers in every approach and run; each request is counted.

## Variables

- **Approach (independent):** baseline without a spec, GitHub Spec Kit, OpenSpec, Kiro, BMAD, Tessl, AGENTS.md.
- **Agent and model (independent, TBD):** each run fixes one agent + model; never assume a specific one.
- **Reference project (controlled):** the same clean copy of `experiment/reference-project/` for every run.

## Isolation

Runs happen **outside this repository**, in a fresh temporary folder created from a clean copy of the reference project,
so that this repo's CLAUDE.md, course materials and notes never enter the agent's context. Only results come back.

## Recorded per run (`experiment/results/`)

Approach and tool version, agent and version, model, date, run id, metrics (TBD), token usage, cost, logs.
