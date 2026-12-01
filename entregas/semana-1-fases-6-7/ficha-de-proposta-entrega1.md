# Ficha de Proposta — Entrega 1 (Fases 6 e 7)
## Pipeline de Ciência de Dados — Trabalho Final (2026.1)

---

### Identificação do Trio e Disciplina
- **Discentes**: Ryan Araújo Ribeiro, João Vítor Guimarães e Yuri Coutinho Costa
- **Docente**: Profa. Trícia Santos Souto
- **Instituição**: UESC (Universidade Estadual de Santa Cruz) — Ciência da Computação
- **Disciplina**: Ciência de Dados (2026.1)
- **Data da Entrega**: Semana 1 — Fases 6 e 7

### Base de Dados
- **Fonte**: DATATRAN 2026 (Polícia Rodoviária Federal — PRF), cobrindo registros de sinistros viários federais ocorridos entre 01/01/2026 e 31/07/2026.
- **Volume e Integridade**: 33.694 registros brutos e 30 atributos. Após o descarte de 1 registro com desfecho nulo (`id = 742921`), consolida-se a base limpa com **33.693 observações**.

---

## Formulação do Problema (Fase 6)

### 1. Tipo de tarefa (Tarefa Escolhida e Justificativa pela EDA)
Classificação supervisionada multiclasse (Caminho A). A Análise Exploratória de Dados (EDA) comprovou a existência de rótulo categórico bem definido (`classificacao_acidente`), com 3 classes populadas e dependência estatística significativa ($p < 0,001$) com atributos de contexto viário, espacial e temporal pré-sinistro, viabilizando o aprendizado supervisionado.

- **Variável-Alvo e Distribuição**: `classificacao_acidente` (qualitativa nominal politômica, 3 classes).
  - *Com Vítimas Feridas*: 26.032 ocorrências (**77,26%**) — classe majoritária.
  - *Sem Vítimas*: 5.195 ocorrências (**15,42%**) — classe intermediária.
  - *Com Vítimas Fatais*: 2.466 ocorrências (**7,32%**) — classe minoritária crítica.

### 2. Unidade de observação e momento da decisão
A unidade de observação é o **sinistro de trânsito individual** registrado pela PRF em rodovia federal. O momento da decisão é o **acionamento inicial / triagem operacional** (despacho de recursos de socorro médico e viaturas de contenção). Toda variável mensurada exclusivamente após o desfecho do acidente foi eliminada na Fase 0 para evitar vazamento de alvo (*target leakage*): `pessoas`, `mortos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados` e `feridos`, além dos metadados administrativos `id`, `regional`, `delegacia` e `uop`.

### 3. Custo dos erros
O custo dos erros é altamente assimétrico:
- **Falso Negativo na classe crítica (*Com Vítimas Fatais*)**: É o erro de maior custo para o negócio, pois classificar um sinistro fatal/grave como leve retarda o envio de resgate médico de suporte avançado (UTI móvel), aumentando drasticamente o risco de letalidade.
- **Falso Positivo**: Classificar um sinistro simples como grave acarreta apenas custo operacional de despacho preventivo de equipe, sem perda irreparável de vidas humanas.

### 4. Métrica Principal e Justificativa (com Métricas Secundárias)
- **Métrica Principal de Decisão**: **F1-Macro** (média harmônica balanceada e não ponderada entre precisão e recall das 3 classes). Sob desbalanceamento severo (77,26% / 15,42% / 7,32%), a acurácia é ilusória (o baseline majoritário alcança 77,26% de acurácia com F1-Macro colapsado em 0,2906).
- **Métricas Secundárias de Diagnóstico**:
  - **Recall da classe Com Vítimas Fatais** (garante sensibilidade para não omitir socorro em acidentes críticos).
  - **Balanced Accuracy** (média da sensibilidade obtida em cada uma das 3 classes).
  - **PR-AUC Macro / Fatal** (área sob a curva Precisão-Recall para a minoria).

### 5. Critério de sucesso
Superar de maneira estatisticamente consistente (média na validação cruzada superior ao baseline e com margem segura de desvio-padrão) todos os classificadores ingênuos de referência (`DummyClassifier`: *most_frequent*, *stratified* e *uniform*). Especificamente, o modelo supervisionado precisa atingir **F1-Macro superior a 0,45** e **Recall Fatal superior a 0,35** (o baseline majoritário possui Recall Fatal rigorosamente nulo: 0,0000).

---

### Particionamento e Prevenção de Vazamento (Fase 7)
- **Separação Estratificada**: Holdout 80/20 (`stratify=y`, `random_state=42`) isolando 26.954 instâncias para treino e 6.739 instâncias para teste final (congeladas e intocadas até a Fase 12).
- **Esquema de Validação Cruzada**: `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` compartilhado por todos os modelos.
- **Arquitetura de Pipeline**: Todo pré-processamento (imputação com indicadora `km_isBAD`, One-Hot Encoding e escalonamento) encapsulado em `ColumnTransformer` dentro do `Pipeline`, garantindo zero vazamento entre folds.

### Segundo Modelo Pretendido
- **Modelo**: **Gradient Tree Boosting** (*LightGBM* / *HistGradientBoostingClassifier*).
- **Justificativa**: Conforme diagnosticado na EDA (Fases 1 a 5 e Hipótese H1), variáveis viárias e ambientais operam por interações conjuntas não-lineares (ex.: pista molhada em reta com baixa visibilidade durante a madrugada amplifica a letalidade). O algoritmo de boosting constrói ensembles aditivos corrigindo erros residuais, suporta ponderação de classes contra desbalanceamento (`class_weight='balanced'`) e acomoda eficientemente atributos categóricos nominais sem exigir suposições restritivas de linearidade.

### Riscos Percebidos e Mitigações
1. **Desbalanceamento Severo de Classes**: A classe fatal representa apenas 7,32% da base. *Mitigação*: Ponderação balanceada de classes (`class_weight='balanced'`), validação estratificada e foco estrito no F1-Macro e Recall Fatal.
2. **Ausência de Velocidade Física Real**: A velocidade dos veículos no impacto não é aferida no boletim. *Mitigação*: Uso de variáveis proxy do desenho viário (tipo de pista, limite da BR e traçado da via).
3. **Alta Cardinalidade Categórica**: Atributos como `municipio`, `br` e `causa_acidente` possuem alta cardinalidade. *Mitigação*: Codificação controlada com tratamento de níveis não vistos (`handle_unknown='ignore'`) ou Target Encoding ajustado apenas dentro de cada fold.
4. **Risco de Vazamento de Dados (Data Leakage)**: Risco de contaminação pré-split por variáveis de desfecho. *Mitigação*: Descarte sumário das variáveis de vítimas na Fase 0, partição de teste isolada antes de qualquer transformação e uso rigoroso de `Pipeline`.
