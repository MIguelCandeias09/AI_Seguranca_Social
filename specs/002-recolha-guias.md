---
id: 002
titulo: Recolha e versionamento dos guias
estado: pronta
fase: 1
depende_de: [001]
---

# 002 · Recolha e versionamento dos guias

## Objetivo
Descarregar os guias práticos do seg-social.pt, saber a versão de cada um e guardar o PDF original, reprocessando só o que mudou.

## Âmbito
- Dentro: crawler do catálogo, download educado, SHA-256, leitura de código/versão/data da ficha técnica, tabelas `guides` e `guide_versions`, upload para Supabase Storage.
- Fora: parsing do conteúdo (spec 003), agendamento semanal (spec 012).

## Critérios de aceitação
- [ ] `uv run python -m app.ingestion.crawl --limit 5` descarrega 5 guias e cria as linhas na base de dados.
- [ ] Correr duas vezes seguidas não descarrega nem cria nada de novo (ETag/Last-Modified e hash).
- [ ] Um PDF com hash diferente cria uma nova `guide_version` e fecha a anterior (`valid_to`).
- [ ] O PDF fica em Storage com a chave `guias/<codigo>/<versao>.pdf`.
- [ ] Respeita o robots.txt, máximo 1 pedido/s, User-Agent identificado.
- [ ] Testes com PDFs de exemplo guardados em `tests/fixtures` (sem rede).

## Desenho
- `httpx` + `selectolax` para o catálogo; Playwright só se o catálogo exigir JavaScript (verificar primeiro).
- Ficha técnica: regex para `(\d{4}) – v([\d.]+)` e data de publicação, a partir do texto da 1.ª/2.ª página (pypdf chega aqui).
- Migração:
  - `guides(id, codigo unique, titulo, categoria, url)`
  - `guide_versions(id, guide_id, versao, publicado_em, sha256 unique, storage_key, valid_from, valid_to)`
- Interface `PdfStore` com implementação Supabase Storage e implementação em pasta local (testes).

## Tarefas
- [ ] Explorar o site: onde está o catálogo, se precisa de JS, robots.txt
- [ ] Migração das tabelas
- [ ] Crawler do catálogo + download com cache HTTP
- [ ] Extração de código, versão e data + testes com 3 guias reais
- [ ] Lógica de versões (novo hash → nova versão)
- [ ] `PdfStore` (local e Supabase)
- [ ] Comando CLI `crawl`

## O que vais aprender
- Ingestão é a fundação de um RAG: se o dado está velho, a resposta está errada por muito bom que seja o modelo.
- Idempotência (correr N vezes = correr 1 vez) e versionamento por hash.
- Scraping responsável.

## Registo
- 2026-12-19: spec criada.
