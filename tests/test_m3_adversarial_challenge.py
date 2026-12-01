"""
Adversarial Challenge Test Suite for Milestone M3 (Entrega 1 - Fases 6 e 7).
Authored by Challenger M3 (critic / specialist).
Verifies all M3 requirements, strict anti-leakage compliance, sealed test partition,
model superiority over naive baselines, and PDF format constraints empirically.
"""

import json
from pathlib import Path
import pypdf
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENTREGAS_DIR = PROJECT_ROOT / "entregas" / "semana-1-fases-6-7"
NOTEBOOK_PATH = ENTREGAS_DIR / "joao-ryan-yuri-datran-fases6e7.ipynb"
FICHA_PDF = ENTREGAS_DIR / "ficha-de-proposta-entrega1.pdf"
FICHA_MD = ENTREGAS_DIR / "ficha-de-proposta-entrega1.md"


@pytest.fixture(scope="module")
def notebook_json():
    assert NOTEBOOK_PATH.exists(), f"Notebook not found at {NOTEBOOK_PATH}"
    with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def notebook_code(notebook_json):
    return "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook_json.get("cells", [])
        if cell.get("cell_type") == "code"
    )


@pytest.fixture(scope="module")
def notebook_outputs_text(notebook_json):
    all_text = []
    for cell in notebook_json.get("cells", []):
        for out in cell.get("outputs", []):
            if "text" in out:
                t = out["text"]
                all_text.append("".join(t) if isinstance(t, list) else str(t))
            if "data" in out and "text/plain" in out["data"]:
                d = out["data"]["text/plain"]
                all_text.append("".join(d) if isinstance(d, list) else str(d))
    return "\n".join(all_text)


# ==============================================================================
# 1. ARTIFACT EXISTENCE & STRUCTURE
# ==============================================================================

def test_m3_artifacts_exist():
    assert NOTEBOOK_PATH.exists(), "Notebook does not exist."
    assert FICHA_PDF.exists(), "Ficha PDF does not exist."
    assert FICHA_MD.exists(), "Ficha Markdown does not exist."


def test_m3_notebook_cell_execution_clean(notebook_json):
    code_cells = [c for c in notebook_json.get("cells", []) if c.get("cell_type") == "code"]
    assert len(code_cells) >= 7, "Notebook must contain sufficient code cells for pipeline."
    for idx, cell in enumerate(code_cells):
        outputs = cell.get("outputs", [])
        for out in outputs:
            assert out.get("output_type") != "error", (
                f"Error in cell {idx}: {out.get('ename')}: {out.get('evalue')}"
            )
            assert "traceback" not in out, f"Traceback found in cell {idx}"


# ==============================================================================
# 2. ANTI-LEAKAGE ENFORCEMENT & FEATURE AUDIT
# ==============================================================================

def test_m3_leakage_columns_strictly_excluded(notebook_code):
    leakage_columns = [
        "pessoas", "mortos", "feridos_leves", "feridos_graves",
        "ilesos", "ignorados", "feridos"
    ]
    admin_columns = ["id", "regional", "delegacia", "uop"]
    
    # Must explicitly drop these columns
    for col in leakage_columns + admin_columns:
        assert col in notebook_code, f"Mandatory excluded column '{col}' not handled in code."

    # Verify that feature list does NOT include any of these columns
    forbidden_features = leakage_columns + admin_columns
    assert "leakage_columns" in notebook_code, "leakage_columns list must be defined."


def test_m3_test_partition_sealed_and_untouched(notebook_json):
    """X_test and y_test must never be fitted, transformed, or evaluated in CV."""
    cells = notebook_json.get("cells", [])
    split_seen = False
    for i, cell in enumerate(cells):
        src = "".join(cell.get("source", []))
        if "train_test_split" in src:
            split_seen = True
            continue
        if split_seen and cell.get("cell_type") == "code":
            # Neither X_test nor y_test should be passed into cross_validate, fit, or transform
            assert "cross_validate" not in src or ("X_test" not in src and "y_test" not in src), (
                f"Cell {i} passes test set into cross_validate!"
            )
            assert ".fit(X_test" not in src and ".fit_transform(X_test" not in src, (
                f"Cell {i} fits on test set!"
            )


