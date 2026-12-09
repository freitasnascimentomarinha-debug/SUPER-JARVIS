---
name: daily-ops-brief
allowed-tools: Read, Write
description: "Brief diário das 07:00 para o usuário: agrega calendário, e-mail (Gmail), notas recentes do cofre de notas (só leitura), pendências de listas configuráveis e (opcional) um boletim de notas de estudo, e entrega um brief curto em Markdown para o agente principal repassar. Se uma fonte falhar, entrega o brief parcial e anota a fonte faltante — nunca trava o brief por causa de uma fonte. Use quando for a rodada das 07:00 ou quando o usuário pedir o resumo da manhã."
---

# Daily Ops Brief — brief diário das 07:00

> **v1 — versão genérica (modelo público).** Template de brief matinal:
> configure as suas fontes em `references/fontes.md` e no script
> `scripts/build_brief.py` (listas de pendências e pasta de boletim são
> argumentos — não há fonte fixa). Roda no seu agente de automação (leve o
> bastante para uma VM pequena, 1 GB de RAM).

Brief matinal do usuário: tudo o que ele precisa saber antes de começar o
dia, num só arquivo curto e direto. O agente principal lê o arquivo no
outbox e repassa ao usuário; o agente que gera o brief **não** fala com o
usuário diretamente.

## Quando roda

- **Todo dia, 07:00** (hora local), acionada pelo agendamento — ver
  `references/agendamento.md`. Deadline interno: **08:00**.
- Sob demanda, quando o agente principal pedir ("brief de hoje" /
  "resumo da manhã").
- **Nunca** rodar duas vezes no mesmo dia sem pedido explícito: se o arquivo
  `brief-diario-AAAA-MM-DD.md` já existe no outbox, só regenerar se o
  agente principal pedir.

## O que o brief agrega (fontes, nesta ordem)

| # | Fonte | Como ler | Configuração |
|---|-------|----------|--------------|
| 1 | **Boletim** (opcional) | Só pelas **notas de estudo já arquivadas** no cofre de notas. Pegar a nota mais recente da pasta configurada. **NUNCA fazer login na fonte do boletim** — o brief só lê notas já arquivadas. | `--bulletin-dir` + `--bulletin-glob` do `build_brief.py` |
| 2 | **E-mail** | Não lidos / últimas 24h, no máximo 5 itens. Gmail (ex.: via skill de Google Workspace). | JSON de entrada `--email-json` |
| 3 | **Calendário** | Compromissos de **hoje** (e amanhã, só se houver conflito ou preparo necessário), via Google Agenda. | JSON de entrada `--calendar-json` |
| 4 | **Notas recentes** | Notas do cofre (**só leitura**) modificadas nas últimas 24h — títulos + 1 linha cada, no máximo 5. | `--vault` |
| 5 | **Pendências** | Seções de pendências das listas configuradas (arquivos `.md` com seção `## Pendências`) + datas próximas (próximos 14 dias) citadas nessas notas. | `--pending "Rótulo:caminho"` (repetível) |
| — | **Resumo da noite** (opcional) | Se disponível, rodar o digest das saídas dos crons da madrugada para incluir o que foi produzido de noite. Se falhar ou não houver nada novo, pular sem drama. | Script de digest configurável |

**Dedup:** manter o estado em `<state-dir>/last-brief.json` (criado pelo
script `build_brief.py`): última data de brief, IDs das mensagens de
e-mail já incluídas e notas já citadas. Um item já briefado **não** volta
no dia seguinte, salvo se for uma pendência em aberto ou um evento de
hoje. Nunca apagar o estado à mão.

## Formato do brief

Ver o template completo em `references/formato-brief.md`. Regras curtas:

- Arquivo: `<out>/brief-diario-AAAA-MM-DD.md`.
- **Curto e direto:** no máximo ~40 linhas, seções fixas, sem enrolação.
- Seções (nesta ordem): `Precisa da sua ação` (itens com ⚠️, no máximo 5,
  com o que fazer em 1 linha cada), `Boletim` (se configurado), `E-mail`,
  `Hoje — compromissos`, `Notas recentes`, `Pendências em aberto`,
  `Fontes` (quais funcionaram e quais falharam).
- **Itens que precisam de ação do usuário ficam destacados** na seção
  `Precisa da sua ação`, com o verbo no imperativo ("Enviar…", "Confirmar…",
  "Ligar…").
- Escrever no idioma do usuário. Nunca inventar: item sem fonte vira "sem
  informação" ou some do brief — nunca preencher com palpite.
