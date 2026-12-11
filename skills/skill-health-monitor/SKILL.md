---
name: skill-health-monitor
description: Use 1x ao dia (após a skill-sync-bridge) ou sob demanda para executar checagem estática das 7 skills da fábrica e smoke test funcional mínimo nas críticas, validar saída e latência a partir de references/health-tests/<skill>.yaml, gravar log local e gerar alerta urgente somente em falha real.
---

# Skill Health Monitor — monitoramento leve de saúde funcional e estática das skills

Skill operacional leve (**versão leve**, sem modelo pesado na rotina) executada do lado do **Jarvis/Muse** para detectar quebras silenciosas de skills já instaladas (após restart, atualização, mudança de API ou corrupção de arquivo), sem sobrecarregar a VM de 1 GB de RAM do Hermes.

> **Integração obrigatória:** esta skill **complementa** a `skill-sync-bridge` e o `skill-doctor`. Ela **NÃO** re-implementa detecção de drift (`md5`/versão/bytes) nem faz avaliação retrospectiva de conversas: lê o mapa vivo `skill-map.yaml` já atualizado pela Sync Bridge e foca em integridade básica + smoke test funcional mínimo.

## Quando usar (e quando NÃO usar)

| Situação | Usar `skill-health-monitor`? | O que fazer |
|---|---|---|
| Rotina diária (`1x/dia`), **depois** da `skill-sync-bridge` | **Sim** | Rodar checagem estática nas 7 skills cobertas e smoke test mínimo nas críticas em `references/health-tests/` |
| Verificação sob demanda após atualização de runtime, API ou modelo | **Sim** | Rodar apenas para a skill afetada e conferir latência e padrões `expected` |
| Suspeita de que uma skill da fábrica parou de responder ou quebrou silenciosamente | **Sim** | Executar o teste canônico da skill e checar `PASS`/`FAIL` no log |
| Detectar divergência de `md5`, versão ou tamanho entre cópia-mãe e réplicas | **Não** | Responsabilidade exclusiva da `skill-sync-bridge`; nunca duplicar lógica de drift |
| Avaliar qualidade/eficiência em conversas reais passadas | **Não** | Responsabilidade do `skill-doctor` |
| Cobrir todas as 32 skills instaladas no Hermes automaticamente | **Não** | Versão leve cobre só as 7 skills da fábrica; expansão exige decisão do Jarvis/Marcus |
| Instalar skill nova, corrigir arquivo divergente ou editar `skill-map.yaml` | **Não** | Nunca instalar nem sobrescrever cópia-mãe/réplicas; se o mapa indicar `drift`/`broken`, apenas registrar |

## Cobertura inicial e critério de inclusão

### Lista inicial (as 7 skills da fábrica)

| Skill | Papel / Dono da cópia-mãe | Réplicas no mapa | Checagem na versão leve | Criticidade |
|---|---|---|---|---|
| `varredura-olheiro` | Muse (operador: Hermes) | `hermes` | Estática + smoke test `funcional` | **Crítica** |
| `estudar-fonte-ptbr` | Muse (operador: Hermes) | `hermes` | Estática + smoke test `funcional` | **Crítica** |
| `protocolo-ponte-hermes` | Muse (Jarvis) | `[]` | Estática + smoke test `funcional` | **Crítica** |
| `consolidarmetas` | Muse (privada COpAb) | `claude` | Estática + smoke test `funcional` | **Crítica** |
| `instalar-skill-hermes` | Muse (Jarvis) | `[]` | Estática (`tipo: estatico`) | Base |
| `rotina-estudo-bono` | Muse (Jarvis, privada) | `[]` | Estática (`tipo: estatico`) | Base |
| `skill-sync-bridge` | Muse (Jarvis) | `[]` (confirmada no mapa, 09/12/2026) | Estática (`tipo: estatico`) | Base |

> **Pendência resolvida em 09/12/2026:** o `skill-map.yaml` já possui as **7 entradas** (a `skill-sync-bridge` foi incluída via Sync Bridge às 00:27 e o check script confirmou "OK: 7 skills em sync"). Se uma skill da cobertura não estiver no mapa numa rodada futura, registrar o aviso no log sem editar o mapa manualmente pelo monitor.

### Critério de inclusão (versão leve)

