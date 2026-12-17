import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "route.py"


def route(task: str) -> dict:
    task_file = ROOT / "tests" / "task.txt"
    task_file.write_text(task, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--task-file", str(task_file), "--json"],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    return json.loads(result.stdout)


def test_explicit_skill_wins():
    data = route("Use $skill-craft to audit this SKILL.md")
    assert data["route"] == "explicit"
    assert data["selected"] == ["skill-craft"]


def test_bug_route_selects_installed_skills():
    data = route("Investigate this bug and add a regression test")
    assert data["route"] == "bug-fix"
    assert data["selected"][:3] == ["diagnosing-bugs", "correct", "poteto-tdd"]


def test_skill_authoring_route():
    data = route("Create a new skill to audit agent instructions")
    assert data["route"] == "skill-authoring"
    assert data["selected"] == ["skill-craft", "writing-for-agents"]


def test_rule_pruning_route():
    data = route("Prune bloated instruction rules")
    assert data["route"] == "rule-pruning"
    assert data["selected"][:2] == ["no-prose", "writing-for-agents"]


def test_in_progress_entries_do_not_make_matt_complete():
    data = route("benchmark this endpoint")
    assert data["libraries"]["matt"]["status"] == "complete"
