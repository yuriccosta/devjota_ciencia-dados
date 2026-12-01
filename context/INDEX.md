---
title: "Índice Global da Camada de Contexto — Ciência de Dados"
doc_type: "index"
summary: "Catálogo mestre da camada de documentação em Markdown, indexando orientações, dados, atividades práticas, trabalho final, dicionário das 30 variáveis e status das hipóteses H1 a H4."
tags: [master-index, context-layer, ciencia-de-dados, datatran, machine-learning, cesar-school]
source_file: "context/INDEX.md"
authors: ["Ryan Araújo Ribeiro", "João Vítor Guimarães", "Yuri Coutinho Costa"]
last_updated: "2026-11-10"
---

# Índice Global da Camada de Contexto — Ciência de Dados

## 1. Visão Geral e Governança do Repositório
- **Instituição de Ensino**: UESC (Universidade Estadual de Santa Cruz)
- **Curso / Período**: Ciência de Dados (Período Letivo 2026.1)
- **Docente Responsável**: Profa. Trícia Santos Souto
- **Equipe de Discentes**: Ryan Araújo Ribeiro, João Vítor Guimarães e Yuri Coutinho Costa
- **Base de Dados Oficial**: DATATRAN 2026 (Polícia Rodoviária Federal, registros de sinistros viários entre jan–jul 2026)
- **Princípios Metodológicos (Nina Zumel & John Mount)**:
  1. *Working Clean*: execução reproduzível sequencial de código sem intervenção manual.
  2. *No Alien Artifacts*: todo gráfico, tabela e métrica possui rastreabilidade direta a células de código.
  3. *Decisão Registrada*: todas as escolhas técnicas justificadas com evidências em quadros de auditoria.
  4. *Teste Intocado*: partição de teste (20%) congelada antes do pré-processamento e avaliada uma única vez.

---

## 2. Catálogo Mestre de Documentos da Camada `/context`

A camada `/context` provê documentação estruturada em Markdown com metadados YAML frontmatter padronizados, facilitando o consumo por agentes autônomos, pesquisadores e sistemas de LLM:

| Seção Temática | Documento Indexado | Tipo | Resumo Executivo | Tags Semânticas |
|---|---|---|---|---|
| **Orientações** | [Diretrizes do Trabalho Final — Pipeline](orientacoes/trabalho-final-pipeline.md) | `orientation` | Guia completo cobrindo Fases 0 a 14, princípios de Zumel & Mount, rubrica e modelo de proposta. | `machine-learning`, `pipeline`, `governanca`, `avaliacao` |
| **Orientações** | [Orientações: Exercício Prático de AM](orientacoes/exercicio-pratico-aula-am.md) | `orientation` | Instruções da aula prática de aprendizado supervisionado com árvores de decisão e explicabilidade. | `machine-learning`, `decision-tree`, `classificacao`, `orientacao-didatica` |
| **Orientações** | [Orientações: Regressão com Árvores](orientacoes/tarefa-pratica-regressao-arvores.md) | `orientation` | Diretrizes para árvores de regressão contínua e modelos de ensemble no dataset California Housing. | `machine-learning`, `regression`, `decision-tree`, `california-housing`, `ensemble` |
| **Dados** | [Dicionário de Dados e Esquema: DATATRAN 2026](dados/datatran2026-schema.md) | `schema` | Esquema das 30 colunas de `datatran2026.csv`, distribuição do alvo, regras de descarte e anti-vazamento. | `datatran`, `prf`, `data-dictionary`, `schema`, `data-leakage` |
| **Atividades** | [Síntese Prática: Árvore de Decisão no Iris](atividades/01-arvore-decisao-iris.md) | `activity` | Síntese de classificação multiclasse no dataset Iris, hiperparâmetros de poda e regras hierárquicas. | `iris`, `decision-tree`, `machine-learning`, `classificacao`, `explicabilidade` |
| **Atividades** | [Síntese Prática: Regressão em California Housing](atividades/02-arvore-regressao-california.md) | `activity` | Síntese de regressão contínua, curva de complexidade `max_depth` e comparação com Random Forest / Gradient Boosting. | `california-housing`, `regression`, `decision-tree`, `random-forest`, `gradient-boosting`, `ensemble` |
| **Trabalho Final** | [Síntese da Etapa 1: Análise Exploratória (AED)](trabalho-final/etapa-1-aed.md) | `report` | Síntese da AED da Etapa 1 cobrindo Fases 0 a 4, auditoria das 30 colunas, hipóteses H1 a H4 e vazamentos de dados. | `eda`, `datatran`, `estatistica`, `hipoteses`, `auditoria`, `data-leakage` |

