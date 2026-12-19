---
id: 005
titulo: Conjunto de referência e avaliação de retrieval
estado: pronta
fase: 1
depende_de: [004]
---

# 005 · Conjunto de referência e avaliação de retrieval

## Objetivo
Medir, com números, se a pesquisa encontra as fontes certas. A partir daqui, nenhuma mudança entra sem mostrar ganho.

## Âmbito
- Dentro: conjunto v0 com 30 a 50 perguntas em PT-PT, métricas deterministas (Recall@10, MRR@10, nDCG@10), script de corrida, relatório comparativo, ablações 0 e 1.
- Fora: métricas de geração e juiz LLM (spec 011), perguntas reais de assistentes sociais (entram quando houver).

## Critérios de aceitação
- [ ] `evals/golden/v0.jsonl` com 30+ itens: pergunta, fontes obrigatórias (guia + secção), números-chave, tipo, `deve_recusar`.
- [ ] Pelo menos 20% adversárias: fora de âmbito, siglas (IAS, CSI), linguagem coloquial.
- [ ] `uv run python -m evals.run --index-version v1-estrutura` grava `evals/runs/<data>-<nome>.json` e imprime as métricas.
- [ ] `evals/ABLACOES.md` tem as linhas 0 (fixo + vetor) e 1 (estrutura + vetor) preenchidas.
- [ ] As métricas correm sem LLM e sem custo.

## Desenho
- Formato de cada item:
  `{"id":"q001","pergunta":"...","fontes":[{"guia":"7013","secao":"D1"}],"numeros":["..."],"tipo":"factual","deve_recusar":false}`
- Perguntas sintéticas geradas por LLM a partir de secções (free tier, dados públicos) e revistas à mão por nós os dois.
- Relatório: tabela por métrica e por tipo de pergunta, com a diferença face à corrida anterior.

## Tarefas
- [ ] Escrever 15 perguntas à mão juntos (aprender o que é uma boa pergunta de teste)
- [ ] Gerar 25 sintéticas e rever
- [ ] Métricas de retrieval + testes unitários das métricas
- [ ] Script de corrida e relatório
- [ ] Ablações 0 e 1

## O que vais aprender
- "Avaliação primeiro": a diferença entre um RAG que parece bom e um que se prova bom.
- Recall@k, MRR, nDCG: o que cada uma mede.
- Ablações: mudar uma coisa de cada vez e medir.

## Registo
- 2026-12-19: spec criada. O plano punha 150–200 perguntas na v1; começamos com v0 pequeno para ter o ciclo a funcionar cedo.
