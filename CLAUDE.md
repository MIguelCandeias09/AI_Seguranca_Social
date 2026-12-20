# Instruções para o Claude neste repositório

Projeto: RAG sobre os guias práticos da Segurança Social, com resposta sempre citada (guia, secção, versão, página).
O Miguel está a aprender na prática: explica o porquê de cada escolha, mostra o código passo a passo e não saltes etapas sem dizer.

## Como trabalhamos (spec-driven, sem burocracia)
- Cada feature tem um ficheiro em `specs/NNN-nome.md`. O índice e a ordem estão em `specs/ROADMAP.md`.
- Não há aprovações formais. O Claude escreve e atualiza as specs; o Miguel lê e comenta quando quiser.
- Antes de começar uma feature: confirma que a spec tem critérios de aceitação claros e marca o estado `em curso`.
- Durante o trabalho: vai marcando as tarefas `[x]` e acrescenta entradas datadas na secção **Registo** da spec (o que se fez, o que se descobriu, o que mudou face ao plano).
- Decisões que mudam o plano vão para `specs/DECISOES.md` (uma entrada curta: contexto, decisão, porquê, alternativa).
- Ao terminar: estado `feita`, atualizar `specs/ROADMAP.md`.
- Repositório sempre organizado e limpo: nada de ficheiros soltos na raiz, temporários ou segredos no git.

## Git
- O Claude nunca faz commits nem push. Prepara as alterações e sugere os comandos git e a mensagem de commit.
- Um ramo por spec (`spec-NNN-nome`). Sem pull requests por agora (D-005).
- Antes do merge, em `backend/`: `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run pytest -rs`.
- Merge: `git switch main`, `git merge --ff-only spec-NNN-nome`, `git push` (o CI corre aqui), `git branch -d spec-NNN-nome`.

## Regras técnicas
- Python 3.12 + uv, ruff, pyright, pytest. Frontend em TypeScript + pnpm.
- Configuração só por variáveis (`APP_ENV`, `DATABASE_URL`, `LLM_PROVIDER`, ...). O mesmo código corre em local, dev e prod.
- Fornecedores (LLM, embeddings, reranker, pesquisa) atrás de interfaces.
- Montantes, prazos e datas vêm de dados e ferramentas, nunca da memória do modelo.
- Sem fonte, sem resposta.
- Nunca usar dados reais de utentes fora de prod; nunca guardar texto não mascarado.
- Fixar versões (lockfile). LiteLLM só atualizado à mão, depois de uns dias.
- Respostas e textos de UI em português de Portugal.
- Ponytail ativo em todas as sessões; correr ponytail-review antes de cada commit e ponytail-audit no fim de cada fase.
