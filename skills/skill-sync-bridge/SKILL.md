---
name: skill-sync-bridge
description: Use quando precisar detectar drift de skills já instaladas entre Muse, Claude Code, Hermes e Antigravity, sincronizar cópia-mãe para réplicas sem corromper arquivos e manter o mapa vivo skill-map.yaml atualizado.
---

# Skill Sync Bridge — sincronização de skills entre modelos, detecção de drift e mapa vivo

Skill operacional leve (sem modelo pesado) para manter réplicas de skills idênticas às respectivas cópias-mãe e preservar um mapa único (`skill-map.yaml`) de onde cada skill mora.

## Quando usar (e quando NÃO usar)

| Situação | Usar `skill-sync-bridge`? | O que fazer |
|---|---|---|
| Rotina diária (`cron`) de checagem entre modelos | **Sim** | Comparar `md5` + versão + bytes, sincronizar divergências seguras e atualizar `skill-map.yaml` |
| Verificação sob demanda após editar uma cópia-mãe | **Sim** | Rodar a checagem apenas para a skill alterada e propagar às réplicas |
| Suspeita de drift silencioso ou arquivo corrompido | **Sim** | Conferir `md5` e tamanho em bytes; restaurar da cópia-mãe |
| Instalar uma skill nova num modelo | **Não** | Usar o fluxo de instalação (`instalar-skill-hermes` / registro humano); esta skill só sincroniza entradas já mapeadas |
| Skill existente no disco sem entrada em `skill-map.yaml` | **Não** | Não sincronizar e não adivinhar dono; registrar aviso no log para decisão do Jarvis/Marcus |
| Promover ajuste feito numa réplica de volta para a cópia-mãe | **Não** | Nunca sincronizar réplica → cópia-mãe; editar a cópia-mãe manualmente primeiro |

## Locais reais e papel de cada modelo

| Papel / Modelo | Caminho real | Transporte |
|---|---|---|
| **Cópia-mãe (Muse)** | `~/workspace/custom-skills/<skill>/SKILL.md` | Leitura local (fonte da verdade) |
| **Réplica Claude Code** | `~/.claude/skills/<skill>/SKILL.md` | Cópia local (`cp` / `rsync`) |
| **Réplica Hermes** (VM Oracle `136.248.88.28`, usuário `hermes-oracle`) | `~/.hermes/skills/<skill>/SKILL.md` | `scp` byte-exato com chave `~/workspace/hermes-install/oracle-hermes-key` (custo zero de requests) |
| **Réplica Antigravity** | **Não assumir caminho fixo.** Descobrir o caminho real das skills gerenciadas pelo `agy` em tempo de execução | Mecanismo nativo do próprio `agy` |
| **Mapa vivo (dados)** | `~/workspace/fabrica-skills-2026-12-07/skill-map.yaml` | Reescrita atômica integral |
| **Registro humano** | `~/workspace/fabrica-skills-2026-12-07/registro-skills.md` | Somente leitura (fonte para gerar/revisar o `skill-map.yaml`) |

## Mapeamento cópia-mãe → réplicas (`skill-map.yaml`)

1. A fonte operacional de mapeamento é `~/workspace/fabrica-skills-2026-12-07/skill-map.yaml`, gerado a partir de `~/workspace/fabrica-skills-2026-12-07/registro-skills.md`.
2. **Skill sem entrada em `skill-map.yaml` NÃO é sincronizada.** Nunca inferir dono nem criar réplica por conta própria.
3. O mapa vivo é um artefato de dados mantido por esta skill — não é uma skill separada.

### Esquema exato do `skill-map.yaml`

Campos obrigatórios por entrada:
- `name`: identificador da skill (mesmo nome da pasta).
- `master_owner`: dono da cópia-mãe (ex.: `muse`).
- `replicas`: lista dos modelos que possuem réplica instalada (ex.: `[claude, hermes, antigravity]` ou `[]`).
- `version`: string de versão lida do frontmatter/metadata da cópia-mãe (ou `"unversioned"` se não houver).
- `last_sync`: timestamp ISO-8601 da última verificação/sincronização (com fuso, ex.: `2026-12-08T21:00:00-03:00`).
- `status`: `ok` | `drift` | `broken`.
- `repo`: URL do repositório de origem ou `null` quando for skill local/interna.

### Exemplo mínimo de `skill-map.yaml` (2 skills)

```yaml
updated_at: "2026-12-08T21:00:00-03:00"
skills:
  - name: varredura-olheiro
    master_owner: muse
    replicas:
      - hermes
    version: "1"
    last_sync: "2026-12-08T21:00:00-03:00"
    status: ok
    repo: null

  - name: consolidarmetas
    master_owner: muse
    replicas:
      - claude
    version: "2"
    last_sync: "2026-12-08T21:00:00-03:00"
    status: ok
    repo: null
```

### Atualização do mapa

