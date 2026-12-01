"""
Adversarial Challenge Test Suite for Milestone M2 (Camada de Contexto Semântico /context).
Authored by Challenger 2 (critic / specialist).
Verifies all M2 challenge requirements, edge cases, cross-references, leakage exclusions,
and numerical consistency against raw data.
"""

from pathlib import Path
import re
import pandas as pd
import pytest
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONTEXT_DIR = PROJECT_ROOT / "context"
RAW_DIR = PROJECT_ROOT / "raw"
DATATRAN_CSV = RAW_DIR / "dados" / "datatran2026.csv"
INDEX_MD = CONTEXT_DIR / "INDEX.md"
SCHEMA_MD = CONTEXT_DIR / "dados" / "datatran2026-schema.md"
PIPELINE_MD = CONTEXT_DIR / "orientacoes" / "trabalho-final-pipeline.md"
AED_MD = CONTEXT_DIR / "trabalho-final" / "etapa-1-aed.md"

EXPECTED_LEAKAGE = [
    "pessoas",
    "mortos",
    "feridos_leves",
    "feridos_graves",
    "ilesos",
    "ignorados",
    "feridos",
]

EXPECTED_ADMIN = [
    "id",
    "regional",
    "delegacia",
    "uop",
]

EXPECTED_PREDICTORS = [
    "data_inversa",
    "dia_semana",
    "horario",
    "uf",
    "br",
    "km",
    "municipio",
    "causa_acidente",
    "tipo_acidente",
    "fase_dia",
    "sentido_via",
    "condicao_metereologica",
    "tipo_pista",
    "tracado_via",
    "uso_solo",
    "veiculos",
    "latitude",
    "longitude",
]


def test_challenge_1_pipeline_phases_cross_references():
    """
    Challenge 1:
    Verify cross-references between the 15 pipeline phases (Fases 0 to 14)
    in context/INDEX.md and the source documents.
    """
    assert INDEX_MD.exists(), "context/INDEX.md does not exist"
    assert PIPELINE_MD.exists(), "context/orientacoes/trabalho-final-pipeline.md does not exist"
    assert AED_MD.exists(), "context/trabalho-final/etapa-1-aed.md does not exist"

    index_text = INDEX_MD.read_text(encoding="utf-8")
    pipeline_text = PIPELINE_MD.read_text(encoding="utf-8")
    aed_text = AED_MD.read_text(encoding="utf-8")

    # 1. Check all 15 phases appear in INDEX.md table
    for phase_num in range(15):
        phase_str = f"Fase {phase_num}"
        assert phase_str in index_text, f"'{phase_str}' missing from context/INDEX.md"

    # 2. Check all 15 phases are defined and detailed in trabalho-final-pipeline.md
    for phase_num in range(15):
        phase_pattern = rf"Fase {phase_num}\b"
        assert re.search(phase_pattern, pipeline_text), (
            f"'{phase_pattern}' is not documented in context/orientacoes/trabalho-final-pipeline.md"
        )

    # 3. Check phases 0 through 4 are documented in etapa-1-aed.md
    for phase_num in range(5):
        phase_pattern = rf"Fase {phase_num}\b"
        assert re.search(phase_pattern, aed_text), (
            f"'{phase_pattern}' is not documented in context/trabalho-final/etapa-1-aed.md"
        )

    # 4. Extract referenced files from INDEX.md table and ensure all exist
    # Matches markdown links [label](path)
    links = re.findall(r"\[.*?\]\((.*?)\)", index_text)
    for link in links:
        # ignore anchors or external urls if any
        if link.startswith("http") or link.startswith("#"):
            continue
        clean_path = link.split("#")[0]
        # Resolve relative to context/
        target_path = (CONTEXT_DIR / clean_path).resolve()
        assert target_path.exists(), f"Link '{link}' in INDEX.md points to non-existent file: {target_path}"