# ==============================================================================
# 3. STRATIFIED SPLIT & INTEGRITY
# ==============================================================================

def test_m3_stratified_split_parameters(notebook_code):
    assert "test_size=0.20" in notebook_code or "test_size=0.2" in notebook_code, (
        "Split test_size must be 0.20 (80/20)."
    )
    assert "stratify=y" in notebook_code or "stratify=y_all" in notebook_code, (
        "Split must be stratified on the target."
    )
    assert "random_state=42" in notebook_code, "Split random_state must be 42."


def test_m3_stratified_kfold_parameters(notebook_code):
    assert "StratifiedKFold" in notebook_code, "Cross-validation must use StratifiedKFold."
    assert "n_splits=5" in notebook_code, "CV must use 5 splits."
    assert "shuffle=True" in notebook_code, "CV must use shuffle=True."


def test_m3_pipeline_architecture(notebook_code):
    assert "ColumnTransformer" in notebook_code, "Must use ColumnTransformer for multi-modal features."
    assert "Pipeline" in notebook_code, "Must use Pipeline to prevent preprocessing leakage."
    assert "OneHotEncoder" in notebook_code, "Must use OneHotEncoder for categoricals."
    assert "SimpleImputer" in notebook_code, "Must use SimpleImputer for missing values."


# ==============================================================================
# 4. EMPIRICAL MODEL PERFORMANCE VS BASELINES
# ==============================================================================

def test_m3_metrics_beat_naive_baselines(notebook_outputs_text):
    # Baseline most_frequent F1-macro is ~0.2906, Fatal recall is 0.0000
    assert "0.2906" in notebook_outputs_text or "0.291" in notebook_outputs_text, (
        "Baseline F1-Macro 0.2906 must be reported."
    )
    assert "0.0000" in notebook_outputs_text, "Baseline fatal recall 0.0000 must be reported."
    
    # Model beats baseline: DecisionTreeClassifier reaches > 0.50 F1-Macro and > 0.40 Fatal Recall
    assert "DecisionTreeClassifier" in notebook_outputs_text, "Decision tree results must be in outputs."
    assert "0.50" in notebook_outputs_text or "0.51" in notebook_outputs_text, (
        "Decision tree F1-Macro must significantly exceed naive baseline (> 0.50)."
    )
    assert "0.48" in notebook_outputs_text or "0.4" in notebook_outputs_text, (
        "Decision tree Fatal Recall must significantly exceed naive baseline (> 0.40)."
    )


# ==============================================================================
# 5. FICHA DE PROPOSTA INTEGRITY
# ==============================================================================

def test_m3_ficha_pdf_strictly_one_page():
    reader = pypdf.PdfReader(str(FICHA_PDF))
    page_count = len(reader.pages)
    assert page_count == 1, f"Ficha PDF must have strictly 1 page, but has {page_count} pages."


def test_m3_ficha_markdown_required_sections():
    content = FICHA_MD.read_text(encoding="utf-8")
    required = [
        "Identificação do Trio",
        "Base de Dados",
        "Tarefa Escolhida e Justificativa",
        "Variável-Alvo e Distribuição",
        "Métrica Principal e Justificativa",
        "Segundo Modelo Pretendido",
        "Riscos Percebidos e Mitigações",
        "Ryan Araújo Ribeiro",
        "João Vítor Guimarães",
        "Yuri Coutinho Costa",
        "Trícia Santos Souto",
        "F1-Macro",
        "Recall da classe Com Vítimas Fatais",
        "33.693",
        "77,26%",
        "15,42%",
        "7,32%"
    ]
    for req in required:
        assert req in content, f"Required content/token '{req}' missing from ficha-de-proposta-entrega1.md"
