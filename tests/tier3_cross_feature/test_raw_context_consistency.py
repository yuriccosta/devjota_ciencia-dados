"""
Tier 3 — Cross-Feature: Raw Data vs Context Layer Consistency.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

from pathlib import Path
import pandas as pd
import pytest
from tests.conftest import (
    DATATRAN_CSV,
    CONTEXT_DIR,
    CONTEXT_INDEX,
    CONTEXT_DADOS_DIR,
    EXPECTED_DATATRAN_COLUMNS,
    EXPECTED_LEAKAGE_COLUMNS,
    EXPECTED_ADMIN_COLUMNS,
)


def test_cross_raw_columns_match_context_schema():
    """Cross-feature: The exact 30 columns in raw CSV must match the schema documented in context/dados/."""
    assert DATATRAN_CSV.exists(), "datatran2026.csv does not exist."
    with open(DATATRAN_CSV, "r", encoding="latin1") as f:
        header = f.readline().strip()
    raw_cols = [c.strip().strip('"').strip("'") for c in header.split(";")]

    # Find schema doc in context/dados/
    schema_files = list(CONTEXT_DADOS_DIR.glob("*.md"))
    assert len(schema_files) > 0, "No schema doc found in context/dados/."
    schema_text = "\n".join(f.read_text(encoding="utf-8") for f in schema_files)

    for col in raw_cols:
        assert col in schema_text, (
            f"Raw column '{col}' from datatran2026.csv is missing from context schema documentation."
        )


def test_cross_target_classes_match_context_documentation():
    """Cross-feature: Target classes present in raw datatran match classes in context documentation."""
    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    raw_classes = set(df["classificacao_acidente"].dropna().unique())

    all_context_text = "\n".join(
        f.read_text(encoding="utf-8") for f in CONTEXT_DIR.rglob("*.md")
    )

    for cls_name in raw_classes:
        assert cls_name in all_context_text, (
            f"Target class '{cls_name}' from raw data is not documented in context layer."
        )


def test_cross_excluded_leakage_features_contract():
    """Cross-feature: All 7 outcome leakage columns and 4 admin columns must be marked for exclusion in context."""
    all_context_text = "\n".join(
        f.read_text(encoding="utf-8") for f in CONTEXT_DIR.rglob("*.md")
    )
    lower_context = all_context_text.lower()

    for col in EXPECTED_LEAKAGE_COLUMNS:
        assert col in lower_context, (
            f"Leakage column '{col}' is not referenced in context exclusion documentation."
        )

    for col in EXPECTED_ADMIN_COLUMNS:
        assert col in lower_context, (
            f"Administrative column '{col}' is not referenced in context exclusion documentation."
        )
