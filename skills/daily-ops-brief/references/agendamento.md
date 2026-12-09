# Agendamento das 07:00 — definição pronta para criar (NÃO CRIAR AQUI)

> **Este arquivo é o padrão de agendamento da rodada das 07:00, para o
> responsável criar no seu sistema de crons. Nenhum agendamento foi criado
> durante a construção desta skill.**

## O que o agendamento faz (passo a passo)

1. **Sincronizar o cofre** (se houver espelho): atualizar a cópia do cofre
   de notas na VM do agente que gera o brief (ex.: rsync), antes de
   enfileirar a tarefa.
2. **Enfileirar UMA tarefa** para o agente que gera o brief, com a data de
   hoje e deadline de 08:00 (hora local). A tarefa diz: rode a skill
   `daily-ops-brief` e gere o brief de hoje, com as fontes configuradas
   (boletim, e-mail, calendário, notas recentes, pendências). Se uma fonte
   falhar, entregue o brief parcial e anote a fonte em `Fontes` — nunca
   trave o brief por causa de uma fonte. Não envie nada ao usuário; o
   agente principal lê o outbox e repassa.
3. **Confirmar que a tarefa chegou** na fila antes de confirmar — sempre
   checar antes de dizer que foi.
4. **Acompanhar o resultado até o deadline das 08:00**: verificar se o
   arquivo `brief-diario-<data de hoje>.md` apareceu no outbox. Se
   aparecer, ler e repassar o resumo ao usuário (os compromissos do dia, o
   que precisa da ação dele e o destaque do boletim). Se até 08:00 o
   arquivo não aparecer, reportar a falha e registrar o motivo no log do
   dia. Fique em silêncio se não houver nada urgente além do brief (o
   brief em si já é a entrega).

## Metadados sugeridos

```yaml
id: daily-ops-brief-0700
title: Brief diário — 07:00
enabled: true
schedule:
  kind: daily
  time: 07:00:00
```

## O que o agendamento aciona e entrega

- **Aciona:** 1 tarefa para o agente que gera o brief (skill
  `daily-ops-brief`).
- **Entrega:** `brief-diario-AAAA-MM-DD.md` no outbox → o agente principal
  lê o arquivo e repassa o resumo ao usuário.
- **Janela:** 07:00 (enfileira) → 08:00 (deadline do arquivo).

## Orçamento e retry

- **Orçamento:** no máximo ~10 requisições do modelo nesta rodada. Se o
  agente bater no teto diário, esperar o reset — **sem** trocar por modelo
  pago, sem recarga.
- **Retry:** se a rodada falhar, tentar de novo em 10 min, até conseguir;
  após 5 tentativas sem sucesso, reportar ao agente principal.