- A cada execução, atualizar `last_sync` e `status` de cada skill verificada.
- Como o arquivo é pequeno, **reescrever o arquivo inteiro** via arquivo temporário + `mv` atômico:
  - `ok`: cópia-mãe e todas as réplicas mapeadas com mesmo `md5`, mesma `version` e bytes íntegros.
  - `drift`: divergência detectada (pendente de aprovação do Marcus ou aguardando janela pós-`scp`).
  - `broken`: cópia-mãe ausente, réplica ausente/corrompida/0 bytes ou falha de transporte.

## Detecção de drift

Para cada skill listada em `skill-map.yaml`, coletar na cópia-mãe e em cada réplica declarada:

1. **Hash de conteúdo (`md5sum`)** do `SKILL.md`.
2. **Versão** no frontmatter/metadata (`version:` ou `metadata.version`), quando existir.
3. **Tamanho em bytes** (`wc -c < SKILL.md` ou `stat -c %s`) como checagem de sanidade (detecta truncamento, arquivo vazio ou UTF-8 corrompido).

**Regra de decisão:**
- Há **drift** se: `md5_replica != md5_mae` **OU** `versao_replica != versao_mae`.
- Se o arquivo da réplica estiver ausente ou com 0 bytes, classificar como **`broken`** (não criar instalação nova silenciosamente sem validar se é perda de réplica existente).

```bash
# Exemplo: comparar cópia-mãe (Muse) com Claude Code e Hermes
SKILL="varredura-olheiro"
KEY="$HOME/workspace/hermes-install/oracle-hermes-key"
HOST="hermes-oracle@136.248.88.28"
SSH_OPTS=(-o ConnectTimeout=30 -o StrictHostKeyChecking=accept-new -i "$KEY")
# Se houver proxy HTTP de saída no ambiente, acrescentar:
# -o ProxyCommand="nc -X connect -x hatch-egress-proxy:3128 %h %p"

# 1. Cópia-mãe (Muse)
md5sum "$HOME/workspace/custom-skills/$SKILL/SKILL.md"
wc -c "$HOME/workspace/custom-skills/$SKILL/SKILL.md"

# 2. Réplica Claude Code (se mapeada)
md5sum "$HOME/.claude/skills/$SKILL/SKILL.md"
wc -c "$HOME/.claude/skills/$SKILL/SKILL.md"

# 3. Réplica Hermes (somente leitura via SSH, custo zero de requests)
ssh "${SSH_OPTS[@]}" "$HOST" \
  "md5sum ~/.hermes/skills/$SKILL/SKILL.md && wc -c ~/.hermes/skills/$SKILL/SKILL.md"
```

## Como sincronizar (sempre cópia-mãe → réplica)

Antes de qualquer sobrescrita:
1. Verificar se a mudança é **destrutiva** (excluir réplica/diretório, ou reescrita integral de réplica com alterações locais não refletidas na cópia-mãe). Se for destrutiva, **PARAR**, marcar `status: drift`, notificar o Jarvis com o diff e **aguardar aprovação explícita do Marcus**.
2. Quando a sincronização for segura (atualização normal da cópia-mãe para réplica desatualizada ou recuperação de arquivo corrompido já aprovado), **fazer backup da réplica antes de sobrescrever**.

### Transporte por modelo

1. **Claude Code (cópia local):**
   ```bash
   SKILL="consolidarmetas"
   BACKUP_DIR="$HOME/.claude/skills/.sync-backups/$SKILL"
   mkdir -p "$BACKUP_DIR"
   cp -p "$HOME/.claude/skills/$SKILL/SKILL.md" \
     "$BACKUP_DIR/SKILL.md.$(date +%Y%m%d-%H%M%S).bak"
   rsync -a "$HOME/workspace/custom-skills/$SKILL/SKILL.md" \
     "$HOME/.claude/skills/$SKILL/SKILL.md"
   md5sum "$HOME/workspace/custom-skills/$SKILL/SKILL.md" \
     "$HOME/.claude/skills/$SKILL/SKILL.md"
   ```

