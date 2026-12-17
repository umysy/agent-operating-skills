# agent-operating-skills

A user-invoked integration layer for discovering and routing work across project-local skills, Matt Pocock skills, and Peteto/pstack skills.

It does not reimplement those libraries. It provides the missing integration layer:

- inventory and capability matching
- complete, partial, or missing installation status
- installation prompts before fallback
- project-local and external skill precedence
- platform-aware handoff
- one report of selected skills, evidence, and unresolved gaps

## Use

```text
/agent-operating-system <describe the task>
```

Use `/skill-craft` directly for creating, revising, auditing, or pruning a skill. Ordinary tasks should route to the existing specialist instead.

## Routing policy

1. An explicitly named skill wins.
2. A project-local specialist wins over an external duplicate.
3. An installed Matt or Peteto specialist wins over a local fallback.
4. Missing libraries are reported before fallback work begins.
5. Fallbacks run only after the user chooses to continue.
6. External skill bodies are never copied into this repository.

## Installation

- Matt skills: run `/setup-matt-pocock-skills` when available.
- Peteto skills: run `/setup-pstack` when available.
- Other harnesses: follow [`integrations/matt/install.md`](integrations/matt/install.md) and [`integrations/peteto/install.md`](integrations/peteto/install.md).

## Contents

- [`SKILL.md`](SKILL.md) is the user-invoked router.
- [`skills/skill-craft`](skills/skill-craft) is an independently usable local specialist.
- [`integrations/matt/catalog.yaml`](integrations/matt/catalog.yaml) and [`integrations/peteto/catalog.yaml`](integrations/peteto/catalog.yaml) describe optional libraries.

## Automatic routing

The router uses [`routes.json`](routes.json) and [`scripts/route.py`](scripts/route.py). The script scans project-local and global skill directories, detects explicit skill names, matches task patterns, reports Matt and Peteto completeness, and emits the next skill commands.

```text
python scripts/route.py "investigate this bug and add a regression test" --json
```

For non-ASCII requests on Windows, write UTF-8 text to a file and use `--task-file`:

```text
python scripts/route.py --task-file request.txt --json
```

The script does not claim to execute a skill. The entry Skill hands the plan to the harness's native skill mechanism, or gives the user the exact next command when native handoff is unavailable. Missing external libraries are reported before fallback use.

## Handoff

The router can emit a concrete handoff with the selected Skill files and their order:

```text
python scripts/route.py --handoff --task-file request.txt
```

For Chinese or other non-ASCII requests on Windows, pipe UTF-8 bytes or use `--task-file`. The router decodes both as UTF-8 and avoids the PowerShell code-page path.
