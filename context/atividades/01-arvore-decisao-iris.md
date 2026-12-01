---
title: "Síntese Prática: Árvore de Decisão no Dataset Iris"
type: "activity"
summary: "Síntese técnica da atividade prática de classificação multiclasse com Árvores de Decisão no dataset Iris, cobrindo hiperparâmetros, visualização e explicabilidade."
tags: [iris, decision-tree, machine-learning, classificacao, explicabilidade]
source_file: "raw/atividades/01-arvore-decisao-iris/Arvore_Decisao_Iris.ipynb"
authors: ["Ryan Araújo Ribeiro", "João Vítor Guimarães", "Yuri Coutinho Costa"]
last_updated: "2026-11-10"
---

# Síntese Prática: Árvore de Decisão no Dataset Iris

## 1. Contexto e Objetivos da Atividade
- **Disciplina**: Ciência de Dados — UESC
- **Docente**: Profa. Trícia Santos Souto
- **Arquivo Original**: `raw/atividades/01-arvore-decisao-iris/Arvore_Decisao_Iris.ipynb`
- **Dataset**: Fisher's Iris Dataset (150 amostras, 4 atributos morfológicos contínuos, 3 classes balanceadas de 50 instâncias cada).
- **Classes-Alvo**: *Iris-setosa*, *Iris-versicolor*, *Iris-virginica*.
- **Atributos de Entrada**: Comprimento e largura da sépala (`sepal length (cm)`, `sepal width (cm)`), comprimento e largura da pétala (`petal length (cm)`, `petal width (cm)`).

---

## 2. Metodologia Experimental e Hiperparâmetros

### 2.1. Particionamento e Ajuste
- Divisão em conjunto de treino (70%) e teste (30%) com estratificação (`stratify=y`) e semente pseudoaleatória controlada (`random_state=42`).
- Treinamento utilizando o estimador `DecisionTreeClassifier` da biblioteca `scikit-learn`.

### 2.2. Exploração de Hiperparâmetros de Regularização
1. **Critério de Divisão (`criterion`)**: Comparação entre `'gini'` (impureza de Gini) e `'entropy'` (ganho de informação de Shannon). Ambos convergiram para partições similares, com Gini apresentando menor custo computacional.
2. **Profundidade Máxima (`max_depth`)**:
   - Árvore não podada (`max_depth=None`): atinge 100% de acurácia no treino, mas gera ramificações excessivas para isolar amostras atípicas no limite entre *versicolor* e *virginica*.
   - Árvore com pré-poda (`max_depth=3`): simplifica a estrutura sem perda expressiva de capacidade preditiva, generalizando perfeitamente no conjunto de teste.
3. **Restrições de Folha**: `min_samples_split=4` e `min_samples_leaf=2` impediram divisões em nós com ruído residual.

---

## 3. Visualização e Explicabilidade do Modelo

### 3.1. Regras Hierárquicas Extraídas (`export_text`)
A inspeção da árvore treinada com `max_depth=3` revela a estrutura de decisão:
```text
|--- petal length (cm) <= 2.45
|   |--- class: setosa
|--- petal length (cm) >  2.45
|   |--- petal width (cm) <= 1.75
|   |   |--- petal length (cm) <= 4.95
|   |   |   |--- class: versicolor
|   |   |--- petal length (cm) >  4.95
|   |   |   |--- class: virginica
|   |--- petal width (cm) >  1.75
|   |   |--- class: virginica
```

### 3.2. Importância dos Atributos (`feature_importances_`)
- `petal width (cm)`: ~56% da importância global (Gini importance / MDI).
- `petal length (cm)`: ~42% da importância global.
- `sepal length (cm)` e `sepal width (cm)`: < 2% de importância residual.
- **Conclusão Biológica**: As dimensões das pétalas são suficientes e decisivas para a segregação morfológica das três espécies.

---

## 4. Avaliação de Desempenho e Lições Aprendidas
- **Desempenho no Teste**: Acurácia de ~97,8% e F1-Score Macro de 0,978 (apenas 1 falso negativo em 45 observações de teste).
- **Separabilidade**: *Iris-setosa* é linearmente separável por um único corte unidimensional em `petal length <= 2.45`. *Versicolor* e *virginica* possuem zona de fronteira difusa resolvida pelo segundo nível em `petal width`.
- **Conexão com o Trabalho Final**: A atividade consolidou o papel da poda (`max_depth`) para evitar sobreajuste e a importância da explicabilidade via regras diretas, diretamente aplicável à Fase 11 e Fase 13 do DATATRAN.
