---
id: 008
titulo: Verificação de citações e números
estado: pronta
fase: 1
depende_de: [007]
---

# 008 · Verificação de citações e números

## Objetivo
Nenhuma resposta chega ao técnico com uma citação inventada ou um número que não está nas fontes.

## Âmbito
- Dentro: verificação determinista de marcas [n], de números/euros/percentagens/datas, verificador de formas do Brasil, regeneração com feedback (1 vez), recusa "não consigo confirmar isto nos guias", ablação 6.
- Fora: juiz LLM frase a frase (spec 011), números vindos de tools de cálculo (spec 019).

## Critérios de aceitação
- [ ] Cada [n] existe no contexto; senão, falha.
- [ ] Cada número da resposta aparece tal e qual (normalizado: "1 234,56 €" = "1234,56") num excerto citado; senão, falha.
- [ ] Falha → uma regeneração com o erro como feedback → se falhar de novo, recusa com as fontes encontradas.
- [ ] Deteta "registro", "equipe", "você" e outras formas do Brasil.
- [ ] Testes com respostas falsas que têm de ser apanhadas (número alterado, [n] inexistente).
- [ ] Taxa de recusas e de regenerações aparece no relatório de avaliação.

## Tarefas
- [ ] Extração e normalização de números em PT
- [ ] Verificador de citações
- [ ] Ciclo regenerar/recusar
- [ ] Verificador PT-PT
- [ ] Testes adversariais + ablação 6

## O que vais aprender
- Guardrails deterministas: código simples que apanha erros que o modelo não vê.
- Porque "o modelo é bom" não chega quando um número errado tem consequências.

## Registo
- 2026-12-19: spec criada.
