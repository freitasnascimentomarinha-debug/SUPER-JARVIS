---
name: token-budget-guard
allowed-tools: Read, Bash, Write, env
description: Guarda do orçamento diário de requisições de um modelo LLM gratuito (teto configurável; padrão 1.000 req/dia UTC), contando as chamadas do dia no log do gateway do seu agente, persistindo o contador diário, alertando aos 80 por cento e travando o gasto ao bater no teto até o reset, sem nunca usar modelo pago. Use antes de rodar qualquer tarefa pesada no seu agente, ao iniciar o dia, e sempre que o gasto do dia parecer alto.
---

> **Baseline do SkillSpector:** os achados aceitos desta skill estão documentados com o motivo no arquivo de baseline que acompanha a skill; re-escanear passando o baseline ao scanner para ver só achados novos.

# Token/Request Budget Guard — guarda de orçamento do modelo gratuito

Skill operacional leve que controla o orçamento diário de requisições do
seu modelo LLM gratuito (ex.: um modelo free via OpenRouter, com teto por
conta gratuita). Roda no seu agente (leve o bastante para uma VM pequena,
1 GB de RAM).

> **Regra de ouro, inegociável:** o teto é de **1.000 requisições/dia**
> (padrão; configure com `--cap`). Se bater no teto, **parar de gastar e
> esperar o reset das 00:00 UTC** — **NUNCA** trocar por modelo pago,
> **NUNCA** recarregar créditos, **NUNCA** trocar o modelo por um pago
> para "terminar" uma tarefa. Tarefa inacabada espera o dia seguinte.

## O que esta skill faz (e o que NÃO faz)

| Faz | NÃO faz |
|---|---|
| Conta as requisições do dia UTC corrente a partir do log do gateway | Não mede tokens (o teto do provedor é por **requisição**, não por token) |
| Persiste o contador diário num JSON de estado | Não lê chave de API nem credencial nenhuma (não há nenhuma neste skill) |
| Alerta no feed aos 80% via comando de alerta configurável | Não cria canal novo de alerta |
| Trava o gasto ao bater em 1.000 (código de saída 2) | Não bloqueia nada sozinha: quem roda a tarefa precisa obedecer ao `STOP` |
| Registra gasto por skill **manualmente** (ledger opcional) | Não rastreia gasto por skill **automaticamente** — o log não permite (ver abaixo) |

## Como conta (método oficial — não inventar outro)

Somar `api_calls=` das linhas `response ready` do log do gateway do seu
agente (`--log`; padrão: `~/budget-guard/gateway.log`) do **dia UTC
corrente** (00:00–00:00 UTC). Se o formato do seu log for diferente,
adapte com `--line-pattern` (grupo 1 = data `AAAA-MM-DD`, grupo 2 = nº de
chamadas).

Formato real da linha (ver `references/counting-method.md` com amostras):

```text
2026-12-09 18:41:26,269 INFO gateway.run: response ready: platform=local chat=local-... session=agent:main:... time=375.6s api_calls=6 response=1745 chars
```

Cada linha é um turno; `api_calls=N` é quantas chamadas à OpenRouter aquele
turno consumiu. O total do dia é a soma de todos os `api_calls=` das linhas
`response ready` cuja data é a de hoje em UTC.

O script `scripts/budget-guard.py` implementa exatamente este método, só com
biblioteca padrão do Python (sem dependências, leve para 1 GB de RAM).

## Arquivo de estado (contador diário)

**Caminho:** `--state` (padrão: `~/budget-guard/budget-state.json`).
O arquivo sobrevive a restarts do agente.

Esquema do JSON:

```json
{
  "date_utc": "2026-12-09",
  "api_calls_total": 17,
  "turns": 4,
  "cap": 1000,
  "alert_80": 800,
  "pct_used": 1.7,
  "remaining": 983,
  "reset_label": "00:00 UTC",
  "alerts_sent": {"50": false, "80": false, "95": false, "100": false},
  "per_skill": {"scout": {"calls": 105, "updated_utc": "2026-12-09T06:30:00Z"}},
  "last_check_utc": "2026-12-09T20:43:00Z"
}
```

