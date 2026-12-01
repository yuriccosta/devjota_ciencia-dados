---
title: "Orientações: Regressão com Árvores de Decisão e Ensembles"
type: "orientation"
summary: "Diretrizes e conceitos para tarefas de regressão com Árvores de Decisão, Random Forest e Gradient Boosting no dataset California Housing."
tags: [machine-learning, regression, decision-tree, california-housing, ensemble]
source_file: "raw/atividades/02-arvore-regressao-california/Tarefa Prática -Regressão com Árvores de Decisão.pdf"
authors: ["Profa. Trícia Santos Souto"]
last_updated: "2026-11-10"
---

# Orientações: Regressão com Árvores de Decisão e Ensembles

## 1. Visão Geral e Objetivos de Aprendizagem
- **Disciplina**: Ciência de Dados — UESC
- **Docente**: Profa. Trícia Santos Souto
- **Objetivo Central**: Desenvolver competências práticas no uso de algoritmos supervisionados baseados em árvores para problemas de **regressão contínua**, utilizando a base de dados *California Housing*.
- **Tópicos Abordados**:
  1. Diferenças fundamentais entre árvores de classificação e regressão (*DecisionTreeRegressor*).
  2. Critérios de partição contínua: Redução da Variância / Erro Quadrático Médio (*Mean Squared Error — MSE*) e Erro Absoluto Médio (*MAE*).
  3. Diagnóstico do balanço viés-variância (*bias-variance trade-off*) em função da profundidade da árvore (`max_depth`).
  4. Introdução a modelos de ensemble: *Random Forest Regressor* (bagging) e *Gradient Boosting Regressor* (boosting).
  5. Validação com partição treino/teste e Validação Cruzada (*5-Fold KFold*).
  6. Análise de resíduos e métricas de regressão: $MAE$, $RMSE$, $R^2$.

---

## 2. Fundamentos Teóricos de Regressão em Árvores

### 2.1. Função de Predição e Critério de Custo
Diferente da classificação (que prediz a classe modal ou distribuição de probabilidades), a árvore de regressão atribui a cada região terminal $R_m$ a **média aritmética** dos valores-alvo das observações ali contidas:
$$\hat{y}_{R_m} = \frac{1}{N_m} \sum_{i \in R_m} y_i$$

A partição busca minimizar a soma residual de quadrados (RSS) ou MSE:
$$MSE(R_m) = \frac{1}{N_m} \sum_{i \in R_m} (y_i - \hat{y}_{R_m})^2$$

### 2.2. Métricas de Avaliação Contínua
- **Mean Absolute Error (MAE)**:
  $$MAE = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i|$$
  Interpretação direta na escala original do alvo, robusto a outliers.
- **Root Mean Squared Error (RMSE)**:
  $$RMSE = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2}$$
  Penaliza severamente grandes desvios e erros de grande magnitude.
- **Coeficiente de Determinação ($R^2$)**:
  $$R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$$
  Mede a proporção da variabilidade total do alvo explicada pelos regressores.

---

## 3. Diretrizes Metodológicas de Experimentação
1. **Curva de Complexidade (Tuning de `max_depth`)**:
   - Avaliar o desempenho variando a profundidade de 1 a 15 nós.
   - Observar que árvores profundas sem controle de poda sofrem sobreajuste severo (ótimo desempenho no treino e colapso no teste).
2. **Comparação com Ensembles**:
   - Contrastar a árvore de decisão isolada com algoritmos de ensemble (*RandomForestRegressor* e *GradientBoostingRegressor*).
   - Demonstrar a redução expressiva de variância proporcionada pelo bagging e boosting.
