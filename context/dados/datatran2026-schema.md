---
title: "Dicionário de Dados e Esquema: DATATRAN 2026 (PRF)"
type: "schema"
summary: "Dicionário completo das 30 variáveis de datatran2026.csv, distribuição da variável-alvo, regras de exclusão de vazamento e metadados de ingestão."
tags: [datatran, prf, data-dictionary, schema, data-leakage]
source_file: "raw/dados/datatran2026.csv"
authors: ["Polícia Rodoviária Federal", "Ryan Araújo Ribeiro", "João Vítor Guimarães", "Yuri Coutinho Costa"]
last_updated: "2026-11-10"
---

# Dicionário de Dados e Esquema: DATATRAN 2026 (PRF)

## 1. Metadados de Ingestão e Armazenamento
- **Origem dos Dados**: Polícia Rodoviária Federal (PRF) — Sinistros de trânsito em rodovias federais brasileiras.
- **Período Temporal**: 01/01/2026 a 31/07/2026 (7 meses).
- **Arquivo Fonte**: `raw/dados/datatran2026.csv` (descompactado de `raw/dados/datatran2026.zip`).
- **Codificação de Caracteres**: `latin1` (ISO-8859-1).
- **Delimitador de Colunas**: Ponto e vírgula (`;`).
- **Separador Decimal em Valores Numéricos**: Vírgula (`,`) — requer tratamento determinístico no parsing para conversão em float.
- **Volume Bruto**: 33.695 linhas (1 linha de cabeçalho + 33.694 registros amostrais) e 30 colunas.
- **Volume Limpo**: **33.693 amostras válidas** (exclusão de 1 registro com valor nulo na variável-alvo).

---

## 2. Variável-Alvo e Distribuição de Classes

A variável dependente para modelagem supervisionada (Caminho A / Fase 6) é a `classificacao_acidente`:
- **Tipo Semântico**: Qualitativa nominal policotômica (3 classes mutuamente exclusivas).
- **Registros Nulos**: 1 linha (`id = 742921`, correspondendo a `< 0,003%` da base), descartada sumariamente antes da divisão estratificada.
- **Distribuição de Frequência nas 33.693 Amostras**:
  1. **`Com Vítimas Feridas`**: 26.032 ocorrências (**77,26%** ou proporção 0,7726) — Classe majoritária.
  2. **`Sem Vítimas`**: 5.195 ocorrências (**15,42%** ou proporção 0,1542) — Classe intermediária (danos materiais exclusivos).
  3. **`Com Vítimas Fatais`**: 2.466 ocorrências (**7,32%** ou proporção 0,0732) — Classe minoritária crítica (letalidade viária).
- **Desbalanceamento Estrutural**: Proporção aproximada de 10,6 : 2,1 : 1,0. Impõe o uso obrigatório de métricas insensíveis à frequência marginal (F1-Macro e Recall Fatal) e veda o uso de Acurácia simples como métrica de seleção.

---

## 3. Classificação Metodológica das Variáveis e Regras Anti-Vazamento

Para assegurar integridade estatística e prevenir vazamento de dados (*data leakage* e *target leakage*), as 30 colunas brutas são categorizadas em 4 grupos estritos:

### 3.1. Variável-Alvo (Target)
- `classificacao_acidente`: Rótulo de severidade supervisionado.

### 3.2. Variáveis de Desfecho Pós-Acidente (Target Leakage — Descarte Obrigatório na Fase 0)
As 7 colunas seguintes registram as consequências diretas do sinistro contabilizadas pelos agentes no atendimento pós-fato. Como definem tautologicamente a variável-alvo (se `mortos > 0` $\rightarrow$ fatal; se `feridos > 0` $\rightarrow$ feridas; se ambos zero $\rightarrow$ sem vítimas), **devem ser completamente excluídas da matriz de preditores**:
- `pessoas`: Total de pessoas envolvidas no sinistro.
- `mortos`: Total de óbitos confirmados.
- `feridos_leves`: Total de indivíduos com lesões leves.
- `feridos_graves`: Total de indivíduos hospitalizados/graves.
- `ilesos`: Total de ocupantes sem ferimentos.
- `ignorados`: Total de ocupantes com estado não identificado.
- `feridos`: Soma total de indivíduos feridos (`feridos_leves + feridos_graves`).