def test_challenge_2_leakage_and_admin_variables_strictly_forbidden():
    """
    Challenge 2:
    Verify that outcome leakage variables ('pessoas', 'mortos', 'feridos_leves',
    'feridos_graves', 'ilesos', 'ignorados', 'feridos') and administrative variables
    ('id', 'regional', 'delegacia', 'uop') are explicitly documented as discarded/forbidden
    for feature matrix in context/dados/datatran2026-schema.md.
    """
    assert SCHEMA_MD.exists(), "context/dados/datatran2026-schema.md does not exist"
    schema_text = SCHEMA_MD.read_text(encoding="utf-8")

    # Verify section 3.2: Target Leakage - Descarte Obrigatório
    assert "Variáveis de Desfecho Pós-Acidente" in schema_text
    assert "Target Leakage" in schema_text
    assert "Descarte Obrigatório" in schema_text

    for var in EXPECTED_LEAKAGE:
        # Must be in section 3.2
        assert f"`{var}`" in schema_text, f"Leakage var `{var}` not formatted in schema"

    # Verify section 3.3: Metadados Administrativos - Descarte Obrigatório
    assert "Metadados Administrativos Internos da PRF" in schema_text
    for var in EXPECTED_ADMIN:
        assert f"`{var}`" in schema_text, f"Admin var `{var}` not formatted in schema"

    # Verify section 3.4: Eligible Predictors MUST NOT contain any leakage or admin variable
    sec_3_4_match = re.search(
        r"### 3\.4\..*?\n(.*?)(?=\n---|\n## |\Z)", schema_text, re.DOTALL
    )
    assert sec_3_4_match, "Section 3.4 (Atributos Preditores Elegíveis) not found"
    sec_3_4_text = sec_3_4_match.group(1)

    for var in EXPECTED_LEAKAGE:
        assert f"`{var}`" not in sec_3_4_text, (
            f"VIOLATION: Leakage variable '{var}' found inside Section 3.4 eligible predictors!"
        )

    for var in EXPECTED_ADMIN:
        assert f"`{var}`" not in sec_3_4_text, (
            f"VIOLATION: Administrative variable '{var}' found inside Section 3.4 eligible predictors!"
        )

    # Verify that Section 3.4 contains exactly the 18 eligible predictors
    for var in EXPECTED_PREDICTORS:
        assert f"`{var}`" in sec_3_4_text, f"Eligible predictor '{var}' missing from Section 3.4"

    # Verify column count: 7 leakage + 4 admin + 1 target + 18 predictors = 30 total columns
    assert len(EXPECTED_LEAKAGE) == 7
    assert len(EXPECTED_ADMIN) == 4
    assert len(EXPECTED_PREDICTORS) == 18
    assert len(EXPECTED_LEAKAGE) + len(EXPECTED_ADMIN) + len(EXPECTED_PREDICTORS) + 1 == 30


def test_challenge_3_schema_numbers_match_raw_datatran():
    """
    Challenge 3:
    Empirically verify all statistical numbers documented in context/dados/datatran2026-schema.md
    against the actual raw dataset raw/dados/datatran2026.csv.
    """
    assert DATATRAN_CSV.exists(), "datatran2026.csv missing"

    df = pd.read_csv(DATATRAN_CSV, sep=";", encoding="latin1", low_memory=False)

    # 1. Total raw records
    assert len(df) == 33694, f"Raw rows expected 33694, got {len(df)}"
    assert df.shape[1] == 30, f"Raw columns expected 30, got {df.shape[1]}"

    # 2. Null row in classificacao_acidente
    null_mask = df["classificacao_acidente"].isna()
    assert null_mask.sum() == 1, f"Expected exactly 1 null in target, got {null_mask.sum()}"
    null_id = df.loc[null_mask, "id"].iloc[0]
    assert int(null_id) == 742921, f"Expected null record id 742921, got {null_id}"

    # 3. Clean sample count
    df_clean = df.dropna(subset=["classificacao_acidente"])
    assert len(df_clean) == 33693, f"Clean sample count expected 33693, got {len(df_clean)}"

    # 4. Class counts and proportions
    class_counts = df_clean["classificacao_acidente"].value_counts().to_dict()
    assert class_counts["Com Vítimas Feridas"] == 26032, f"Got {class_counts.get('Com Vítimas Feridas')}"
    assert class_counts["Sem Vítimas"] == 5195, f"Got {class_counts.get('Sem Vítimas')}"
    assert class_counts["Com Vítimas Fatais"] == 2466, f"Got {class_counts.get('Com Vítimas Fatais')}"

    # 5. Check percentages
    total = len(df_clean)
    prop_feridas = class_counts["Com Vítimas Feridas"] / total
    prop_sem = class_counts["Sem Vítimas"] / total
    prop_fatais = class_counts["Com Vítimas Fatais"] / total

    assert round(prop_feridas * 100, 2) == 77.26
    assert round(prop_sem * 100, 2) == 15.42
    assert round(prop_fatais * 100, 2) == 7.32

    # 6. Check 80/20 train/test split numbers
    train_count = round(total * 0.8)
    test_count = total - train_count
    assert train_count == 26954
    assert test_count == 6739


