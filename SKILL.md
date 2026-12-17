---
name: agent-operating-system
description: Discover and route a user request across installed agent skills and optional Matt or Peteto libraries.
---

## Route a request

1. Run `python scripts/route.py --json "<request>"` or pipe the request as UTF-8 through standard input.
2. For a direct handoff, run `python scripts/route.py --handoff --task-file request.txt`.
3. Treat the result as a plan until the selected Skill file is loaded.
4. Respect an explicitly named Skill and do not add unrelated workflow steps.
5. Use `skill-craft` only for creating, revising, auditing, or pruning a Skill or agent instruction file.
6. Prefer project-local Skills, then installed Matt or Peteto Skills, then a local fallback only after user approval.

## Check optional libraries

- Detect Matt and Peteto by their catalog entries and installed `SKILL.md` files.
- Report each library as complete, partial, or missing before using a fallback.
- If a needed library is partial or missing, show its installation command and ask whether to install it or continue with fallback.
- Never claim that a missing Skill was called.

## Handoff and verify

- Load each selected path from the route plan in order. Use the platform's native Skill handoff when available.
- If native handoff is unavailable, show the generated handoff and exact `/skill-name` commands. Do not claim execution.
- Preserve selected Skills' own workflows and acceptance criteria.
- Report selected Skills, actual files loaded, evidence collected, fallback decisions, and unresolved gaps.
