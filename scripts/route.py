#!/usr/bin/env python3
"""Discover installed skills and produce an explainable routing or handoff plan."""
from __future__ import annotations
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = {
    "matt": ROOT / "integrations" / "matt" / "catalog.yaml",
    "peteto": ROOT / "integrations" / "peteto" / "catalog.yaml",
}
ROUTES = ROOT / "routes.json"


def catalog_names(path: Path) -> set[str]:
    if not path.exists():
        return set()
    names: set[str] = set()
    category = None
    for line in path.read_text(encoding="utf-8").splitlines():
        category_match = re.match(r"^  ([^:]+):$", line)
        if category_match:
            category = category_match.group(1)
        elif line.strip().startswith("- ") and category != "in-progress":
            names.add(line.strip()[2:])
    return names


def skill_roots() -> list[Path]:
    roots = [Path.cwd() / ".agents" / "skills", Path.cwd() / ".claude" / "skills"]
    for key in ("CODEX_HOME", "HOME", "USERPROFILE"):
        value = os.environ.get(key)
        if value:
            base = Path(value)
            roots.extend([
                base / ".codex" / "skills",
                base / ".gemini" / "config" / "skills",
                base / ".claude" / "skills",
            ])
    roots.append(ROOT / "skills")
    return list(dict.fromkeys(roots))


def installed() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for root in skill_roots():
        if not root.exists():
            continue
        for item in root.iterdir():
            skill_file = item / "SKILL.md"
            if item.is_dir() and skill_file.exists() and item.name not in found:
                found[item.name] = skill_file
    return found


def explicit_skill(task: str, known: set[str]) -> str | None:
    for name in sorted(known, key=len, reverse=True):
        if re.search(rf"(?:\$|/|\b){re.escape(name)}\b", task, re.I):
            return name
    return None


def read_task(args: argparse.Namespace) -> str:
    if args.task_file:
        return args.task_file.read_text(encoding="utf-8")
    if args.task:
        return " ".join(args.task)
    return sys.stdin.buffer.read().decode("utf-8").strip()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="*", help="user request; omit to read UTF-8 stdin")
    parser.add_argument("--task-file", type=Path, help="UTF-8 file containing the user request")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--handoff", action="store_true", help="emit a loadable execution handoff")
    args = parser.parse_args()
    task = read_task(args)
    found_paths = installed()
    found = set(found_paths)
    catalogs = {source: catalog_names(path) for source, path in CATALOGS.items()}
    rules = json.loads(ROUTES.read_text(encoding="utf-8"))["rules"]
    known = found | set().union(*catalogs.values())
    explicit = explicit_skill(task, known)
    matched = next((rule for rule in rules if any(pattern.casefold() in task.casefold() for pattern in rule["patterns"])), None)
    if explicit:
        selected, route_id, fallback = [explicit], "explicit", []
    elif matched:
        selected = [name for name in matched["preferred"] if name in found]
        fallback = [name for name in matched["fallback"] if name not in found]
        route_id = matched["id"]
    else:
        selected, fallback, route_id = [], [], "unclassified"
    def status(names: set[str]) -> str:
        return "complete" if names and names <= found else ("partial" if names & found else "missing")
    selected_sources = {
        source: [name for name in selected if name in names]
        for source, names in catalogs.items()
    }
    result = {
        "task": task,
        "route": route_id,
        "explicit_skill": explicit,
        "selected": selected,
        "fallback": fallback,
        "selected_sources": {
            **selected_sources,
            "local": [name for name in selected if not any(name in names for names in catalogs.values())],
        },
        "paths": {name: str(found_paths[name]) for name in selected if name in found_paths},
        "libraries": {
            source: {
                "status": status(names),
                "installed": sorted(names & found),
                "missing": sorted(names - found),
            }
            for source, names in catalogs.items()
        },
        "next": [f"/{name}" for name in (selected or fallback)],
    }
    if args.handoff:
        print("# Agent skill handoff")
        print(f"Route: {route_id}")
        print(f"User request: {task}")
        if not selected:
            print("No installed skill matched. Ask the user to clarify or approve a fallback.")
        else:
            print("Load and execute these skills in order:")
            for name in selected:
                path = found_paths.get(name)
                print(f"- `{name}`: `{path}`")
            print("Preserve each skill's workflow. Return evidence and unresolved gaps.")
    elif args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Route: {route_id}")
        print(f"Selected: {', '.join(selected) or 'none'}")
        print(f"Fallback after user approval: {', '.join(fallback) or 'none'}")
        for source, data in result["libraries"].items():
            print(f"{source}: {data['status']} ({len(data['installed'])} detected, {len(data['missing'])} missing)")
        print("Next: " + (" -> ".join(result["next"]) if result["next"] else "ask for clarification"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
