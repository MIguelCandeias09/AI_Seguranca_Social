---
id: 012
titulo: Deploy dev/demo e ingestão semanal
estado: esboço
fase: 2
depende_de: [010, 011]
---

# 012 · Deploy dev/demo e ingestão semanal

## Objetivo
Pôr a demo pública online em free tiers, com a ingestão a correr sozinha todas as semanas.

## Âmbito
- Dentro:
  - API FastAPI em Google Cloud Run (região UE), máximo de instâncias limitado
  - Frontend estático no Cloudflare Pages
  - Projeto Supabase dev (base de dados + Storage)
  - GitHub Actions: ingestão semanal (crawler → parsing → índice novo → avaliação → promoção do active_index)
  - Segredos em GitHub Environments; alertas de orçamento na Google Cloud
  - Modelos quantizados (ONNX int8) para arranques a frio mais rápidos
- Fora: Produção com dados reais (spec 022); OpenTofu (spec 022)

## Critérios de aceitação (provisórios)
- [ ] URL pública a responder com fontes
- [ ] Ingestão semanal corre e só promove o índice se a avaliação passar
- [ ] Aviso visível para não introduzir dados pessoais
- [ ] Custo 0 € no mês

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Contentores, Cloud Run, CI/CD, deploy blue/green do índice, gestão de cold starts.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
