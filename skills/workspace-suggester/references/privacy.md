# Privacidade — travas duras (não negociáveis)

Estas travas vêm do Marcus e do desenho juntado. Quebrar uma delas é motivo
para desligar a skill, não para "ajustar depois".

## 1. As travas

| Trava | O que significa na prática |
|---|---|
| **Percepção só dentro do Muse do usuário** | A skill NÃO acessa WhatsApp, e-mail, calendário ou arquivos diretamente. Recebe sinais JÁ PROCESSADOS (JSON via ponte). Nada sai da máquina dele. |
| **A skill nunca guarda senha** | Nem login, nem token, nem credencial — nem no estado, nem nos logs, nem nos templates. A pessoa digita as credenciais na UI do serviço (Infosimples, banco, etc.). A skill só sabe COMO chamar a API. |
| **Local-first** | Tudo roda na máquina do usuário (Muse) ou na VM dele (Hermes/Oracle). Nenhum dado vai para nuvem, exceto chamadas de API que o usuário autoriza (Open-Meteo, Infosimples). |
| **Opt-in explícito** | Nenhum espaço é criado sem aceite. A proposta aparece; a pessoa aceita, edita, adia ou dispensa. Sem aceite, nada acontece. |
| **Kill switch** | `hermes skill disable workspace-suggester` (Hermes) ou desligar a skill no Muse para tudo. O cron para. Os dados ficam para auditoria. |
| **Dados sensíveis mascarados** | Logs da skill: CPF/CNPJ/tokens viram `***MASKED***`. Nunca logar o conteúdo de uma conta, fatura ou e-mail — só o fato de que o padrão existe ("conta da Light 3x", nunca o valor). |
| **Aprendizado local** | Preferências (widget favorito, API preferida, horário de alerta) ficam em `<state-dir>/preferences.json` — só local. |

## 2. O que a skill NUNCA faz

- Ler `.env`, `~/.ssh`, `~/.aws`, chaves, segredos ou dados privados.
- Pedir senha, token ou credencial no chat — nem para "testar".
- Enviar sinal, proposta ou feedback para fora da máquina do usuário.
- Criar espaço, conectar conta ou assinar alerta sem aceite explícito.
- Observar tela, teclado ou arquivos fora dos sinais que o agente já processou.
- Usar dado de saúde, financeiro ou de conta para qualquer fim que não seja a sugestão daquele espaço.

## 3. Onde mora o estado (local)

| Arquivo (em `<state-dir>/`) | O que guarda |
|---|---|
| `signals.json` | Últimos sinais recebidos (entrada) |
| `patterns.json` | Padrões detectados |
| `proposals.json` | Propostas geradas |
| `active.json` | A sugestão ativa (no máximo 1) |
| `feedback.json` | Histórico de aceitar/editar/adiar/dispensar |
| `cooldowns.json` | Pausas por padrão |
| `spaces.json` | Espaços que já existem (nome + tópicos) — base do dedup |
| `preferences.json` | Memória de correção (edições) |

Padrão no Muse: `<state-dir>` = `~/workspace/workspace-suggester-state/`.
Padrão no Hermes: `~/.hermes/workspace-suggester/`. O estado é dado do
usuário — **nunca vai para o repositório público**.
