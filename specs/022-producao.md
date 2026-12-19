---
id: 022
titulo: Ambiente de produção e operação
estado: esboço
fase: 5
depende_de: [017, 021]
---

# 022 · Ambiente de produção e operação

## Objetivo
Ter um ambiente de produção pronto para o piloto, com dados reais mascarados.

## Âmbito
- Dentro:
  - LLM pago, sem treino, alojado na UE, com DPA (escolhido pela avaliação)
  - Supabase prod, Cloud Run api-prod, Pages com domínio
  - GitHub Environment prod com aprovação; deploy gradual 10% → 100% com rollback
  - Sentry, uptime check, alertas (erros, p95, gasto)
  - Painel interno: perguntas/dia, custo, p95, recusas, cache, perguntas sem resposta
  - Avaliação semanal de amostra do tráfego; infraestrutura em OpenTofu
  - Retenção configurável (30 dias por defeito)
- Fora: Faturação

## Critérios de aceitação (provisórios)
- [ ] AIPD e DPAs feitos (tarefas fora do código)
- [ ] Rollback testado
- [ ] Alertas testados

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Operar um sistema de IA em produção: custos, privacidade, fiabilidade.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
