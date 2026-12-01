"""
Tier 1 — Feature Coverage: R3 Entrega 1 (Fases 6 e 7) & Ficha de Proposta.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import json
from pathlib import Path
import pytest
from tests.conftest import (
    ENTREGAS_DIR,
    NOTEBOOK_PATH,
    FICHA_MD_PATH,
    FICHA_PDF_PATH,
    EXPECTED_AUTHORS,
)


def test_r3_delivery_files_presence():
    """Verify that all 3 delivery artifacts exist in entregas/semana-1-fases-6-7/."""
    assert ENTREGAS_DIR.exists() and ENTREGAS_DIR.is_dir(), (
        f"Delivery directory {ENTREGAS_DIR} does not exist."
    )
    assert NOTEBOOK_PATH.exists(), f"Notebook missing: {NOTEBOOK_PATH}"
    assert FICHA_MD_PATH.exists(), f"Proposal markdown missing: {FICHA_MD_PATH}"
    assert FICHA_PDF_PATH.exists(), f"Proposal PDF missing: {FICHA_PDF_PATH}"


def test_r3_notebook_valid_json_and_nbformat():
    """Verify that notebook is valid JSON with nbformat version 4 and contains cells."""
    assert NOTEBOOK_PATH.exists(), f"Notebook not found: {NOTEBOOK_PATH}"

    with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
        nb_data = json.load(f)

    assert "cells" in nb_data, "Notebook JSON must have 'cells' key."
    assert len(nb_data["cells"]) >= 10, "Notebook should have at least 10 cells."
    assert nb_data.get("nbformat") == 4, f"Notebook nbformat should be 4, got {nb_data.get('nbformat')}."


def test_r3_notebook_stratified_split_implemented():
    """Verify that notebook implements 80/20 stratified split with random_state=42."""
    notebook_text = NOTEBOOK_PATH.read_text(encoding="utf-8")

    assert "train_test_split" in notebook_text, "Notebook must use train_test_split."
    assert "test_size=0.2" in notebook_text or "test_size=0.20" in notebook_text, (
        "Notebook must specify test_size=0.2 (80/20 split)."
    )
    assert "stratify" in notebook_text, "Notebook must stratify split on target."
    assert "random_state=42" in notebook_text, "Notebook must use random_state=42."


def test_r3_dummy_classifier_and_metrics_in_notebook():
    """Verify notebook implements DummyClassifier baselines and macro F1 metric."""
    notebook_text = NOTEBOOK_PATH.read_text(encoding="utf-8")

    assert "DummyClassifier" in notebook_text, "Notebook must use DummyClassifier."
    assert "f1_macro" in notebook_text or "macro" in notebook_text.lower(), (
        "Notebook must evaluate using F1-Macro."
    )
    assert "StratifiedKFold" in notebook_text, "Notebook must use StratifiedKFold cross-validation."
    assert "Pipeline" in notebook_text or "ColumnTransformer" in notebook_text, (
        "Notebook must use Pipeline or ColumnTransformer to prevent leakage."
    )


def test_r3_ficha_de_proposta_required_sections():
    """Verify that ficha-de-proposta-entrega1.md contains all 7 mandatory sections."""
    assert FICHA_MD_PATH.exists(), f"Ficha MD not found: {FICHA_MD_PATH}"
    content = FICHA_MD_PATH.read_text(encoding="utf-8")
    lower = content.lower()

    # 1. Authors
    for author in EXPECTED_AUTHORS:
        assert author.lower() in lower, f"Author '{author}' missing from proposal."

    # 2. Database
    assert "datatran" in lower or "prf" in lower, "Database must be mentioned in proposal."

    # 3. Task / Target
    assert "classificacao_acidente" in lower or "classificação" in lower, (
        "Target variable or classification task must be mentioned."
    )

    # 4. Metric
    assert "f1" in lower or "macro" in lower, "Main metric (F1-Macro) must be mentioned."

    # 5. Second model
    assert "segundo modelo" in lower or "gradient" in lower or "random forest" in lower or "árvore" in lower, (
        "Second planned model must be proposed."
    )

    # 6. Risks
    assert "risco" in lower or "desbalanceamento" in lower, "Risks must be addressed in proposal."
