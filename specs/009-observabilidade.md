---
id: 009
titulo: Observabilidade com Langfuse e feedback
estado: pronta
fase: 1
depende_de: [007]
---

# 009 · Observabilidade com Langfuse e feedback

## Objetivo
Ver por dentro cada resposta: que excertos vieram, que prompt foi, quanto custou e demorou, e o que o utilizador achou.

## Âmbito
- Dentro: Langfuse (cloud Hobby na UE ou Docker local), um span por etapa, tokens e custo, versão do prompt e `index_version` em cada trace, endpoint de feedback (👍👎 + motivo), sincronização de prompts, datasets do Langfuse para as corridas de avaliação.
- Fora: Sentry e alertas (spec 022), painel interno (spec 022).

## Critérios de aceitação
- [ ] Uma pergunta gera um trace com spans: retrieval (vetor, texto), fusão, reranking, geração, verificação.
- [ ] Cada span LLM tem tokens, custo e modelo.
- [ ] `POST /feedback` grava o voto como score no trace.
- [ ] As corridas de `evals.run` aparecem como experiências comparáveis no Langfuse.
- [ ] Sem Langfuse configurado, a app corre na mesma (observabilidade opcional em local).

## Desenho
- SDK do Langfuse (baseado em OpenTelemetry) com decorators nas funções de cada etapa.
- Callback do LiteLLM para tokens e custo.

## Tarefas
- [ ] Projeto Langfuse dev (região UE)
- [ ] Instrumentar as etapas
- [ ] Feedback
- [ ] Ligar avaliação a datasets/experiências
- [ ] Sessão juntos: diagnosticar 3 respostas más só pelos traces

## O que vais aprender
- Observabilidade de LLMs: distinguir "a pesquisa falhou" de "o modelo inventou".
- Traces e spans (OpenTelemetry), custo por pedido.
- Fechar o ciclo: feedback → novos itens no conjunto de referência.

## Registo
- 2026-12-19: spec criada.
