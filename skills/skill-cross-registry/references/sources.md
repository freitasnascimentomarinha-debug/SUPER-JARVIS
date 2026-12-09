# Fontes do registro — comandos exatos e pegadinhas

Todas as contagens são de arquivos `SKILL.md` (um por skill). Contar
diretórios infla o número: diretórios sem `SKILL.md` existem (ex.: no Muse,
`journal-and-morning-paper/`, `muse-agent-guide-recipes/` e
`standing-orders/` não tinham `SKILL.md` em 09/12/2026).

## 1. Muse — `~/workspace/custom-skills/` (VM do agente principal)

```bash
# contagem
find ~/workspace/custom-skills -maxdepth 2 -name SKILL.md | wc -l
# lista de nomes (um por linha, ordenada) — é o que o inventario consome
find ~/workspace/custom-skills -maxdepth 2 -name SKILL.md \
  | sed 's|.*/custom-skills/||;s|/SKILL.md||' | sort > muse-skills.txt
# diretórios sem SKILL.md (para o relatório, seção "observações")
for d in ~/workspace/custom-skills/*/; do [ -f "$d/SKILL.md" ] || echo "SEM SKILL.md: $d"; done
```

Contagem: ao vivo, a cada rodada (nunca fixe um número antigo).

## 2. Claude Code — `~/.claude/skills/` (VM do agente principal)

```bash
find ~/.claude/skills -maxdepth 2 -name SKILL.md | wc -l
find ~/.claude/skills -maxdepth 2 -name SKILL.md \
  | sed 's|.*/.claude/skills/||;s|/SKILL.md||' | sort > claude-skills.txt
```

Contagem: ao vivo, a cada rodada (nunca fixe um número antigo).

## 3. Agente remoto — diretório de skills (via SSH)

SSH (somente leitura para inspecionar). Configure o acesso com variáveis
de ambiente (sem elas, use `--remote-list` com um arquivo):

```bash
# CROSS_REGISTRY_SSH_HOST="usuario@host"        (obrigatório para --fetch-remote)
# CROSS_REGISTRY_SSH_KEY="~/.ssh/sua-chave"     (opcional)
# CROSS_REGISTRY_SSH_PROXY="nc -X connect -x seu-proxy:3128 %h %p"  (opcional)
# CROSS_REGISTRY_REMOTE_SKILLS_DIR="~/skills"   (diretório de skills no agente remoto)
```

O script (`--fetch-remote`) lista os `SKILL.md` do diretório remoto e
devolve os nomes ordenados. Contagem: ao vivo, a cada rodada.

**Não contar** (biblioteca empacotada do agente, não registro instalado):
diretórios de biblioteca que vêm com o agente (ex.: `agent/skills/`,
`optional-skills/`). Se um dia o agente remoto passar a ativar skills
dessa biblioteca, anote a origem separadamente no relatório; não some à
contagem do registro instalado.

### BM25 (plugin de busca por BM25 do agente remoto)

- Plugin: `~/plugins/skill-retrieval/` (`plugin.yaml`, `SKILL.md`,
  `scripts/bm25_retriever.py`).
- Índice: `~/plugin-data/skill-retrieval/data.db`.
- Uso no Cross-Registry: dada a descrição de uma skill (ou de um caso do
  usuário), pedir os vizinhos mais próximos por BM25 e verificar se algum
  vizinho já resolve o mesmo caso com outro nome. O retriever indexa as
  descrições das skills ativas. Se o plugin estiver desabilitado ou o
  índice desatualizado, registre isso no relatório e caia para a
  comparação manual de descrições — não invente vizinhos.

### Como o agente remoto recebe as listas do Muse e do Claude

O agente remoto não alcança a VM do agente principal. O agente principal
gera `muse-skills.txt` e `claude-skills.txt` (comandos acima) e envia pela
ponte entre os agentes (ex.: enfileirar uma tarefa → cai na inbox do
agente remoto; o cron da ponte roda a cada 5 min, uma tarefa por vez, e o
resultado volta). O Cross-Registry no agente remoto roda com os arquivos
recebidos — nunca com caminho da VM do agente principal.

## 4. Antigravity — fonte manual/parcial

**Não há como listar por comando** (verificado em dez/2026):

- O CLI `agy` não tem subcomando de skills: `agy skills` e `agy list`
  devolvem o help geral.
- `agy plugin list` devolve `No plugins installed.` (plugins não são skills).
- Não há diretório de skills no disco: `~/.config/antigravity/` só tem
  credencial; `~/.cache/antigravity/` só tem `staging`.

Procedimento: o usuário (pela interface do Antigravity) anota as skills
visíveis e entrega como arquivo de texto, um nome por linha. Sem esse
arquivo, o relatório marca Antigravity como **não contabilizado (fonte
manual, sem acesso por comando)**. Re-verificar a cada rodada: se um dia
surgir um comando ou diretório, atualizar esta referência e o `SKILL.md`.
