---
id: 004
titulo: Chunking, embeddings e índice
estado: pronta
fase: 1
depende_de: [003]
---

# 004 · Chunking, embeddings e índice

## Objetivo
Cortar as secções em pedaços pela estrutura dos guias, gerar embeddings com bge-m3 e guardar tudo no Postgres pronto para pesquisa vetorial e de texto.

## Âmbito
- Dentro: chunking por subsecção, caminho à frente do texto, tabelas como pedaços próprios, bge-m3 em CPU, `halfvec(1024)` + HNSW, `tsvector` portuguese + unaccent, `index_version` e `active_index`, pesquisa vetorial simples.
- Fora: contexto gerado por LLM (spec 013), pesquisa híbrida e reranker (spec 006).

## Critérios de aceitação
- [ ] Chunks de 200 a 500 tokens; subsecções grandes divididas por parágrafo, minúsculas juntas à vizinha.
- [ ] Cada chunk começa com o caminho, ex.: `Complemento por Dependência (7013 v4.45) > D. Qual o valor a receber? > D1`.
- [ ] Interface `Embedder` com implementação bge-m3; trocar de modelo é mudar `EMBEDDINGS_MODEL`.
- [ ] Também existe o chunker de tamanho fixo (512 tokens) para a ablação 0.
- [ ] `uv run python -m app.ingestion.index --index-version v0-fixo` e `--index-version v1-estrutura` criam dois índices lado a lado.
- [ ] `search_vector("valor do complemento por dependência", k=10)` devolve chunks da 7013 no topo.

## Desenho
- Migração: `chunks(id, section_id, index_version, ordem, texto, contexto, embedding halfvec(1024), tsv tsvector, tokens)`; índice HNSW (`halfvec_cosine_ops`) e GIN no `tsv`; tabela `active_index(nome, index_version)`.
- Configuração de texto: `create text search configuration pt (copy = portuguese)` + `unaccent`.
- Embeddings em lotes; cache em disco por hash do texto para não recalcular.

## Tarefas
- [ ] Chunker por estrutura + chunker fixo
- [ ] Interface `Embedder` + bge-m3 (sentence-transformers ou FlagEmbedding)
- [ ] Migração dos chunks e índices
- [ ] Comando `index` com `--index-version`
- [ ] Pesquisa vetorial simples + teste

## O que vais aprender
- O que é um embedding e porque a semelhança de cosseno encontra textos parecidos.
- Chunking: porque cortar às cegas estraga o contexto.
- HNSW (índice aproximado), `halfvec` (metade do espaço), full-text do Postgres.

## Registo
- 2026-12-19: spec criada.
