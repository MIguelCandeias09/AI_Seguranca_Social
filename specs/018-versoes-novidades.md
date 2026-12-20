---
id: 018
titulo: Explorador de guias e "o que mudou"
estado: esboço
fase: 4
depende_de: [012]
---

# 018 · Explorador de guias e "o que mudou"

## Objetivo
Ver os guias por tema, o histórico de versões e as diferenças entre versões.

## Âmbito
- Dentro:
  - Diff por secção entre versões consecutivas
  - Feed "o que mudou"
  - Explorador por tema com versão em vigor e histórico
  - Perguntas com data de referência (regras antigas)
  - Guias retirados do catálogo: fechar a versão em vigor (`valid_to`) quando um guia desaparece do catálogo. Cuidado: só numa leitura completa e válida do catálogo, para um erro de rede não fechar tudo (vem da spec 002).
  - Temas: o site não tem categorias (D-006); derivar do código (ex.: 1.º dígito) ou de outra fonte
- Fora: Subscrição por email (mais tarde)

## Critérios de aceitação (provisórios)
- [ ] Diff correto em 3 pares de versões reais
- [ ] Feed atualizado pela ingestão semanal

## Desenho e tarefas
Detalham-se quando a feature chegar a `pronta`. Ver a secção respetiva do plano de stack.

## O que vais aprender
Diffs estruturados e versionamento temporal (valid_from/valid_to).

## Registo
- 2026-12-19: esboço criado a partir do plano de stack.
- 2026-12-20: acrescentados os guias retirados do catálogo e a origem dos temas, vindos da spec 002.
