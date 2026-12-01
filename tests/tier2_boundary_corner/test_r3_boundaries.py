"""
Tier 2 — Boundary & Corner Cases: R3 Model Partitioning, Ficha PDF & CV Configuration.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import json
from pathlib import Path
import pypdf
import pytest
from tests.conftest import (
    FICHA_PDF_PATH,
    DATATRAN_CSV,
    NOTEBOOK_PATH,
    EXPECTED_TOTAL_ROWS_IN_CSV,
    EXPECTED_CLEAN_SAMPLES,
    EXPECTED_TRAIN_SAMPLES,
    EXPECTED_TEST_SAMPLES,
    EXPECTED_CLASS_PROPORTIONS,
)


def test_r3_ficha_pdf_strictly_one_page():
    """Boundary test: ficha-de-proposta-entrega1.pdf must contain EXACTLY 1 page."""
    assert FICHA_PDF_PATH.exists(), f"Proposal PDF does not exist: {FICHA_PDF_PATH}"
    reader = pypdf.PdfReader(str(FICHA_PDF_PATH))
    page_count = len(reader.pages)
    assert page_count == 1, (
        f"PDF page count boundary violated: ficha-de-proposta-entrega1.pdf has {page_count} pages, "
        "must have strictly 1 page."
    )


def test_r3_target_na_boundary_handling():
    """Boundary test: The raw data contains exactly 1 NA in target, yielding exactly 33,693 valid samples."""
    import pandas as pd

    assert DATATRAN_CSV.exists(), "datatran2026.csv does not exist."
    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)

    na_count = df["classificacao_acidente"].isna().sum()
    assert na_count == 1, f"Expected exactly 1 NA in 'classificacao_acidente', found {na_count}."

    valid_count = len(df[df["classificacao_acidente"].notna()])
    assert valid_count == EXPECTED_CLEAN_SAMPLES, (
        f"Expected {EXPECTED_CLEAN_SAMPLES} valid rows, found {valid_count}."
    )


def test_r3_split_exact_sample_counts():
    """Boundary test: 80/20 train/test split must partition 33,693 samples into 26,954 train and 6,739 test."""
    from sklearn.model_selection import train_test_split
    import pandas as pd

    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    clean_df = df[df["classificacao_acidente"].notna()]

    train_df, test_df = train_test_split(
        clean_df,
        test_size=0.20,
        random_state=42,
        stratify=clean_df["classificacao_acidente"]
    )

    assert len(train_df) == EXPECTED_TRAIN_SAMPLES, (
        f"Train size mismatch: expected {EXPECTED_TRAIN_SAMPLES}, got {len(train_df)}."
    )
    assert len(test_df) == EXPECTED_TEST_SAMPLES, (
        f"Test size mismatch: expected {EXPECTED_TEST_SAMPLES}, got {len(test_df)}."
    )


def test_r3_stratified_split_class_proportion_tolerance():
    """Corner case: Class distributions in train and test must match raw distribution within 0.1% tolerance."""
    from sklearn.model_selection import train_test_split
    import pandas as pd

    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    clean_df = df[df["classificacao_acidente"].notna()]
    raw_props = clean_df["classificacao_acidente"].value_counts(normalize=True)

    train_df, test_df = train_test_split(
        clean_df,
        test_size=0.20,
        random_state=42,
        stratify=clean_df["classificacao_acidente"]
    )

    train_props = train_df["classificacao_acidente"].value_counts(normalize=True)
    test_props = test_df["classificacao_acidente"].value_counts(normalize=True)

    tolerance = 0.001  # 0.1%
    for cls_name, exp_prop in EXPECTED_CLASS_PROPORTIONS.items():
        assert abs(train_props[cls_name] - exp_prop) <= tolerance, (
            f"Train proportion for '{cls_name}' deviated by > 0.1%: "
            f"train={train_props[cls_name]:.4f}, exp={exp_prop:.4f}"
        )
        assert abs(test_props[cls_name] - exp_prop) <= tolerance, (
            f"Test proportion for '{cls_name}' deviated by > 0.1%: "
            f"test={test_props[cls_name]:.4f}, exp={exp_prop:.4f}"
        )


def test_r3_stratified_kfold_parameters_in_notebook():
    """Boundary test: StratifiedKFold in notebook must configure 5 splits, shuffle=True, and random_state=42."""
    assert NOTEBOOK_PATH.exists(), f"Notebook not found: {NOTEBOOK_PATH}"
    content = NOTEBOOK_PATH.read_text(encoding="utf-8")

    assert "n_splits=5" in content, "StratifiedKFold must specify n_splits=5."
    assert "shuffle=True" in content, "StratifiedKFold must specify shuffle=True."
    assert "random_state=42" in content, "StratifiedKFold must specify random_state=42."
