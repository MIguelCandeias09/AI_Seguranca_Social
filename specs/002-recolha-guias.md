---
id: 002
titulo: Recolha e versionamento dos guias
estado: feita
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
- [x] `uv run python -m app.ingestion.crawl --limit 5` descarrega 5 guias e cria as linhas na base de dados.
- [x] Correr duas vezes seguidas não descarrega nenhum PDF nem cria linhas (url igual → salta; hash igual → só atualiza o url). D-007.
- [x] Um PDF com hash diferente cria uma nova `guide_version` e fecha a anterior (`valid_to`).
- [x] O PDF fica em Storage com a chave `guias/<fonte_id>/<sha256>.pdf` (D-006).
- [x] Respeita o robots.txt, máximo 1 pedido/s, User-Agent identificado.
- [x] As traduções EN/FR/ES ficam de fora: 142 de 202 itens no catálogo de 2026-12-20.
- [x] Um guia que falhe (download, PDF inválido, conflito de código) não para os outros; o resumo final conta novos, iguais, versões novas, sem versão e falhados, e o código de saída é 1 se algum falhou.
- [x] Um PDF sem ficha técnica legível fica guardado com `versao` nula e um aviso no log.
- [x] Testes com a resposta da API e PDFs de exemplo guardados em `tests/fixtures` (sem rede).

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
- Módulos em `backend/app/ingestion/`: `catalogo.py`, `ficha.py`, `cliente_http.py`, `storage.py`, `versoes.py`, `crawl.py`.
- User-Agent: `AI-Seguranca-Social/0.1 (+https://github.com/MIguelCandeias09/AI_Seguranca_Social)`.

## Tarefas
- [x] Explorar o site: onde está o catálogo, se precisa de JS, robots.txt
- [x] Dependências `httpx` e `pypdf`
- [x] Amostras de PDFs, leitura das fichas técnicas e fixtures (com `tests/fixtures/README.md`)
- [x] Migração das tabelas + `versoes.py` + testes
- [x] `catalogo.py` + testes com a resposta gravada
- [x] `ficha.py` + testes com 3 guias reais
- [x] `cliente_http.py` (robots.txt, 1 pedido/s, User-Agent) + testes
- [x] `PdfStore` (local e Supabase) + bucket + testes
- [x] Comando CLI `crawl` + teste ponta a ponta
- [x] Corridas reais e relatório de extração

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
- 2026-12-20: instalados `httpx` 0.29.0 e `pypdf` 7.4.2.
- 2026-12-20: 5 amostras em `data/amostras/` (fora do git): 7013, N35j, IPSS (DGSSS), FAQ dos Trabalhadores Independentes e RP 5098.
  - Os PDFs enviam `Last-Modified` mas não `ETag`; a API do catálogo não envia nenhum dos dois.
  - Nos 4 que abrem, a ficha técnica está na pág. 2. O código e a versão vêm a seguir a `TÍTULO` e a data na linha a seguir a `DATA DE PUBLICAÇÃO`, sempre por extenso (`21 de maio de 2026`, `02 de março de 2018`).
  - Variantes: `(7013 – v4.45)`, `(N35J – V4.12)` (no ficheiro é `N35j`), `(v1.2)` sem código (IPSS) e a FAQ sem parênteses, com `v 09` no fim da linha do título.
  - RP 5098: cifrado com AES-256 e palavra-passe vazia. O pypdf precisa do `cryptography` para o abrir (com ele, `decrypt("")` funciona, verificado pelo Miguel), e mesmo assim não tem ficha técnica.
  - Decidido: os PDFs cifrados contam como ficha ilegível (PDF guardado, versão nula, aviso). Se o relatório da recolha completa mostrar muitos guias cifrados, a solução é só instalar o `cryptography`. O código é guardado sempre em maiúsculas, porque a ficha é a verdade.
  - Há códigos com hífen interno no catálogo (`N40-B-SVIPermanentes`). A regra do código aceita `N40-B`; confirmar no relatório da recolha completa.
  - Fixtures: 7013, N35J e FAQ, cortados às 3 primeiras páginas.
