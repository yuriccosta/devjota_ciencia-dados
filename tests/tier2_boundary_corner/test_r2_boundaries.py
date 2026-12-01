"""
Tier 2 — Boundary & Corner Cases: R2 Context Layer & Frontmatter Metadata.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import re
from pathlib import Path
import pytest
from tests.conftest import (
    PROJECT_ROOT,
    CONTEXT_DIR,
    CONTEXT_INDEX,
    EXPECTED_DATATRAN_COLUMNS,
    EXPECTED_HYPOTHESIS_STATUS,
    extract_yaml_frontmatter,
)


def test_r2_yaml_frontmatter_starts_on_line_one():
    """Boundary test: YAML frontmatter must begin strictly at byte 0 / line 1 (---)."""
    md_files = list(CONTEXT_DIR.rglob("*.md"))
    assert len(md_files) > 0, "No markdown files found in context/."

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        assert content.startswith("---\n") or content.startswith("---\r\n"), (
            f"File {md_file} does not start strictly with '---' on line 1."
        )


def test_r2_index_references_all_30_datatran_columns():
    """Boundary test: All 30 column names of datatran2026.csv must be referenced across context docs."""
    combined_docs = "\n".join(
        f.read_text(encoding="utf-8") for f in CONTEXT_DIR.rglob("*.md")
    )

    missing_cols = [
        col for col in EXPECTED_DATATRAN_COLUMNS
        if col not in combined_docs
    ]
    assert len(missing_cols) == 0, (
        f"The following {len(missing_cols)} columns from datatran2026 are not documented in context: {missing_cols}"
    )


def test_r2_hypotheses_exact_status_boundary():
    """Boundary test: Hypotheses H1-H4 must have their exact Etapa 1 outcome strings."""
    all_context = "\n".join(
        f.read_text(encoding="utf-8") for f in CONTEXT_DIR.rglob("*.md")
    )

    for h_code, expected_status in EXPECTED_HYPOTHESIS_STATUS.items():
        assert h_code in all_context, f"{h_code} not mentioned in context."
        # Match case-insensitively the status phrase
        status_pattern = re.compile(
            rf"{h_code}.*?({re.escape(expected_status)})",
            re.IGNORECASE | re.DOTALL
        )
        assert status_pattern.search(all_context), (
            f"Expected status '{expected_status}' for {h_code} not found in context docs."
        )


def test_r2_no_broken_relative_markdown_links():
    """Corner case: Relative links [text](path.md) in context/INDEX.md must point to existing files."""
    assert CONTEXT_INDEX.exists(), "context/INDEX.md does not exist."
    content = CONTEXT_INDEX.read_text(encoding="utf-8")

    # Match markdown links: [text](link)
    link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    matches = link_pattern.findall(content)

    for text, link in matches:
        # Ignore external links or anchor only
        if link.startswith("http://") or link.startswith("https://") or link.startswith("#"):
            continue

        clean_link = link.split("#")[0]  # strip anchor
        if not clean_link:
            continue

        target_path = (CONTEXT_INDEX.parent / clean_link).resolve()
        assert target_path.exists(), (
            f"Broken relative link in context/INDEX.md: [{text}]({link}) -> {target_path} does not exist."
        )


def test_r2_frontmatter_tags_must_be_list_with_minimum_items():
    """Boundary test: 'tags' in YAML frontmatter must be a list containing at least 2 tags."""
    md_files = list(CONTEXT_DIR.rglob("*.md"))

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        frontmatter, _ = extract_yaml_frontmatter(content)
        assert frontmatter is not None, f"Missing frontmatter in {md_file}."
        tags = frontmatter.get("tags")
        assert isinstance(tags, (list, tuple)), (
            f"'tags' in {md_file} must be a list, got {type(tags)}."
        )
        assert len(tags) >= 2, (
            f"'tags' in {md_file} must have at least 2 items, got {len(tags)}."
        )
