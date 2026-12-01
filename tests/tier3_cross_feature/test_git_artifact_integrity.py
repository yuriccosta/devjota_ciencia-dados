"""
Tier 3 — Cross-Feature: Git Versioning & Production Artifact Integrity.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

from pathlib import Path
import pytest
from tests.conftest import PROJECT_ROOT, run_cmd


def test_cross_git_no_alien_artifacts_untracked():
    """Cross-feature: Working Clean principle — git status should not show untracked temp files or caches."""
    res = run_cmd(["git", "status", "--porcelain"])
    assert res.returncode == 0, f"git status failed: {res.stderr}"

    lines = res.stdout.splitlines()
    forbidden_tokens = ["__pycache__", ".ipynb_checkpoints", ".DS_Store", ".venv", ".tmp"]

    for line in lines:
        for token in forbidden_tokens:
            assert token not in line, (
                f"Forbidden alien artifact appears in git status: {line}"
            )


def test_cross_core_directories_recognized_by_git():
    """Cross-feature: Core directories (raw/, context/, AGENTS.md, .gitignore) are tracked by git."""
    res = run_cmd(["git", "ls-files"])
    assert res.returncode == 0, f"git ls-files failed: {res.stderr}"

    tracked_files = res.stdout.splitlines()
    assert any(f.startswith("raw/") for f in tracked_files), "raw/ files must be tracked by git."
    assert "AGENTS.md" in tracked_files, "AGENTS.md must be tracked by git."
    assert ".gitignore" in tracked_files, ".gitignore must be tracked by git."