- Entra na cobertura apenas **skill usada diariamente cuja falha bloqueia trabalho** do Marcus, do Jarvis ou da rotina do Ultron/Hermes.
- A lista **não cresce automaticamente** (o Hermes tem 32 skills instaladas e a versão leve não varre todas).
- Toda inclusão ou promoção de `estatico` para `funcional` depende de **decisão explícita do Jarvis/Marcus**.

## Integração com a Skill Sync Bridge (`skill-map.yaml`)

1. **Fonte única das skills:** ler `~/workspace/fabrica-skills-2026-12-07/skill-map.yaml` para saber quais skills estão ativas, onde está a cópia-mãe (`~/workspace/custom-skills/<skill>/SKILL.md`) e quais réplicas existem.
2. **Ordem de execução diária:**
   - **1º** roda a `skill-sync-bridge` (ex.: cron `skill-sync-bridge-diario` às 07:27 BRT), comparando `md5sum`/versão/bytes e atualizando `last_sync` e `status` no `skill-map.yaml`.
   - **2º** roda o `skill-health-monitor` (em janela posterior, com o mapa já atualizado).
3. **Não re-implementar drift:** este monitor **não** calcula `md5sum` de réplicas nem compara diff entre cópia-mãe e réplicas.
4. **Reação a `drift` ou `broken` no mapa:** se `skill-map.yaml` já marcar `status: drift` ou `status: broken` para uma skill:
   - O monitor **registra** o estado no log local (`skill-health-monitor.log`) e, no caso de `broken`, trata como falha estática/estrutural para alerta urgente (se ainda não houver alerta aberto).
   - O monitor **NÃO tenta consertar sozinho** (não roda `scp`, não copia arquivos, não altera `skill-map.yaml`).

## Formato dos testes canônicos (`references/health-tests/<skill>.yaml`)

Cada teste canônico vive em `references/health-tests/<skill>.yaml` (dentro da pasta da skill) com esquema YAML fixo:

| Campo | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| `skill` | string | **Sim** | Identificador exato da skill (mesmo nome da pasta e do `skill-map.yaml`). |
| `modelo_alvo` | string | **Sim** | Modelo/ambiente alvo do teste (`hermes`, `muse` ou `claude`). |
| `input` | string | **Sim** | Texto de entrada canônica mínima ou caminho de arquivo-fixture sintético (sem dado sensível). |
| `expected` | objeto | **Sim** | Contém `deve_conter` (lista de padrões obrigatórios na saída) e `nao_deve_conter` (lista de padrões proibidos na saída). |
| `timeout_segundos` | inteiro | **Sim** | Tempo máximo permitido para execução da checagem/smoke test, em segundos. |
| `tipo` | enum | **Sim** | `estatico` (apenas integridade local) ou `funcional` (integridade estática + smoke test mínimo). |

Exemplo mínimo do esquema:

```yaml
skill: protocolo-ponte-hermes
modelo_alvo: muse
tipo: funcional
timeout_segundos: 30
input: |
  Validar localmente (dry-run, sem scp e sem ops_feed) o JSON do brief e o comando SSH padrão da ponte.
expected:
  deve_conter:
    - "task_id"
    - "expected_format"
    - "hatch-egress-proxy:3128"
  nao_deve_conter:
    - "Traceback"
    - "completed --"
```

## Entradas canônicas concretas por skill (4 críticas)

Extraídas diretamente das `SKILL.md` reais em `~/workspace/custom-skills/`:

| Skill crítica | `modelo_alvo` | Entrada canônica mínima (`input`) | Critérios `expected` (`deve_conter` / `nao_deve_conter`) | `timeout_segundos` |
|---|---|---|---|---|
| `varredura-olheiro` | `hermes` | Rodada limitada aos **3 repositórios conhecidos** do teste v1 (`mattpocock/skills`, `obra/superpowers`, `anthropics/skills`), modo dry-run/leitura sem escrever `scout-*.md` no outbox de produção e sem usar X/Twitter; retornar resumo curto com veredito por candidato e checagem da regra anti-"já temos" (`SKILL.md` + `scripts/`). | Deve conter: `IGNORAR` / `SUBSTITUIR` / `INSTALAR` / `MONITORAR`, menção à regra anti-"já temos" e verificação de `scripts/`. Não deve conter: `x.com`, `twitter.com`, `403`, `Traceback`, `pay-per-use`. | `180` |
| `estudar-fonte-ptbr` | `hermes` | Identificar **apenas a próxima fonte da ordem** (`Anthropic` → `Google/Antigravity` → `Hermes` → `Meta/Muse` → `sites de desenvolvedores`) consultando o índice conhecido de estudos arquivados (sem rede pesada, sem baixar artigos completos); devolver o nome da próxima fonte na ordem (ou informar impossibilidade de confirmar índice sem adivinhar), estrutura pt-BR e lembrete de fonte+data. | Deve conter: `Hermes` (ou próxima fonte não arquivada / aviso explícito de índice inacessível), formato pt-BR (`Fontes dele`, `O que muda para nós`). Não deve conter: texto inventado sem fonte, `Traceback`, `paywall`, dado sensível. | `120` |
| `protocolo-ponte-hermes` | `muse` | Validar localmente (sem enviar nada via `scp` e sem criar tarefa em `ops_feed.py`) um JSON sintético de brief com todos os campos obrigatórios (`title`, `context`, `deadline`, `expected_format`, `requested_by`, `task_id`) e a sintaxe exata do comando SSH com proxy (`hatch-egress-proxy:3128`, chave `oracle-hermes-key`, host `hermes-oracle@136.248.88.28`). | Deve conter: todos os 6 campos do brief, `-03:00`, `nc -X connect -x hatch-egress-proxy:3128 %h %p`, `ops_feed.py create`. Não deve conter: `Traceback`, execução real de `scp` ou `event --status completed`. | `30` |
| `consolidarmetas` | `muse` | Planilha-teste **sintética mínima de 2 OM** (`OM_TESTE_A` com 1 item de `1000.00` e `OM_TESTE_B` com 1 item de `500.00`, sem nenhum dado real de Marinha/NIP), validando detecção automática do tipo pelas colunas, fórmulas com **vírgula** (nunca `;`), recálculo via `soffice --headless --convert-to xlsx` + leitura `openpyxl(..., data_only=True)` e conferência de total (`1500.00`). | Deve conter: `1500.0` (ou `1500.00`), fórmula com `,` (`SUM` / `SUMIF`), status de conferência `OK`. Não deve conter: `Erro:508`, `#REF!`, `#VALUE!`, `#NAME?`, `None`, `;` em fórmula. | `60` |

> As outras 3 skills da cobertura inicial (`instalar-skill-hermes`, `rotina-estudo-bono`, `skill-sync-bridge`) operam inicialmente com `tipo: estatico` (validação local barata sem acionar fluxos externos, BONO/CAPTCHA ou alterações na VM).

## Como validar saída e medir latência

### 1. Checagem estática (obrigatória para todas as 7 skills)

Executada localmente no Muse em < 1 s (custo zero de IA e zero requests OpenRouter):

1. Verificar que `~/workspace/custom-skills/<skill>/SKILL.md` **existe** e tem **tamanho > 0 bytes**.
2. Ler como **UTF-8 válido** (falha de encoding = `FAIL`).
3. Extrair o bloco frontmatter YAML entre `---` e `---` na abertura do arquivo e parsear com `yaml.safe_load`.
4. Confirmar `name` presente, string não vazia e igual ao identificador da pasta/mapa, e `description` presente e não vazia.
5. Conferir no `skill-map.yaml` se a skill consta no mapa e se `status` atual não é `broken`.

```bash
python3 - <<'PY'
import os, time, yaml

home = os.path.expanduser("~")
skills = [
    "instalar-skill-hermes", "varredura-olheiro", "estudar-fonte-ptbr",
    "protocolo-ponte-hermes", "rotina-estudo-bono", "consolidarmetas", "skill-sync-bridge"
]

for name in skills:
    t0 = time.monotonic()
    path = os.path.join(home, "workspace/custom-skills", name, "SKILL.md")
    ok, reason = True, "ok"
    if not os.path.isfile(path) or os.path.getsize(path) == 0:
        ok, reason = False, "arquivo ausente ou 0 bytes"
    else:
        try:
            text = open(path, encoding="utf-8").read()
            if not text.startswith("---\n"):
                ok, reason = False, "sem frontmatter YAML"
            else:
                fm = yaml.safe_load(text.split("---\n", 2)[1]) or {}
                if fm.get("name") != name or not fm.get("description"):
                    ok, reason = False, f"frontmatter inválido (name={fm.get('name')!r})"
        except Exception as e:
            ok, reason = False, f"erro leitura/YAML: {e}"
    lat = round(time.monotonic() - t0, 4)
    print(f"{name}: {'PASS' if ok else 'FAIL'} ({reason}) | latencia={lat}s")
PY
```

