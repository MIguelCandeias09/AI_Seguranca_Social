# Specs: como funcionam

Spec-driven development, versão leve. A spec serve para pensar antes de escrever código e para deixar registado o que se fez. Não serve para pedir licença.

## Ficheiros
| Ficheiro | Para quê |
|---|---|
| `ROADMAP.md` | Fases, ordem das features e estado de cada uma |
| `DECISOES.md` | Registo de decisões que mudam ou concretizam o plano |
| `_modelo.md` | Modelo de uma spec nova |
| `NNN-nome.md` | Uma spec por feature |

## Ciclo de uma feature
1. **Escrever** (Claude): objetivo, âmbito, critérios de aceitação, desenho e tarefas.
2. **Construir** (juntos): tarefa a tarefa, com testes. O Claude explica cada peça.
3. **Registar** (Claude): entradas datadas no Registo da spec, decisões em `DECISOES.md`.
4. **Fechar**: critérios cumpridos, estado `feita`, roadmap atualizado.

Sem fases de aprovação. Se algo mudar a meio, muda-se a spec e regista-se porquê.

## Estados
`esboço` (só objetivo e âmbito; detalha-se quando chegar a vez) · `pronta` · `em curso` · `feita` · `adiada`

## Fonte
O plano de stack completo, com justificações e fontes: https://claude.ai/code/artifact/f6fb8dd9-80e2-44a2-a1e6-311fbf965309
