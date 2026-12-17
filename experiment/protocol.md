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
- Proposed approaches, to confirm at the selection (task 1.3.1): Spec Kit (spec-first), OpenSpec and BMAD (spec-anchored). BMAD is dropped first; Spec Kit and OpenSpec always stay, to keep the contrast. The cut is decided before the comparison runs and only on consumption, never on results. The pilot uses BMAD, expected to consume the most.
- Three primary metrics, tested statistically: (1) API-equivalent cost (tokens by class x public API prices fixed on one date); (2) run time, without waits for usage limits; (3) percentage of hidden acceptance tests passed at the end.
- Each primary metric is its own family of tests, corrected for the six pairs of conditions, so five runs remain the minimum. One correction across all three metrics (18 tests) would need at least six.
- Secondary metrics, reported without tests: tokens by class, requests for human intervention, all tests passed (yes/no), static analysis, regressions, results before and after the requirement changes.
- The pilot must avoid a ceiling: if every condition passes all tests, quality cannot be compared.
- All runs and all tests execute on the same machine, one run at a time, with no other heavy work. Its specifications (CPU, RAM, disk, GPU, OS, tool versions) are recorded before the pilot and do not change until the last run.
- The model runs on the provider's servers, so the same machine does not remove variation in time. Random, interleaved order spreads it, and the start time of each run is recorded.
- 8 to 10 features delivered in sequence; one or two of them change earlier requirements. Same text, order and moment for every approach; results reported before and after the changes.
- Unattended runs: review points and questions get the same scripted answers in every approach and run; each request is counted.

## Details confirmed on 17 December 2026 (author; text in `doc/chapters/05-proposed-solution.md`)

- Runs in blocks: one run of every condition per block, in random order.
- Pairs compared with the exact two-sided Mann-Whitney test, Holm correction per primary metric, effect size and interval.
- A run the agent fails to finish is a result and is kept; a run stopped by a usage limit or technical fault is repeated from the start.
- Web search disabled during runs; logs checked for access outside the workspace.
- No LLM judge, no subjective rubric, no cost per successful task.

## Variables

- **Approach (independent):** baseline without a spec, GitHub Spec Kit, OpenSpec, Kiro, BMAD, Tessl, AGENTS.md.
- **Agent and model (independent, TBD):** each run fixes one agent + model; never assume a specific one.
- **Reference project (controlled):** the same clean copy of `experiment/reference-project/` for every run.

## Isolation

Runs happen **outside this repository**, in a fresh temporary folder created from a clean copy of the reference project,
so that this repo's CLAUDE.md, course materials and notes never enter the agent's context. Only results come back.

## Recorded per run (`experiment/results/`)

Approach and tool version, agent and version, model, date, run id, metrics (TBD), token usage, cost, logs.