def test_challenge_4_markdown_links_and_frontmatter_in_all_context_files():
    """
    Challenge 4:
    Verify that every markdown file in context/ has strictly valid YAML frontmatter,
    starting on line 1, containing mandatory metadata fields, and that all relative links resolve.
    """
    md_files = list(CONTEXT_DIR.rglob("*.md"))
    assert len(md_files) >= 8, f"Expected at least 8 context markdown files, found {len(md_files)}"

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        lines = content.splitlines()

        # Frontmatter must start on line 1 with '---'
        assert lines[0].strip() == "---", f"{md_file} line 1 is not '---'"
        end_idx = -1
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                end_idx = idx
                break
        assert end_idx > 0, f"{md_file} has unclosed frontmatter"

        yaml_content = "\n".join(lines[1:end_idx])
        meta = yaml.safe_load(yaml_content)
        assert isinstance(meta, dict), f"{md_file} frontmatter is not a dict"
        assert "title" in meta, f"{md_file} missing 'title' in frontmatter"
        assert ("type" in meta or "doc_type" in meta), f"{md_file} missing 'type'/'doc_type' in frontmatter"
        assert "summary" in meta, f"{md_file} missing 'summary' in frontmatter"
        assert "tags" in meta and isinstance(meta["tags"], list), f"{md_file} 'tags' must be a list"
        assert "source_file" in meta, f"{md_file} missing 'source_file' in frontmatter"

        # Check source_file points to an existing file
        src_path = (PROJECT_ROOT / meta["source_file"]).resolve()
        assert src_path.exists(), f"{md_file} source_file '{meta['source_file']}' does not exist on disk"

        # Check relative markdown links within the body
        body = "\n".join(lines[end_idx + 1:])
        links = re.findall(r"\[.*?\]\((.*?)\)", body)
        for link in links:
            if link.startswith("http") or link.startswith("#") or link.startswith("mailto:"):
                continue
            clean_link = link.split("#")[0]
            # Link is relative to md_file.parent
            target = (md_file.parent / clean_link).resolve()
            assert target.exists(), f"Broken relative link '{link}' in {md_file} -> {target}"


def test_challenge_5_hypotheses_consistency():
    """
    Challenge 5:
    Verify that hypotheses H1 to H4 have identical status and statistical conclusions
    between context/INDEX.md and context/trabalho-final/etapa-1-aed.md.
    """
    index_text = INDEX_MD.read_text(encoding="utf-8")
    aed_text = AED_MD.read_text(encoding="utf-8")

    expected_statuses = {
        "H1": "Mantida com ressalva",
        "H2": "Confirmada",
        "H3": "Descartada",
        "H4": "Mantida com ressalva",
    }

    for h_code, status in expected_statuses.items():
        assert h_code in index_text
        assert h_code in aed_text
        assert status in index_text
        assert status in aed_text
