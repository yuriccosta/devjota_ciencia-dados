# TEST_READY — Suíte de Testes E2E Pronta para Execução

## 1. Visão Geral
A suíte de testes ponta a ponta (*End-to-End* / E2E) do projeto `ciencia-de-dados` está integralmente implementada, estruturada em **4 Tiers** e validada para execução automatizada.

- **Localização dos testes**: `tests/`
- **Runner Principal**: `tests/run_e2e_tests.py`
- **Total de Casos de Teste**: 53 testes
- **Princípio**: Caixa-opaca (*opaque-box*), derivado estritamente de `ORIGINAL_REQUEST.md`, `PROJECT.md` e das rubricas acadêmicas.

---

## 2. Comandos de Execução

### Execução da Suíte Completa
```bash
python3 tests/run_e2e_tests.py
```
*Ou utilizando o ambiente virtual Python com scikit-learn e nbconvert:*
```bash
/tmp/cd_venv/bin/python tests/run_e2e_tests.py
```

### Execução por Tier
```bash
python3 tests/run_e2e_tests.py --tier 1    # Tier 1: Feature Coverage (20 testes)
python3 tests/run_e2e_tests.py --tier 2    # Tier 2: Boundary & Corner Cases (20 testes)
python3 tests/run_e2e_tests.py --tier 3    # Tier 3: Cross-Feature Combinations (8 testes)
python3 tests/run_e2e_tests.py --tier 4    # Tier 4: Real-World Workload Scenarios (5 testes)
```

### Execução por Requisito Específico
```bash
python3 tests/run_e2e_tests.py --req R1    # Requisito 1: Organização e Governança (10 testes)
python3 tests/run_e2e_tests.py --req R2    # Requisito 2: Camada de Contexto (10 testes)
python3 tests/run_e2e_tests.py --req R3    # Requisito 3: Entrega 1 / Fases 6 e 7 (10 testes)
python3 tests/run_e2e_tests.py --req R4    # Requisito 4: Git e GitHub (10 testes)
```

### Execução Nativa via Pytest
```bash
/tmp/cd_venv/bin/pytest tests/ -v
```

---

## 3. Matriz de Cobertura por Tier e Requisito

| Tier | Descrição | R1 | R2 | R3 | R4 | Total |
|---|---|:---:|:---:|:---:|:---:|:---:|
| **Tier 1** | Feature Coverage (Happy Path & Presença de Artefatos) | 5 | 5 | 5 | 5 | **20** |
| **Tier 2** | Boundary & Corner Cases (Limites Rígidos, Formatos, Tolerâncias) | 5 | 5 | 5 | 5 | **20** |
| **Tier 3** | Cross-Feature Combinations (Contratos Cruzados, Schemas, Anti-Leakage) | 2 | 2 | 2 | 2 | **8** |
| **Tier 4** | Real-World Workloads (Execução Real de Notebook, PDF & Modelos) | — | — | 3 | 2 | **5** |
| **Total** | | **12** | **12** | **15** | **14** | **53** |

---

## 4. Checklist Detalhado de Features

### R1 — Organização `/raw` e Governança
- [x] Raiz livre de arquivos soltos de atividades e dados brutos (`test_r1_no_loose_original_files_in_root`)
- [x] Alocação dos 9 arquivos nas 5 pastas semânticas em `raw/` (`test_r1_semantic_folders_and_files_in_raw`)
- [x] Extração e legibilidade de `datatran2026.csv` com 30 colunas (`test_r1_datatran_extracted_and_readable`)
- [x] Presença de `AGENTS.md` com trio acadêmico e princípios de Zumel & Mount (`test_r1_agents_md_presence_and_required_sections`)
- [x] Regras de `.gitignore` para Python, Jupyter, macOS e `.venv` (`test_r1_gitignore_rules`)
- [x] Limite estrito de linhas `< 80` em `AGENTS.md` (`test_r1_agents_md_strict_line_limit`)
- [x] Exatamente 33.695 linhas em `datatran2026.csv` (`test_r1_datatran_exact_row_count`)
- [x] Decodificação de acentuação em `latin1` sem caracteres corrompidos (`test_r1_datatran_latin1_diacritics_decoding`)
- [x] Ausência de artefatos temporários ou resíduos estranhos (`test_r1_no_alien_artifacts_boundary`)
- [x] Ignorância de checkpoints e arquivos ocultos do SO (`test_r1_gitignore_corner_cases`)

