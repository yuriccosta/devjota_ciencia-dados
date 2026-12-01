"""
Tier 1 — Feature Coverage: R1 Raw File Organization & Repository Governance.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import unicodedata
from pathlib import Path
import pytest
from tests.conftest import (
    PROJECT_ROOT,
    RAW_DIR,
    DATATRAN_CSV,
    DATATRAN_ZIP,
    AGENTS_MD,
    GITIGNORE,
    EXPECTED_RAW_FILES_MAP,
    EXPECTED_DATATRAN_COLUMNS,
    EXPECTED_AUTHORS,
)


def _normalize(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def test_r1_no_loose_original_files_in_root():
    """Verify that no original PDF, IPYNB, or ZIP files remain loose in project root."""
    root_files = [f.name for f in PROJECT_ROOT.iterdir() if f.is_file()]
    prohibited_extensions = {".pdf", ".ipynb", ".zip"}
    loose_originals = [
        f for f in root_files
        if Path(f).suffix.lower() in prohibited_extensions
    ]
    assert len(loose_originals) == 0, (
        f"Found loose original files in project root: {loose_originals}. "
        "All original files must be placed in raw/ subfolders."
    )


def test_r1_semantic_folders_and_files_in_raw():
    """Verify that raw/ contains the 5 semantic directories with all expected original files."""
    assert RAW_DIR.exists() and RAW_DIR.is_dir(), "raw/ directory does not exist."

    for subfolder, expected_files in EXPECTED_RAW_FILES_MAP.items():
        folder_path = RAW_DIR / subfolder
        assert folder_path.exists() and folder_path.is_dir(), (
            f"Expected subfolder {folder_path} does not exist."
        )

        existing_files = {_normalize(f.name) for f in folder_path.iterdir() if f.is_file()}
        for exp_file in expected_files:
            norm_exp = _normalize(exp_file)
            assert norm_exp in existing_files, (
                f"File '{exp_file}' missing from '{folder_path}'. Existing: {existing_files}"
            )


def test_r1_datatran_extracted_and_readable():
    """Verify that datatran2026.csv is extracted, non-empty, and has the 30 expected columns."""
    assert DATATRAN_CSV.exists(), f"Extracted file {DATATRAN_CSV} does not exist."
    assert DATATRAN_CSV.stat().st_size > 5_000_000, "datatran2026.csv is unusually small or empty."

    # Read header line
    with open(DATATRAN_CSV, "r", encoding="latin1") as f:
        header_line = f.readline().strip()

    columns = [col.strip().strip('"').strip("'") for col in header_line.split(";")]
    assert len(columns) == 30, f"Expected 30 columns in datatran2026.csv, found {len(columns)}."
    assert columns == EXPECTED_DATATRAN_COLUMNS, (
        f"Columns mismatch in datatran2026.csv.\nFound: {columns}\nExpected: {EXPECTED_DATATRAN_COLUMNS}"
    )


def test_r1_agents_md_presence_and_required_sections():
    """Verify AGENTS.md exists, has <80 lines, and contains core governance content."""
    assert AGENTS_MD.exists(), "AGENTS.md does not exist in project root."
    content = AGENTS_MD.read_text(encoding="utf-8")
    lines = [line for line in content.splitlines()]

    assert len(lines) < 80, f"AGENTS.md has {len(lines)} lines; must be strictly < 80 lines."

    # Check team members
    for author in EXPECTED_AUTHORS:
        assert author.lower() in content.lower(), f"Author '{author}' missing from AGENTS.md."

    # Check Zumel & Mount principles
    assert "working clean" in content.lower(), "Principle 'Working Clean' missing from AGENTS.md."
    assert "no alien artifacts" in content.lower() or "alien artifacts" in content.lower(), (
        "Principle 'No Alien Artifacts' missing from AGENTS.md."
    )
    assert "decis" in content.lower(), "Principle 'Decisão Registrada' missing from AGENTS.md."
    assert "teste" in content.lower() and "intocado" in content.lower(), (
        "Principle 'Conjunto de Teste Intocado' missing from AGENTS.md."
    )


def test_r1_gitignore_rules():
    """Verify .gitignore exists and ignores python, jupyter, macos, and virtualenv patterns."""
    assert GITIGNORE.exists(), ".gitignore does not exist in project root."
    content = GITIGNORE.read_text(encoding="utf-8")

    expected_patterns = [
        "__pycache__",
        ".ipynb_checkpoints",
        ".DS_Store",
        ".venv",
    ]
    for pattern in expected_patterns:
        assert pattern in content, f"Pattern '{pattern}' missing from .gitignore."
