---
title: "Diretrizes do Trabalho Final — Pipeline de Ciência de Dados"
type: "orientation"
summary: "Guia completo de orientações do Trabalho Final cobrindo as Fases 0 a 14, os 4 princípios de Zumel & Mount, rubrica de avaliação e modelo da Ficha de Proposta."
tags: [machine-learning, pipeline, governanca, avaliacao]
source_file: "raw/orientacoes/Trabalho Final – Pipeline de Ciência de Dados - Detalhe.pdf"
authors: ["Profa. Trícia Santos Souto"]
last_updated: "2026-11-10"
---

# Diretrizes do Trabalho Final — Pipeline de Ciência de Dados

## 1. Identificação Acadêmica e Institucional
- **Instituição**: UESC (Universidade Estadual de Santa Cruz)
- **Disciplina**: Ciência de Dados (Período Letivo 2026.1)
- **Docente Responsável**: Profa. Trícia Santos Souto
- **Documento de Origem**: `Trabalho Final – Pipeline de Ciência de Dados - Detalhe.pdf` (18 páginas)

---

## 2. Princípios Fundamentais de Governança (Nina Zumel & John Mount)
A disciplina adota rigorosamente os princípios metodológicos propostos por Nina Zumel e John Mount (*Practical Data Science with R*), essenciais para reprodutibilidade, integridade científica e auditoria de modelos preditivos:

1. **Working Clean**:
   - Todo o fluxo de análise e modelagem, desde a carga dos dados brutos até a exportação de métricas finais, deve ser executado sequencialmente via código limpo sem qualquer dependência de intervenção manual ou estado oculto em memória.
   - *Penalidade crítica*: notebooks que apresentarem erros de execução de ponta a ponta sofrem desconto automático de 10% na nota final.
2. **No Alien Artifacts**:
   - Todo gráfico, tabela, métrica escalar ou inferência apresentada no relatório analítico deve ser rastreável a uma célula de código explicitamente documentada no notebook correspondente (e.g., indicando "Fonte: célula N").
   - Qualquer artefato presente no texto sem respaldo reproduzível no código é desconsiderado na avaliação.
3. **Decisão Registrada**:
   - Toda escolha técnica realizada pela equipe — incluindo critérios de descarte de variáveis, estratégias de imputação, codificação categórica, balanceamento e seleção de hiperparâmetros — deve constar formalmente no **Quadro de Decisões de Modelagem** ou no **Quadro de Descarte de Variáveis**, explicitando as alternativas consideradas e a evidência estatística da escolha.
4. **Conjunto de Teste Intocado**:
   - A partição de teste (20% dos dados limpos) é separada estritamente no início do particionamento estratificado e permanece 100% selada durante todas as fases de exploração, imputação, seleção de variáveis e ajuste de hiperparâmetros.
   - O conjunto de teste é consultado **exatamente uma única vez**, na Fase 12, para mensuração imparcial do desempenho do modelo campeão.

---

## 3. Estrutura Metodológica do Pipeline (Fases 0 a 14)
O pipeline completo é dividido em dois blocos metodológicos articulados:

### Bloco A: Análise Exploratória e Engenharia de Atributos (Fases 0 a 5)
- **Fase 0 — Inspeção e Formulação de Hipóteses**:
  - Definição do problema de negócio e do caminho metodológico (Caminho A: Supervisionado ou Caminho B: Não-Supervisionado).
  - Formulação das hipóteses de negócio $H_1, H_2, \dots, H_n$.
  - Mapeamento e descarte imediato de vazamento de alvo (*target leakage*) e metadados administrativos.
- **Fase 1 — Condicionamento e Tratamento Inicial**:
  - Inspeção de distribuição de variáveis, verificação de consistência e valores faltantes.
  - Criação de indicadores de ausência/anomalia (e.g., `isBAD`, `missing`) e imputações determinísticas.
- **Fase 2 — Engenharia de Atributos**:
  - Transformações univariadas (correção de assimetria via Log10, padronização Z-score).
  - Codificação de variáveis categóricas nominais via One-Hot Encoding ou Target Encoding com suavização de Laplace.
- **Fase 3 — Análise Bivariada e Multivariada**:
  - Testes de significância estatística contra o desfecho (ANOVA, Kruskal-Wallis, Qui-Quadrado, V de Cramér).
  - Filtragem preliminar de atributos sem relevância estatística ($p \ge 0,05$).
- **Fase 4 — Diagnóstico de Colinearidade e Multicolinearidade**:
  - Identificação e remoção de colinearidade perfeita ($|r| = 1,0$).
  - Eliminação iterativa de preditores com Fator de Inflação de Variância severo ($VIF > 5,0$).
- **Fase 5 — Conexão com Aprendizado de Máquina**:
  - Justificativa das famílias de algoritmos candidatos com base nos padrões, geometrias e distribuições observadas na AED.

### Bloco B: Modelagem Preditiva, Validação e Governança (Fases 6 a 14)
- **Fase 6 — Formulação Formal do Problema e Baselines**:
  - Definição estrita da tarefa supervisionada multiclasse (`classificacao_acidente`: *Com Vítimas Feridas*, *Sem Vítimas*, *Com Vítimas Fatais*).
  - Definição da matriz de custo dos erros: o falso negativo da classe fatal possui custo crítico (vidas humanas).
  - Seleção da métrica primária: **F1-Macro** (média não-ponderada que penaliza o abandono de classes raras).
  - Seleção da métrica secundária de segurança: **Recall da classe fatal**.
  - Estabelecimento de baselines ingênuos via `DummyClassifier` (`most_frequent`, `stratified`, `uniform`, `prior`).
