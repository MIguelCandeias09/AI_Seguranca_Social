---
id: 017
titulo: Mascaramento de dados pessoais e prompt injection
estado: esboço
fase: 3
depende_de: [007]
---

# 017 · Mascaramento de dados pessoais e prompt injection

## Objetivo
Os dados pessoais dos utentes nunca saem do servidor em claro e perguntas maliciosas são travadas. Obrigatório antes de qualquer dado real.

## Âmbito
- Dentro:
  - Presidio com spaCy pt_core_news_lg e reconhecedores portugueses (NIF com módulo 11, NISS, CC, IBAN PT50, telefone +351, código postal, datas de nascimento → idade)
  - Pseudonimização reversível só em memória
  - Llama Prompt Guard 2 86M (até 512 tokens por parte; atribuição "Built with Llama")
  - Limites de tamanho e rate limit
  - Traces guardam só texto mascarado
- Fora: Multi-tenancy (spec 021)

## Critérios de aceitação (provisórios)
- [ ] Testes com dados falsos: 100% dos NIF/NISS/IBAN apanhados
- [ ] Nada em claro na base de dados nem no Langfuse
- [ ] Conjunto de tentativas de injection bloqueado ≥ 90%

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Privacidade desde o desenho, NER, classificadores de segurança.

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
