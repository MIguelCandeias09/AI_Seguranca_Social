---
id: 007
titulo: Geração com citações
estado: pronta
fase: 1
depende_de: [006]
---

# 007 · Geração com citações (LiteLLM + FastAPI)

## Objetivo
Responder em PT-PT a partir dos excertos, com marcas [n] ligadas a guia, secção, versão e página, através de uma API em streaming.

## Âmbito
- Dentro: LiteLLM como gateway (versão fixada), prompt de sistema versionado em `prompts/`, montagem do contexto (parent-child, ~6000 tokens), saída estruturada Pydantic, endpoint FastAPI `POST /perguntas` com streaming, avisos fixos.
- Fora: verificação (spec 008), router e cache (specs 015, 016).

## Critérios de aceitação
- [ ] `LLM_PROVIDER` troca entre Ollama local e um free tier sem mudar código.
- [ ] `prompts/resposta.md` com versão no cabeçalho; a resposta guarda a versão usada.
- [ ] Saída: `Resposta(texto, citacoes[], prestacoes[], documentos[], confianca, precisa_validacao)`.
- [ ] Contexto expande o chunk para a subsecção-mãe, sem duplicados, com cabeçalho de guia/versão/data/páginas.
- [ ] Os excertos vão delimitados e o prompt manda ignorar instruções dentro deles.
- [ ] Nunca escreve "tem direito"/"não tem direito"; inclui o aviso legal e a indicação de IA.
- [ ] `curl` ao endpoint devolve a resposta em streaming.

## Desenho
- `app/generation/llm.py`: cliente LiteLLM com modelos por uso (`resposta`, `juiz`, `router`) na configuração.
- `app/generation/context.py`: montagem e orçamento de tokens.
- `app/api/main.py`: FastAPI, SSE para streaming.
- Free tiers só com dados públicos e perguntas sintéticas (nunca dados de utentes).

## Tarefas
- [ ] LiteLLM com versão fixada + configuração de modelos
- [ ] Prompt de sistema v1
- [ ] Montagem do contexto
- [ ] Saída estruturada + testes
- [ ] Endpoint FastAPI com streaming
- [ ] Comparar 2 modelos grátis em 10 perguntas, à mão

## O que vais aprender
- Prompt engineering para RAG: instruções, delimitação do contexto, formato de citações.
- Saída estruturada (o modelo devolve JSON validado por Pydantic).
- Gateways de modelos e porque não ficar preso a um fornecedor.
- Streaming (SSE).

## Registo
- 2026-12-19: spec criada.
