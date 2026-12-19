# AI Segurança Social

Assistente de IA (RAG) sobre os guias práticos da Segurança Social. Responde sempre com a fonte: guia, secção, versão e página.

> Projeto em construção. A informação gerada não dispensa a consulta dos guias oficiais nem da lei.

## Onde está o quê
| Pasta | Conteúdo |
|---|---|
| `specs/` | Specs por feature, roadmap e registo de decisões. Começa por `specs/ROADMAP.md`. |
| `backend/` | Python: configuração, base de dados e, mais tarde, ingestão, pesquisa e API |
| `supabase/` | Configuração do Supabase local e migrações SQL |
| `CLAUDE.md` | Regras de trabalho para o Claude neste repositório |

As pastas `frontend/`, `prompts/` e `evals/` aparecem à medida que as features são construídas.

## Como correr
Precisa de [uv](https://docs.astral.sh/uv/), [Supabase CLI](https://supabase.com/docs/guides/local-development/cli/getting-started) e Docker.

```sh
supabase start                        # Postgres + pgvector em Docker (na raiz do repositório)
cd backend
cp .env.example .env.local            # e preencher SUPABASE_SERVICE_KEY com o `supabase status`
uv sync                               # instala as dependências do uv.lock
uv run pytest                         # testes
uv run ruff check . ; uv run ruff format --check . ; uv run pyright   # lint, formato, tipos
uv run python -m app.config           # mostra a configuração ativa
```

`supabase stop` para a base de dados; `supabase db reset` recria-a a partir das migrações.
