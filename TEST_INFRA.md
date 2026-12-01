# TEST_INFRA — Arquitetura da Suíte de Testes E2E (Tiers 1–4)

## 1. Visão Geral e Princípios
A suíte de testes ponta a ponta (*End-to-End* / E2E) do projeto `ciencia-de-dados` é projetada sob o paradigma **caixa-opaca** (*opaque-box*), derivando suas expectativas estritamente de `ORIGINAL_REQUEST.md`, `PROJECT.md` e das rubricas acadêmicas oficiais da disciplina.

A suíte segue os 4 princípios fundamentais de governança (Zumel & Mount):
1. **Working Clean**: Todos os artefatos de código e notebooks executam do início ao fim sem warnings destrutivos ou erros.
2. **No Alien Artifacts**: Nenhum arquivo temporário, lixo de execução ou resíduo estranho polui a árvore de produção.
3. **Decisão Registrada**: Rastreabilidade integral de variáveis descartadas e transformações estatísticas.
4. **Conjunto de Teste Intocado**: 0% de vazamento de dados (*data leakage*); teste (20%) totalmente selado.

---

## 2. Matriz de Requisitos e Critérios de Aceite

| ID | Requisito | Escopo & Critérios de Aceite |
|---|---|---|
| **R1** | Organização `/raw` e Governança | Raiz limpa de originais; 9 arquivos alocados em 5 subdiretórios semânticos; `datatran2026.csv` extraído com integridade (`latin1`, `;`, 33.695 linhas); `AGENTS.md` presente e conciso (<80 linhas); `.gitignore` cobrindo Python, Jupyter, macOS e `.venv`. |
| **R2** | Camada de Contexto `/context` | Todos os `.md` com YAML frontmatter válido e campos obrigatórios (`title`, `doc_type`/`type`, `summary`, `tags`); `context/INDEX.md` com catálogo completo, variáveis do `datatran2026`, status das hipóteses H1–H4 e fases 0–14; documentação fiel de regras e atividades. |
| **R3** | Entrega 1 (Fases 6 e 7) + Ficha | `joao-ryan-yuri-datran-fases6e7.ipynb` executável do início ao fim sem erros (*Working Clean*); split estratificado 80/20 antes do pré-processamento (treino: 26.954, teste: 6.739); 0% de vazamento de teste; `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` com `Pipeline`/`ColumnTransformer`; baselines de `DummyClassifier` (`most_frequent`, `stratified`, `uniform`, `prior`); `ficha-de-proposta-entrega1.pdf` com rigorosamente 1 página. |
| **R4** | Git, GitHub Privado e Colaboração | Repositório Git inicializado com branch `main`; remote configurado para `ryanribeiroz/ciencia-de-dados`; repositório GitHub com visibilidade estritamente privada; colaborador `yuriccosta` convidado com permissão de escrita/push; pendência do usuário de João Vítor documentada. |

---

## 3. Pirâmide de Testes em 4 Tiers

### Tier 1: Feature Coverage (Cobertura de Requisitos)
Verifica a presença, estrutura formal e comportamento padrão de cada funcionalidade declarada em R1, R2, R3 e R4.
- Mínimo de 5 casos de teste por requisito (total: 20 testes).
- Foco: Happy-path e existência de artefatos estruturados.

### Tier 2: Boundary & Corner Cases (Limites e Casos de Borda)
Testa os limites rigorosos de especificação e restrições de formato:
- `AGENTS.md`: contagem estrita de linhas `< 80` (não apenas `<= 80`).
- `ficha-de-proposta-entrega1.pdf`: contagem de páginas rigorosamente `== 1` via parser binário `pypdf`.
- `datatran2026.csv`: remoção de exatamente 1 linha `NA` na coluna alvo `classificacao_acidente`, resultando em exatamente 33.693 amostras válidas.
- Partição 80/20: exatamente 26.954 amostras de treino e 6.739 amostras de teste, com conservação de proporções das 3 classes dentro de tolerância de 0,1%.
- Encoding e separador: leitura de caracteres acentuados em `latin1` e delimitador `;`.
- Git: visibilidade remota é booleano `true` para `isPrivate`.