- 2026-12-20: migração `guias` aplicada em local. Os testes de base de dados correm num esquema temporário com rollback, por isso funcionam no CI (onde as migrações não são aplicadas) sem tocar nos dados locais.
- 2026-12-20: `catalogo.py` valida a resposta com pydantic e recusa urls fora de `https://www.seg-social.pt/`; os títulos ficam sem espaços a mais.
- 2026-12-20: `ficha.py` com normalização NFKC (o pypdf devolve espaços finos `\u202f`) e travessões normalizados; a regra do código aceita `N40-B`.
- 2026-12-20: o módulo HTTP chama-se `cliente_http.py` e não `http.py`, para não se confundir com o `http` da biblioteca padrão. Não segue redirecionamentos (um 3xx é erro).
- 2026-12-20: bucket `guias` criado em local com `supabase seed buckets --local`, sem reiniciar. O Storage local aceita a chave `sb_secret_…` nos cabeçalhos `apikey` e `Authorization`. O `allowed_mime_types` do bucket só olha para o `Content-Type` (aceitou 9 bytes de texto como PDF), por isso a validação `%PDF-` do cliente é a que conta.
- 2026-12-20: CLI `crawl` com `psycopg.connect(autocommit=True)` em vez do pool da spec 001: um guia gravado fica gravado mesmo que um seguinte falhe. 57 testes a passar.
- 2026-12-20: corridas reais. `--limit 5` gravou 5 guias (7 pedidos ao site em cerca de 8 s); a 2.ª corrida fez só 2 pedidos (robots.txt e catálogo) e deu `igual=5`. Recolha completa: 142 guias, 142 versões e 142 PDFs no Storage, 0 falhas, 139 pedidos em 2 min 33 s.
- 2026-12-20: relatório de extração.
  - A 1.ª versão das regras deixou 21 guias sem versão. 15 tinham ficha com variantes não previstas: `v.1.18`, `v-1.34`, `v3. 07`, `v1 05`, `(2004 V4.16)` sem travessão, `(N 39 - v4.27)`, `(35 A – V4.07)`, `(N65 D – V1.03)`, `DATA PUBLICAÇÃO` sem "DE" e `29 outubro de 2025` sem "de". Ficaram como testes de texto e as regras foram alargadas.
  - Depois da correção: 130 com código, 135 com versão e 130 com data. A recolha não volta a ler guias com o mesmo url (D-007), por isso as linhas locais foram atualizadas com um script de uma só vez que releu os PDFs do Storage local, sem pedidos ao site.
  - Sem versão (7): 6 documentos sem ficha técnica (os 2 de Registo no Portal, CRP e COMPAMID dos Açores, a FAQ da Cultura e o RP 5098, cifrado) e o 3014, cuja ficha diz `(3014 – v1.25 v1.26)`: é ambíguo, por isso não se escolhe.
  - Sem data (12): os 6 sem ficha, 5 só com mês e ano (não se inventa o dia) e o 7020 (Simulador de Pensões), que não tem data.
  - Sem código (12): os 6 sem ficha, o 3014, a FAQ dos Trabalhadores Independentes, IPSS, Mutualistas e FGCT (a ficha só tem a versão) e o 2047 (o código está no título, fora dos parênteses).
  - Erro conhecido de um PDF: o N08 diz `(N08 – v.40)` e fica `versao = "40"`, o que está escrito (o nome do ficheiro indica v4-40).
  - Só 1 PDF cifrado (o RP 5098), por isso não é preciso o `cryptography`. Códigos com hífen: aparece `7017-A`. O `N40-B` do nome do ficheiro está na ficha como `N40B`.
- 2026-12-20: ponytail-review com 1 "must fix" e 2 menores, todos corrigidos.
  - O `id` da API ia para a chave do Storage sem validação: com `../` podia escrever noutro bucket com a chave de serviço. Agora só aceita `[A-Za-z0-9_-]`, com teste.
  - O `sem_versao` passou a contar só o que ficou gravado.
  - O ajudante dos testes de versões passou a usar `dataclasses.replace`, sem `pyright: ignore`.
- 2026-12-20: o Miguel correu os 72 testes contra um Postgres simples (sem Supabase, como no CI) e passam todos. Com as correções da revisão são 76, a passar contra o Supabase local.
- 2026-12-20: spec fechada. Todos os critérios verificados.
  - Fica para depois: guias retirados do catálogo (spec 018); voltar a extrair a ficha dos PDFs guardados quando as regras mudarem (a recolha só lê PDFs novos; ver na spec 003, que já relê os PDFs).
