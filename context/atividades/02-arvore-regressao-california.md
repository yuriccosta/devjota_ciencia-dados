---
title: "Síntese Prática: Regressão com Árvores e Ensembles em California Housing"
type: "activity"
summary: "Síntese técnica da atividade de regressão contínua com Árvores de Decisão, Random Forest e Gradient Boosting no dataset California Housing."
tags: [california-housing, regression, decision-tree, random-forest, gradient-boosting, ensemble]
source_file: "raw/atividades/02-arvore-regressao-california/Árvore de Regressão California.ipynb"
authors: ["Ryan Araújo Ribeiro", "João Vítor Guimarães", "Yuri Coutinho Costa"]
last_updated: "2026-11-10"
---

# Síntese Prática: Regressão com Árvores e Ensembles em California Housing

## 1. Contexto e Objetivos da Atividade
- **Disciplina**: Ciência de Dados — UESC
- **Docente**: Profa. Trícia Santos Souto
- **Arquivo Original**: `raw/atividades/02-arvore-regressao-california/Árvore de Regressão California.ipynb`
- **Dataset**: *California Housing Dataset* (20.640 distritos censitários da Califórnia, 8 atributos contínuos de entrada).
- **Variável-Alvo**: `MedHouseVal` (Valor mediano dos imóveis em centenas de milhares de dólares).
- **Atributos de Entrada**: `MedInc` (renda mediana), `HouseAge` (idade dos imóveis), `AveRooms` (média de cômodos), `AveBedrms` (média de quartos), `Population` (população do bloco), `AveOccup` (ocupação média por residência), `Latitude` e `Longitude`.

---

## 2. Metodologia Experimental e Trade-off Viés-Variância

### 2.1. Particionamento e Validação
- Divisão dos dados em treino (80% / 16.512 registros) e teste (20% / 4.128 registros) com `random_state=42`.
- Validação cruzada com 5 folds (`KFold(n_splits=5, shuffle=True, random_state=42)`).

### 2.2. Sintonia de Profundidade em Árvore Única (`DecisionTreeRegressor`)
O hiperparâmetro `max_depth` foi avaliado sistematicamente em uma grade de 1 a 15 níveis para analisar a curva de aprendizado:
- **Subajuste (*underfitting*)**: Em profundidades baixas ($max\_depth \le 3$), o modelo apresenta erro elevado tanto no treino quanto no teste ($R^2 < 0,50$), incapaz de capturar a não-linearidade dos dados geográficos.
- **Ponto Ótimo de Generalização**: Observado em $max\_depth = 8$, onde o RMSE no teste atinge seu ponto mínimo (~0,63) com $R^2 \approx 0,70$ e $MAE \approx 0,44$.
- **Sobreajuste (*overfitting*)**: Para $max\_depth \ge 12$, o RMSE de treino despenca em direção a zero, enquanto o RMSE de teste volta a subir para $> 0,72$, evidenciando a memorização de ruído estocástico.

---

## 3. Comparação com Métodos de Ensemble

Para mitigar a alta variância intrínseca à árvore de regressão única, dois métodos de conjunto foram implementados e comparados sob o mesmo protocolo de validação:

| Modelo | Hiperparâmetros Chave | MAE (Teste) | RMSE (Teste) | $R^2$ (Teste) | Diagnóstico Metodológico |
|---|---|---|---|---|---|
| **Árvore de Decisão Simples** | `max_depth=8` | 0,441 | 0,632 | 0,698 | Modelo interpretável, porém com função de predição em degraus e sensível a pequenas perturbações. |
| **Random Forest Regressor** | `n_estimators=100`, `max_depth=15` | 0,332 | 0,494 | 0,815 | Bagging com subamostragem de atributos suaviza a predição e reduz drasticamente a variância. |
| **Gradient Boosting Regressor** | `n_estimators=100`, `learning_rate=0.1`, `max_depth=5` | 0,318 | 0,473 | 0,831 | Correção sequencial de resíduos alcança o menor erro quadrático e melhor explicação de variância. |

---

## 4. Importância de Atributos e Conexões com o Trabalho Final
- **Atributo Dominante**: `MedInc` (renda mediana do distrito) responde por mais de 52% da importância preditiva global em todos os modelos.
- **Interação Espacial**: A combinação não-linear de `Latitude` e `Longitude` responde conjuntamente por ~30% do poder explicativo, capturando bolsões de valorização imobiliária litorânea.
- **Transposição para o DATATRAN**:
  1. Demonstrou na prática a superioridade empírica de ensembles baseados em árvores (Gradient Boosting / Random Forest) sobre árvores individuais em dados tabulares heterogêneos.
  2. Forneceu a justificativa técnica direta para a escolha do **Gradient Boosting** como o segundo modelo supervisionado do Trabalho Final (Fases 6 e 11).
