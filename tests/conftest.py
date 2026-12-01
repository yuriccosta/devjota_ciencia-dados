"""
Shared fixtures, configuration, and authoritative specifications for E2E tests.
Derived strictly from ORIGINAL_REQUEST.md, PROJECT.md, and academic specifications.
"""

import os
import re
import subprocess
from pathlib import Path
import pytest
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Paths
RAW_DIR = PROJECT_ROOT / "raw"
RAW_DADOS_DIR = RAW_DIR / "dados"
DATATRAN_CSV = RAW_DADOS_DIR / "datatran2026.csv"
DATATRAN_ZIP = RAW_DADOS_DIR / "datatran2026.zip"

RAW_ORIENTACOES_DIR = RAW_DIR / "orientacoes"
RAW_ATIVIDADES_DIR = RAW_DIR / "atividades"
RAW_IRIS_DIR = RAW_ATIVIDADES_DIR / "01-arvore-decisao-iris"
RAW_CALIFORNIA_DIR = RAW_ATIVIDADES_DIR / "02-arvore-regressao-california"
RAW_TRABALHO_FINAL_DIR = RAW_DIR / "trabalho-final" / "etapa-1-aed"

AGENTS_MD = PROJECT_ROOT / "AGENTS.md"
GITIGNORE = PROJECT_ROOT / ".gitignore"

CONTEXT_DIR = PROJECT_ROOT / "context"
CONTEXT_INDEX = CONTEXT_DIR / "INDEX.md"
CONTEXT_DADOS_DIR = CONTEXT_DIR / "dados"
CONTEXT_ORIENTACOES_DIR = CONTEXT_DIR / "orientacoes"
CONTEXT_ATIVIDADES_DIR = CONTEXT_DIR / "atividades"
CONTEXT_TRABALHO_FINAL_DIR = CONTEXT_DIR / "trabalho-final"

ENTREGAS_DIR = PROJECT_ROOT / "entregas" / "semana-1-fases-6-7"
NOTEBOOK_PATH = ENTREGAS_DIR / "joao-ryan-yuri-datran-fases6e7.ipynb"
FICHA_MD_PATH = ENTREGAS_DIR / "ficha-de-proposta-entrega1.md"
FICHA_PDF_PATH = ENTREGAS_DIR / "ficha-de-proposta-entrega1.pdf"

# Authoritative Constants derived from Explorer & Spec Miner surveys
EXPECTED_RAW_FILES_MAP = {
    "orientacoes": [
        "Trabalho Final – Pipeline de Ciência de Dados - Detalhe.pdf",
        "Exercício Prático - Aula AM.pdf",
    ],
    "dados": [
        "datatran2026.zip",
        "datatran2026.csv",
    ],
    "atividades/01-arvore-decisao-iris": [
        "Arvore_Decisao_Iris.ipynb",
        "Exercicio_Pratico_Arvore_de_Decisao_Iris.pdf",
    ],
    "atividades/02-arvore-regressao-california": [
        "Árvore de Regressão California.ipynb",
        "Tarefa Prática -Regressão com Árvores de Decisão.pdf",
    ],
    "trabalho-final/etapa-1-aed": [
        "joao-ryan-yuri-datran-notebook.ipynb",
        "joao-ryan-yuri-datran-relatorio.pdf",
    ],
}

EXPECTED_DATATRAN_COLUMNS = [
    "id", "data_inversa", "dia_semana", "horario", "uf", "br", "km",
    "municipio", "causa_acidente", "tipo_acidente", "classificacao_acidente",
    "fase_dia", "sentido_via", "condicao_metereologica", "tipo_pista",
    "tracado_via", "uso_solo", "pessoas", "mortos", "feridos_leves",
    "feridos_graves", "ilesos", "ignorados", "feridos", "veiculos",
    "latitude", "longitude", "regional", "delegacia", "uop"
]

EXPECTED_LEAKAGE_COLUMNS = [
    "pessoas", "mortos", "feridos_leves", "feridos_graves",
    "ilesos", "ignorados", "feridos"
]

EXPECTED_ADMIN_COLUMNS = [
    "id", "regional", "delegacia", "uop"
]

EXPECTED_TOTAL_ROWS_IN_CSV = 33695  # 1 header + 33694 samples
EXPECTED_CLEAN_SAMPLES = 33693      # 33694 - 1 row where classificacao_acidente is NA
EXPECTED_TRAIN_SAMPLES = 26954      # 80% stratified
EXPECTED_TEST_SAMPLES = 6739        # 20% stratified

EXPECTED_CLASS_PROPORTIONS = {
    "Com Vítimas Feridas": 0.7726,
    "Sem Vítimas": 0.1542,
    "Com Vítimas Fatais": 0.0732,
}

EXPECTED_HYPOTHESIS_STATUS = {
    "H1": "Mantida com ressalva",
    "H2": "Confirmada",
    "H3": "Descartada",
    "H4": "Mantida com ressalva",
}

EXPECTED_AUTHORS = ["Ryan", "João", "Yuri"]
EXPECTED_PROFESSOR = "Trícia"


def extract_yaml_frontmatter(content: str):
    """Extract and parse YAML frontmatter from markdown content."""
    pattern = r"^---\s*\n(.*?)\n---\s*\n"
    match = re.match(pattern, content, re.DOTALL)
    if not match:
        return None, content
    raw_yaml = match.group(1)
    body = content[match.end():]
    data = yaml.safe_load(raw_yaml)
    return data, body


def run_cmd(cmd_list, timeout=120):
    """Run command and return CompletedProcess."""
    return subprocess.run(
        cmd_list,
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=timeout
    )
