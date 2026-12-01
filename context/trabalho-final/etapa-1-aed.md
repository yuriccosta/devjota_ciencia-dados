---
title: "Síntese da Etapa 1: Análise Exploratória de Dados (AED) — DATATRAN 2026"
type: "report"
summary: "Síntese completa do relatório e notebook da Etapa 1 cobrindo Fases 0 a 4, auditoria das 30 variáveis, testes de H1 a H4 e mapeamento de vazamentos de dados."
tags: [eda, datatran, estatistica, hipoteses, auditoria, data-leakage]
source_file: "raw/trabalho-final/etapa-1-aed/joao-ryan-yuri-datran-relatorio.pdf"
authors: ["Ryan Araújo Ribeiro", "João Vítor Guimarães", "Yuri Coutinho Costa"]
last_updated: "2026-11-10"
---

# Síntese da Etapa 1: Análise Exploratória de Dados (AED) — DATATRAN 2026

## 1. Identificação do Projeto e Documentos Analisados
- **Instituição**: UESC (Universidade Estadual de Santa Cruz) — Ciência de Dados (2026.1)
- **Docente**: Profa. Trícia Santos Souto
- **Equipe de Discentes**: Ryan Araújo Ribeiro, João Vítor Guimarães, Yuri Coutinho Costa
- **Arquivos Originais da Etapa 1**:
  - Relatório Técnico: `raw/trabalho-final/etapa-1-aed/joao-ryan-yuri-datran-relatorio.pdf` (35 páginas)
  - Caderno Computacional: `raw/trabalho-final/etapa-1-aed/joao-ryan-yuri-datran-notebook.ipynb` (75 células)
- **Base de Dados**: DATATRAN 2026 (Polícia Rodoviária Federal), cobrindo sinistros de trânsito em rodovias federais entre 01/01/2026 e 31/07/2026.
- **Amostragem**: 33.694 registros brutos. Com a exclusão de 1 registro com desfecho nulo (`id = 742921`), consolida-se a base limpa de **33.693 observações**.

---

## 2. Metodologia Executada na Etapa 1 (Fases 0 a 4)

A Etapa 1 compreendeu o Bloco A do pipeline da disciplina:
1. **Fase 0 — Inspeção e Formulação de Hipóteses**:
   - Definição do Caminho A (Aprendizado Supervisionado) para predizer a severidade de sinistros viários.
   - Formulação teórica de quatro hipóteses de domínio ($H_1$ a $H_4$).
   - Identificação imediata e descarte de 7 variáveis de desfecho pós-sinistro (*target leakage*) e 4 metadados administrativos da PRF.
2. **Fase 1 — Condicionamento e Tratamento Inicial**:
   - Tratamento de caracteres especiais, separadores decimais (vírgula para ponto) e codificação `latin1`.
   - Diagnóstico de dados faltantes em `km` (1.050 registros) e `br` (rodovias informadas como zero). Imputação pela mediana e criação do indicador binário de ausência `km_isBAD`.
3. **Fase 2 — Engenharia de Atributos**:
   - Correção de assimetria da contagem de veículos via transformação logarítmica (`veiculos_log10 = log10(veiculos + 1)`).
   - Padronização z-score para atributos contínuos (`latitude`, `longitude`, `hora`, `km`).
   - Extração de flags binárias multi-rótulo para `tracado_via` (e.g., `tracado_reta`, `tracado_curva`, `tracado_cruzamento`).
   - Codificação One-Hot Encoding para variáveis nominais com $\le 10$ categorias (`fase_dia`, `condicao_metereologica`, `tipo_pista`, `uso_solo`, `dia_semana`, `sentido_via`).
   - Target Encoding com suavização de Laplace para categóricas de alta cardinalidade (`causa_acidente`, `tipo_acidente`, `br`, `municipio`, `uf`).
4. **Fase 3 — Análise Bivariada e Multivariada**:
   - Aplicação de testes de independência (Qui-Quadrado, ANOVA unidirecional, Kruskal-Wallis) e coeficientes de associação (V de Cramér).
   - Descarte de atributos com $p \ge 0,05$ em relação ao desfecho.