---

## 3. Matriz de Rastreamento das 15 Fases do Pipeline (Fases 0 a 14)

O desenvolvimento do Trabalho Final estrutura-se em 15 fases articuladas em dois blocos metodológicos, distribuídas pelas semanas letivas da disciplina:

| Bloco | Fase | Nome da Fase | Pergunta Central e Escopo Metodológico | Arquivos Associados | Marco / Semana |
|---|---|---|---|---|---|
| **A** | **Fase 0** | Inspeção e Hipóteses | Formulação do problema (Caminho A), formulação de H1–H4 e descarte imediato de vazamento de alvo. | `trabalho-final/etapa-1-aed.md`, `dados/datatran2026-schema.md` | Etapa 1 / Semana 0 |
| **A** | **Fase 1** | Condicionamento | Tratamento de NAs, conversão vírgula/ponto, criação de flags de anomalia (`km_isBAD`). | `trabalho-final/etapa-1-aed.md`, `dados/datatran2026-schema.md` | Etapa 1 / Semana 0 |
| **A** | **Fase 2** | Engenharia de Atributos | Log10 em `veiculos`, Z-Score em contínuas, One-Hot e Target Encoding com Laplace. | `trabalho-final/etapa-1-aed.md` | Etapa 1 / Semana 0 |
| **A** | **Fase 3** | Bivariada / Multivariada | Testes de hipóteses estatísticas (ANOVA, Kruskal-Wallis, Qui-Quadrado, V de Cramér). | `trabalho-final/etapa-1-aed.md` | Etapa 1 / Semana 0 |
| **A** | **Fase 4** | Colinearidade | Remoção de colinearidade perfeita ($|r|=1,0$) e redução iterativa de $VIF \le 2,75$. | `trabalho-final/etapa-1-aed.md` | Etapa 1 / Semana 0 |
| **A** | **Fase 5** | Conexão com ML | Justificativa empírica das famílias de modelos com base na topologia da AED. | `orientacoes/trabalho-final-pipeline.md` | Etapa 1 / Semana 0 |
| **B** | **Fase 6** | Formulação do Problema | Definição da tarefa multiclasse (`classificacao_acidente`), baselines `DummyClassifier`, métrica F1-Macro e Recall Fatal. | `orientacoes/trabalho-final-pipeline.md`, `entregas/semana-1-fases-6-7/` | Entrega 1 / Semana 1 |
| **B** | **Fase 7** | Particionamento e Anti-Vazamento | Split estratificado 80/20, `StratifiedKFold` 5 splits, encapsulamento estrito em `Pipeline`/`ColumnTransformer`. | `orientacoes/trabalho-final-pipeline.md`, `entregas/semana-1-fases-6-7/` | Entrega 1 / Semana 1 |
| **B** | **Fase 8** | Ajustes Pré-Modelagem | Adaptações específicas por estimador (escalonamento, esparsidade). | `orientacoes/trabalho-final-pipeline.md` | Entrega 2 / Semana 2 |
| **B** | **Fase 9** | Ausentes e Sintéticos | Comparação sistemática de métodos de imputação e geração controlada de amostras na validação cruzada. | `orientacoes/trabalho-final-pipeline.md` | Entrega 2 / Semana 2 |
| **B** | **Fase 10** | Desbalanceamento | Avaliação de `class_weight='balanced'`, sub/sobeamostragem e ajuste de limiar com reporte de desvio-padrão. | `orientacoes/trabalho-final-pipeline.md` | Entrega 3 / Semana 3 |
| **B** | **Fase 11** | Modelagem e Hiperparâmetros | Sintonia sistemática de hiperparâmetros para Árvore de Decisão e Gradient Boosting via CV. | `orientacoes/trabalho-final-pipeline.md` | Entrega 3 / Semana 3 |
| **B** | **Fase 12** | Comparação de Desempenho | Ranking estatístico pareado (Wilcoxon/Friedman) e avaliação única e definitiva no conjunto de teste selado. | `orientacoes/trabalho-final-pipeline.md` | Entrega 4 / Semana 4 |
| **B** | **Fase 13** | Interpretação e Explicabilidade | Importâncias por permutação, árvores de inferência, PDP/ICE e reconciliação conclusiva com H1–H4. | `orientacoes/trabalho-final-pipeline.md` | Entrega 4 / Semana 4 |
| **B** | **Fase 14** | Conclusão e Auditoria | Síntese de valor para a PRF, Quadro de Decisões, Quadro de Descarte estendido e relatório final. | `orientacoes/trabalho-final-pipeline.md` | Entrega Final / Semana 5 |

