---
name: skill-craft
description: Create, revise, or prune a skill, AGENTS.md/CLAUDE.md, or agent workflow.
disable-model-invocation: true
---

## 1. Align
- Restate the goal in plain language at kickoff and each milestone.
- Inspect the target, sibling skills, repository facts, and available checks before drafting.
- When a goal is vague, teach a concrete domain term first, then rewrite the requirement with the chosen term.
- State outcomes and constraints. Leave implementation open unless sequence matters.
- Done when the artifact, scope, invocation mode, and acceptance evidence are explicit.

## 2. Keep Rules in the Narrowest Layer
- Keep root `AGENTS.md`/`CLAUDE.md` to repo-wide invariants needed on every task.
- Put task-specific procedures in a skill, and subsystem rules in a scoped instruction file or linked reference.
- Read live facts from authoritative sources such as the file tree, `package.json`, or `--help`.
- Fix recurring failures at the highest applicable layer: architecture, types/linters/tests, empirical checks, concise prose, then manual inspection.
- Confirm the higher-layer check exists and passes before deleting its prose rule.
- Done when each remaining rule is non-derivable, unenforceable in code, and assigned to the narrowest scope.

## 3. Write Tight
- Default new skills to `disable-model-invocation: true` with a one-line human description. Omit it only when autonomous invocation is required, then describe only distinct trigger branches.
- Keep shared steps inline. Put branch-only detail behind a pointer naming its trigger and target file.
- State desired behavior directly. Pair any hard prohibition with the permitted next action.
- Use established terms once instead of repeating explanations. Define unfamiliar terms where they first appear.
- If later steps cause premature completion, use a real context boundary such as a fresh session or subagent.
- Done when frontmatter is valid, the name matches its directory, every pointer resolves, and each step has a checkable criterion.

## 4. Verify and Prune
- Exercise the real artifact. Check frontmatter, paths, referenced scripts, and a representative dry run. Test non-matching prompts when autonomous invocation is enabled.
- Delete stale, duplicate, code-enforceable, and no-op lines. Keep one source of truth.
- For disputed prose, compare fresh-context runs with and without the rule while holding model, prompt, settings, and starting state fixed. If isolated comparison is unavailable, mark the rule unresolved instead of guessing.
- Done when checks and dry runs pass, root instruction files contain no task-only workflow, and every retained line changes a decision.
