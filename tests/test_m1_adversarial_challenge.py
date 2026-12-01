"""
Adversarial Challenge Test Suite for Milestone M1 (Organização /raw e Governança).
Authored by Challenger 1 (critic / specialist).
Verifies all 5 core challenge requirements and edge cases empirically.
"""

import csv
import fnmatch
import hashlib
import json
import os
import unicodedata
import zipfile
from pathlib import Path
import pandas as pd
import pypdf
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "raw"
AGENTS_MD = PROJECT_ROOT / "AGENTS.md"
GITIGNORE = PROJECT_ROOT / ".gitignore"
DATATRAN_CSV = RAW_DIR / "dados" / "datatran2026.csv"
DATATRAN_ZIP = RAW_DIR / "dados" / "datatran2026.zip"


def _normalize_nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def _normalize_nfd(text: str) -> str:
    return unicodedata.normalize("NFD", text)


def test_challenge_1_raw_file_existence_and_parsing():
    """
    Challenge 1:
    Verify that all 10 files in raw/ exist, can be opened and parsed:
    - JSON for notebooks (nbformat, cells)
    - pypdf for PDFs (> 0 pages, extract text)
    - zipfile for zip (valid CRC)
    - csv for datatran2026.csv (header & rows)
    - macOS NFD vs NFC handling
    """
    expected_files = {
        "orientacoes/Trabalho Final – Pipeline de Ciência de Dados - Detalhe.pdf": "pdf",
        "orientacoes/Exercício Prático - Aula AM.pdf": "pdf",
        "dados/datatran2026.zip": "zip",
        "dados/datatran2026.csv": "csv",
        "atividades/01-arvore-decisao-iris/Arvore_Decisao_Iris.ipynb": "notebook",
        "atividades/01-arvore-decisao-iris/Exercicio_Pratico_Arvore_de_Decisao_Iris.pdf": "pdf",
        "atividades/02-arvore-regressao-california/Árvore de Regressão California.ipynb": "notebook",
        "atividades/02-arvore-regressao-california/Tarefa Prática -Regressão com Árvores de Decisão.pdf": "pdf",
        "trabalho-final/etapa-1-aed/joao-ryan-yuri-datran-notebook.ipynb": "notebook",
        "trabalho-final/etapa-1-aed/joao-ryan-yuri-datran-relatorio.pdf": "pdf",
    }

    # Discover all physical files in raw/
    raw_files = [f for f in RAW_DIR.rglob("*") if f.is_file()]
    assert len(raw_files) == 10, f"Expected exactly 10 files in raw/, found {len(raw_files)}: {[str(f.relative_to(RAW_DIR)) for f in raw_files]}"

    # Test file presence and parsing for each expected file
    for rel_path_nfc, file_type in expected_files.items():
        # Find matching file on disk taking NFD/NFC into account
        matched_file = None
        for f in raw_files:
            rel = str(f.relative_to(RAW_DIR))
            if _normalize_nfc(rel) == _normalize_nfc(rel_path_nfc):
                matched_file = f
                break

        assert matched_file is not None, f"Expected file not found in raw/: {rel_path_nfc}"
        assert matched_file.exists(), f"File path does not exist: {matched_file}"
        assert matched_file.stat().st_size > 0, f"File is empty (0 bytes): {matched_file}"

        # Deep parsing checks
        if file_type == "notebook":
            with open(matched_file, "r", encoding="utf-8") as jf:
                nb_data = json.load(jf)
            assert "cells" in nb_data, f"Notebook {matched_file} missing 'cells' key"
            assert isinstance(nb_data["cells"], list) and len(nb_data["cells"]) > 0, f"Notebook {matched_file} has 0 cells"
            assert "nbformat" in nb_data, f"Notebook {matched_file} missing 'nbformat'"
            assert nb_data["nbformat"] >= 4, f"Notebook {matched_file} outdated nbformat: {nb_data['nbformat']}"

        elif file_type == "pdf":
            reader = pypdf.PdfReader(str(matched_file))
            assert len(reader.pages) > 0, f"PDF {matched_file} has 0 pages"
            # Verify text extractable from first page without corruption
            page_text = reader.pages[0].extract_text()
            assert len(page_text.strip()) > 10, f"PDF {matched_file} first page text too short or empty: {page_text[:50]}"

        elif file_type == "zip":
            with zipfile.ZipFile(str(matched_file), "r") as zf:
                test_result = zf.testzip()
                assert test_result is None, f"Zip CRC test failed on {matched_file}: {test_result}"
                assert "datatran2026.csv" in zf.namelist(), f"datatran2026.csv missing inside zip: {zf.namelist()}"

        elif file_type == "csv":
            with open(matched_file, "r", encoding="latin1") as cf:
                reader = csv.reader(cf, delimiter=";")
                header = next(reader)
                assert len(header) == 30, f"CSV header has {len(header)} columns; expected 30"
                row_count = sum(1 for _ in reader)
                assert row_count == 33694, f"CSV data rows = {row_count}; expected 33694"

    # Specific macOS NFD verification
    # Ensure accented files exist and can be accessed even if referenced by NFC or NFD string
    accented_rel_paths = [
        "atividades/02-arvore-regressao-california/Árvore de Regressão California.ipynb",
        "atividades/02-arvore-regressao-california/Tarefa Prática -Regressão com Árvores de Decisão.pdf",
        "orientacoes/Exercício Prático - Aula AM.pdf",
        "orientacoes/Trabalho Final – Pipeline de Ciência de Dados - Detalhe.pdf",
    ]
    for rel_str in accented_rel_paths:
        nfc_path = RAW_DIR / _normalize_nfc(rel_str)
        nfd_path = RAW_DIR / _normalize_nfd(rel_str)
        assert nfc_path.exists(), f"Path using NFC string does not exist: {nfc_path}"
        assert nfd_path.exists(), f"Path using NFD string does not exist: {nfd_path}"


