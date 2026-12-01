"""
Tier 2 — Boundary & Corner Cases: R1 Organization & Governance.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import unicodedata
from pathlib import Path
import pytest
from tests.conftest import (
    PROJECT_ROOT,
    RAW_DIR,
    DATATRAN_CSV,
    AGENTS_MD,
    GITIGNORE,
    EXPECTED_TOTAL_ROWS_IN_CSV,
)


def test_r1_agents_md_strict_line_limit():
    """Boundary test: AGENTS.md must have strictly fewer than 80 lines (< 80)."""
    assert AGENTS_MD.exists(), "AGENTS.md does not exist."
    content = AGENTS_MD.read_text(encoding="utf-8")
    lines = content.splitlines()
    line_count = len(lines)
    assert line_count < 80, (
        f"AGENTS.md line limit boundary violated: has {line_count} lines (must be < 80)."
    )
    assert line_count > 10, "AGENTS.md is abnormally short (< 10 lines)."


def test_r1_datatran_exact_row_count():
    """Boundary test: datatran2026.csv must have exactly 33,695 lines (1 header + 33,694 records)."""
    assert DATATRAN_CSV.exists(), "datatran2026.csv does not exist."

    line_count = 0
    with open(DATATRAN_CSV, "r", encoding="latin1") as f:
        for _ in f:
            line_count += 1

    assert line_count == EXPECTED_TOTAL_ROWS_IN_CSV, (
        f"datatran2026.csv exact line count boundary violated: expected {EXPECTED_TOTAL_ROWS_IN_CSV}, got {line_count}."
    )


def test_r1_datatran_latin1_diacritics_decoding():
    """Corner case: Reading with latin1 encoding decodes Portuguese diacritics without replacement chars."""
    with open(DATATRAN_CSV, "r", encoding="latin1") as f:
        # Check first 500 lines for accented characters
        sample_lines = [f.readline() for _ in range(500)]

    full_sample = "".join(sample_lines)
    assert "\ufffd" not in full_sample, "Found Unicode replacement character \\ufffd in decoded CSV."

    # Verify presence of Portuguese diacritics (ã, ó, é, ç)
    has_diacritics = any(c in full_sample for c in ["ã", "ó", "é", "ç", "í", "ê"])
    assert has_diacritics, "Expected Portuguese diacritics (ã, ó, é, ç) in raw datatran sample."


def test_r1_no_alien_artifacts_boundary():
    """Boundary test: verify no alien artifacts (__MACOSX, .DS_Store, .tmp, .swp) in raw/ or root."""
    forbidden_patterns = [".tmp", ".swp", "~", ".bak"]

    for base_dir in [PROJECT_ROOT, RAW_DIR]:
        for p in base_dir.rglob("*"):
            if ".git" in p.parts or ".agents" in p.parts or "node_modules" in p.parts:
                continue
            assert "__MACOSX" not in p.parts, f"Alien artifact __MACOSX found at {p}."
            assert not any(p.name.endswith(pat) for pat in forbidden_patterns), (
                f"Alien artifact temporary file found: {p}"
            )


def test_r1_gitignore_corner_cases():
    """Corner case: .gitignore must cover specific tricky dev artifacts."""
    content = GITIGNORE.read_text(encoding="utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip() and not line.startswith("#")]

    # Check for virtual env variations
    has_venv = any(".venv" in line or "venv/" in line for line in lines)
    assert has_venv, ".gitignore must ignore virtual environments (.venv or venv/)."

    # Check for jupyter checkpoints
    has_checkpoints = any(".ipynb_checkpoints" in line for line in lines)
    assert has_checkpoints, ".gitignore must ignore .ipynb_checkpoints."

    # Check for macos metadata
    has_ds_store = any(".DS_Store" in line for line in lines)
    assert has_ds_store, ".gitignore must ignore .DS_Store."