### 2. Checagem funcional (`tipo: funcional`) e medição de latência

1. Capturar timestamp inicial (`inicio = time.monotonic()`).
2. Executar a verificação/smoke test mínimo dentro de `timeout_segundos`.
3. Capturar timestamp final (`fim = time.monotonic()`) e calcular `latencia_s = round(fim - inicio, 3)`.
4. Validar a saída capturada (`stdout` / arquivo de saída temporário) contra `expected`:
   - **PASS:** todos os padrões de `expected.deve_conter` encontrados **E** nenhum padrão de `expected.nao_deve_conter` encontrado **E** `latencia_s <= timeout_segundos`.
   - **FAIL:** qualquer padrão obrigatório ausente, qualquer padrão proibido presente, erro de execução (`returncode != 0`) ou estouro de `timeout_segundos`.

## Onde registrar (log local e `ops_feed`)

1. **Log local obrigatório:** `~/workspace/fabrica-skills-2026-12-07/skill-health-monitor.log`
   - Gravar **uma linha por checagem** no formato:
     ```text
     2026-12-09T07:40:00-03:00 | skill=varredura-olheiro | modelo=hermes | tipo=funcional | resultado=PASS | latencia=3.412s | detalhe=3 repos validados
     ```
   - Campos por linha: `data` (ISO-8601 com `-03:00`), `skill`, `modelo`, `tipo`, `resultado` (`PASS` ou `FAIL`), `latencia` (segundos) e `detalhe` curto.
2. **`ops_feed` (`~/.hermes/scripts/ops_feed.py`) — só quando aplicável:**
   - Em execuções `PASS`: **não** criar nem atualizar tarefa com push no feed OPS (regra do silêncio; economiza mensagens no Telegram do Marcus).
   - Em falha real relevante de produção que exija rastreamento/intervenção: registrar no feed via CLI (`ops_feed.py create` / `event`) apontando para o arquivo `urgent-` no outbox.
   - **Nunca** editar `ops.db` diretamente nem marcar `completed`/`failed`/`started` no feed "para testar".

## Alerta urgente e regra do silêncio

### Regra do silêncio (igual à `skill-sync-bridge`)

- **Tudo `PASS`:** **SILÊNCIO.** Nenhuma mensagem ao Jarvis ou ao Marcus, nenhum arquivo em `outbox/`, nenhum push no `ops_feed`. Apenas gravar as linhas em `~/workspace/fabrica-skills-2026-12-07/skill-health-monitor.log`.

### Quando gerar alerta urgente (SÓ em falha real)

Gerar alerta urgente **exclusivamente** quando houver **falha real**:
- **Falha estática** (arquivo `SKILL.md` ausente, `0` bytes, UTF-8 inválido, frontmatter inválido ou `status: broken` no `skill-map.yaml`) **também é urgente** e dispara alerta na hora, antes de rodar o smoke test funcional.
- **Falha funcional** (padrão de `deve_conter` ausente, padrão de `nao_deve_conter` presente, erro de execução ou timeout).

**Como emitir:**
1. Criar o arquivo `urgent-AAAA-MM-DD-HHMM.md` no outbox do Hermes (`~/.hermes/ops-center/outbox/urgent-AAAA-MM-DD-HHMM.md`) — lido pelo cron `vigia-urgente-ultron` — **e** notificar o Jarvis imediatamente.
2. **Campos obrigatórios no corpo do `urgent-AAAA-MM-DD-HHMM.md`:**
   - `skill`: nome da skill que falhou
   - `modelo`: `hermes` / `muse` / `claude`
   - `input usado`: entrada canônica exata (ou caminho da fixture) aplicada no teste
   - `saída obtida vs esperada`: resumo objetivo do trecho obtido (ou erro estático) comparado com o esperado em `deve_conter` / `nao_deve_conter`
   - `latência`: tempo medido em segundos (ex.: `0.002s` ou `timeout > 60s`)

## Frequência, onde roda e proteção da VM de 1 GB do Hermes