---

## 4. Matriz de Hipóteses de Negócio da Etapa 1 (H1 a H4)

A tabela abaixo sintetiza o diagnóstico estatístico e o status conclusivo para as quatro hipóteses investigadas:

| Código | Hipótese Teórica Formulada | Variáveis Envolvidas | Teste Aplicado | Resultado Empírico Observado | Status Conclusivo |
|---|---|---|---|---|---|
| **H1** | Céu claro e pista reta aumentam a severidade do sinistro devido ao excesso de confiança e altas velocidades. | `condicao_metereologica`, `tracado_via`, gravidade | Qui-Quadrado e V de Cramér | $V = 0,030$, $\chi^2 = 30,2$, $p = 3,9 \times 10^{-8}$. Estatisticamente significante pela amostra massiva, porém magnitude do efeito é desprezível. | **Mantida com ressalva** |
| **H2** | Acidentes de madrugada envolvem menos veículos, mas matam proporcionalmente mais. | `fase_dia` ('Plena Noite'), `veiculos`, `mortos` | Mann-Whitney U e Teste de Proporções | Veículos: $p = 2,6 \times 10^{-56}$; Taxa de óbito: 10,5% na madrugada vs 5,7% de dia ($p < 10^{-50}$). | **Confirmada** |
| **H3** | A tipologia do acidente muda substancialmente entre estados da federação devido à infraestrutura e frota. | `uf`, `tipo_acidente` | Qui-Quadrado e V de Cramér | $V = 0,081$, $\chi^2 = 3496,0$, $p = 0,0$. Rejeição estatística com tamanho de efeito irrisório no contexto operacional. | **Descartada** |
| **H4** | Relevo/Região influencia o tipo de sinistro, gerando maior taxa de saída de pista em determinadas regiões. | `regiao` (agrupada de `uf`), `tipo_acidente` ('Saída de leito carroçável') | Qui-Quadrado e V de Cramér | $V = 0,103$, $\chi^2 = 354,6$, $p = 1,8 \times 10^{-75}$. Centro-Oeste registrou 22,4% de saídas de pista vs 10,4% no Nordeste. | **Mantida com ressalva** |

---

## 5. Dicionário Referencial das 30 Variáveis de `datatran2026.csv`

Para assegurar conformidade integral com a auditoria de dados e prevenir vazamento de informação, todas as 30 variáveis originais de `datatran2026.csv` (delimitador `;`, codificação `latin1`) estão documentadas e classificadas conforme seu papel metodológico:

