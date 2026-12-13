---
name: agent-operating-system
description: Route a user request to the best available agent skill and verify the result.
disable-model-invocation: true
---

## 1. Classify the request
- Respect an explicitly named skill and route to it directly.
- Route skill creation, revision, or auditing to `skill-craft`.
- Route ordinary engineering work to the best available specialist skill.
- Route questions about skills to help only. Do not start the task.
- Done when the request type, requested skill, and acceptance evidence are explicit.

## 2. Discover capabilities
- Inspect the available skills and classify Matt, Peteto, project-local, and local fallback capabilities.
- If the Matt or Peteto library is missing or partial, report that before work and show its complete installation route.
- Ask whether to install it or continue with the local fallback. Do not silently substitute a fallback.
- Prefer an installed specialist over a duplicate local implementation.
- Done when the selected route and every missing dependency are visible to the user.

## 3. Align and execute
- Restate the goal in plain language. When a vague goal has useful domain terms, teach the terms and rewrite the requirement after the user chooses.
- Give the agent the outcome, constraints, and evidence required. Leave implementation details open unless sequence matters.
- Use the platform's native skill invocation mechanism when available. Otherwise provide the exact next skill command instead of claiming automatic delegation.
- Do not load skill-authoring guidance for a task that only uses an existing skill.
- Done when the selected skill completes the requested work without unrelated workflow steps.

## 4. Verify and correct
- Run the real artifact or workflow and match evidence to the claim.
- Prefer architecture, types/linters/tests, and executable checks before adding prose rules.
- For design choices, compare practical alternatives. For disputed prose, use fixed-context comparison when available.
- Report what was verified, what remains uncertain, and which fallback or external skill was used.
- Done when the acceptance evidence passes and unresolved gaps are explicit.
