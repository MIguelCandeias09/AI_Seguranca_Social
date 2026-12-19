# Roadmap

Cada fase acaba numa coisa que funciona e que se pode mostrar. Os portões dizem quando avançar; se um falhar, a fase continua.
Estados: `esboço` · `pronta` · `em curso` · `feita` · `adiada`

## Fase 1 · RAG mínimo local
Objetivo: perguntar num terminal/API e receber uma resposta citada e verificada, com traces e métricas.

| Spec | Feature | Estado |
|---|---|---|
| [001](001-fundacoes.md) | Fundações do repositório | em curso |
| [002](002-recolha-guias.md) | Recolha e versionamento dos guias | pronta |
| [003](003-parsing-docling.md) | Parsing com Docling e árvore de secções | pronta |
| [004](004-indexacao.md) | Chunking, embeddings e índice | pronta |
| [005](005-avaliacao-retrieval.md) | Conjunto de referência e avaliação de retrieval | pronta |
| [006](006-pesquisa-hibrida.md) | Pesquisa híbrida e reranking | pronta |
| [007](007-geracao-citacoes.md) | Geração com citações (LiteLLM + FastAPI) | pronta |
| [008](008-verificacao.md) | Verificação de citações e números | pronta |
| [009](009-observabilidade.md) | Observabilidade com Langfuse e feedback | pronta |

**Portão:** Recall@10 ≥ 0,85 e citações 100% válidas no conjunto v0; tabela de ablações 0 a 3 preenchida.

## Fase 2 · Demo pública
Só avança quando o Miguel decidir lançar (ver D-004).
Objetivo: um site com o modo pergunta, a correr na cloud em free tiers, só com dados públicos.

| Spec | Feature | Estado |
|---|---|---|
| [010](010-frontend-pergunta.md) | Frontend: pergunta rápida e fontes no PDF | esboço |
| [011](011-avaliacao-completa-ci.md) | Avaliação de geração e portão no CI | esboço |
| [012](012-deploy-demo.md) | Deploy dev/demo e ingestão semanal | esboço |

**Portão:** métricas da v1 nas metas do plano; p95 < 8 s; custo zero.

## Fase 3 · Qualidade e custo
| Spec | Feature | Estado |
|---|---|---|
| [013](013-contexto-gerado.md) | Contexto gerado nos chunks | esboço |
| [014](014-tabela-factos.md) | Tabela de factos (montantes, prazos, documentos) | esboço |
| [015](015-router-compreensao.md) | Router e compreensão da pergunta | esboço |
| [016](016-cache.md) | Cache exata e semântica | esboço |
| [017](017-guardrails-privacidade.md) | Mascaramento de dados pessoais e prompt injection | esboço |

**Portão:** cada feature mostra ganho na avaliação (ou fica como ablação documentada); testes de mascaramento a 100%.

## Fase 4 · Produto
| Spec | Feature | Estado |
|---|---|---|
| [018](018-versoes-novidades.md) | Explorador de guias e "o que mudou" | esboço |
| [019](019-modo-caso.md) | Tools e agente do modo caso | esboço |
| [020](020-servidor-mcp.md) | Servidor MCP | esboço |

## Fase 5 · Piloto
| Spec | Feature | Estado |
|---|---|---|
| [021](021-contas-organizacoes.md) | Contas, organizações, papéis e isolamento | esboço |
| [022](022-producao.md) | Ambiente de produção e operação | esboço |

**Portão:** AIPD feita, DPA com fornecedores, LLM pago na UE, testes de isolamento entre entidades a passar.

## Tarefas fora do código (acompanhar em paralelo)
- [ ] Falar com 2 ou 3 assistentes sociais e recolher perguntas reais (alimenta a spec 005)
- [ ] Pedir ao ISS confirmação escrita das condições de reutilização dos guias (antes de cobrar)
- [ ] Decidir o desenho do modo caso face ao AI Act (antes da spec 019)
- [ ] Avaliação de impacto (AIPD) e documentos RGPD (antes do piloto)
- [ ] Escolher o LLM de produção pela avaliação (antes da spec 022)
