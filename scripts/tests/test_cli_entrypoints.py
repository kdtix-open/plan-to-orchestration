from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "script_path",
    [
        "scripts/create_issues.py",
        "scripts/set_relationships.py",
        "scripts/set_project_fields.py",
        "scripts/compliance_check.py",
        "scripts/queue_order.py",
    ],
)
def test_documented_cli_entrypoints_run_help(script_path: str) -> None:
    result = subprocess.run(
        [sys.executable, script_path, "--help"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
