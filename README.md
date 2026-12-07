# devjota_ciencia-dados

Repositório do Trabalho Final de **Ciência de Dados (UESC — 2026.1)**, ministrada pela Profa. Trícia Santos Souto.

- **Equipe:** Ryan Araújo Ribeiro (`@ryanribeiroz`), Yuri Coutinho Costa (`@yuriccosta`) e João Vítor Guimarães.
- **Base:** DATATRAN 2026 (Polícia Rodoviária Federal, jan–jul/2026, 33.693 registros válidos em `raw/dados/datatran2026.csv`).

## Estrutura de entregas

- `raw/`: enunciados, dados brutos e entrega da Etapa 1 (AED, Fases 0–4) — imutáveis.
- `context/`: documentação de contexto, esquema da base e síntese da Etapa 1.
- `entregas/semana-1-fases-6-7/` e `entregas/semana-2-fases-8-10/`: entregas parciais históricas (formulação inicial multiclasse com F1-Macro).
- `entregas/semana-5-fases-11-14/`: **Entrega Final consolidada** (`joao-ryan-yuri-datran-fases5a14.ipynb`, `TF_joao_ryan_yuri.pdf` e `artefatos/`). Após revisão da docente, a modelagem final adotou a formulação **binária** (`fatal = 1` para *"Com Vítimas Fatais"*, 7,32%) com **PR-AUC** como métrica principal e retomada dos filtros das Fases 3 e 4 estritamente em `X_train`.
- `tests/`: suíte automatizada de auditoria e integridade do repositório.

## Reprodutibilidade

```bash
pip install -r requirements.txt
```
