---
name: "skill-cross-registry"
allowed-tools: Read, Bash, Write, env
description: "Registro unificado das skills dos seus modelos/agentes (ex.: Muse, Claude Code, um agente de vigia e Antigravity): conta as skills ao vivo em cada fonte, detecta duplicatas por nome e por função com BM25, acha lacunas para os casos do usuário (definidos em references/user-cases.json) e gera o relatório que alimenta a fábrica de skills. Estende o skill-map.yaml existente, não o substitui. Use quando a fábrica pedir um inventário, quando instalar um lote novo de skills, ou na rodada semanal do registro."
---

> **Baseline do SkillSpector:** os achados aceitos desta skill estão documentados com o motivo no arquivo de baseline que acompanha a skill; re-escanear passando o baseline ao scanner para ver só achados novos.

# Skill Cross-Registry — registro unificado de skills

Um único inventário das skills dos seus modelos/agentes. A skill **conta ao
vivo em cada fonte** — nunca fixe números antigos no relatório (os números
de uma rodada já mudaram na rodada seguinte).

## As 4 fontes (como obter cada lista)

| Modelo | Fonte canônica | Como listar (comando exato) |
|---|---|---|
| Muse | `~/workspace/custom-skills/` (VM do agente principal) | `find ~/workspace/custom-skills -maxdepth 2 -name SKILL.md \| wc -l` |
| Claude Code | `~/.claude/skills/` (VM do agente principal) | `find ~/.claude/skills -maxdepth 2 -name SKILL.md \| wc -l` |
| Agente remoto | `~/skills/` (VM do agente de vigia; configurável com `CROSS_REGISTRY_REMOTE_SKILLS_DIR`) | via SSH, ver abaixo |
| Antigravity | **manual/parcial** — não há comando | ver abaixo |

Detalhes, comandos SSH exatos e pegadinhas de cada fonte:
`references/sources.md`. Leia antes de rodar o inventário.

Regras de contagem:

- **Uma skill = um arquivo `SKILL.md`.** Contar diretórios infla o número
  (diretórios sem `SKILL.md` existem).
- **Agente remoto: contar só o diretório de skills instaladas** (ex.:
  `~/skills/`). Bibliotecas empacotadas que vêm com o agente (ex.:
  `agent/skills/`, `optional-skills/`) não são skills instaladas no
  registro — não entram na contagem.
- **Antigravity não é contável por comando.** O CLI `agy` não tem subcomando
  de listar skills (`agy skills` e `agy list` não existem; `agy plugin list`
  devolve "No plugins installed") e não há diretório de skills no disco
  (`~/.config/antigravity` só tem credencial). A lista do Antigravity é
  manual: o usuário (pela interface do Antigravity) anota as skills visíveis
  no Antigravity e entrega como arquivo. Sem esse arquivo, o relatório
  marca Antigravity como **não contabilizado** e explica o motivo — nunca
  inventa um número.

## Como o agente remoto acessa as listas do agente principal

O agente remoto **não tem acesso direto** a `~/workspace/custom-skills/`
nem a `~/.claude/skills/` (estão na VM do agente principal, não na VM do
agente de vigia). O fluxo é:

1. O agente principal gera as listas (ou o relatório) nesta VM.
2. O agente principal envia o arquivo pela ponte entre os agentes (ex.:
   `bridge.py enqueue` → cai na inbox do agente remoto; o cron da ponte
   roda a cada 5 minutos, uma tarefa por vez, e o resultado volta em
   `results/`).
3. O agente remoto roda o inventário com as listas que recebeu.

Nunca peça ao agente remoto para ler um caminho da VM do agente principal
diretamente.

## Detectar duplicatas

Dois níveis, nesta ordem:

