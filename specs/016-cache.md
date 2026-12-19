---
id: 016
titulo: Cache exata e semântica
estado: esboço
fase: 3
depende_de: [015]
---

# 016 · Cache exata e semântica

## Objetivo
Não pagar duas vezes pela mesma pergunta factual.

## Âmbito
- Dentro:
  - Prompt caching do fornecedor
  - Cache exata (hash da pergunta normalizada + active_index)
  - Cache semântica (pgvector, cosseno ≥ 0,95), só factuais sem dados pessoais
  - Invalidação por versão de guia citada; validade 30 dias
- Fora: Respostas do modo caso (nunca entram na cache)

## Critérios de aceitação (provisórios)
- [ ] Taxa de acerto medida no Langfuse
- [ ] Guia novo apaga as entradas que o citavam
- [ ] Nenhuma resposta errada servida por cache num teste de perguntas parecidas mas diferentes

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Cache semântica e os riscos de falsos positivos.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