5. **Fase 4 — Diagnóstico de Colinearidade e Multicolinearidade**:
   - Identificação de correlação linear perfeita ($|r| = 1,0$) entre `sentido_via_missing` e `km_isBAD`, eliminando a primeira para evitar divisão por zero no VIF.
   - Loop iterativo de descarte por Fator de Inflação de Variância ($VIF > 5,0$), resultando no descarte de `fase_dia_Plena Noite` ($VIF = 6,02$) e estabilização de todos os preditores finais com $VIF \le 2,75$.

---

## 3. Avaliação Rigorosa das Hipóteses de Negócio (H1 a H4)

A tabela a seguir documenta a formulação, os testes inferenciais aplicados, os resultados empíricos e o status conclusivo para cada hipótese examinada:

| Hipótese | Formulação Teórica | Variáveis Envolvidas | Teste Estatístico Aplicado | Resultados Empíricos Obtidos | Status Conclusivo |
|---|---|---|---|---|---|
| **H1** | Céu claro e pista reta aumentam a severidade do acidente devido ao excesso de confiança e velocidades operacionais elevadas. | `condicao_metereologica`, `tracado_via`, severidade (`mortos > 0 \| feridos_graves > 0`) | Teste de Independência Qui-Quadrado e V de Cramér | $V = 0,030$, $\chi^2 = 30,2$, $p = 3,9 \times 10^{-8}$. Há significância estatística pela amostra massiva, porém o tamanho do efeito é clinicamente desprezível. | **Mantida com ressalva** |
| **H2** | Acidentes no período da madrugada envolvem menor quantidade média de veículos, mas apresentam letalidade proporcionalmente superior. | `fase_dia` ('Plena Noite'), `veiculos`, `mortos` (taxa de letalidade) | Teste U de Mann-Whitney (veículos) e Teste de Proporções Qui-Quadrado (letalidade) | Veículos: $p = 2,6 \times 10^{-56}$ (média de 1,42 veículos na madrugada vs 1,74 no dia). Letalidade: 10,5% na madrugada vs 5,7% durante o dia ($p < 10^{-50}$). | **Confirmada** |
| **H3** | A tipologia do sinistro viário sofre alteração estrutural substancial entre as Unidades da Federação em decorrência de disparidades de infraestrutura e frota. | `uf`, `tipo_acidente` | Teste Qui-Quadrado de Independência e V de Cramér | $V = 0,081$, $\chi^2 = 3496,0$, $p = 0,0$. Apesar de $p < 0,05$, o valor de Cramér é desprezível ($V < 0,10$), indicando homogeneidade relativa no padrão de acidentes. | **Descartada** |
| **H4** | O relevo e a macrorregião influenciam a tipologia do sinistro, gerando taxa desproporcional de saídas de pista em áreas com topografia acidentada. | `regiao` (agrupamento de `uf`), `tipo_acidente == 'Saída de leito carroçável'` | Teste Qui-Quadrado de Aderência e V de Cramér | $V = 0,103$, $\chi^2 = 354,6$, $p = 1,8 \times 10^{-75}$. Centro-Oeste apresentou 22,4% de saídas de pista contra apenas 10,4% no Nordeste. Efeito limiar fraco. | **Mantida com ressalva** |

---

## 4. Quadro de Auditoria e Descarte de Variáveis da Etapa 1

Em estrita consonância com o princípio **Decisão Registrada** (Nina Zumel & John Mount), todas as exclusões foram formalizadas no log de auditoria:

