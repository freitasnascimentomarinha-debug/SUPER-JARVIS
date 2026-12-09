# Formato do relatório do Cross-Registry

Um arquivo markdown por rodada. Nome sugerido:
`relatorio-cross-registry-AAAA-MM-DD.md`. Um exemplo real está em
`examples/relatorio-exemplo-2026-12-09.md`.

```markdown
# Relatório Cross-Registry — <data da coleta>

## Contagens (ao vivo, <data e hora da coleta>)

| Modelo | Skills (SKILL.md) | Fonte | Observações |
|---|---|---|---|
| Muse | N | ~/workspace/custom-skills/ | ... |
| Claude Code | N | ~/.claude/skills/ | ... |
| Agente remoto | N | diretório remoto (via SSH) | ... |
| Antigravity | — | manual | não contabilizado (sem comando de listagem) |

Total único (por nome, nos 3 registros contáveis): N
```

## Duplicatas por nome (mesmo nome em 2+ modelos)

Tabela com: nome, modelos onde existe, md5 iguais? (amostra verificada),
classificação (réplica idêntica / divergente). Réplicas idênticas vão para
o `skill-map.yaml`; divergentes vão para decisão do usuário.

```markdown
## Duplicatas por nome

| Skill | Modelos | md5 iguais? | Classificação |
|---|---|---|---|
| ... | ... | sim/não (amostra de N) | réplica / divergente |
```

Incluir o total e quantos foram amostrados por md5.

## Duplicatas por função (nome diferente, mesmo caso)

Só as confirmadas por BM25 ou comparação de descrição. Tabela com: caso,
skills envolvidas, modelos, recomendação (fundir / manter as duas / decidir).

## Lacunas (casos do usuário sem cobertura)

Tabela com: caso, área, status (lacuna/parcial), o que existe de parecido,
proposta de skill para a fábrica, modelo que mais precisa dela.

## Candidatas à fábrica

Lista curta, ordenada por dor (o que o usuário faz manualmente hoje):
1. ...
Cada item: caso, proposta em uma frase, modelo-alvo.

## Fontes inacessíveis / limitações da rodada

Toda fonte que não pôde ser contada, com o motivo exato (ex.: Antigravity
sem comando de listagem; SSH indisponível; índice BM25 desatualizado).
Nunca omitir uma fonte sem explicar.

## Observações

Diretórios sem SKILL.md, divergências de md5, mudanças de contagem em
relação à rodada anterior.
```
