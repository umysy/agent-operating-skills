import json
import subprocess
import sys
import tempfile
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "route.py"


def route(task: str) -> dict:
    task_file = tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False)
    try:
        task_file.write(task)
        task_file.flush()
        task_file.close()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--task-file", task_file.name, "--json"],
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=True,
        )
    finally:
        try:
            os.unlink(task_file.name)
        except FileNotFoundError:
            pass
    return json.loads(result.stdout)


def route_stdin(task: str) -> dict:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--json"],
        input=task.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    return json.loads(result.stdout.decode("utf-8"))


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


def test_utf8_stdin_routes_chinese_requests():
    data = route_stdin("\u6e05\u7406\u9879\u76ee\u91cc\u5197\u957f\u7684\u89c4\u5219\u6587\u6863")
    assert data["route"] == "rule-pruning"
    assert data["selected"][:2] == ["no-prose", "writing-for-agents"]


def test_utf8_stdin_routes_chinese_skill_authoring():
    data = route_stdin("\u5e2e\u6211\u521b\u5efa\u4e00\u4e2a\u65b0\u7684 skill \u6765\u5ba1\u6838 agent instructions")
    assert data["route"] == "skill-authoring"
    assert data["selected"] == ["skill-craft", "writing-for-agents"]


def test_handoff_contains_real_skill_paths():
    task_file = ROOT / "tests" / "handoff-task.txt"
    task_file.write_text("benchmark this slow endpoint", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--handoff", "--task-file", str(task_file)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "benchmark-checklist" in result.stdout
    assert "SKILL.md" in result.stdout