| Fase | Variável Auditada | Decisão | Justificativa Técnica Registrada |
|---|---|---|---|
| Fase 0 | `id` | **Descartada** | Identificador de controle administrativo da PRF; sem relação com a mecânica do sinistro. |
| Fase 0 | `regional` | **Descartada** | Circunscrição administrativa da PRF; desprovida de valor preditivo físico. |
| Fase 0 | `delegacia` | **Descartada** | Divisão administrativa interna da PRF. |
| Fase 0 | `uop` | **Descartada** | Unidade Operacional Policial da PRF. |
| Fase 0 | `pessoas` | **Descartada** | Variável de desfecho mensurada pós-acidente; risco direto de vazamento de alvo (*target leakage*). |
| Fase 0 | `mortos` | **Descartada** | Variável de desfecho; determina diretamente o rótulo `Com Vítimas Fatais`. |
| Fase 0 | `feridos_leves` | **Descartada** | Variável de desfecho; determina diretamente o rótulo `Com Vítimas Feridas`. |
| Fase 0 | `feridos_graves` | **Descartada** | Variável de desfecho; determina diretamente o rótulo `Com Vítimas Feridas`. |
| Fase 0 | `ilesos` | **Descartada** | Variável de desfecho; determina diretamente o rótulo `Sem Vítimas`. |
| Fase 0 | `ignorados` | **Descartada** | Variável de apuração pós-fato; vazamento de desfecho. |
| Fase 0 | `feridos` | **Descartada** | Soma de feridos leves e graves; vazamento direto de desfecho. |
| Fase 1 | Amostra com `classificacao_acidente == NaN` | **Descartada** | 1 registro (id `742921`) sem rótulo-alvo; impossibilita treinamento e validação supervisionada. |
| Fase 1 | `km` | **Mantida** | Imputação pela mediana condicional com indicador de anomalia `km_isBAD`. |
| Fase 1 | `br` | **Mantida** | Imputação de código categórico para rodovias ausentes/zeradas. |
| Fase 2 | `veiculos` | **Mantida** | Transformação logarítmica Log10 para corrigir assimetria e Z-score. |
| Fase 2 | `latitude`, `longitude`, `hora`, `km` | **Mantidas** | Padronização via Z-Score. |
| Fase 2 | `tracado_via` | **Mantida** | Decomposição em atributos binários de presença geométrica. |
| Fase 3 | `tracado_curva` | **Descartada** | Teste de independência Qui-Quadrado sem significância estatística ($p \ge 0,05$). |
| Fase 3 | `tracado_desvio_temporario` | **Descartada** | Teste de independência Qui-Quadrado sem significância estatística ($p \ge 0,05$). |
| Fase 3 | `tracado_em_obras` | **Descartada** | Teste de independência Qui-Quadrado sem significância estatística ($p \ge 0,05$). |
| Fase 3 | `tracado_tunel` | **Descartada** | Teste de independência Qui-Quadrado sem significância estatística ($p \ge 0,05$). |
| Fase 4 | `sentido_via_missing` | **Descartada** | Colinearidade linear perfeita ($|r| = 1,0$) com `km_isBAD`, inviabilizando o cálculo do VIF. |
| Fase 4 | `fase_dia_Plena Noite` | **Descartada** | Multicolinearidade severa com $VIF = 6,02$ ($> 5,0$) na primeira iteração. |
| Fase 4 | Demais 45 atributos transformados | **Mantidas** | Todos com multicolinearidade controlada ($VIF \le 2,75$). |

---

## 5. Auditoria de Vazamento de Dados (*Data Leakage*) Identificado na Etapa 1

Embora a equipe tenha evitado o vazamento de alvo (*target leakage*) ao excluir as colunas de vítimas na Fase 0, a Etapa 1 operou em caráter exclusivamente exploratório **sem efetuar o particionamento prévio em treino e teste (holdout)**. Isso gerou as seguintes contaminações metodológicas que devem ser corrigidas na Entrega 1:
1. **Imputação de Mediana Pré-Split**: A mediana de `km` foi computada sobre todas as 33.693 amostras, vazando a localização central do teste para o treino.
2. **Padronização Global (Z-Score)**: Médias e desvios de `km`, `latitude`, `longitude`, `hora` e `veiculos_log10` foram extraídos da base completa.
3. **Target Encoding Pré-Split com Laplace**: O cálculo das probabilidades condicionais a posteriori para `causa_acidente`, `tipo_acidente`, `br`, `municipio` e `uf` utilizou os rótulos de gravidade das amostras que deveriam pertencer ao teste.
4. **Seleção de Atributos e Filtro VIF Globais**: A significância estatística e a covariância de preditores foram calculadas com a participação indevida do teste.
5. **Remediação Obrigatória na Entrega 1**: Aplicação imediata de `train_test_split(test_size=0.20, stratify=y, random_state=42)`, congelamento absoluto das 6.739 instâncias de teste e encapsulamento de todos os transformadores em `Pipeline`/`ColumnTransformer` avaliados via `StratifiedKFold(n_splits=5)`.
