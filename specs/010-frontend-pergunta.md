---
id: 010
titulo: Frontend: pergunta rápida e fontes no PDF
estado: esboço
fase: 2
depende_de: [007, 009]
---

# 010 · Frontend: pergunta rápida e fontes no PDF

## Objetivo
Uma interface web para fazer perguntas e abrir cada fonte no PDF, na página certa, com o trecho destacado.

## Âmbito
- Dentro:
  - Next.js (App Router, export estático), TypeScript, Tailwind, shadcn/ui
  - Chat em streaming (AI SDK da Vercel ou assistant-ui) com marcas [n]
  - Cartões de fonte (guia, secção, versão, página) e pdf.js com destaque
  - Feedback 👍👎 com motivo; avisos fixos e indicação de IA
  - Acessibilidade WCAG 2.2 AA e layout para tablet
- Fora: Login (spec 021); modo caso (spec 019); explorador de guias (spec 018)

## Critérios de aceitação (provisórios)
- [ ] Pergunta → resposta em streaming com cartões de fonte
- [ ] Clicar numa fonte abre o PDF em #page=N com o trecho destacado
- [ ] Navegável só com teclado; contraste AA
- [ ] Textos em PT-PT, sem "tem direito"

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Frontend moderno com streaming, renderização de PDFs e acessibilidade.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