### Tier 3: Cross-Feature Combinations (Interações Cruzadas)
Verifica os contratos de interface entre diferentes subsistemas:
- **Raw Data ↔ Context Schema**: As 30 colunas documentadas no dicionário de dados em `/context` coincidem perfeitamente em nome e ordem com as colunas de `raw/dados/datatran2026.csv`.
- **Context Exclusion ↔ ML Pipeline Leakage**: As colunas administrativas e de desfecho marcadas para exclusão em `/context` são exatamente as variáveis removidas da matriz $X$ no pipeline do notebook.
- **Hypothesis Status ↔ Notebook Findings**: Os status das hipóteses H1–H4 no `context/INDEX.md` refletem fielmente os resultados da AED da Etapa 1.
- **Model Baselines ↔ Ficha de Proposta**: As métricas de F1-Macro e Recall Fatal documentadas na Ficha de Proposta coincidem com os cálculos executados no notebook.
- **Working Clean ↔ Gitignore**: Arquivos gerados durante a execução dos testes ou notebooks não sujam o `git status` graças ao `.gitignore`.

### Tier 4: Real-World Workload Scenarios (Cargas e Execução Real)
Exercita a esteira completa em condições reais de produção acadêmica:
- **Execução Real do Notebook**: Conversão e execução do notebook `joao-ryan-yuri-datran-fases6e7.ipynb` via `nbconvert`/`nbclient`, validando que todas as células rodam sequencialmente com código de saída 0 e sem exceções.
- **Validação de Desempenho Estatístico**: O modelo de Árvore de Decisão com pesos balanceados atinge $F1\text{-Macro} > 0,2906$ (superando o baseline ingênuo `most_frequent`) e $Recall_{\text{fatal}} > 0,50$ na validação cruzada estratificada de 5 folds.
- **Inspeção Forense do PDF**: O arquivo `ficha-de-proposta-entrega1.pdf` é inspecionado textualmente via `pypdf` para confirmar a presença das 7 seções obrigatórias exigidas pela Profa. Trícia.

---

## 4. Estrutura de Diretórios de Teste

```
tests/
├── __init__.py
├── conftest.py                             # Caminhos base, fixtures, helpers de validação
├── run_e2e_tests.py                        # Runner CLI com filtros (--tier, --req, --verbose)
├── tier1_feature_coverage/
│   ├── __init__.py
│   ├── test_r1_raw_governance.py           # 5 testes: R1 coverage
│   ├── test_r2_context_layer.py            # 5 testes: R2 coverage
│   ├── test_r3_modeling_delivery.py        # 5 testes: R3 coverage
│   └── test_r4_git_collaboration.py        # 5 testes: R4 coverage
├── tier2_boundary_corner/
│   ├── __init__.py
│   ├── test_r1_boundaries.py               # 5 testes: limites R1 (<80 linhas, latin1, etc.)
│   ├── test_r2_boundaries.py               # 5 testes: limites R2 (YAML rigoroso, schema 30 cols)
│   ├── test_r3_boundaries.py               # 5 testes: limites R3 (PDF 1 pág, 26954/6739 split)
│   └── test_r4_boundaries.py               # 5 testes: limites R4 (private repo, main branch)
├── tier3_cross_feature/
│   ├── __init__.py
│   ├── test_raw_context_consistency.py     # Schema raw vs context
│   ├── test_data_pipeline_contract.py      # Exclusion contract & leak-free split
│   └── test_git_artifact_integrity.py      # Git status limpo vs .gitignore
└── tier4_real_world_workloads/
    ├── __init__.py
    ├── test_notebook_clean_execution.py    # Execução real do notebook
    ├── test_models_vs_baselines.py         # Superação dos baselines ingênuos
    └── test_pdf_rendering_inspection.py    # Inspeção de 1 página e texto do PDF
```

---

## 5. Execução e Critérios de Sucesso

### Comando de Execução Principal
```bash
/tmp/cd_venv/bin/python tests/run_e2e_tests.py
```
Ou com opções de filtro:
```bash
/tmp/cd_venv/bin/python tests/run_e2e_tests.py --tier 1
/tmp/cd_venv/bin/python tests/run_e2e_tests.py --tier 2
/tmp/cd_venv/bin/python tests/run_e2e_tests.py --tier 3
/tmp/cd_venv/bin/python tests/run_e2e_tests.py --tier 4
/tmp/cd_venv/bin/python tests/run_e2e_tests.py --req R1
```
Também compatível com pytest:
```bash
/tmp/cd_venv/bin/pytest tests/ -v
```

### Critério de Sucesso Global
- Exit code: `0` em caso de 100% de aprovação.
- Relatório visual formatado no terminal com discriminação por Tier e Requisito.
- Diagnóstico detalhado em caso de falha indicando o arquivo, critério violado e valor observado vs esperado.