def test_challenge_2_root_cleanliness_and_no_loose_files():
    """
    Challenge 2:
    Assert zero loose PDF/notebook/csv/zip files in project root.
    Check root directory hygiene for No Alien Artifacts.
    """
    root_entries = list(PROJECT_ROOT.iterdir())
    root_files = [f for f in root_entries if f.is_file()]

    prohibited_extensions = {".pdf", ".ipynb", ".csv", ".zip", ".tar", ".gz", ".rar", ".7z"}
    loose_violating_files = [
        f.name for f in root_files
        if f.suffix.lower() in prohibited_extensions
    ]
    assert len(loose_violating_files) == 0, (
        f"Alien Artifacts found in root directory: {loose_violating_files}. "
        "Root must contain zero loose raw files."
    )

    # Assert no non-hidden files other than approved documentation/governance
    allowed_root_files = {"AGENTS.md", "TEST_INFRA.md", "TEST_READY.md", ".gitignore"}
    for f in root_files:
        assert f.name in allowed_root_files, f"Unexpected loose file in root: {f.name}"


def test_challenge_3_datatran_csv_deep_integrity_and_sha256():
    """
    Challenge 3:
    Assert datatran2026.csv:
    - Shape (33694, 30)
    - Delimiter ';'
    - Encoding 'latin1'
    - Exactly 1 null in classificacao_acidente (33693 valid)
    - Compute and verify SHA256 of extracted csv against stream from zip
    """
    assert DATATRAN_CSV.exists(), f"datatran2026.csv missing at {DATATRAN_CSV}"
    assert DATATRAN_ZIP.exists(), f"datatran2026.zip missing at {DATATRAN_ZIP}"

    # Verify SHA256 of extracted CSV against zip stream
    with zipfile.ZipFile(DATATRAN_ZIP, "r") as zf:
        assert "datatran2026.csv" in zf.namelist()
        with zf.open("datatran2026.csv") as zf_stream:
            h_zip = hashlib.sha256()
            while chunk := zf_stream.read(65536):
                h_zip.update(chunk)
            zip_sha256 = h_zip.hexdigest()

    h_disk = hashlib.sha256()
    with open(DATATRAN_CSV, "rb") as f_disk:
        while chunk := f_disk.read(65536):
            h_disk.update(chunk)
    disk_sha256 = h_disk.hexdigest()

    assert zip_sha256 == disk_sha256, (
        f"SHA256 mismatch between zip stream and disk file!\n"
        f"Zip Stream: {zip_sha256}\n"
        f"Disk File:  {disk_sha256}"
    )

    # Verify DataFrame shape, encoding, delimiter, and target null
    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)
    assert df.shape == (33694, 30), f"Expected shape (33694, 30), got {df.shape}"

    # Target variable audit
    assert "classificacao_acidente" in df.columns, "Target column 'classificacao_acidente' not found"
    null_count = df["classificacao_acidente"].isna().sum()
    valid_count = df["classificacao_acidente"].notna().sum()
    assert null_count == 1, f"Expected exactly 1 null in classificacao_acidente, got {null_count}"
    assert valid_count == 33693, f"Expected exactly 33693 valid samples in classificacao_acidente, got {valid_count}"

    # Verify that the null row is indeed index 0 (id 742921)
    null_index = df[df["classificacao_acidente"].isna()].index.tolist()
    assert null_index == [0], f"Expected null row at index 0, found at {null_index}"
    assert df.loc[0, "id"] == 742921, f"Expected ID 742921 at null row, found {df.loc[0, 'id']}"

    # Verify target class distribution
    class_counts = df["classificacao_acidente"].value_counts()
    assert "Com Vítimas Feridas" in class_counts
    assert "Sem Vítimas" in class_counts
    assert "Com Vítimas Fatais" in class_counts
    assert class_counts["Com Vítimas Feridas"] == 26032
    assert class_counts["Sem Vítimas"] == 5195
    assert class_counts["Com Vítimas Fatais"] == 2466


