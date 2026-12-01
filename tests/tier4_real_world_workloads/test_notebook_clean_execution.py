"""
Tier 4 — Real-World Workload: End-to-End Clean Execution of Notebook (Working Clean).
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

import sys
import subprocess
from pathlib import Path
import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError
import pytest
from tests.conftest import NOTEBOOK_PATH, PROJECT_ROOT


def test_workload_notebook_runs_cleanly_end_to_end():
    """Real-World Workload: joao-ryan-yuri-datran-fases6e7.ipynb executes from start to finish without errors."""
    assert NOTEBOOK_PATH.exists(), f"Notebook does not exist: {NOTEBOOK_PATH}"

    # Read the notebook
    with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    # Execute all cells using NotebookClient
    client = NotebookClient(
        nb,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(NOTEBOOK_PATH.parent)}}
    )

    try:
        client.execute()
    except CellExecutionError as e:
        pytest.fail(f"Notebook execution failed on cell: {e}")

    # Verify that execution completed and cells have outputs
    executed_code_cells = [
        c for c in nb.cells
        if c.cell_type == "code" and c.execution_count is not None
    ]
    assert len(executed_code_cells) > 0, "No code cells executed in notebook."

    # Verify no cell has error output
    for idx, cell in enumerate(nb.cells):
        if cell.cell_type == "code":
            for output in cell.get("outputs", []):
                assert output.output_type != "error", (
                    f"Cell {idx} produced unhandled error: {output.get('ename')}: {output.get('evalue')}"
                )