- **Fase 7 — Particionamento Estratificado e Prevenção de Vazamento**:
  - Split estratificado 80/20 (`random_state=42`, `stratify=y`) antes de qualquer pré-processamento.
  - Esquema de validação cruzada estratificada em 5 folds (`StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`).
  - Isolamento estrito de todos os transformadores em objetos `Pipeline` e `ColumnTransformer`.
- **Fase 8 — Ajustes Pré-Modelagem**:
  - Adaptação das matrizes aos requisitos de cada algoritmo (e.g., escalonamento para modelos sensíveis a distância, codificação esparsa para árvores).
- **Fase 9 — Tratamento de Ausentes e Dados Sintéticos**:
  - Avaliação de estratégias de imputação e balanceamento com validação cruzada interna.
- **Fase 10 — Tratamento do Desbalanceamento**:
  - Experimentos comparativos com ponderação de pesos (`class_weight='balanced'`), técnicas de amostragem (SMOTE/undersampling) e ajuste de limiares de decisão.
- **Fase 11 — Modelagem e Sintonia de Hiperparâmetros**:
  - Treinamento da Árvore de Decisão base e do segundo modelo supervisionado (e.g., Gradient Boosting / LightGBM).
  - Otimização sistemática via `GridSearchCV` ou `RandomizedSearchCV` monitorando F1-Macro.
- **Fase 12 — Comparação de Desempenho e Avaliação Final**:
  - Comparação pareada nas 5 folds de treino (média $\pm$ desvio-padrão) com testes de significância (Wilcoxon / Friedman).
  - Avaliação única e definitiva do modelo campeão no conjunto de teste intocado.
- **Fase 13 — Interpretação e Explicabilidade**:
  - Análise de importância de atributos por permutação (*permutation importance*).
  - Extração de regras de decisão da árvore e gráficos de dependência parcial (PDP/ICE).
  - Confronto dos achados com as hipóteses formuladas na Fase 0 ($H_1$ a $H_4$).
- **Fase 14 — Conclusão, Auditoria e Recomendações**:
  - Síntese de valor de negócio, recomendações operacionais para a PRF e consolidação final do Quadro de Decisões e Quadro de Descarte.

---

## 4. Grade de Correção e Rubrica de Avaliação

### Composição da Nota da Disciplina
- **Entregas Parciais (Semanas 1 a 4)**: 20% da nota global (5% por entrega semanal).
- **Trabalho Final (Relatório + Notebook + Arguição Oral)**: 80% da nota global.

### Ponderação dos Critérios do Trabalho Final (100% dos 80%)
| Dimensão Avaliada | Fases Abrangidas | Peso Relativo | Critérios de Excelência |
|---|---|---|---|
| **Problema e Tarefa** | Fases 6 e 7 | 15% | Formulação coerente com a AED, custo de erros justificado, split estratificado sem vazamento de dados. |
| **Preparação da Base** | Fases 8 a 10 | 20% | Pré-processamento encapsulado em pipelines, justificativa sólida para tratamento de NAs e desbalanceamento. |
| **Modelos e Hiperparâmetros** | Fase 11 | 20% | Árvore de decisão base ajustada, segundo modelo justificado, sintonia de hiperparâmetros por validação cruzada. |
| **Comparação de Desempenho** | Fase 12 | 20% | Folds idênticas, reporte com média $\pm$ dp, testes pareados e avaliação única no conjunto de teste. |
| **Explicabilidade** | Fase 13 | 15% | Regras da árvore, importâncias por permutação, PDP/ICE e confronto conclusivo com $H_1 \dots H_n$. |
| **Conclusão e Governança** | Fase 14 e Geral | 10% | Quadros de auditoria completos, impacto prático, cumprimento rigoroso de Zumel & Mount. |

---

## 5. Modelo e Estrutura da Ficha de Proposta (Entrega 1)
A Entrega 1 exige o preenchimento de uma Ficha de Proposta com **rigorosamente 1 página** (formato PDF e Markdown), contendo os seguintes campos obrigatórios:
1. **Identificação**: Discentes (Ryan Araújo Ribeiro, João Vítor Guimarães, Yuri Coutinho Costa), Docente (Profa. Trícia Santos Souto) e Disciplina (Ciência de Dados — UESC).
2. **Base de Dados**: DATATRAN 2026 (Polícia Rodoviária Federal, jan–jul 2026, 33.693 amostras limpas).
3. **Tarefa Escolhida e Justificativa pela AED (máximo 5 linhas)**: Classificação multiclasse supervisionada da severidade dos sinistros (`classificacao_acidente`). A AED demonstrou viabilidade de predição com base nos preditores pré-sinistro, desbalanceamento estrutural e relevância operacional para resgate médico.
4. **Variável-Alvo**: `classificacao_acidente` (Classes: *Com Vítimas Feridas* [77,26%], *Sem Vítimas* [15,42%], *Com Vítimas Fatais* [7,32%]).
5. **Métrica Principal e Justificativa**: F1-Score Macro, garantindo igual peso a classes majoritárias e minoritárias, complementado pelo Recall da classe fatal para controle de falsos negativos críticos.
6. **Segundo Modelo Pretendido e Justificativa**: Ensemble de árvores (Gradient Boosting / LightGBM / Random Forest), justificado por capturar interações multivariadas não-lineares (clima, traçado, iluminação e localização) superiores a uma árvore simples.
7. **Riscos Percebidos**: Severo desbalanceamento de classes, dados ausentes em atributos de localização (`km`) e risco de contaminação pré-split mitigated via arquitetura `Pipeline`.
