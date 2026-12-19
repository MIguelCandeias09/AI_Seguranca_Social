---
id: 011
titulo: Avaliação de geração e portão no CI
estado: esboço
fase: 2
depende_de: [005, 008, 009]
---

# 011 · Avaliação de geração e portão no CI

## Objetivo
Medir a qualidade das respostas (não só da pesquisa) e impedir que uma alteração piore o sistema sem ninguém dar por isso.

## Âmbito
- Dentro:
  - Conjunto v1 com 150–200 perguntas (40% reais, 40% sintéticas, 20% adversárias)
  - DeepEval (testes ao estilo pytest) e Ragas (métricas de RAG)
  - Juiz de outra família de modelos, calibrado com ~50 respostas avaliadas à mão (concordância ≥ 80%)
  - CI: em cada PR, testes + avaliação de retrieval; em cada merge, avaliação completa; queda > 2 pontos bloqueia
  - Prompts tratados como código: alteração de prompt corre a avaliação completa
- Fora: Avaliação semanal de tráfego de prod (spec 022)

## Critérios de aceitação (provisórios)
- [ ] Metas da v1: Recall@10 ≥ 0,90, fidelidade ≥ 0,95, correção ≥ 0,85, citações ≥ 0,95, números 100%, recusas ≥ 0,90
- [ ] Relatório no PR comparado com a main
- [ ] Portão de bloqueio a funcionar num PR de teste

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
LLM-as-a-judge e os seus vieses, métricas de RAG, CI para sistemas não deterministas.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
