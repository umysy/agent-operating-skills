#!/usr/bin/env python3
"""Discover installed skills and produce an explainable route plan."""
from __future__ import annotations
import argparse, json, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = [ROOT / "integrations" / "matt" / "catalog.yaml", ROOT / "integrations" / "peteto" / "catalog.yaml"]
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
            roots.extend([base / ".codex" / "skills", base / ".gemini" / "config" / "skills", base / ".claude" / "skills"])
    roots.append(ROOT / "skills")
    return list(dict.fromkeys(roots))


def installed() -> set[str]:
    found: set[str] = set()
    for root in skill_roots():
        if not root.exists():
            continue
        for item in root.iterdir():
            if item.is_dir() and (item / "SKILL.md").exists():
                found.add(item.name)
    return found


def explicit_skill(task: str, known: set[str]) -> str | None:
    for name in sorted(known, key=len, reverse=True):
        if re.search(rf"(?:\$|/|\b){re.escape(name)}\b", task, re.I):
            return name
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="*", help="user request")
    parser.add_argument("--task-file", type=Path, help="UTF-8 file containing the user request")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.task_file:
        task = args.task_file.read_text(encoding="utf-8")
    else:
        task = " ".join(args.task)
    found = installed()
    matt = catalog_names(CATALOGS[0])
    peteto = catalog_names(CATALOGS[1])
    rules = json.loads(ROUTES.read_text(encoding="utf-8"))["rules"]
    explicit = explicit_skill(task, found | matt | peteto)
    matched = next((r for r in rules if any(p.lower() in task.lower() for p in r["patterns"])), None)
    if explicit:
        selected = [explicit]
        route_id = "explicit"
        fallback = []
    elif matched:
        selected = [n for n in matched["preferred"] if n in found]
        fallback = [n for n in matched["fallback"] if n not in found]
        route_id = matched["id"]
    else:
        selected, fallback, route_id = [], [], "unclassified"
    status = lambda names: "complete" if names and names <= found else ("partial" if names & found else "missing")
    matt_selected = [n for n in selected if n in matt]
    peteto_selected = [n for n in selected if n in peteto]
    result = {
        "task": task, "route": route_id, "explicit_skill": explicit,
        "selected": selected, "fallback": fallback,
        "selected_sources": {"matt": matt_selected, "peteto": peteto_selected, "local": [n for n in selected if n not in matt and n not in peteto]},
        "libraries": {"matt": {"status": status(matt), "installed": sorted(matt & found), "missing": sorted(matt - found)},
                      "peteto": {"status": status(peteto), "installed": sorted(peteto & found), "missing": sorted(peteto - found)}},
        "next": [f"/{n}" for n in (selected or fallback)]
    }
    if args.json:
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
