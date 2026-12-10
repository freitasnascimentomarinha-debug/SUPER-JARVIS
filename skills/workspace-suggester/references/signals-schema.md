# Esquema de sinais, gatilhos e confiança

## 1. Formato de entrada (JSON)

Os sinais chegam como JSON — no Muse, o agente conta a partir da própria
conversa e memória; no Hermes, chegam pela ponte Jarvis→Hermes
(`references/mvp-fases.md`).

```json
{
  "user_id": "marcus",
  "window_days": 14,
  "occurrences": [
    {
      "kind": "topic",
      "key": "clima-chuva",
      "keywords": ["chuva", "temperatura", "tempo", "vai chover"],
      "timestamps": ["2026-12-06T07:05:00-03:00", "2026-12-09T07:15:00-03:00"],
      "examples": ["vai chover hoje?", "temperatura agora"]
    },
    {
      "kind": "service",
      "key": "light",
      "provider": "Light",
      "keywords": ["Light", "conta de luz", "vencimento", "valor"],
      "timestamps": ["2026-12-08T19:20:00-03:00", "2026-12-09T18:45:00-03:00"],
      "examples": ["qual o valor da conta da Light?"]
    },
    {
      "kind": "app",
      "key": "app-tempo",
      "keywords": ["app de tempo"],
      "timestamps": ["2026-12-09T08:00:00-03:00"],
      "examples": ["uso o app de tempo todo dia"]
    }
  ],
  "context": {"city": "Rio de Janeiro", "neighborhood": "Penha"}
}
```

Campos: `kind` é `topic` | `service` | `intent` | `app`. `key` identifica o
padrão (é a chave do cooldown e do mapeamento para template — ver §3).
`provider` só existe para `service`. `examples` guarda até 3 perguntas exatas
(é a evidência da proposta — só o usuário vê).

## 2. Gatilhos

| Gatilho | Condição | Cooldown |
|---|---|---|
| Tema recorrente | Mesmo tópico ≥ 3x em 14 dias | 7 dias por tópico |
| Serviço detectado | Entidade ≥ 2x em 14 dias | 14 dias por provedor |
| Intenção repetida | Mesmo pedido de ação ≥ 2x em 14 dias | 7 dias |
| App identificado | App que a pessoa usa, identificado 1x | 14 dias por app |
| Padrão sazonal | Tópico anual (IPVA, IPTU, matrícula) no mês certo | 30 dias |
| Janela habitual | Horário habitual de consulta (ex.: 7h) | Respeita o silêncio 00:00–07:00 |

**Máximo 1 sugestão ativa por vez.** Se ignorada 3x, pausa de 30 dias para
aquele padrão.

## 3. Mapeamento padrão → template

O `score_proposal.py` usa esta tabela (chave do padrão → template):

| Chave do padrão | Template |
|---|---|
| clima-chuva, tempo, chuva, app-tempo | clima-chuva |
| light, conta-luz, aguas-do-rio, conta-agua, telefone, conta-telefone, app-contas | contas-casa |
| financas, fatura, app-financas | financas |
| transporte, supervia, metro, brt, app-transporte | transporte-rj |
| saude, app-saude | saude |
| email | email-triagem |
| documentos, boletim | documentos-estudos |
| condominio, igreja, rotina | rotina-igreja-condominio |
| app-noticias, ipva, iptu, matricula | espaco-do-dia |

Chave sem template na tabela é ignorada (não vira proposta) — o mapeamento
cresce com o feedback, não com chute.

## 4. Confiança — fórmula exata

```
base = 0,55 se sazonal, senão 0,50
+ 0,05 por ocorrência acima do mínimo do gatilho (máx. +0,20)
+ 0,10 se a última ocorrência foi há <= 3 dias
+ 0,10 se o padrão nomeia um provedor concreto (Light, Águas do Rio)
teto = 0,95 (nunca 1,0)
propor só se >= 0,60
```

Exemplo: "vai chover?" 5x em 14 dias, última há 1 dia, sem provedor:
0,50 + 0,05×(5−3)=0,10 + 0,10 (recência) = **0,70 → propõe**.
Exemplo: Light 2x, última há 10 dias, com provedor:
0,50 + 0,00 + 0,00 + 0,10 = **0,60 → propõe (no limite)**.

## 5. Cooldowns e feedback (o que cada resposta faz)

| Resposta | Efeito |
|---|---|
| Aceitar | Sai de ativa; template entra em `spaces.json`; reforça o padrão |
| Editar | Ajuste vira memória de correção (`preferences.json`); proposta regenerada |
| Adiar | Cooldown de 7 dias para o padrão |
| Dispensar | Marca como ruído; 3 dispensas do mesmo padrão = pausa de 30 dias |
| Ignorar (48h sem resposta) | Ruído fraco; pausa de 7 dias |

No Hermes, os comandos são `/ws-accept`, `/ws-edit`, `/ws-snooze`, `/ws-dismiss`
(Telegram). No Muse, o feedback vai pelo Painel dos Jarvis ou pelo chat — o
`scripts/feedback.py` registra do mesmo jeito.