### R2 — Camada de Contexto Otimizada para Agentes em `/context`
- [ ] Presença de `context/INDEX.md` estruturado (`test_r2_context_structure_and_index_presence`)
- [ ] YAML frontmatter válido com `title`, `summary`/`description` e `tags` em 100% dos `.md` (`test_r2_yaml_frontmatter_validity_in_all_context_docs`)
- [ ] `context/INDEX.md` catalogando orientações, dados, atividades e trabalho final (`test_r2_index_md_lists_documents_and_sections`)
- [ ] Schema de `datatran2026.csv` documentado em `context/dados/` (`test_r2_datatran_schema_documentation`)
- [ ] Status de H1–H4 e fases 0 a 14 documentados (`test_r2_hypothesis_status_and_pipeline_phases`)
- [ ] Frontmatter iniciando rigorosamente na linha 1 com `---` (`test_r2_yaml_frontmatter_starts_on_line_one`)
- [ ] Todas as 30 colunas referenciadas na documentação (`test_r2_index_references_all_30_datatran_columns`)
- [ ] Status literais das hipóteses conforme Etapa 1 (`test_r2_hypotheses_exact_status_boundary`)
- [ ] Ausência de links relativos quebrados no `INDEX.md` (`test_r2_no_broken_relative_markdown_links`)
- [ ] `tags` como listas com no mínimo 2 tags semânticas (`test_r2_frontmatter_tags_must_be_list_with_minimum_items`)

### R3 — Entrega 1 do Trabalho Final (Fases 6 e 7)
- [ ] Presença de notebook, ficha `.md` e ficha `.pdf` (`test_r3_delivery_files_presence`)
- [ ] Notebook válido em JSON / nbformat v4 com células sequenciais (`test_r3_notebook_valid_json_and_nbformat`)
- [ ] Partição 80/20 estratificada com `random_state=42` (`test_r3_notebook_stratified_split_implemented`)
- [ ] Baselines de `DummyClassifier` e métrica primária F1-Macro (`test_r3_dummy_classifier_and_metrics_in_notebook`)
- [ ] Ficha de Proposta cobrindo as 7 seções obrigatórias (`test_r3_ficha_de_proposta_required_sections`)
- [ ] `ficha-de-proposta-entrega1.pdf` com RIGOROSAMENTE 1 página (`test_r3_ficha_pdf_strictly_one_page`)
- [ ] Tratamento de exatamente 1 valor nulo no alvo, resultando em 33.693 amostras (`test_r3_target_na_boundary_handling`)
- [ ] Exatamente 26.954 amostras no treino e 6.739 no teste (`test_r3_split_exact_sample_counts`)
- [ ] Preservação das proporções de classe dentro de tolerância de 0,1% (`test_r3_stratified_split_class_proportion_tolerance`)
- [ ] StratifiedKFold configurado com `n_splits=5`, `shuffle=True`, `random_state=42` (`test_r3_stratified_kfold_parameters_in_notebook`)

### R4 — Git, GitHub Privado e Colaboradores
- [ ] Repositório Git inicializado com branch `main` (`test_r4_git_repository_initialized`, `test_r4_git_default_branch_is_main`)
- [ ] Remote `origin` apontando para `ryanribeiroz/ciencia-de-dados` (`test_r4_git_remote_origin_configured`)
- [ ] Repositório remoto configurado como estritamente privado (`test_r4_github_repo_private_visibility`, `test_r4_git_remote_visibility_strictly_private`)
- [ ] Colaborador `yuriccosta` convidado com permissão de escrita/push (`test_r4_collaborator_invited_and_joao_pending_documented`, `test_r4_collaborator_permissions_include_push`)
- [ ] Pendência do usuário GitHub de João Vítor documentada no repositório (`test_r4_joao_documentation_specifies_missing_handle`)

---

## 5. Status Atual e Verificabilidade Progressiva
- **M1 (Organização & Governança)**: 10/10 testes passando (100% de sucesso).
- **M2 (Camada de Contexto)**: Testes prontos e aguardando implementação dos arquivos Markdown em `context/`.
- **M3 (Entrega 1)**: Testes prontos para validação da Ficha de 1 página e execução do Notebook.
- **M4 (Git & GitHub)**: Testes prontos para verificação da visibilidade privada e colaboração.
- **M5 (Gate Final)**: A suíte completa será reexecutada pelo orchestrator para atestar a conformidade global antes da entrega.
