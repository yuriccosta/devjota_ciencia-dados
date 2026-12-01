"""
Tier 4 — Real-World Workload: Ficha de Proposta PDF Rendering & Text Inspection.
Derived from ORIGINAL_REQUEST.md and PROJECT.md.
"""

from pathlib import Path
import pypdf
import pytest
from tests.conftest import FICHA_PDF_PATH, EXPECTED_AUTHORS


def test_workload_pdf_exactly_one_page_and_valid_structure():
    """Real-World Workload: PDF must be readable, valid, and contain strictly 1 page."""
    assert FICHA_PDF_PATH.exists(), f"Proposal PDF does not exist: {FICHA_PDF_PATH}"
    assert FICHA_PDF_PATH.stat().st_size > 1000, "Proposal PDF file is too small or corrupt."

    reader = pypdf.PdfReader(str(FICHA_PDF_PATH))
    assert len(reader.pages) == 1, (
        f"PDF page inspection failed: expected strictly 1 page, found {len(reader.pages)}."
    )


def test_workload_pdf_contains_all_academic_sections():
    """Real-World Workload: Text extracted from page 1 must contain all mandatory academic sections."""
    reader = pypdf.PdfReader(str(FICHA_PDF_PATH))
    page1 = reader.pages[0]
    extracted_text = page1.extract_text()
    assert len(extracted_text) > 200, "Extracted text from PDF is abnormally short."

    lower = extracted_text.lower()

    # 1. Authors
    for author in EXPECTED_AUTHORS:
        assert author.lower() in lower, f"Author '{author}' missing from PDF text."

    # 2. Database
    assert "datatran" in lower or "prf" in lower, "Dataset missing from PDF text."

    # 3. Main metric
    assert "f1" in lower or "macro" in lower, "F1-Macro metric missing from PDF text."

    # 4. Target variable
    assert "classificacao" in lower or "classificação" in lower or "acidente" in lower, (
        "Classification task / target missing from PDF text."
    )

    # 5. Risks
    assert "risco" in lower or "desbalanceamento" in lower, "Risks section missing from PDF text."