2. **Hermes (`scp` byte-exato — NUNCA via modelo na ponte):**
   - **Proibição absoluta:** **NUNCA pedir ao Hermes para reproduzir arquivo grande pela ponte** (o modelo reescreve o texto, corrompe UTF-8/trunca e estoura o timeout de 600 s).
   - **Papel da ponte:** apenas verificação pequena e somente leitura (ex.: confirmar carregamento após `scp`).
   - **Monitoramento pós-`scp` (~10 min):** agentes `hermes_kernel_runner` órfãos de tarefas que estouraram timeout podem reescrever o arquivo minutos depois do `scp`. Após copiar por `scp`, **monitorar o `md5` remoto por ~10 minutos** (ex.: conferir em +3 min, +6 min e +10 min) antes de dar como sincronizado e marcar `status: ok`.

   ```bash
   SKILL="varredura-olheiro"
   MAE="$HOME/workspace/custom-skills/$SKILL/SKILL.md"
   KEY="$HOME/workspace/hermes-install/oracle-hermes-key"
   HOST="hermes-oracle@136.248.88.28"
   SSH_OPTS=(-o ConnectTimeout=30 -o StrictHostKeyChecking=accept-new -i "$KEY")

   # Backup remoto antes de sobrescrever
   ssh "${SSH_OPTS[@]}" "$HOST" \
     "mkdir -p ~/.hermes/skills/.sync-backups/$SKILL && \
      cp -p ~/.hermes/skills/$SKILL/SKILL.md \
      ~/.hermes/skills/.sync-backups/$SKILL/SKILL.md.\$(date +%Y%m%d-%H%M%S).bak"

   # Envio byte-exato via scp
   scp "${SSH_OPTS[@]}" "$MAE" "$HOST:~/.hermes/skills/$SKILL/SKILL.md"

   # Conferência imediata + monitoramento de ~10 min contra runners órfãos
   md5sum "$MAE"
   ssh "${SSH_OPTS[@]}" "$HOST" "md5sum ~/.hermes/skills/$SKILL/SKILL.md && wc -c ~/.hermes/skills/$SKILL/SKILL.md"
   # Re-verificar md5 remoto após ~10 min antes de consolidar status: ok
   ```

3. **Antigravity (`agy` em tempo de execução):**
   - Não hardcodar caminho no script ou no processo.
   - Em tempo de execução, consultar o `agy` (ex.: `agy --help` / listagem de skills do `agy`) para localizar o diretório real onde a skill está instalada.
   - Fazer backup da réplica encontrada e sincronizar usando o mecanismo próprio do `agy` (instalação/atualização a partir da cópia-mãe), validando `md5sum` e bytes ao final.

## Quando e como notificar (regra do silêncio)

- **Tudo em sync (`ok`):** **SILÊNCIO.** Não enviar mensagem ao Jarvis nem criar alerta no `outbox/`. Apenas gravar linha no log local e atualizar `last_sync` e `status: ok` em `skill-map.yaml`.
- **Houve diff real, sync aplicada, erro (`broken`) ou bloqueio aguardando aprovação:** notificar o Jarvis via `bridge-inbox/outbox` (`~/.hermes/ops-center/outbox/` ou tarefa na ponte via `~/.hermes/scripts/bridge.py`).

Campos obrigatórios na notificação ao Jarvis:
1. **`skill`**: nome da skill divergente.
2. **`modelo divergente`**: qual réplica divergiu (`claude`, `hermes`, `antigravity`).
3. **`md5 antes/depois`**: hash da réplica antes, hash da cópia-mãe / depois da sync (mais tamanho em bytes).
4. **`o que mudou`**: resumo objetivo do `diff -u` entre réplica e cópia-mãe (ou motivo de `broken`/pendência de aprovação).

## Segurança e travas obrigatórias

- **Nunca** instalar skill nova (sem entrada em `skill-map.yaml`, ignorar e logar aviso).
- **Nunca** sobrescrever a cópia-mãe a partir de uma réplica.
- **Sempre** criar backup da réplica antes de sincronizar.
- **Nunca** executar mudança destrutiva (excluir diretório/réplica ou sobrescrever divergência ampla/alteração local relevante) sem aprovação explícita do Marcus.
- **Nunca** pedir ao Hermes para reproduzir arquivo grande via ponte (usar sempre `scp` byte-exato).
- **Nunca** criar agentes custom no Antigravity.
- **Nunca** pedir senha ou chave privada em chat (usar apenas `~/workspace/hermes-install/oracle-hermes-key` no disco).

## Frequência sugerida e custo

- **Cron diário (1x/dia)**, executando script leve (`md5sum` + checagem de versão/bytes), **sem carregar nenhum modelo de IA** na verificação de rotina.
- **Sob demanda** sempre que uma cópia-mãe em `~/workspace/custom-skills/` for alterada.

## Como testar (skill de teste isolada)

Execute em área temporária sem alterar nenhuma skill de produção:

1. **Preparar fixture de teste:** criar `~/workspace/custom-skills/_sync-test/SKILL.md` (v1) e uma réplica divergente (v0, conteúdo diferente) no alvo de teste, mais uma cópia temporária do `skill-map.yaml` apontando apenas para `_sync-test`.
2. **Verificar detecção de drift:** rodar a checagem e confirmar que `md5` e bytes divergem e que o status calculado é `drift`.
3. **Executar sincronização controlada:** rodar o sync (backup + cópia da cópia-mãe para a réplica), conferir `md5sum` e `wc -c` idênticos entre cópia-mãe e réplica, e verificar geração da notificação contendo `skill`, `modelo divergente`, `md5 antes/depois` e `o que mudou`.
4. **Conferir mapa e silêncio:** validar `status: ok` e `last_sync` atualizado no mapa de teste; rodar uma segunda checagem imediata e confirmar que **nenhuma notificação** foi emitida.
5. **Limpar:** remover o diretório `_sync-test` da cópia-mãe, da réplica de teste e a entrada temporária do mapa.