- **Nunca** incluir no brief: senhas, chaves, tokens, dados de login,
  conteúdo integral de e-mail privado ou de documento sensível. Só
  títulos/resumos curtos.

## Passo a passo (execução no agente)

1. **Confirmar o cofre:** o agendamento já sincronizou o espelho do cofre
   antes de enfileirar (se houver espelho). Se o cofre estiver vazio ou
   desatualizado (nenhum arquivo com data de hoje/ontem), anotar em
   `Fontes` e seguir com as outras fontes.
2. **Coletar cada fonte** (ordem da tabela acima). Para cada uma, registrar
   `OK` ou `FALHOU: <motivo curto>`.
3. **Rodar o montador** (determinístico, sem modelo):
   ```bash
   python3 scripts/build_brief.py \
     --vault ~/cofre \
     --out ~/outbox \
     --date AAAA-MM-DD \
     --email-json /tmp/brief-email.json \
     --calendar-json /tmp/brief-calendar.json \
     --pending "Casa:~/cofre/casa.md" \
     --pending "Trabalho:~/cofre/trabalho.md" \
     --bulletin-dir ~/cofre/boletim
   ```
   Os arquivos `--email-json` / `--calendar-json`, `--pending` e
   `--bulletin-dir` são opcionais: se não existirem, o script marca a
   fonte como indisponível e segue. O script lê o boletim, as notas
   recentes e as pendências direto do cofre.
4. **Conferir o arquivo gerado:** abrir e ler `brief-diario-AAAA-MM-DD.md`
   (título, data, seções presentes, nenhuma credencial, nenhuma linha
   inventada). Se o arquivo estiver vazio ou corrompido, regenerar uma vez;
   se falhar de novo, escrever um brief mínimo à mão com o que houver.
5. **Não enviar nada ao usuário.** O agente principal lê o outbox e
   repassa. Silêncio nos canais do usuário por parte do agente que gera o
   brief.

## Se uma fonte falhar (regra de ouro)

**Entregar o brief parcial e anotar a fonte faltante — nunca travar o brief
por causa de uma fonte.** Na seção `Fontes`, listar cada fonte com `OK` ou
`FALHOU: <motivo>`. Se TODAS as fontes falharem, entregar mesmo assim um
brief mínimo ("Sem dados hoje — fontes indisponíveis: …") para o agente
principal saber que a rodada rodou. Só gerar um alerta se o próprio script
de montagem quebrar (arquivo não gerado) — fonte isolada falhando **não** é
urgente.

## Custo e proteção do agente (VM pequena)

- Brief barato: coleta local + no máximo ~10 requisições do modelo (só para
  resumir e priorizar). Muito abaixo de um teto típico de 1.000 req/dia
  (modelo gratuito). Se bater no teto, esperar o reset — **sem** trocar por
  modelo pago, sem recarga. (Para controlar o teto, ver a skill
  `token-budget-guard`.)
- Não baixar nada pesado, não abrir navegador, não rodar modelo pesado.
- Se houver fila de tarefas, respeitá-la (1 tarefa por vez).

## Travas de segurança obrigatórias

- **Nunca** fazer login na fonte do boletim. O boletim no brief vem **só**
  das notas de estudo já arquivadas no cofre.
- **Nunca** colocar credenciais, senhas, chaves ou dados de login nos
  arquivos da skill, no brief ou no estado (`last-brief.json`).
- **Nunca** escrever no cofre de notas (só leitura; o agente principal
  sincroniza e apaga o que for escrito lá, se houver espelho).
- **Nunca** enviar e-mail, responder e-mail ou marcar e-mail como lido.
  O brief só **lê**.
- **Nunca** criar agentes custom no Antigravity (queimam 4× a cota).
- **Nunca** instalar nada por conta própria; **nunca** publicar nada sem a
  decisão do usuário.
- Só ferramentas/skills **gratuitas**.

## Como testar (smoke test, sem enviar nada)

1. Rodar `scripts/build_brief.py` em dry-run contra uma cópia local do
   cofre (ex.: `~/cofre/`) com `--out /tmp/...`.
2. Conferir: arquivo gerado, seções presentes, boletim com a nota mais
   recente arquivada, pendências reais do cofre, seção `Fontes` listando o
   que funcionou e o que não estava acessível.
3. Exemplo gerado no smoke test: `examples/brief-diario-exemplo.md`.
4. O smoke test **não** envia nada a ninguém e **não** escreve no outbox
   de produção.