1. **Mesmo nome em modelos diferentes** — candidato forte a réplica.
   Confirme com o md5 do `SKILL.md`:
   `md5sum <modelo-a>/<nome>/SKILL.md <modelo-b>/<nome>/SKILL.md`.
   Réplica idêntica (md5 igual) = duplicata saudável, entra no
   `skill-map.yaml` como `replicas`. Md5 diferente com o mesmo nome =
   **divergência**: registrar no relatório para o usuário decidir qual é a
   cópia-mãe.
2. **Mesma função, nome diferente** — use o BM25 do plugin
   `skill-retrieval` (plugin de busca por BM25 do agente remoto):
   `~/plugins/skill-retrieval/scripts/bm25_retriever.py`
   (índice em `~/plugin-data/skill-retrieval/data.db`). Consulte a
   descrição da skill suspeita e veja o que o BM25 devolve como vizinhos.
   No Muse (sem o plugin), compare as descrições do frontmatter e agrupe
   por palavras-chave. Duplicata funcional = duas skills que resolvem o
   mesmo caso do usuário com o mesmo método; registre como candidata a
   fusão, nunca apague nada sem a decisão do usuário.

## Detectar lacunas

Compare a união dos registros com a lista de casos do usuário em
`references/user-cases.json` (documentada em `references/user-cases.md`).
Um caso é **lacuna** quando nenhuma skill cobre aquele trabalho de ponta a
ponta; é **parcial** quando existe skill genérica mas falta o fluxo
específico do usuário. Cada lacuna vira uma candidata à fábrica de skills,
com o caso, o modelo que mais precisa dela e o que já existe de parecido.
Para escrever os seus casos, siga o guia em `references/user-cases.md`.

## Gerar o relatório

Rode o script (stdlib only, sem dependências):

```bash
python3 scripts/inventory.py \
  --muse-list <arquivo> --claude-list <arquivo> \
  --remote-list <arquivo> [--antigravity-list <arquivo>] \
  [--cases <casos.json>] --out <relatorio.md>
```

Sem `--*-list`, o script tenta gerar as listas do Muse e do Claude
sozinho (está na VM do agente principal). A lista do agente remoto vem
por SSH ou por arquivo entregue pela ponte — o script aceita `--fetch-remote`
para buscar via SSH na hora (ver `references/sources.md` para o comando exato).

O script conta ao vivo, cruza os nomes, amostra md5 das duplicatas
homônimas e testa os casos de `references/user-cases.json`. Formato de
saída: `references/report-template.md`. Um relatório de exemplo está em
`examples/relatorio-exemplo.md`.

## Atualizar o skill-map.yaml

O mapa vivo fica no `skill-map.yaml` da fábrica de skills (Muse ↔
Claude Code, gerado pela Skill Sync Bridge). O Cross-Registry o
**estende**: cada duplicata confirmada (nome igual + md5 igual) ganha uma
entrada com `master_owner`, `replicas`, `version`, `last_sync`, `status` e
`repo`. Não apague entradas existentes nem reescreva o arquivo do zero —
acrescente e atualize `updated_at`. O agente remoto e o Antigravity entram
como valores de `replicas` quando confirmados.

## Frequência

- **Semanal** (rodada de rotina), ou
- **Quando a fábrica pedir** (antes de propor skills novas), ou
- **Depois de instalar um lote** de skills em qualquer modelo.

## Regras duras

- Só ferramentas e skills **gratuitas**.
- **Nunca** colocar credenciais, senhas, chaves ou dados privados nos
  arquivos da skill nem no relatório (listas de nomes de skills não são
  dados privados; descrições com dados pessoais não entram).
- **Nunca** criar agentes customizados do Antigravity (queimam 4x a cota).
- Teto do agente remoto: **30 MB por item**; **zero skills de imagem**
  no agente remoto.
- Não instalar nada no agente remoto por conta própria — a instalação é
  centralizada pelo coordenador. Esta skill só inventaria e relata.
- Números do relatório são sempre da rodada corrente, com a data da
  coleta. Número sem data é número sem valor.
