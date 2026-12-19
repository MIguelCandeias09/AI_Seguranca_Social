---
id: 019
titulo: Tools e agente do modo caso
estado: esboço
fase: 4
depende_de: [014, 015, 017]
---

# 019 · Tools e agente do modo caso

## Objetivo
Dado um cenário (agregado, idades, situação), listar as prestações a explorar com o porquê, fontes, regras de acumulação e checklist de documentos. Nunca "tem direito".

## Âmbito
- Dentro:
  - Sete tools em Python com esquemas Pydantic, só leitura, sem LLM por dentro: pesquisar_guias, ler_secao, obter_factos, calcular_montante, regras_acumulacao, checklist_documentos, comparar_versoes
  - Agente Pydantic AI, máximo 6 passos, timeout
  - Formulário sem campos de nome; exportação PDF
  - Rever antes de começar: LangGraph vs Pydantic AI (D-002) e desenho face ao AI Act
- Fora: Avaliação de elegibilidade de uma pessoa concreta sem parecer jurídico

## Critérios de aceitação (provisórios)
- [ ] Cálculos só quando o guia define a fórmula
- [ ] Latência < 20 s
- [ ] Conjunto de 20 casos avaliado

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Agentes com tools, function calling, limites e avaliação de agentes.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
