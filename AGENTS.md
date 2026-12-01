# Governança e Diretrizes do Repositório — Ciência de Dados

## 1. Contexto Acadêmico
- **Instituição**: UESC (Universidade Estadual de Santa Cruz)
- **Disciplina**: Ciência de Dados (2026.1)
- **Docente**: Profa. Trícia Santos Souto
- **Equipe**: Ryan Araújo Ribeiro (@ryanribeiroz), Yuri Coutinho Costa (@yuriccosta) e João Vítor Guimarães (pendente de usuário GitHub / aguardando confirmação de handle)

## 2. Princípios de Zumel & Mount
1. **Working Clean**: Código e notebooks executáveis de ponta a ponta sem erros.
2. **No Alien Artifacts**: Nenhum resíduo temporário ou artefato estranho no repositório.
3. **Decisão Registrada**: Toda transformação, filtro ou descarte documentado em auditoria.
4. **Teste Intocado**: Partição de teste (20%) selada antes de qualquer cálculo ou ajuste.

## 3. Regras dos Dados (DATATRAN 2026)
- **Fonte**: PRF (jan–jul 2026), 30 colunas brutas, codificação `latin1`, separador `;`.
- **Alvo**: `classificacao_acidente` (1 nulo descartado $\rightarrow$ 33.693 amostras limpas).
- **Anti-Vazamento Estrito**:
  - Excluir variáveis de desfecho (`pessoas`, `mortos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`, `feridos`).
  - Excluir metadados administrativos (`id`, `regional`, `delegacia`, `uop`).
  - Split estratificado 80/20 antes de qualquer imputação, codificação ou seleção.
- **Validação**: `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` via `Pipeline`.

## 4. Mapa de Diretórios
- `raw/`: Arquivos originais imutáveis (enunciados, dados brutos, entregas anteriores).
- `context/`: Camada de documentação em Markdown com YAML frontmatter e `INDEX.md`.
- `entregas/`: Cadernos executáveis (`.ipynb`) e fichas de entrega do Trabalho Final.
- `tests/`: Suíte automatizada de testes e auditoria de integridade.

## 5. Skills Modulares (`.agents/skills/`)
- Procedimentos das Fases 8–14, contratos em `.agents/manifest.json` e validação QA residem em `.agents/skills/` (`orquestrador-pipeline`, `preproc-datatran`, `modelagem-datatran`, `relatorio-explicabilidade`, `apresentacao-arguicao`, `validador-governanca`).