def test_challenge_4_agents_md_governance_rules():
    """
    Challenge 4:
    Assert AGENTS.md:
    - Count lines (< 80)
    - Presence of CESAR School
    - Presence of Profa. Trícia
    - Presence of trio (Ryan, João, Yuri)
    - Presence of 4 principles (Working Clean, No Alien Artifacts, Decisão Registrada, Teste Intocado)
    - Presence of DATATRAN rules
    - Presence of directory map (raw/, context/, entregas/, tests/)
    """
    assert AGENTS_MD.exists(), "AGENTS.md does not exist"
    lines = AGENTS_MD.read_text(encoding="utf-8").splitlines()
    num_lines = len(lines)
    assert num_lines < 80, f"AGENTS.md exceeds line limit: {num_lines} lines (must be < 80)"

    text = AGENTS_MD.read_text(encoding="utf-8")
    lower_text = text.lower()

    # Academic context & trio
    assert "uesc" in lower_text, "UESC not mentioned in AGENTS.md"
    assert "trícia" in lower_text or "tricia" in lower_text, "Profa. Trícia not mentioned in AGENTS.md"
    assert "ryan" in lower_text, "Ryan not mentioned in AGENTS.md"
    assert "joão" in lower_text or "joao" in lower_text, "João not mentioned in AGENTS.md"
    assert "yuri" in lower_text, "Yuri not mentioned in AGENTS.md"

    # 4 Zumel & Mount principles
    assert "working clean" in lower_text, "'Working Clean' missing from AGENTS.md"
    assert "no alien artifacts" in lower_text or "alien artifacts" in lower_text, "'No Alien Artifacts' missing from AGENTS.md"
    assert "decisão registrada" in lower_text or "decisao registrada" in lower_text, "'Decisão Registrada' missing from AGENTS.md"
    assert "teste intocado" in lower_text, "'Teste Intocado' missing from AGENTS.md"

    # DATATRAN rules & anti-leakage
    assert "datatran" in lower_text, "DATATRAN not mentioned in AGENTS.md"
    assert "33.693" in text or "33693" in text, "33.693 clean samples count not mentioned in AGENTS.md"
    assert "classificacao_acidente" in text, "Target 'classificacao_acidente' not mentioned in AGENTS.md"

    leakage_vars = ["pessoas", "mortos", "feridos_leves", "feridos_graves", "ilesos", "ignorados", "feridos"]
    for lk in leakage_vars:
        assert lk in text, f"Leakage outcome variable '{lk}' not explicitly listed in AGENTS.md"

    admin_vars = ["id", "regional", "delegacia", "uop"]
    for adm in admin_vars:
        assert adm in text, f"Admin variable '{adm}' not listed in AGENTS.md"

    assert "80/20" in text, "Stratified split 80/20 not mentioned in AGENTS.md"
    assert "stratifiedkfold" in lower_text, "StratifiedKFold not mentioned in AGENTS.md"

    # Directory map
    for d in ["raw/", "context/", "entregas/", "tests/"]:
        assert d in text, f"Directory '{d}' missing from directory map in AGENTS.md"