Regras do estado:

- Ao mudar o dia UTC, o contador **zera** e as flags `alerts_sent` voltam a
  `false` (o script faz isso sozinho ao ler um `date_utc` diferente).
- O arquivo é a **única** fonte de "já alertei hoje": cada limiar alerta no
  máximo **1 vez por dia**.
- Nunca editar o JSON à mão para "ganhar" orçamento. Se o número parecer
  errado, recontar a partir do `gateway.log` (o log manda, o JSON obedece).

## Tetos

| Limiar | Valor | O que acontece |
|---|---|---|
| Total do dia | **1.000 req** (configurável com `--cap`) | Teto duro do provedor (conta gratuita) |
| Aviso | 500 req (50%) | Só registra no estado; sem alerta |
| **Alerta** | **800 req (80%)** | **Alerta no feed** via comando de alerta (1x/dia) |
| Crítico | 950 req (95%) | Alerta no feed + push ao canal de alerta (status `blocked`) |
| **Teto** | **1.000 req (100%)** | **STOP**: parar todo gasto, esperar o reset das 00:00 UTC |
| Por skill | **300 req/dia (30%)** | Nenhuma skill sozinha pode passar de 30% do dia (ver justificativa) |

### Justificativa do teto por skill (30% do teto/dia)

- Num deployment real medido (dez/2026): o dia mais pesado teve **371
  api_calls** (44 turnos) — o dia inteiro coube em 37% do teto.
- A rodada mais pesada de uma única skill ficou em torno de **105 api_calls**.
- 30% do teto dá **~3x de folga** sobre a maior rodada já vista, e ao mesmo
  tempo impede que uma skill descontrolada (loop, retry infinito) coma o dia
  inteiro sozinha: com 300 (de 1.000), ainda sobram 700 para todo o resto.
- O teto por skill só vale para o que estiver no ledger manual
  (`per_skill`); não há como medi-lo automaticamente (ver limitação abaixo).

## Limitação conhecida: o log NÃO permite rastrear por skill

**As linhas `response ready` do log do gateway NÃO trazem o nome da skill.**
Trazem só `platform`, `chat`, `session`, `time`, `api_calls` e `response`.
Exemplo real (deployment de referência, dez/2026): nenhuma das 71 linhas
`response ready` do log continha nome de skill — só aparece o mecanismo de
busca de skills, não a skill executada no turno.

Consequência honesta, sem maquiagem:

1. **O rastreio automático é só do TOTAL do dia.** É ele que alimenta os
   alertas de 50/80/95/100%.
2. **O rastreio por skill é manual e opcional**, via ledger no estado:
   quem roda uma tarefa pesada sob uma skill conhecida anota o gasto com
   `budget-guard.py note --skill <nome> --calls <N>` (o `N` pode ser
   estimado pela diferença do total antes/depois da tarefa).
3. **O teto por skill (300/dia) só é fiscalizável no ledger.** Se o ledger
   de uma skill passar de 300, o script avisa e a skill deve ser pausada
   até o reset.
4. **Melhoria futura (não fazer nesta versão):** para rastrear por skill de
   verdade, o gateway precisaria registrar o nome da skill executada em
   cada turno (ex.: campo `skill=` na linha `response ready`). Isso é
   mudança no agente/gateway, fora do escopo desta skill — registrar como
   pendência para o usuário decidir.

## Uso

Rodar **no agente** (via SSH ou pelo próprio agente). Aponte `--log`,
`--state` e `--ops-feed` para os caminhos do seu agente (ou configure as
variáveis `BUDGET_GUARD_LOG`, `BUDGET_GUARD_STATE`, `BUDGET_GUARD_OPS_FEED`).

