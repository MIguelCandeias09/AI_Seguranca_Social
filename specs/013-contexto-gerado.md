---
id: 013
titulo: Contexto gerado nos chunks
estado: esboço
fase: 3
depende_de: [006, 011]
---

# 013 · Contexto gerado nos chunks

## Objetivo
Cada chunk ganha 50–100 tokens escritos por um LLM que o situam no guia (contextual retrieval), e cada tabela ganha uma frase que a descreve.

## Âmbito
- Dentro:
  - Geração uma vez por versão de guia (free tier, dados públicos)
  - Contexto entra nos embeddings e no índice de texto
  - Frase descritiva para cada tabela
  - Ablação 4; late chunking como alternativa a comparar
- Fora: —

## Critérios de aceitação (provisórios)
- [ ] Ablação 4 registada com ganho/perda de Recall@10 e custo
- [ ] Não regenera para versões já processadas

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Contextual retrieval e como medir se compensa o custo.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