- **Frequência:** **1x por dia** (nunca de 6 em 6 horas), executada **após** a janela da `skill-sync-bridge`.
- **Onde roda:** do lado do **Jarvis/Muse** (script Python leve), para não consumir RAM nem processos na VM Oracle do Hermes (1 OCPU, 1 GB RAM, que adia tarefas se RAM livre < 140 MB).
- **Custo zero na checagem estática:** as 7 checagens estáticas rodam localmente no Muse (0 tokens, 0 requests na OpenRouter).
- **Smoke test mínimo e proteção de cota:**
  - Smoke test funcional roda **só nas skills críticas**, com **input mínimo** e **sem modelo pesado** na rotina.
  - Respeitar a cota gratuita do Hermes (`nvidia/nemotron-3-ultra-550b-a55b:free` via OpenRouter, **1.000 req/dia**, reset às **21:00 BRT**): priorizar validações determinísticas/dry-run locais (`protocolo-ponte-hermes`, `consolidarmetas`) e limitar chamadas remotas ao estritamente mínimo (no máximo 1 smoke test leve por skill crítica do Hermes ao dia, respeitando a fila 1-por-vez da ponte).

## Travas de segurança obrigatórias

- **Nunca** instalar skill nova (o monitor apenas lê e testa skills cobertas).
- **Nunca** sobrescrever a cópia-mãe (`~/workspace/custom-skills/<skill>/SKILL.md`) nem qualquer réplica.
- **Nunca** pedir ao Hermes para reproduzir arquivo grande pela ponte (qualquer transporte de arquivo é `scp` byte-exato pela `skill-sync-bridge`).
- **Nunca** criar agentes custom no Antigravity (queimam 4x a cota — usar somente agentes padrão).
- **Nunca** pedir senha ou chave privada em chat (usar apenas `~/workspace/hermes-install/oracle-hermes-key` no disco quando SSH de leitura for necessário).
- **Nunca** subir documento de trabalho sensível (NIP, valores reais de OM, sistemas internos, conteúdo privado do BONO) em testes ou fontes externas — fixtures funcionais usam apenas dados sintéticos fictícios.
- **Nunca** marcar `completed`, `failed` ou `started` no `ops_feed` "para testar" (dispara push real no Telegram do Marcus).

## Como testar o próprio monitor (skill de teste isolada `_health-test`)

Executar em área isolada sem alterar nenhuma skill de produção, sem escrever no `skill-map.yaml` real e sem disparar `ops_feed`:

1. **Preparar fixture isolada:**
   - Criar `~/workspace/custom-skills/_health-test/SKILL.md` válida (frontmatter com `name: _health-test` e `description`), um arquivo de teste `/tmp/health-test.yaml` (`tipo: funcional`, `deve_conter: ["HEALTH_OK"]`, `nao_deve_conter: ["FAIL_MARKER"]`) e um mapa temporário `/tmp/health-test-map.yaml` apontando apenas para `_health-test`.
2. **Testar detecção de `PASS`:**
   - Rodar a checagem estática + validação funcional simulada devolvendo `"HEALTH_OK"`; confirmar `resultado=PASS`, latência registrada em segundos e **nenhum** arquivo `urgent-*.md` gerado.
3. **Testar detecção de `FAIL` forçado:**
   - Rodar contra saída que não bate no padrão esperado (ex.: `"SAIDA_QUEBRADA FAIL_MARKER"`) e também com fixture estática inválida (0 bytes ou frontmatter sem `name`); confirmar `resultado=FAIL` e geração de alerta de teste em `/tmp/health-test-outbox/urgent-AAAA-MM-DD-HHMM.md` contendo os 5 campos obrigatórios (`skill`, `modelo`, `input usado`, `saída obtida vs esperada`, `latência`).
4. **Testar silêncio na 2ª checagem ok:**
   - Restaurar `~/workspace/custom-skills/_health-test/SKILL.md` para o estado válido, remover o alerta de `/tmp/health-test-outbox/`, rodar uma 2ª checagem `PASS` imediata e confirmar que o log de teste recebeu a linha `PASS` e **nenhum** alerta novo foi emitido.
5. **Limpar tudo:**
   - Remover `~/workspace/custom-skills/_health-test/`, `/tmp/health-test.yaml`, `/tmp/health-test-map.yaml` e `/tmp/health-test-outbox/`, confirmando que `~/workspace/fabrica-skills-2026-12-07/skill-map.yaml` e `~/workspace/custom-skills/` de produção permaneceram intactos.
