# agent-operating-skills

A standalone, user-invoked integration layer for routing agent work across Matt-inspired skills, Peteto/pstack skills, project-local skills, and local fallbacks.

It does not require either external library. When one is missing or partial, the entry skill reports the gap, shows the installation route, and lets the user choose installation or a local fallback.

## Entry point

```text
/agent-operating-system <describe the task>
```

Use `/skill-craft` directly when the task is specifically about creating, revising, or auditing a skill.

## Routing policy

1. An explicitly named skill wins.
2. An installed specialist wins over a duplicate fallback.
3. Missing Matt or Peteto libraries are reported before work starts.
4. Fallbacks are used only after the user chooses to continue.
5. Skill-authoring guidance is loaded only for skill-authoring tasks.

## Installation

- Matt skills: run `/setup-matt-pocock-skills` when available.
- Peteto skills: run `/setup-pstack` when available.
- For other harnesses, follow the installation instructions in [`integrations/matt/install.md`](integrations/matt/install.md) and [`integrations/peteto/install.md`](integrations/peteto/install.md).

The [`skills/skill-craft`](skills/skill-craft) directory remains independently usable.
