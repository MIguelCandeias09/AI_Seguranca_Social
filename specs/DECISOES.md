# Registo de decisões

Formato curto: contexto, decisão, porquê, alternativa. A mais recente fica em cima.
O ponto de partida é o plano de stack (ver `README.md`); aqui só entra o que o muda ou concretiza.

---

## D-008 · Supabase Storage por REST com httpx, sem o cliente `supabase` (2026-12-20)
- **Contexto:** a spec 002 só precisa de enviar um PDF para o Storage.
- **Decisão:** `SupabasePdfStore` faz `POST /storage/v1/object/guias/<chave>` com o `httpx`, que já é usado na recolha. O bucket `guias` (privado, só PDF, 50 MiB) é declarado em `supabase/config.jsonc` para o ambiente local; na cloud cria-se com `supabase seed buckets` (spec 012).
- **Porquê:** o cliente `supabase` traz auth, realtime e postgrest para um único pedido.
- **Alternativa:** o pacote `supabase` (ou `storage3`), se o Storage passar a precisar de mais do que enviar e ler ficheiros.

## D-007 · Mudanças detetadas pelo url do catálogo e confirmadas pelo hash (2026-12-20)
- **Contexto:** a spec previa ETag/Last-Modified, mas a API do catálogo não os envia. Cada upload no site gera um nome de ficheiro novo (sufixo aleatório), logo um url novo.
- **Decisão:** url igual ao da versão em vigor → o guia é saltado sem pedido nenhum; url diferente → descarrega-se e o SHA-256 decide se é uma versão nova ou o mesmo PDF reenviado (nesse caso só se atualiza o url).
- **Porquê:** zero pedidos numa corrida sem mudanças e sem cache HTTP para gerir; o hash continua a ser a verdade.
- **Alternativa:** pedidos HEAD aos PDFs com `Last-Modified` (os PDFs enviam-no, sem `ETag`; a API do catálogo não envia nenhum), à custa de 142 pedidos por corrida.

## D-006 · Modelo de dados dos guias (2026-12-20)
- **Contexto:** a exploração do site (Registo da spec 002) mostrou que o código nem sempre existe nem tem 4 dígitos, que a versão nem sempre está no nome do ficheiro, que não há categorias e que o catálogo mistura guias e FAQ.
- **Decisão:**
  - O guia é identificado pelo `id` do item na API (`fonte_id`), que sobrevive aos uploads.
  - `codigo` opcional, unique só quando existe: se o site trocar os ids, os conflitos falham alto em vez de duplicar guias.
  - Sem `categoria` (o site não tem); `tipo` com `guia` ou `faq`, que tem um sinal fiável no título. Os guias para entidades não são um tipo: muitos guias "normais" também são para entidades.
  - Chave no Storage `guias/<fonte_id>/<sha256>.pdf`: existe sempre, mesmo sem código ou versão, e um PDF nunca é sobrescrito por outro.
- **Porquê:** a chave tem de existir mesmo quando a ficha técnica falha, e nenhum dado pode ser inventado.
- **Alternativa:** chave por código e `guias/<codigo>/<versao>.pdf`, como no plano inicial; partia com os guias sem código e sobrescrevia PDFs republicados com a mesma versão.

## D-005 · Sem pull requests na fase pessoal; CI só no `main` (2026-12-20)
- **Contexto:** projeto de uma pessoa, em uso pessoal (D-004). A PR da spec 001 foi a única: para uma pessoa só, é um passo a mais.
- **Decisão:** um ramo local por spec (`spec-NNN-nome`), verificações locais (ruff, pyright, pytest) antes do merge, merge `--ff-only` no `main` e push. O CI corre em pushes para o `main` e à mão (`workflow_dispatch`).
- **Porquê:** menos passos e histórico linear.
- **Custo:** um erro que escape às verificações locais só aparece depois de chegar ao `main`.
- **Alternativa:** pull requests com CI obrigatório (ruleset no `main`), a retomar quando entrar outra pessoa ou quando se lançar.

## D-004 · Primeiro uso pessoal, lançar só depois de testar (2026-12-19)
- **Contexto:** o Miguel quer testar o sistema várias vezes antes de decidir lançar.
- **Decisão:** desenvolve-se e testa-se tudo em local, só para uso pessoal. A fase 2 (demo pública e deploy) e tudo o que precise de estar online só avançam quando o Miguel decidir lançar, com base nas opiniões recolhidas.
- **Porquê:** aprender e validar a qualidade sem custos nem exposição.

## D-003 · Specs leves, escritas pelo Claude (2026-12-19)
- **Contexto:** o spec-driven development "clássico" tem fases de aprovação que atrasam um projeto de uma pessoa.
- **Decisão:** uma spec por feature num só ficheiro, sem aprovações. O Claude escreve e mantém specs, registo e decisões; o Miguel lê e comenta.
- **Porquê:** fica tudo registado sem trabalho manual.

## D-002 · Pydantic AI para o agente; LangGraph em aberto (2026-12-19)
- **Contexto:** o fluxo principal é linear (pesquisar, reordenar, responder); só o modo caso tem um agente de 4 a 6 passos.
- **Decisão:** Pydantic AI, como no plano. A spec 019 (modo caso) reavalia o LangGraph antes de começar.
- **Porquê:** menos conceitos, tipos fortes, independente do fornecedor.
- **Alternativa:** LangGraph, se o modo caso precisar de estado persistente, pausas para aprovação humana ou se o Miguel o quiser aprender por ser muito pedido no mercado.

## D-001 · Supabase em vez de Neon, R2 e Better Auth (2026-12-19)
- **Contexto:** o plano usava Neon (Postgres), Cloudflare R2 (PDFs) e Better Auth (login). O Miguel já conhece o Supabase.
- **Decisão:** Supabase para Postgres + pgvector, Storage (PDFs) e Auth. Em local, `supabase start` (Supabase CLI em Docker) dá a mesma stack.
- **Porquê:** uma só plataforma conhecida, painel visual, RLS integrado com o Auth. O código só vê `DATABASE_URL` e uma interface de storage, por isso continua portável.
- **Custos/limites a vigiar (confirmar nos preços atuais quando chegar a altura):** o plano grátis pausa o projeto após cerca de uma semana sem uso e tem limite de tamanho da base de dados; SSO SAML (Entra ID) é de plano pago.
- **Alternativa:** Neon + R2 + Better Auth, como no plano original.
- **Mantém-se do plano:** Firebase fica de fora (não é relacional, não serve a pesquisa híbrida).
