"""
Tier 1 — Feature Coverage: R2 Context Layer (/context) & Semantic Indexing.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

from pathlib import Path
import pytest
from tests.conftest import (
    CONTEXT_DIR,
    CONTEXT_INDEX,
    CONTEXT_DADOS_DIR,
    EXPECTED_DATATRAN_COLUMNS,
    EXPECTED_HYPOTHESIS_STATUS,
    extract_yaml_frontmatter,
)


def test_r2_context_structure_and_index_presence():
    """Verify context/ directory exists and contains INDEX.md."""
    assert CONTEXT_DIR.exists() and CONTEXT_DIR.is_dir(), "context/ directory does not exist."
    assert CONTEXT_INDEX.exists(), "context/INDEX.md does not exist."
    assert CONTEXT_INDEX.stat().st_size > 500, "context/INDEX.md is too short or empty."


def test_r2_yaml_frontmatter_validity_in_all_context_docs():
    """Verify that every markdown file in context/ contains valid YAML frontmatter with mandatory keys."""
    md_files = list(CONTEXT_DIR.rglob("*.md"))
    assert len(md_files) >= 5, f"Expected at least 5 markdown files in context/, found {len(md_files)}."

    for md_path in md_files:
        content = md_path.read_text(encoding="utf-8")
        frontmatter, body = extract_yaml_frontmatter(content)
        assert frontmatter is not None, f"File {md_path} missing valid YAML frontmatter (delimited by ---)."
        assert isinstance(frontmatter, dict), f"Frontmatter in {md_path} must be a YAML dictionary."

        # Verify mandatory keys
        assert "title" in frontmatter, f"'title' key missing in frontmatter of {md_path}."
        has_summary = ("summary" in frontmatter) or ("description" in frontmatter)
        assert has_summary, f"'summary' or 'description' missing in frontmatter of {md_path}."
        assert "tags" in frontmatter, f"'tags' key missing in frontmatter of {md_path}."


def test_r2_index_md_lists_documents_and_sections():
    """Verify context/INDEX.md references orientations, data, activities, and final project."""
    content = CONTEXT_INDEX.read_text(encoding="utf-8")
    lower = content.lower()

    assert "orienta" in lower, "context/INDEX.md must reference orientacoes."
    assert "dados" in lower or "datatran" in lower, "context/INDEX.md must reference data."
    assert "atividades" in lower or "iris" in lower or "california" in lower, (
        "context/INDEX.md must reference practical activities."
    )
    assert "trabalho final" in lower or "etapa 1" in lower, (
        "context/INDEX.md must reference trabalho final / etapa 1."
    )


def test_r2_datatran_schema_documentation():
    """Verify that datatran schema is documented in context/dados/ with columns, delimiter, and encoding."""
    assert CONTEXT_DADOS_DIR.exists(), "context/dados/ directory does not exist."
    data_docs = list(CONTEXT_DADOS_DIR.glob("*.md"))
    assert len(data_docs) >= 1, "No documentation markdown file found in context/dados/."

    combined_text = "\n".join(f.read_text(encoding="utf-8") for f in data_docs)

    # Check mention of encoding latin1 and separator ;
    assert "latin" in combined_text.lower(), "Documentation must mention latin1 encoding."
    assert ";" in combined_text, "Documentation must mention delimiter ';'."

    # Check key columns documented
    for col in ["classificacao_acidente", "km", "tipo_acidente", "causa_acidente", "br", "uf"]:
        assert col in combined_text, f"Column '{col}' must be documented in context/dados/."


def test_r2_hypothesis_status_and_pipeline_phases():
    """Verify that context/INDEX.md or context docs record the status of hypotheses H1-H4 and phases 0-14."""
    all_context_text = "\n".join(
        f.read_text(encoding="utf-8") for f in CONTEXT_DIR.rglob("*.md")
    )

    # Check hypotheses H1, H2, H3, H4
    for h_name in ["H1", "H2", "H3", "H4"]:
        assert h_name in all_context_text, f"Hypothesis '{h_name}' missing from context layer documentation."

    # Check phases 0 to 14 or Bloco A/Bloco B
    assert "fase 6" in all_context_text.lower() or "fases 6" in all_context_text.lower(), (
        "Fase 6 must be documented in context layer."
    )
    assert "fase 7" in all_context_text.lower() or "fases 7" in all_context_text.lower(), (
        "Fase 7 must be documented in context layer."
    )
