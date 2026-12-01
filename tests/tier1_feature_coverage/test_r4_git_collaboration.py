"""
Tier 1 — Feature Coverage: R4 Git Initialization, Private GitHub & Collaboration.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import json
import subprocess
from pathlib import Path
import pytest
from tests.conftest import PROJECT_ROOT, run_cmd


def test_r4_git_repository_initialized():
    """Verify that git repository is initialized at project root."""
    git_dir = PROJECT_ROOT / ".git"
    assert git_dir.exists() and git_dir.is_dir(), ".git directory not found in project root."

    res = run_cmd(["git", "status"])
    assert res.returncode == 0, f"git status failed: {res.stderr}"


def test_r4_git_default_branch_is_main():
    """Verify that current branch is 'main'."""
    res = run_cmd(["git", "branch", "--show-current"])
    assert res.returncode == 0, f"git branch failed: {res.stderr}"
    branch_name = res.stdout.strip()
    assert branch_name == "main", f"Expected current branch to be 'main', found '{branch_name}'."


def test_r4_git_remote_origin_configured():
    """Verify that remote 'origin' is configured to ryanribeiroz/ciencia-de-dados."""
    res = run_cmd(["git", "remote", "get-url", "origin"])
    assert res.returncode == 0, f"git remote get-url origin failed: {res.stderr}"
    remote_url = res.stdout.strip()
    assert "ryanribeiroz/ciencia-de-dados" in remote_url, (
        f"Remote origin URL mismatch: expected 'ryanribeiroz/ciencia-de-dados', got '{remote_url}'."
    )


def test_r4_github_repo_private_visibility():
    """Verify that the GitHub repository exists and has private visibility."""
    res = run_cmd(["gh", "repo", "view", "ryanribeiroz/ciencia-de-dados", "--json", "isPrivate,name,owner"])
    assert res.returncode == 0, f"gh repo view failed: {res.stderr}"

    data = json.loads(res.stdout)
    assert data.get("isPrivate") is True, f"Repository visibility must be private, got {data}."
    assert data.get("name") == "ciencia-de-dados", f"Repository name mismatch: {data.get('name')}"


def test_r4_collaborator_invited_and_joao_pending_documented():
    """Verify collaborator yuriccosta is invited/added, and Joao's pending status is documented."""
    # Check yuriccosta collaborator or invitation
    inv_res = run_cmd(["gh", "api", "repos/ryanribeiroz/ciencia-de-dados/invitations"])
    collab_res = run_cmd(["gh", "api", "repos/ryanribeiroz/ciencia-de-dados/collaborators/yuriccosta"])

    has_invitation = (inv_res.returncode == 0 and "yuriccosta" in inv_res.stdout)
    is_collaborator = (collab_res.returncode == 0)

    assert has_invitation or is_collaborator, (
        "Collaborator 'yuriccosta' is neither invited nor listed as collaborator."
    )

    # Check documentation of Joao's pending status
    all_governance_text = ""
    for filename in ["AGENTS.md", "README.md"]:
        f_path = PROJECT_ROOT / filename
        if f_path.exists():
            all_governance_text += "\n" + f_path.read_text(encoding="utf-8")

    lower = all_governance_text.lower()
    has_joao = "joão" in lower or "joao" in lower
    has_pending = "pendên" in lower or "pendent" in lower or "aguard" in lower or "github" in lower

    assert has_joao and has_pending, (
        "João Vítor's pending GitHub username must be documented in AGENTS.md or README.md."
    )