| # | Nome da Coluna | Tipo Bruto | Classificação Metodológica | Tratamento / Decisão Registrada |
|---|---|---|---|---|
| 1 | `id` | Inteiro | Metadado Administrativo PRF | **Descartada na Fase 0** (controle sequencial sem valor físico/causal). |
| 2 | `data_inversa` | Data (`YYYY-MM-DD`) | Preditor Temporal | Extração de mês e dia da semana para engenharia de atributos. |
| 3 | `dia_semana` | Texto | Preditor Temporal | Categórica nominal; binarizada via One-Hot Encoding. |
| 4 | `horario` | Hora (`HH:MM:SS`) | Preditor Temporal | Extração da hora cheia (0–23); padronizada via Z-Score. |
| 5 | `uf` | Texto (2 letras) | Preditor Espacial | Target Encoding com suavização de Laplace ajustado estritamente no treino. |
| 6 | `br` | Inteiro / Float | Preditor Viário | Imputação de código categórico para rodovias ausentes/zeradas e Target Encoding. |
| 7 | `km` | Float (vírgula) | Preditor Viário | Conversão decimal vírgula $\rightarrow$ ponto; imputação pela mediana e indicador `km_isBAD`. |
| 8 | `municipio` | Texto | Preditor Espacial | Alta cardinalidade (> 1.000); Target Encoding com suavização de Laplace no treino. |
| 9 | `causa_acidente` | Texto | Preditor Dinâmico | Causa presumível; agrupamento e Target Encoding com Laplace no treino. |
| 10 | `tipo_acidente` | Texto | Preditor Dinâmico | Dinâmica do impacto; Target Encoding com Laplace ou One-Hot no treino. |
| 11 | `classificacao_acidente` | Texto | **Variável-Alvo Supervisionada** | **Alvo multiclasse** (Com Vítimas Feridas, Sem Vítimas, Com Vítimas Fatais). 1 registro nulo excluído. |
| 12 | `fase_dia` | Texto | Preditor Ambiental | Condição luminosa; binarizada via One-Hot Encoding. Atenção ao VIF de `Plena Noite`. |
| 13 | `sentido_via` | Texto | Preditor Viário | Direção da pista; One-Hot Encoding. Descartada `sentido_via_missing` por $|r|=1$ com `km_isBAD`. |
| 14 | `condicao_metereologica` | Texto | Preditor Ambiental | Clima instantâneo; binarizada via One-Hot Encoding. |
| 15 | `tipo_pista` | Texto | Preditor Viário | Configuração de faixas (Simples, Dupla, Múltipla); One-Hot Encoding. |
| 16 | `tracado_via` | Texto | Preditor Viário | Geometria da via; extração determinística em flags binárias multi-rótulo (`tracado_reta`, etc.). |
| 17 | `uso_solo` | Texto | Preditor Espacial | Classificação de solo (Urbano vs Não Urbano); One-Hot Encoding. |
| 18 | `pessoas` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (contagem pós-acidente; risco de vazamento de desfecho). |
| 19 | `mortos` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (desfecho direto; define `Com Vítimas Fatais`). |
| 20 | `feridos_leves` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (desfecho direto; define `Com Vítimas Feridas`). |
| 21 | `feridos_graves` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (desfecho direto; define `Com Vítimas Feridas`). |
| 22 | `ilesos` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (desfecho direto; define `Sem Vítimas`). |
| 23 | `ignorados` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (apuração pós-fato; vazamento de informação). |
| 24 | `feridos` | Inteiro | **Vazamento de Alvo** | **Descartada na Fase 0** (soma de feridos leves e graves; define diretamente o alvo). |
| 25 | `veiculos` | Inteiro | Preditor Dinâmico | Quantidade de veículos; assimetria corrigida via Log10 e Z-Score. |
| 26 | `latitude` | Float (vírgula) | Preditor Espacial | Coordenada geográfica; conversão decimal vírgula $\rightarrow$ ponto e padronização Z-Score. |
| 27 | `longitude` | Float (vírgula) | Preditor Espacial | Coordenada geográfica; conversão decimal vírgula $\rightarrow$ ponto e padronização Z-Score. |
| 28 | `regional` | Texto | Metadado Administrativo PRF | **Descartada na Fase 0** (estrutura burocrática interna da PRF sem valor preditivo). |
| 29 | `delegacia` | Texto | Metadado Administrativo PRF | **Descartada na Fase 0** (estrutura burocrática interna da PRF sem valor preditivo). |
| 30 | `uop` | Texto | Metadado Administrativo PRF | **Descartada na Fase 0** (Unidade Operacional Policial da PRF sem valor preditivo). |