```bash
# 1. Checar o orçamento do dia (conta, atualiza o estado, alerta se preciso)
python3 scripts/budget-guard.py check

# Saída típica (dia leve):
# USED=17 TURNS=4 PCT=1.7% REMAINING=983 RESET=00:00 UTC (00:00 UTC 2026-12-10)

# 2. Só ver o último estado guardado, sem recontar
python3 scripts/budget-guard.py status

# 3. Anotar gasto de uma skill no ledger manual (opcional)
python3 scripts/budget-guard.py note --skill scout --calls 105

# 4. Simular sem escrever estado nem alertar
python3 scripts/budget-guard.py check --dry-run

# 5. Outro teto / modelo / rótulo de reset (ex.: conta com 500 req/dia)
python3 scripts/budget-guard.py --cap 500 --model "meu-modelo-free"   --reset-label "21:00 BRT" check
```

Códigos de saída do `check`:

| Código | Significado | O que fazer |
|---|---|---|
| `0` | Dentro do orçamento (abaixo de 1.000) | Pode gastar, respeitando o restante |
| `2` | **Teto atingido (STOP)** | **Parar tudo que gasta requisição; esperar o reset (00:00 UTC)** |
| `3` | Erro (log ausente/ilegível) | Ver o erro exato, não assumir número nenhum |

**Quando rodar o `check`:** antes de qualquer tarefa pesada no seu agente
(estudo, varredura, instalação em lote), ao iniciar o dia, e sempre
que o gasto parecer alto. Custo do `check`: zero requisições à OpenRouter
(só lê arquivo local).

## O que fazer ao bater no teto (1.000 req)

1. O `check` sai com código **2** e imprime `STOP`.
2. **Parar** imediatamente qualquer tarefa que chame o modelo: nada de
   "só mais um turno", nada de trocar para modelo pago, nada de recarga.
3. Avisar no feed (o script já emite o alerta de 100% uma vez no dia).
4. Deixar o trabalho pendente anotado (inbox do Ops Center) para o dia
   seguinte.
5. **Esperar o reset: 00:00 UTC** (rótulo local configurável com
   `--reset-label`). Depois do reset o contador zera sozinho na próxima
   checagem.

## Como emite o alerta no feed (via comando de alerta configurável)

Usar o **feed existente** do seu agente — o comando de alerta padrão é
`ops_feed.py` (`--ops-feed`; adapte para o seu sistema de alertas).
**Não criar canal novo.** Detalhe dos comandos em
`references/counting-method.md`.

- **80% (800 req):** cria a tarefa `Alerta: orçamento <modelo> em 80%` e
  registra evento com status `waiting` — aparece no feed, **sem** push ao
  canal de alerta (aviso, não emergência).
- **95% e 100%:** evento com status `blocked` — aparece no feed **e** dá push
  ao canal de alerta do usuário, porque aí é emergência real (quase sem
  orçamento / teto atingido).
- **Deduplicação:** cada limiar alerta no máximo 1x/dia (flag em
  `alerts_sent` no estado). Sem o comando de alerta disponível, o script
  **não falha**: registra o alerta como pendente no estado e imprime o
  comando que deveria ter rodado.

## Histórico real (evidência — deployment de referência, medido no log do gateway)

| Dia UTC | Turnos | api_calls | % do teto |
|---|---|---|---|
| 07/12/2026 | 44 | 371 | 37,1% |
| 08/12/2026 | 23 | 116 | 11,6% |
| 09/12/2026 (até 20:43 UTC) | 4 | 17 | 1,7% |

Nenhum dia chegou perto do teto até aqui — o risco real é uma rodada
descontrolada (loop/retry), não o uso normal. É para isso que existem o
alerta de 80% e o STOP de 100%.

## Regras duras desta skill

- **Só ferramentas e serviços gratuitos.** Nada pago, nada de recarga.
- **Nunca** colocar credenciais, senhas, chaves de API ou dados privados nos
  arquivos da skill. O script não lê nem envia credencial nenhuma.
- **Nunca** criar agentes customizados do Antigravity.
- **Nunca** inventar outro método de contagem: o método é somar `api_calls=`
  das linhas `response ready` do `gateway.log` do dia UTC corrente.
- **Nunca** "ajustar" o contador para caber mais gasto no dia.
