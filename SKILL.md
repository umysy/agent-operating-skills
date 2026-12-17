---
name: agent-operating-system
description: Discover and route a user request across installed agent skills and optional Matt or Peteto libraries.
---

## Route a request\n\nRun `python scripts/route.py "<user request>" --json` to produce the route plan before handing off. Treat the JSON as a plan, not proof that a skill was executed.

- Respect an explicitly named skill. Do not add unrelated workflow steps.
- Classify the request as skill help, skill authoring, or ordinary work.
- Inspect the current skill inventory and match the request to the narrowest installed specialist.
- Use `skill-craft` only for creating, revising, auditing, or pruning a skill or agent instruction file.
- Prefer project-local skills, then installed Matt or Peteto skills, then a local fallback only when the user accepts it.
- Done when the route, selected skill, and acceptance evidence are clear.

## Check optional libraries

- Detect Matt and Peteto by their catalog entry points and representative files, then report each as complete, partial, or missing.
- If either library is partial or missing and would materially improve the task, tell the user what is absent and show the complete installation command or adapter instructions before proceeding.
- Ask whether to install the library or continue with the local fallback. Never silently claim that an external skill is available.
- Do not copy external skill bodies into this repository. Catalogs describe capabilities and installation only.
- Done when the user can see every missing dependency and has chosen installation or fallback.

## Handoff and verify

- Read `selected`, `fallback`, and library status from the route plan. Use the platform's native skill invocation mechanism for each selected skill in order. If a selected skill is missing, show its install command and stop for user choice. Only use `fallback` after explicit user approval.
- Preserve the selected skill's own workflow and acceptance criteria. This entry point coordinates rather than reimplements them.
- After a routed workflow, report the selected skills, fallback decisions, evidence collected, and unresolved gaps.
- Done when the routed skill has returned its result and the handoff report distinguishes verified facts from unverified claims.

