---
id: 020
titulo: Servidor MCP
estado: esboço
fase: 4
depende_de: [019]
---

# 020 · Servidor MCP

## Objetivo
Expor a base de conhecimento pública como servidor MCP, para as entidades a ligarem ao assistente que já usam.

## Âmbito
- Dentro:
  - SDK Python oficial, especificação mais recente (confirmar na altura)
  - Streamable HTTP, sem estado, no Cloud Run
  - As tools (só leitura), os guias como resources, 2 prompts
  - OAuth com o servidor de autorização da app; API key por entidade para clientes simples
- Fora: Dados de utilizadores, histórico ou casos

## Critérios de aceitação (provisórios)
- [ ] Ligado e testado no Claude e noutro cliente MCP
- [ ] Pedidos sem autenticação recusados

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
O protocolo MCP, servidores sem estado e OAuth.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
