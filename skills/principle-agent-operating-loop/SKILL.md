---
name: principle-agent-operating-loop
description: Apply a goal-aligned, evidence-led operating loop when directing an agent through ambiguous or consequential work.
disable-model-invocation: true
---

# Agent operating loop

Treat the agent as an autonomous executor. The human sets the outcome, expands the design space, chooses among meaningful alternatives, and accepts evidence. The agent explores and implements. Architecture and automated checks constrain recurring errors.

## Align the goal

- Restate the current goal in plain language at kickoff and at milestones.
- When a wish is vague, teach the relevant domain terms and offer the useful choices before rewriting the requirement.
- State the outcome, constraints, affected paths, and acceptance evidence. Leave implementation details open unless order is part of the requirement.
- Set an ambitious root-cause bar. Do not accept a workaround that leaves the shared cause or sibling paths broken.
- Done when the goal is recognizable in plain language, important choices are explicit, and the acceptance evidence is named.

## Delegate the work

- Let the agent choose the implementation path within the stated outcome and constraints.
- Do not prescribe every command or intermediate edit. Intervene at goal changes, design choices, blocked decisions, and acceptance.
- When several designs are plausible, ask for comparable working alternatives and the same evidence for each.
- Done when the agent has a bounded task and can proceed without hand-held sequencing.

## Prove the result

- Run the real artifact or workflow. Treat a verbal claim as unverified.
- Match evidence to the claim. Use recordings for motion or timing, screenshots for static state, logs or tests for behavior, and same-workload benchmarks for performance.
- Recheck the original failure and other paths that share its cause.
- Report what was exercised, what the evidence showed, and what remains uncertain.
- Done when the acceptance evidence passes for every affected path.

## Move rules into stronger controls

When the agent repeats a mistake, repair the highest effective layer first:

1. Change the architecture so the failure is difficult or impossible to express.
2. Encode invariants in types, linters, scripts, or automated tests.
3. Add an executable workflow check and run it against the real artifact.
4. Add a concise prose rule for judgment the stronger layers cannot encode.
5. Use manual inspection only where automation cannot decide.

Before deleting a prose rule, confirm that its replacement check exists and passes. For disputed prose, compare fresh-context runs with and without the rule while holding the model, settings, prompt, and starting state fixed. Delete rules that do not change the result. Mark inconclusive comparisons as unresolved.

Done when recurring failures are addressed at the highest applicable layer and retained prose changes a decision.

## Keep context lean

- Keep always-loaded instruction files limited to repo-wide invariants needed on every task.
- Put task procedures in user-invoked skills, subsystem rules in scoped instruction files, and branch-specific detail behind on-demand references.
- Keep one source of truth. Remove stale, duplicate, derivable, code-enforceable, and no-op instructions.
- Done when each retained instruction has a unique decision, a narrow scope, and a checkable reason to exist.
