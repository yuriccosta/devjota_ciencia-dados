---
title: "Orientações: Exercício Prático de Aprendizado de Máquina — Árvores de Decisão"
type: "orientation"
summary: "Instruções pedagógicas e conceituais da aula prática de introdução ao Aprendizado de Máquina com foco em Árvores de Decisão para classificação."
tags: [machine-learning, decision-tree, classificacao, orientacao-didatica]
source_file: "raw/orientacoes/Exercício Prático - Aula AM.pdf"
authors: ["Profa. Trícia Santos Souto"]
last_updated: "2026-11-10"
---

# Orientações: Exercício Prático de Aprendizado de Máquina — Árvores de Decisão

## 1. Visão Geral e Objetivos de Aprendizagem
- **Disciplina**: Ciência de Dados — UESC
- **Docente**: Profa. Trícia Santos Souto
- **Objetivo Central**: Introduzir os fundamentos práticos de Aprendizado de Máquina Supervisionado utilizando modelos baseados em Árvores de Decisão (*Decision Tree Classifier*), focando em:
  1. Compreensão do mecanismo de divisão recursiva do espaço amostral.
  2. Critérios de impureza: Índice de Gini (*Gini impurity*) e Entropia / Ganho de Informação (*Information Gain*).
  3. Prevenção de sobreajuste (*overfitting*) através de hiperparâmetros de pré-poda (`max_depth`, `min_samples_split`, `min_samples_leaf`).
  4. Interpretação visual e explicabilidade do modelo via `plot_tree`, `export_text` e `feature_importances_`.
  5. Avaliação do desempenho preditivo com métricas apropriadas para classificação multiclasse (Acurácia, Precisão, Recall e F1-Score Macro/Weighted).

---

## 2. Conceitos Teóricos e Metodologia

### 2.1. Critérios de Divisão dos Nós
- **Índice de Gini**:
  $$Gini(t) = 1 - \sum_{i=1}^{C} p(i|t)^2$$
  Mede a probabilidade de um elemento aleatório ser incorretamente classificado caso seja rotulado aleatoriamente de acordo com a distribuição de classes no nó $t$.
- **Entropia (Shannon)**:
  $$Entropy(t) = - \sum_{i=1}^{C} p(i|t) \log_2 p(i|t)$$
  Quantifica a desordem ou incerteza no nó $t$.

### 2.2. Hiperparâmetros Críticos de Regularização (Pré-Poda)
- `max_depth`: Limita a profundidade máxima da árvore, controlando diretamente a complexidade do modelo e mitigando sobreajuste (*overfitting*).
- `min_samples_split`: Número mínimo de instâncias exigido para que um nó interno seja subdividido.
- `min_samples_leaf`: Número mínimo de amostras que cada folha terminal deve conter.
- `criterion`: Escolha entre `'gini'` (padrão computacionalmente eficiente) e `'entropy'`.

### 2.3. Boas Práticas de Validação
- **Divisão Treino/Teste**: Realizada via `train_test_split` com semente fixa (`random_state=42`) para reprodutibilidade.
- **Estratificação**: Garantir que as proporções originais das classes sejam mantidas tanto no conjunto de treinamento quanto no conjunto de teste (`stratify=y`).
- **Métricas Multiclasse**: Não se restringir à acurácia simples; computar matriz de confusão e métricas balanceadas por classe.
