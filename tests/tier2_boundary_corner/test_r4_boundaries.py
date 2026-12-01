"""
Tier 2 — Boundary & Corner Cases: R4 Git Remote Visibility & Collaboration Constraints.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import json
from pathlib import Path
import pytest
from tests.conftest import PROJECT_ROOT, run_cmd


def test_r4_git_remote_visibility_strictly_private():
    """Boundary test: GitHub repository must have visibility strictly equal to private (isPrivate == True)."""
    res = run_cmd(["gh", "repo", "view", "ryanribeiroz/ciencia-de-dados", "--json", "isPrivate"])
    assert res.returncode == 0, f"Failed to query GitHub repository: {res.stderr}"

    data = json.loads(res.stdout)
    assert data.get("isPrivate") is True, f"Repository is not private! Data: {data}"


def test_r4_git_branch_strictly_main():
    """Boundary test: Default branch must be strictly 'main' (not master, trunk or dev)."""
    res = run_cmd(["git", "branch", "--show-current"])
    assert res.returncode == 0, f"git branch failed: {res.stderr}"
    assert res.stdout.strip() == "main", f"Expected branch 'main', got '{res.stdout.strip()}'."


def test_r4_git_repo_slug_exact_match():
    """Boundary test: Repository owner and name must strictly match 'ryanribeiroz/ciencia-de-dados'."""
    res = run_cmd(["gh", "repo", "view", "ryanribeiroz/ciencia-de-dados", "--json", "nameWithOwner"])
    assert res.returncode == 0, f"Failed to query repository slug: {res.stderr}"

    data = json.loads(res.stdout)
    assert data.get("nameWithOwner") == "ryanribeiroz/ciencia-de-dados", (
        f"Unexpected nameWithOwner: {data.get('nameWithOwner')}"
    )


def test_r4_collaborator_permissions_include_push():
    """Corner case: yuriccosta invitation or collaborator record must grant push/write access."""
    inv_res = run_cmd(["gh", "api", "repos/ryanribeiroz/ciencia-de-dados/invitations"])
    collab_res = run_cmd(["gh", "api", "repos/ryanribeiroz/ciencia-de-dados/collaborators/yuriccosta/permission"])

    has_valid_permission = False
    if collab_res.returncode == 0:
        data = json.loads(collab_res.stdout)
        perm = data.get("permission")
        if perm in ["admin", "write", "maintain"]:
            has_valid_permission = True

    if not has_valid_permission and inv_res.returncode == 0:
        invitations = json.loads(inv_res.stdout)
        for inv in invitations:
            invitee = inv.get("invitee", {}).get("login", "")
            if invitee == "yuriccosta":
                permissions = inv.get("permissions", "")
                if permissions in ["write", "admin", "maintain", "push"]:
                    has_valid_permission = True

    assert has_valid_permission, (
        "Collaborator 'yuriccosta' must have write/push permissions."
    )


def test_r4_joao_documentation_specifies_missing_handle():
    """Boundary test: AGENTS.md or README.md must explicitly document João's missing handle as pending."""
    doc_paths = [PROJECT_ROOT / "AGENTS.md", PROJECT_ROOT / "README.md"]
    found_doc = False
    for path in doc_paths:
        if path.exists():
            text = path.read_text(encoding="utf-8")
            if "joão" in text.lower() or "joao" in text.lower():
                if "pend" in text.lower() or "aguard" in text.lower():
                    found_doc = True
                    break

    assert found_doc, "João Vítor's pending GitHub handle is not explicitly documented in AGENTS.md or README.md."
