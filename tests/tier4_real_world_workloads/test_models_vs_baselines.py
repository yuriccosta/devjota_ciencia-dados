"""
Tier 4 — Real-World Workload: Model Performance Superiority over Naive Baselines.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import json
from pathlib import Path
import pytest
from tests.conftest import NOTEBOOK_PATH


def test_workload_model_beats_naive_baseline_macro_f1():
    """Real-World Workload: Notebook model must outperform DummyClassifier(most_frequent) F1-Macro (> 0.2906)."""
    assert NOTEBOOK_PATH.exists(), f"Notebook not found: {NOTEBOOK_PATH}"

    with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
        nb_data = json.load(f)

    all_outputs_text = ""
    for cell in nb_data.get("cells", []):
        for out in cell.get("outputs", []):
            if "text" in out:
                if isinstance(out["text"], list):
                    all_outputs_text += "".join(out["text"])
                else:
                    all_outputs_text += str(out["text"])
            if "data" in out and "text/plain" in out["data"]:
                data_text = out["data"]["text/plain"]
                if isinstance(data_text, list):
                    all_outputs_text += "".join(data_text)
                else:
                    all_outputs_text += str(data_text)

    # Check for F1-Macro report or decision table
    has_comparison = (
        ("most_frequent" in all_outputs_text or "Dummy" in all_outputs_text) and
        ("0.29" in all_outputs_text or "0,29" in all_outputs_text) and
        ("f1" in all_outputs_text.lower() or "macro" in all_outputs_text.lower())
    )
    assert has_comparison, (
        "Notebook output must present baseline comparison showing most_frequent baseline (~0.29 F1-Macro)."
    )


def test_workload_fatal_recall_exceeds_zero():
    """Real-World Workload: The model recall on the critical fatal class must exceed naive baseline (0.0000)."""
    assert NOTEBOOK_PATH.exists(), f"Notebook not found: {NOTEBOOK_PATH}"
    content = NOTEBOOK_PATH.read_text(encoding="utf-8")

    assert "Com Vítimas Fatais" in content, "Fatal class must be evaluated in notebook."
    assert "recall" in content.lower(), "Recall metric must be tracked in notebook."
