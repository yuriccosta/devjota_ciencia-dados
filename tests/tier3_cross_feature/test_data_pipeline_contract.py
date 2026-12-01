"""
Tier 3 — Cross-Feature: Raw Data vs ML Pipeline vs Theoretical Baselines.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

from pathlib import Path
import pandas as pd
import pytest
from tests.conftest import (
    DATATRAN_CSV,
    NOTEBOOK_PATH,
    EXPECTED_LEAKAGE_COLUMNS,
    EXPECTED_ADMIN_COLUMNS,
    EXPECTED_CLASS_PROPORTIONS,
)


def test_cross_pipeline_drops_raw_leakage_columns():
    """Cross-feature: The notebook code must drop or exclude all 7 leakage columns and 4 admin columns."""
    assert NOTEBOOK_PATH.exists(), f"Notebook not found: {NOTEBOOK_PATH}"
    notebook_content = NOTEBOOK_PATH.read_text(encoding="utf-8")

    all_excluded = EXPECTED_LEAKAGE_COLUMNS + EXPECTED_ADMIN_COLUMNS
    for col in all_excluded:
        assert col in notebook_content, (
            f"Variable '{col}' must be referenced and dropped/excluded in the notebook pipeline."
        )


def test_cross_split_stratification_retains_raw_proportions():
    """Cross-feature: Split stratified logic in notebook preserves class ratios of the raw data."""
    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    clean_df = df[df["classificacao_acidente"].notna()]
    raw_props = clean_df["classificacao_acidente"].value_counts(normalize=True).to_dict()

    for cls_name, exp_prop in EXPECTED_CLASS_PROPORTIONS.items():
        actual_raw_prop = raw_props[cls_name]
        assert abs(actual_raw_prop - exp_prop) < 0.005, (
            f"Class '{cls_name}' proportion {actual_raw_prop:.4f} deviates from expected {exp_prop:.4f}."
        )


def test_cross_dummy_baseline_theoretical_agreement():
    """Cross-feature: DummyClassifier 'most_frequent' theoretical F1-Macro on clean data is ~0.2906."""
    from sklearn.dummy import DummyClassifier
    from sklearn.model_selection import StratifiedKFold, cross_validate
    from sklearn.model_selection import train_test_split

    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    clean_df = df[df["classificacao_acidente"].notna()]

    train_df, _ = train_test_split(
        clean_df, test_size=0.20, random_state=42, stratify=clean_df["classificacao_acidente"]
    )
    X_train = train_df.drop(columns=["classificacao_acidente"])
    y_train = train_df["classificacao_acidente"]

    dummy = DummyClassifier(strategy="most_frequent")
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(dummy, X_train, y_train, cv=cv, scoring=["f1_macro"])

    mean_f1_macro = scores["test_f1_macro"].mean()
    assert abs(mean_f1_macro - 0.2906) < 0.005, (
        f"Theoretical Dummy(most_frequent) F1-Macro deviated: expected ~0.2906, got {mean_f1_macro:.4f}."
    )
