---
id: 021
titulo: Contas, organizações, papéis e isolamento
estado: esboço
fase: 5
depende_de: [012]
---

# 021 · Contas, organizações, papéis e isolamento

## Objetivo
Cada entidade cliente é uma organização isolada, com utilizadores, papéis, limites e auditoria.

## Âmbito
- Dentro:
  - Supabase Auth (link mágico); SSO para entidades mais tarde (plano pago, ver D-001)
  - Tabelas organizations, memberships; papéis técnico/coordenador/admin/superadmin
  - org_id + Row-Level Security em todas as tabelas com dados de clientes
  - Tabelas usage e audit_log; API keys em hash
  - Limites por utilizador e por entidade
- Fora: Faturação (fase comercial)

## Critérios de aceitação (provisórios)
- [ ] Testes automáticos que tentam ler dados de outra entidade e falham
- [ ] Superadmin opera sem ver o conteúdo das perguntas

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Multi-tenancy, RLS no Postgres, autenticação e autorização.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