def test_challenge_5_gitignore_rules_and_agents_protection():
    """
    Challenge 5:
    Assert .gitignore:
    - Caches (__pycache__, .pytest_cache) ignored
    - ipynb checkpoints (.ipynb_checkpoints) ignored
    - venvs (.venv, venv, env) ignored
    - .DS_Store ignored
    - .agents/ NOT ignored (explicit negation)
    """
    assert GITIGNORE.exists(), ".gitignore does not exist"
    content = GITIGNORE.read_text(encoding="utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip() and not line.startswith("#")]

    # Check rule tokens
    assert any("__pycache__" in rule for rule in lines), "__pycache__ missing from .gitignore"
    assert any(".pytest_cache" in rule for rule in lines), ".pytest_cache missing from .gitignore"
    assert any(".ipynb_checkpoints" in rule for rule in lines), ".ipynb_checkpoints missing from .gitignore"
    assert any(".venv" in rule for rule in lines), ".venv missing from .gitignore"
    assert any(".DS_Store" in rule for rule in lines), ".DS_Store missing from .gitignore"

    # Check that .agents/ is explicitly unignored
    assert "!.agents/" in lines, "Rule '!.agents/' missing from .gitignore"
    assert "!.agents/**" in lines, "Rule '!.agents/**' missing from .gitignore"

    # Pattern matching simulation
    def matches_gitignore(path_str: str) -> bool:
        ignored = False
        parts = path_str.split("/")
        for rule in lines:
            if rule.startswith("!"):
                neg_rule = rule[1:]
                # Check negation
                if fnmatch.fnmatch(path_str, neg_rule) or path_str.startswith(neg_rule.rstrip("/") + "/") or any(fnmatch.fnmatch(p, neg_rule.rstrip("/")) for p in parts):
                    ignored = False
            else:
                clean_rule = rule.rstrip("/")
                if fnmatch.fnmatch(path_str, rule) or fnmatch.fnmatch(path_str, f"*/{rule}") or fnmatch.fnmatch(path_str, f"{clean_rule}/*"):
                    ignored = True
                elif any(fnmatch.fnmatch(p, clean_rule) for p in parts):
                    ignored = True
                elif fnmatch.fnmatch(Path(path_str).name, rule):
                    ignored = True
        return ignored

    # Verify standard ignored paths
    assert matches_gitignore("__pycache__/test.cpython-314.pyc"), "__pycache__ should be ignored"
    assert matches_gitignore(".pytest_cache/v/cache/stepwise"), ".pytest_cache should be ignored"
    assert matches_gitignore(".ipynb_checkpoints/Untitled-checkpoint.ipynb"), ".ipynb_checkpoints should be ignored"
    assert matches_gitignore("subfolder/.ipynb_checkpoints/test.ipynb"), "nested .ipynb_checkpoints should be ignored"
    assert matches_gitignore(".venv/bin/python"), ".venv should be ignored"
    assert matches_gitignore("venv/bin/activate"), "venv should be ignored"
    assert matches_gitignore("env/bin/pip"), "env should be ignored"
    assert matches_gitignore(".DS_Store"), ".DS_Store should be ignored"
    assert matches_gitignore("raw/dados/.DS_Store"), "nested .DS_Store should be ignored"

    # Verify .agents/ is NOT ignored
    assert not matches_gitignore(".agents/teamwork/plan.md"), ".agents/teamwork/plan.md MUST NOT be ignored!"
    assert not matches_gitignore(".agents/rules.md"), ".agents/rules.md MUST NOT be ignored!"


def test_challenge_6_adversarial_utf8_decode_failure():
    """
    Challenge 6 (Adversarial stress test):
    Attempting to decode datatran2026.csv with UTF-8 must fail (UnicodeDecodeError).
    This proves that latin1 encoding is strictly necessary and prevents silent data corruption.
    """
    with open(DATATRAN_CSV, "rb") as f:
        raw_bytes = f.read(100_000)

    with pytest.raises(UnicodeDecodeError):
        raw_bytes.decode("utf-8")


def test_challenge_7_raw_directory_exact_subfolder_structure():
    """
    Challenge 7:
    Verify exact subfolder structure under raw/ and zero unexpected files.
    """
    expected_subdirs = {
        "orientacoes",
        "dados",
        "atividades",
        "atividades/01-arvore-decisao-iris",
        "atividades/02-arvore-regressao-california",
        "trabalho-final",
        "trabalho-final/etapa-1-aed",
    }
    actual_subdirs = {
        str(p.relative_to(RAW_DIR))
        for p in RAW_DIR.rglob("*")
        if p.is_dir()
    }
    assert actual_subdirs == expected_subdirs, f"Unexpected subdirs in raw/: {actual_subdirs ^ expected_subdirs}"


if __name__ == "__main__":
    print("Executing Standalone Adversarial Verification Suite for M1...")
    tests = [
        test_challenge_1_raw_file_existence_and_parsing,
        test_challenge_2_root_cleanliness_and_no_loose_files,
        test_challenge_3_datatran_csv_deep_integrity_and_sha256,
        test_challenge_4_agents_md_governance_rules,
        test_challenge_5_gitignore_rules_and_agents_protection,
        test_challenge_6_adversarial_utf8_decode_failure,
        test_challenge_7_raw_directory_exact_subfolder_structure,
    ]
    for t in tests:
        print(f"Running {t.__name__}...", end=" ", flush=True)
        t()
        print("PASS")
    print("All M1 Adversarial Challenge tests PASSED successfully!")

