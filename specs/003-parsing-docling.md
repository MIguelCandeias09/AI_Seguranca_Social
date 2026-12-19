---
id: 003
titulo: Parsing com Docling e árvore de secções
estado: pronta
fase: 1
depende_de: [002]
---

# 003 · Parsing com Docling e árvore de secções

## Objetivo
Transformar cada PDF numa árvore de secções limpa (A a J e subsecções), com páginas e tabelas preservadas, pronta para cortar em chunks.

## Âmbito
- Dentro: Docling, limpeza de cabeçalhos/rodapés, deteção de secções, tabelas em JSON + Markdown, tabela `sections`.
- Fora: frase descritiva das tabelas gerada por LLM (spec 013), extração de factos (spec 014), modelo de visão para páginas difíceis (só se a avaliação mostrar necessidade).

## Critérios de aceitação
- [ ] O guia 7013 (Complemento por Dependência) produz as secções A a J com subsecções (ex.: D1) e páginas inicial/final corretas.
- [ ] A tabela de montantes da D1 sai com cabeçalhos e todas as linhas, em JSON e Markdown.
- [ ] Texto sem "ISS, I.P. Pág. X/Y", título repetido, capa ou contactos.
- [ ] Teste de contrato com 3 guias de estrutura diferente: se o parser deixar de encontrar secções, o teste falha.
- [ ] Deteção de tabelas partidas (células vazias, colunas desalinhadas) gera aviso no log.
- [ ] `uv run python -m app.ingestion.parse --guia 7013` grava `sections` e mostra a árvore.

## Desenho
- Docling → `DoclingDocument` → JSON sem perdas guardado ao lado do PDF (permite reprocessar sem voltar a fazer parsing).
- Limpeza por regras: linhas que se repetem em >50% das páginas são cabeçalho/rodapé.
- Secções: títulos que começam por letra A–J seguida de ponto/espaço, subsecções por letra+número.
- Migração: `sections(id, guide_version_id, caminho, titulo, pagina_inicio, pagina_fim, texto, tabelas jsonb, ordem)`.

## Tarefas
- [ ] Correr o Docling num guia e olhar para o output (Markdown e JSON) juntos
- [ ] Limpeza de cabeçalhos e rodapés
- [ ] Construção da árvore de secções
- [ ] Tabelas: JSON + Markdown com cabeçalhos
- [ ] Deteção de tabelas partidas
- [ ] Testes de contrato com 3 guias
- [ ] CLI `parse`

## O que vais aprender
- Porque o parsing é a etapa que mais pesa na qualidade de um RAG sobre PDFs.
- Layout analysis, ordem de leitura, estrutura de tabelas, OCR: o que o Docling faz por dentro.
- Testes de contrato para dados externos que mudam sem aviso.

## Registo
- 2026-12-19: spec criada.
