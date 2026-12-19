---
id: 006
titulo: Pesquisa híbrida e reranking
estado: pronta
fase: 1
depende_de: [005]
---

# 006 · Pesquisa híbrida e reranking

## Objetivo
Juntar pesquisa por vetores e por texto e reordenar com um cross-encoder, para acertar em siglas, códigos e detalhes ("1.º escalão").

## Âmbito
- Dentro: pesquisa lexical (full-text), fusão RRF (k=60), filtros (versão em vigor, guias), reranker bge-reranker-v2-m3 (top 50 → 8), ablações 2 e 3.
- Fora: multi-query e reescrita (spec 015); late interaction e BM25 (ablações opcionais, só se houver tempo).

## Critérios de aceitação
- [ ] `retrieve(pergunta, filtros) -> list[Excerto]` com citação (guia, secção, versão, páginas).
- [ ] Interface `Reranker`; trocar por Qwen3-Reranker-0.6B é configuração.
- [ ] Perguntas com siglas ("valor do IAS") melhoram face à v1 (ver por tipo no relatório).
- [ ] Ablações 2 (+híbrida) e 3 (+reranker) no `ABLACOES.md`, com latência.
- [ ] Recall@10 ≥ 0,85 no v0 (portão da fase 1) ou registo do que falta.

## Desenho
- Duas queries SQL (top 50 cada) e fusão em Python: `score = Σ 1/(60 + rank)`.
- Filtro por defeito: `guide_versions.valid_to is null`.
- Reranker em CPU com lotes; medir o tempo, porque é a etapa mais lenta.

## Tarefas
- [ ] Pesquisa full-text com `websearch_to_tsquery('pt', ...)`
- [ ] RRF + testes
- [ ] Filtros
- [ ] Interface `Reranker` + bge-reranker-v2-m3
- [ ] Ablações 2 e 3

## O que vais aprender
- Porque vetores falham em termos exatos e texto falha em sinónimos, e porque juntar os dois ganha.
- Bi-encoder (embeddings) vs cross-encoder (reranker): rapidez vs precisão.
- Reciprocal Rank Fusion.

## Registo
- 2026-12-19: spec criada.
