from __future__ import annotations

import re
from pathlib import Path

from scripts import create_issues

REPO_ROOT = Path(__file__).resolve().parents[2]
PLAN_PATH = REPO_ROOT / "docs" / "plans" / "plan-to-project-to-backlog-orchestration.md"


def test_canonical_plan_exists() -> None:
    assert PLAN_PATH.exists(), f"Expected canonical plan at {PLAN_PATH}"


def test_canonical_plan_has_no_template_placeholders() -> None:
    text = PLAN_PATH.read_text(encoding="utf-8")
    unresolved = re.findall(
        r"\[(?:CRITERION|ASSUMPTION|ITEM|PROJECT-SPECIFIC|DESCRIPTION|DATE|OWNER|TITLE|FEATURE|ARTIFACT)",
        text,
    )
    assert not unresolved, f"Plan still contains template placeholders: {unresolved}"


def test_canonical_plan_parse_matches_scope_backlog_shape() -> None:
    hierarchy = create_issues.parse_plan(str(PLAN_PATH))

    assert hierarchy["scope"]["title"] == "Plan to Project to Backlog Orchestration"
    assert hierarchy["scope"]["priority"] == "P0"
    assert hierarchy["scope"]["size"] == "L"

    assert (
        hierarchy["initiative"]["title"]
        == "Sandbox-First Repo Orchestration Proving"
    )
    assert hierarchy["initiative"]["priority"] == "P0"
    assert hierarchy["initiative"]["size"] == "L"

    assert len(hierarchy["epics"]) == 5
    assert len(hierarchy["stories"]) == 12
    assert len(hierarchy["tasks"]) == 24


def test_canonical_plan_keeps_parent_child_chain_for_backlog_generation() -> None:
    hierarchy = create_issues.parse_plan(str(PLAN_PATH))

    epic = next(
        item
        for item in hierarchy["epics"]
        if item["title"] == "Provision the sandbox repo and GitHub project"
    )
    story = next(
        item
        for item in hierarchy["stories"]
        if item["title"] == "Generate the sandbox backlog from the canonical plan"
    )
    task = next(
        item
        for item in hierarchy["tasks"]
        if (
            item["title"]
            == "Run the sandbox backlog generation workflow and validate created issues"
        )
    )

    assert epic["parent_ref"] == "Sandbox-First Repo Orchestration Proving"
    assert story["parent_ref"] == "Provision the sandbox repo and GitHub project"
    assert task["parent_ref"] == "Generate the sandbox backlog from the canonical plan"


def test_canonical_plan_preserves_dogfood_priority_boundary() -> None:
    hierarchy = create_issues.parse_plan(str(PLAN_PATH))

    dogfood_epic = next(
        item
        for item in hierarchy["epics"]
        if item["title"] == "Dogfood the proven workflow on repo-orchestrator"
    )
    final_story = next(
        item
        for item in hierarchy["stories"]
        if (
            item["title"]
            == "Run the real repo with local Codex worker and local Copilot reviewer"
        )
    )

    assert dogfood_epic["priority"] == "P1"
    assert dogfood_epic["size"] == "M"
    assert final_story["priority"] == "P1"
    assert final_story["size"] == "S"
