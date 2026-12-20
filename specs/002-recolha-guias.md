---
id: 002
titulo: Recolha e versionamento dos guias
estado: em curso
fase: 1
depende_de: [001]
---

# 002 · Recolha e versionamento dos guias

## Objetivo
Descarregar os guias práticos do seg-social.pt, saber a versão de cada um e guardar o PDF original, reprocessando só o que mudou.

## Âmbito
- Dentro: leitura do catálogo pela API JSON, filtro das traduções, download educado, SHA-256, leitura de código/versão/data da ficha técnica, tabelas `guides` e `guide_versions`, upload para Supabase Storage.
- Fora: parsing do conteúdo (spec 003), agendamento semanal (spec 012), guias retirados do catálogo (spec 018), categorias (o site não as tem; D-006).

## Critérios de aceitação
- [ ] `uv run python -m app.ingestion.crawl --limit 5` descarrega 5 guias e cria as linhas na base de dados.
- [ ] Correr duas vezes seguidas não descarrega nenhum PDF nem cria linhas (url igual → salta; hash igual → só atualiza o url). D-007.
- [ ] Um PDF com hash diferente cria uma nova `guide_version` e fecha a anterior (`valid_to`).
- [ ] O PDF fica em Storage com a chave `guias/<fonte_id>/<sha256>.pdf` (D-006).
- [ ] Respeita o robots.txt, máximo 1 pedido/s, User-Agent identificado.
- [ ] As traduções EN/FR/ES ficam de fora: 142 de 202 itens no catálogo de 2026-12-20.
- [ ] Um guia que falhe (download, PDF inválido, conflito de código) não para os outros; o resumo final conta novos, iguais, versões novas, sem versão e falhados, e o código de saída é 1 se algum falhou.
- [ ] Um PDF sem ficha técnica legível fica guardado com `versao` nula e um aviso no log.
- [ ] Testes com a resposta da API e PDFs de exemplo guardados em `tests/fixtures` (sem rede).

## Desenho
- Catálogo: `GET https://www.seg-social.pt/ptss/rest/public/pssd/practical-guide?skip=0&take=250` devolve `{totalCount, items}`. Validado com pydantic; aborta se `totalCount` for maior que os itens recebidos.
- Traduções: um item é tradução se o título acabar em ` EN|FR|ES` ou se o nome do ficheiro, sem o sufixo aleatório de 22 caracteres, acabar em `EN|FR|ES`.
- `tipo`: `faq` se o título tiver "Perguntas Frequentes", senão `guia`.
- Ficha técnica: texto das páginas 1 a 3 com pypdf, travessões normalizados, código e versão depois de "FICHA TÉCNICA", data de publicação por extenso ou numérica. O que faltar fica nulo, com aviso; nunca se inventa (ex.: só mês e ano → data nula). A versão é texto ("4.2" ≠ "4.20").
- Mudanças (D-007): url igual ao da versão em vigor → salta sem pedido; url novo → descarrega e compara o SHA-256.
- Ordem: upload para o Storage primeiro, base de dados depois, numa transação por guia.
- Migração:
  - `guides(id, fonte_id unique, codigo, titulo, tipo)`, com `codigo` unique só quando não é nulo.
  - `guide_versions(id, guide_id, versao, publicado_em, sha256, url, storage_key, valid_from, valid_to)`, no máximo uma versão em vigor por guia.
  - RLS ativo sem políticas nas duas tabelas.
- Atualizações: o `titulo` vem do catálogo em todas as corridas; o `codigo` só muda quando a ficha nova o traz (um nulo nunca apaga um valor).
- `PdfStore` (Protocol com `put`): `SupabasePdfStore` (REST com httpx, D-008) e `LocalPdfStore` (testes). Bucket `guias` privado em `supabase/config.jsonc`.
- Módulos em `backend/app/ingestion/`: `catalogo.py`, `ficha.py`, `http.py`, `storage.py`, `versoes.py`, `crawl.py`.
- User-Agent: `AI-Seguranca-Social/0.1 (+https://github.com/MIguelCandeias09/AI_Seguranca_Social)`.

## Tarefas
- [x] Explorar o site: onde está o catálogo, se precisa de JS, robots.txt
- [ ] Dependências `httpx` e `pypdf`
- [ ] Amostras de PDFs, leitura das fichas técnicas e fixtures (com `tests/fixtures/README.md`)
- [ ] Migração das tabelas + `versoes.py` + testes
- [ ] `catalogo.py` + testes com a resposta gravada
- [ ] `ficha.py` + testes com 3 guias reais
- [ ] `http.py` (robots.txt, 1 pedido/s, User-Agent) + testes
- [ ] `PdfStore` (local e Supabase) + bucket + testes
- [ ] Comando CLI `crawl` + teste ponta a ponta
- [ ] Corridas reais e relatório de extração

## O que vais aprender
- Ingestão é a fundação de um RAG: se o dado está velho, a resposta está errada por muito bom que seja o modelo.
- Idempotência (correr N vezes = correr 1 vez) e versionamento por hash.
- Scraping responsável.

## Registo
- 2026-12-19: spec criada.
- 2026-12-20: exploração do site (2 pedidos, robots.txt e API).
  - O catálogo é carregado por JavaScript, mas usa uma API JSON pública que devolve os 202 itens num pedido. Não é preciso Playwright nem selectolax.
  - robots.txt: `User-Agent: * / Disallow:` (tudo permitido). Os PDFs estão no mesmo host (`/storage1/files/`).
  - A API não envia `ETag` nem `Last-Modified`. Cada upload gera um nome de ficheiro com um sufixo aleatório de 22 caracteres, por isso o url muda (D-007).
  - 60 traduções EN/FR/ES, 142 guias em português. Duas traduções não têm a língua no título ("Prestações de Desemprego – Montante Único" só tem `-EN-` no ficheiro; em `2004--…PessoaSingularEN-` o `EN` está colado ao nome).
  - Códigos variados (N49, 3012A, N35j, P02); 12 guias em português sem código no nome do ficheiro; nenhum código repetido. 53 dos 142 nomes de ficheiro não seguem o padrão `código-Nome-vX-YY`, por isso a versão vem da ficha técnica.
  - O catálogo mistura guias, 2 FAQ, guias para entidades (IPSS, mutualistas, agências funerárias) e um requerimento (RP 5098).
  - `tags` sempre vazio; 24 itens sem `updatedAt`. 99 itens criados a 2025-06-18 foram atualizados até dezembro de 2026: o site edita o item e o `id` sobrevive aos uploads (D-006).
  - A API não ordena por data. Maior PDF com 4 MB, cerca de 49 MB no total em português.
- 2026-12-20: plano aprovado com alterações: check `valid_to >= valid_from` (o `now()` é constante numa transação), o código só é atualizado quando a ficha o traz, o título atualiza-se em todas as corridas, os guias retirados do catálogo passam para a spec 018, as fixtures PDF vão para o git com um README de origem e o contacto no User-Agent é o url do repositório.
