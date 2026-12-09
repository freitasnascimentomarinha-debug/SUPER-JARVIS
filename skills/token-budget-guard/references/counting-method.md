# Método de contagem — como medir o gasto do dia

## O método (oficial)

Somar as chamadas do dia no log do gateway do seu agente. O padrão
esperado é: uma linha por turno, com a data (`AAAA-MM-DD`) e o nº de
chamadas daquele turno. O dia é o **dia UTC corrente** (00:00–00:00 UTC).

O script `budget-guard.py` implementa exatamente este método, só com
biblioteca padrão do Python. O padrão de linha é configurável com
`--line-pattern` (grupo 1 = data, grupo 2 = nº de chamadas).

## Formato de exemplo (log de gateway de um agente)

Exemplo real de um deployment de referência (dez/2026), medido por
leitura direta do log do gateway:

```bash
DIA=$(date -u +%F)
grep "^$DIA" ~/budget-guard/gateway.log | grep "response ready" \
  | grep -o "api_calls=[0-9]*" | cut -d= -f2 \
  | awk '{s+=$1} END {print s}'
# turnos:
grep "^$DIA" ~/budget-guard/gateway.log | grep -c "response ready"
```

Formato real da linha (exemplo):

```text
2026-12-09 18:41:26,269 INFO gateway.run: response ready: platform=local chat=local-... session=agent:main:... time=375.6s api_calls=6 response=1745 chars
```

Campos presentes: data/hora, `platform`, `chat`, `session`, `time`,
`api_calls`, `response` (chars). **Campo ausente: nome da skill.**

Se o seu gateway registra o log num formato diferente, passe o padrão com
`--line-pattern`, ex.:

```bash
python3 scripts/budget-guard.py --log /caminho/do/seu-gateway.log \
  --line-pattern '^(\\d{4}-\\d{2}-\\d{2}).*api_calls=(\\d+)' check
```

## Totais medidos (exemplo real, dias UTC completos)

| Dia UTC | Turnos (`response ready`) | api_calls | % do teto de 1.000 |
|---|---|---|---|
| 07/12/2026 | 44 | 371 | 37,1% |
| 08/12/2026 | 23 | 116 | 11,6% |
| 09/12/2026 (até 20:43 UTC) | 4 | 17 | 1,7% |

Nenhum dia chegou perto do teto. O risco real é uma rodada descontrolada,
não o uso normal.

## Por que NÃO dá para rastrear por skill a partir do log (evidência)

1. Nenhuma das 71 linhas `response ready` do log de exemplo contém nome de
   skill — só `platform`/`chat`/`session`/`time`/`api_calls`/`response`.
2. Busca no log do agente do mesmo período por nomes de skills retornou
   **zero** ocorrências. O único termo de skill que aparece com frequência
   é o mecanismo de busca de skills, não a skill executada no turno.
3. Conclusão: **rastreio automático = só o total do dia**. Rastreio por
   skill = ledger manual (`budget-guard.py note`). Para rastreio automático
   por skill, o gateway precisaria registrar o nome da skill por turno
   (ex.: campo `skill=` na linha `response ready`) — mudança no
   agente/gateway, fora do escopo desta skill.

## Alertas no feed — comandos exatos do comando de alerta

O comando de alerta padrão é `ops_feed.py` (caminho configurável com
`--ops-feed`; adapte para o seu sistema de alertas). Interface de
exemplo, lida do próprio arquivo no deployment de referência:

```bash
# create NÃO aceita --id: gera o id e o imprime na stdout. Capturar:
TID=$(python3 ~/budget-guard/ops_feed.py create --title "Alerta: orçamento do modelo em 80%" \
  --assignee agente --objective "Orçamento diário do modelo em 80% (800 de 1000 requisições). Reset às 00:00 UTC.")
python3 ~/budget-guard/ops_feed.py event --id "$TID" --status waiting \
  --message "Orçamento diário do modelo em 80% (800 de 1000 requisições, restam 200). Reset às 00:00 UTC. Segurar tarefas pesadas."
```

Regras do comando de alerta (no exemplo acima) que o script respeita:

- Estados válidos: `queued, started, in_progress, waiting,
  approval_required, blocked, completed, failed, cancelled`.
- Push ao canal de alerta **só** para `started, blocked, approval_required,
  failed, completed`. Por isso o alerta de 80% usa `waiting` (só aparece no
  feed, sem push) e os de 95%/100% usam `blocked` (feed + push ao canal de
  alerta do usuário).
- `create` sempre inicia a tarefa como `queued`; o `event` muda o status.
- O `budget-guard.py` implementa exatamente esta sequência (captura o id da
  stdout do `create`). Sem o comando de alerta disponível, ele não falha:
  avisa e imprime o comando que deveria ter rodado.

## Limites do método (caveats honestos)

- O método conta **o que o gateway registrou**. Trabalho que rode fora do
  gateway (subagente direto, CLI) e não gere linha `response ready` não
  aparece na conta. Se o total parecer baixo demais para o dia, conferir o
  log do agente antes de concluir que sobra orçamento.
- Se o log do gateway rotacionar no meio do dia, o `check` passa a contar
  só o arquivo atual. Nesse caso, somar também o arquivo rotacionado
  (ex.: `gateway.log.1`, se existir) antes de concluir — pendência anotada
  para a próxima versão do script, se a rotação acontecer.
