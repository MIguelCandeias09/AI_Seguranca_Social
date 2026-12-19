---
id: 014
titulo: Tabela de factos
estado: esboço
fase: 3
depende_de: [003, 008]
---

# 014 · Tabela de factos

## Objetivo
Extrair montantes, prazos, documentos, condições e regras de acumulação para uma tabela, para que os números venham de dados e não da memória do modelo.

## Âmbito
- Dentro:
  - LLM extrai para esquemas Pydantic, cada facto com secção e página
  - Cada número extraído tem de aparecer tal e qual no texto; os que falham vão para revisão manual
  - Factos relevantes juntos ao contexto da resposta
  - Tabela glossary (IAS, CSI, RSI, PSI…)
- Fora: Cálculos (spec 019)

## Critérios de aceitação (provisórios)
- [ ] Factos extraídos de 10 guias com ≥ 95% de precisão numa amostra revista à mão
- [ ] Fila de revisão manual a funcionar

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Extração estruturada com LLMs e validação contra a fonte.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
