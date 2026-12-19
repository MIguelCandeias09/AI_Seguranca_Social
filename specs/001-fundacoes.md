---
id: 001
titulo: Fundações do repositório
estado: em curso
fase: 1
depende_de: []
---

# 001 · Fundações do repositório

## Objetivo
Ter um repositório onde qualquer peça nova se encaixa sem discussão: estrutura de pastas, ferramentas, configuração por ambiente, base de dados local e CI mínimo.

## Âmbito
- Dentro: estrutura do monorepo, uv + ruff + pyright + pytest, módulo de configuração, Supabase local, migrações SQL, GitHub Actions com lint e testes.
- Fora: frontend (spec 010), deploy (spec 012).

## Critérios de aceitação
- [ ] `uv sync` instala tudo e `uv run pytest` passa num clone limpo.
- [ ] `supabase start` levanta Postgres com a extensão `vector` ativa.
- [ ] `uv run python -m app.config` mostra a configuração ativa para `APP_ENV=local`.
- [ ] Uma pull request corre ruff, pyright e pytest no GitHub Actions.
- [ ] `.env.local` está no `.gitignore` e existe `.env.example`.

## Desenho
```
/
├─ CLAUDE.md
├─ specs/                  # specs, roadmap, decisões
├─ backend/
│  ├─ pyproject.toml
│  ├─ app/
│  │  ├─ config.py         # pydantic-settings
│  │  ├─ db.py             # ligação ao Postgres (psycopg 3)
│  │  ├─ ingestion/        # specs 002–004
│  │  ├─ retrieval/        # specs 004, 006
│  │  ├─ generation/       # specs 007, 008
│  │  └─ api/              # FastAPI
│  └─ tests/
├─ supabase/
│  ├─ config.toml
│  └─ migrations/          # SQL versionado
├─ prompts/                # prompts versionados (spec 007)
├─ evals/                  # conjunto de referência e corridas (spec 005)
├─ frontend/               # spec 010
└─ .github/workflows/
```
- Configuração: `Settings` com `APP_ENV` (`local|dev|prod`), `DATABASE_URL`, `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`, `LLM_PROVIDER`, `EMBEDDINGS_MODEL`, `RERANKER_MODEL`, `LEXICAL_BACKEND`. Lê de `.env.local` em local e de variáveis de ambiente no resto.
- SQL à mão em migrações do Supabase (sem ORM no início). Mais fácil de perceber o que o pgvector e o full-text fazem.

## Tarefas
- [x] Criar estrutura de pastas e `pyproject.toml` (Python 3.12, uv)
- [x] Configurar ruff, pyright e pytest
- [x] `app/config.py` com pydantic-settings e teste
- [ ] `supabase init`, primeira migração: `create extension vector; create extension unaccent;`
- [ ] `app/db.py` com pool de ligações e teste que faz `select 1`
- [ ] Workflow `ci.yml` (lint, tipos, testes)
- [ ] `.env.example`, `.gitignore`, README curto com "como correr"

## O que vais aprender
- Porque é que um projeto de IA é 80% engenharia normal: config, testes, CI.
- uv (gestor de pacotes rápido e lockfile), pydantic-settings (12-factor config).
- Supabase CLI em local: a mesma base de dados em local e na cloud.

## Registo
- 2026-12-19: spec criada a partir do plano de stack. Supabase em vez de Neon (D-001).
- 2026-12-19: início. No PC já existem Python 3.12 e Docker 28.4; faltam uv e Supabase CLI (instalar com confirmação).
- 2026-12-19: instalados uv 0.14.0 (winget), Scoop e Supabase CLI 3.7.0 (scoop).
- 2026-12-19: `backend/` com `pyproject.toml` (`package = false`: é uma aplicação, não uma biblioteca) e `uv.lock`. Só se criaram `app/` e `tests/`; as outras pastas do desenho aparecem com as specs que as usam (o git não guarda pastas vazias). Ruff, pyright (modo `strict`) e pytest configurados no `pyproject.toml`.
- 2026-12-19: `app/config.py`. Descobertas: (1) `APP_ENV` lê-se sempre do ambiente e é passado explicitamente, senão um `.env.local` com `APP_ENV=prod` faria a app julgar-se em prod; (2) `DATABASE_URL` é `SecretStr`, porque leva a palavra-passe e não pode aparecer em logs; (3) o pyright não conhece os argumentos que o pydantic-settings preenche do ambiente (`database_url`, `_env_file`), por isso tem dois `pyright: ignore` comentados. 6 testes.