### 3.3. Metadados Administrativos Internos da PRF (Descarte Obrigatório na Fase 0)
As 4 colunas seguintes representam identificadores e estruturas organizacionais internas da Polícia Rodoviária Federal, sem qualquer relação causal com a física ou dinâmica dos acidentes:
- `id`: Identificador sequencial único do registro no sistema da PRF.
- `regional`: Superintendência regional da PRF responsável pelo trecho.
- `delegacia`: Delegacia da PRF circunscricionária.
- `uop`: Unidade Operacional Policial da PRF vinculada.

### 3.4. Atributos Preditores Elegíveis (Pré-Acidente)
As 18 colunas restantes contêm informações contextuais, ambientais, espaciais, temporais e viárias conhecidas antes ou no momento da ocorrência:
- `data_inversa`, `dia_semana`, `horario`, `uf`, `br`, `km`, `municipio`, `causa_acidente`, `tipo_acidente`, `fase_dia`, `sentido_via`, `condicao_metereologica`, `tipo_pista`, `tracado_via`, `uso_solo`, `veiculos`, `latitude`, `longitude`.

---

## 4. Dicionário Completo das 30 Colunas do DATATRAN 2026

A tabela abaixo documenta exaustivamente todas as 30 colunas do dataset bruto `datatran2026.csv`:

| # | Coluna | Tipo Bruto | Descrição Semântica | Valores Nulos | Papel no Pipeline | Tratamento / Decisão Registrada |
|---|---|---|---|---|---|---|
| 1 | `id` | Inteiro | Identificador sequencial interno do sinistro no banco de dados da PRF. | 0 | Metadado Administrativo | **Descartada** na Fase 0 por ausência de valor preditivo. |
| 2 | `data_inversa` | Texto (`YYYY-MM-DD`) | Data em que o acidente ocorreu. | 0 | Preditor Temporal | Extração de mês e dia; utilizada em engenharia temporal. |
| 3 | `dia_semana` | Texto | Dia da semana por extenso (e.g., "segunda-feira", "domingo"). | 0 | Preditor Temporal | Categórica nominal ($\le 10$ classes); codificada via One-Hot Encoding. |
| 4 | `horario` | Texto (`HH:MM:SS`) | Horário do sinistro registrado no boletim. | 0 | Preditor Temporal | Extração da hora cheia (0 a 23); padronizada via Z-Score. |
| 5 | `uf` | Texto (2 letras) | Unidade Federativa da ocorrência (27 estados/DF). | 0 | Preditor Geográfico | Categórica de média cardinalidade; tratada via Target Encoding com Laplace no treino. |
| 6 | `br` | Inteiro / Float | Número identificador da rodovia federal (e.g., 101, 116). | 0 (com 0 = missing) | Preditor Viário | Imputação de código categórico de rodovia; Target Encoding no treino. |
| 7 | `km` | Float (vírgula) | Quilômetro da rodovia onde ocorreu o impacto. | 1.050 (0 brutos ou NA) | Preditor Viário | Conversão decimal vírgula $\rightarrow$ ponto; imputação pela mediana e indicador `km_isBAD`. |
| 8 | `municipio` | Texto | Nome do município onde se localiza o trecho viário. | 0 | Preditor Geográfico | Alta cardinalidade (> 1.000); Target Encoding com Laplace na partição de treino. |
| 9 | `causa_acidente` | Texto | Causa primária presumível identificada pela perícia da PRF. | 0 | Preditor Dinâmico | Alta cardinalidade; agrupamento semântico e Target Encoding com Laplace no treino. |
| 10 | `tipo_acidente` | Texto | Mecânica do impacto (e.g., Colisão frontal, Saída de leito carroçável). | 0 | Preditor Dinâmico | Categórica; Target Encoding com Laplace ou One-Hot nas classes mais expressivas. |
| 11 | `classificacao_acidente` | Texto | Gravidade global consolidada do sinistro. | **1 nulo** (id 742921) | **Variável-Alvo** | **Alvo multiclasse supervisionado** (3 classes). Linha nula descartada. |
| 12 | `fase_dia` | Texto | Condição de iluminação natural (Amanhecer, Pleno dia, Anoitecer, Plena Noite). | 0 | Preditor Ambiental | Categórica nominal; binarizada via One-Hot Encoding. Atenção ao VIF de `Plena Noite`. |
| 13 | `sentido_via` | Texto | Sentido de deslocamento no momento do sinistro (Crescente, Decrescente). | 0 | Preditor Viário | One-Hot Encoding. Descartar `sentido_via_missing` por colinearidade $|r|=1$ com `km_isBAD`. |
| 14 | `condicao_metereologica` | Texto | Condição do clima no instante do fato (Céu Claro, Chuva, Nublado, Nevoeiro). | 0 | Preditor Ambiental | Categórica nominal ($\le 10$ classes); codificada via One-Hot Encoding. |
| 15 | `tipo_pista` | Texto | Configuração das faixas de rolamento (Simples, Dupla, Múltipla). | 0 | Preditor Viário | Categórica nominal; codificada via One-Hot Encoding. |
| 16 | `tracado_via` | Texto | Geometria do traçado viário (Reta, Curva, Interseção, Ponte, Viaduto). | 0 | Preditor Viário | Extração multi-rótulo em flags binárias determinísticas (`tracado_reta`, etc.). |
| 17 | `uso_solo` | Texto | Área urbana ou rural (Urbano, Não). | 0 | Preditor Espacial | Categórica binária; codificada via One-Hot Encoding. |
| 18 | `pessoas` | Inteiro | Total de indivíduos envolvidos no sinistro. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (resultado pós-acidente). |
| 19 | `mortos` | Inteiro | Total de vítimas fatais imediatas no local. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (define diretamente o alvo). |
| 20 | `feridos_leves` | Inteiro | Total de vítimas com lesões corporais leves. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (define diretamente o alvo). |
| 21 | `feridos_graves` | Inteiro | Total de vítimas com lesões corporais graves. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (define diretamente o alvo). |
| 22 | `ilesos` | Inteiro | Total de indivíduos ilesos. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (define diretamente o alvo). |
| 23 | `ignorados` | Inteiro | Total de indivíduos com estado físico ignorado. | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (resultado pós-acidente). |
| 24 | `feridos` | Inteiro | Total de indivíduos feridos (`feridos_leves + feridos_graves`). | 0 | **Vazamento de Alvo** | **Descartada** na Fase 0 (define diretamente o alvo). |
| 25 | `veiculos` | Inteiro | Quantidade de veículos envolvidos no acidente. | 0 | Preditor Dinâmico | Numérica discreta com forte assimetria positiva; transformada via Log10 e Z-Score. |
| 26 | `latitude` | Float (vírgula) | Coordenada geográfica de latitude do ponto do impacto. | 0 (conversão vírgula) | Preditor Espacial | Conversão decimal vírgula $\rightarrow$ ponto; padronizada via Z-Score. |
| 27 | `longitude` | Float (vírgula) | Coordenada geográfica de longitude do ponto do impacto. | 0 (conversão vírgula) | Preditor Espacial | Conversão decimal vírgula $\rightarrow$ ponto; padronizada via Z-Score. |
| 28 | `regional` | Texto | Código da superintendência regional da PRF. | 0 | Metadado Administrativo | **Descartada** na Fase 0 por ausência de valor causal/preditivo. |
| 29 | `delegacia` | Texto | Código da delegacia circunscricionária da PRF. | 0 | Metadado Administrativo | **Descartada** na Fase 0 por ausência de valor causal/preditivo. |
| 30 | `uop` | Texto | Código da Unidade Operacional Policial da PRF. | 0 | Metadado Administrativo | **Descartada** na Fase 0 por ausência de valor causal/preditivo. |

---

## 5. Particionamento Estratificado e Isolamento de Teste

Para atender ao princípio **Teste Intocado** (Nina Zumel & John Mount) e impedir vazamento de dados (*leakage*):
- **Amostras Limpas**: $N = 33.693$.
- **Divisão Estratificada 80/20**:
  - `X_train`, `y_train`: **26.954 amostras** (80,00%).
  - `X_test`, `y_test`: **6.739 amostras** (20,00%).
- **Preservação de Proporções nos Folds**:
  - *Com Vítimas Feridas*: 77,26% em treino e teste.
  - *Sem Vítimas*: 15,42% em treino e teste.
  - *Com Vítimas Fatais*: 7,32% em treino e teste.
- **Validação Cruzada**: `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` restrita aos 26.954 registros de treino.
