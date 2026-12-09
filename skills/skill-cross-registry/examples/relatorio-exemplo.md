# Relatório Cross-Registry — 2026-12-09 (EXEMPLO)

> **Exemplo fictício** para mostrar o formato do relatório. Os números
> abaixo são inventados — numa rodada real, todos os números são contados
> ao vivo, com a data da coleta.

Coleta: 2026-12-09 20:46 UTC. Contagens ao vivo (um `SKILL.md` = uma skill).

## Contagens

| Modelo | Skills | Fonte | Observacoes |
|---|---|---|---|
| Muse | 120 | ~/workspace/custom-skills/ | |
| Claude Code | 110 | ~/.claude/skills/ | |
| Agente remoto | 25 | ~/skills (SSH na hora) | biblioteca empacotada do agente NAO contada |
| Antigravity | — | manual | **nao contabilizado**: `agy` nao tem comando de listar skills e nao ha diretorio de skills no disco |

Total unico por nome (3 registros contaveis): **180**.

## Duplicatas por nome

- Muse x Claude Code: **80** nomes em comum.
- Muse x Agente remoto: **2** nomes em comum: `estudar-fonte`, `varredura-diaria`.
- Claude Code x Agente remoto: **0** nomes em comum: nenhum.
- Nos 3 modelos: **0**.

Amostra md5 Muse x Claude (80 nomes verificados): 78 identicos (replica), 2 divergentes.

Divergentes (mesmo nome, conteudo diferente):

- `minha-skill-exemplo`
- `outra-skill-exemplo`

Agente remoto x Muse (md5 verificado via SSH):

- `estudar-fonte`: md5 iguais? sim (replica)
- `varredura-diaria`: md5 iguais? sim (replica)

## Duplicatas por funcao (nome diferente, mesmo caso)

Nao detectadas nesta rodada por BM25 (requer consulta ao indice do
skill-retrieval no agente remoto ou comparacao manual de descricoes). Ver
`references/sources.md`.

## Lacunas (casos do usuário sem cobertura)

| Area | Caso | Status | Skill que cobre |
|---|---|---|---|
| Trabalho | Leitura e estudo do boletim oficial | coberto | `rotina-estudo-boletim` |
| Trabalho | E-mail de trabalho | coberto | `email-trabalho` |
| Trabalho | Minutas e documentos oficiais | coberto | `minuta` |
| Trabalho | Gestão de estagiários | **lacuna** | — |
| Trabalho | Escala de plantão e fainas | **lacuna** | — |
| Casa | Manutenção e laudos do condomínio | **lacuna** | — |
| Casa | Comunicação e cobrança com moradores | **lacuna** | — |
| Comunidade | Material de estudo (EBD/aulas) | coberto | `material-estudo` |
| Comunidade | Boletins da comunidade | **lacuna** | — |
| Família | Finanças da família | **lacuna** | — |
| Família | Cartões de aniversário | **lacuna** | — |
| Família | Vídeo de apresentação para a família | **parcial** | sem skill com esse fluxo; skills genéricas de vídeo existem |

## Candidatas a fabrica (lacunas, por dor)

1. **Gestão de estagiários** (Trabalho) — skill que cubra o fluxo do usuário de ponta a ponta.
2. **Escala de plantão e fainas** (Trabalho) — skill que cubra o fluxo do usuário de ponta a ponta.
3. **Manutenção e laudos do condomínio** (Casa) — skill que cubra o fluxo do usuário de ponta a ponta.
4. **Finanças da família** (Família) — skill que cubra o fluxo do usuário de ponta a ponta.
5. **Cartões de aniversário** (Família) — skill que cubra o fluxo do usuário de ponta a ponta.

## Fontes inacessiveis / limitacoes da rodada

- Antigravity: **nao contabilizado** — o CLI `agy` nao tem subcomando de listar skills e nao ha diretorio de skills no disco.
- (nenhuma outra limitacao)

## Observacoes

- Diretorios vs SKILL.md: Muse 122 dirs / 120 SKILL.md; Claude 111 dirs / 110 SKILL.md (dirs sem SKILL.md nao contam).
- Duplicatas por nome com md5 igual sao replicas saudaveis: entram no skill-map.yaml como `replicas`. Md5 diferente com o mesmo nome e divergencia, nao replica.
