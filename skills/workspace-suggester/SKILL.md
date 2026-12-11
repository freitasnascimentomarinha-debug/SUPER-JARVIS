---
name: workspace-suggester
description: "Percebe o que a pessoa pede e usa com frequência e sugere um espaço de trabalho no Muse para aquilo — ou melhorar um espaço que já existe. Use quando o usuário pedir para sugerir espaços, quando notar um tema repetido (3+ vezes em 14 dias, como clima/chuva ou conta de luz), um serviço mencionado (2+ vezes, como Light ou Águas do Rio), um app que a pessoa já usa e daria para trazer para o Muse, ou um padrão sazonal (IPVA, IPTU, matrícula). Dispara também para montar o espaço do dia (clima+agenda+contas+notícias) e propor espaços compartilhados (família, condomínio). NÃO use para criar um espaço que o usuário já pediu diretamente (isso é construção de espaço), nem para sugerir algo que já existe sem antes propor melhorar o existente. Nunca cria nada sem aceite explícito; nunca guarda senha."
compatibility: "Python 3 stdlib apenas, sem dependências. Roda no Muse; a versão Hermes (MVP fases 1–6) vai por scp quando o Marcus aprovar."
---

# Workspace Suggester — espaços que se sugerem

> **v1.0 — criada em 10/12/2026.** Desenho juntado validado pelo Marcus na noite de 09/12/2026: pesquisa profunda do Jarvis (nenhum match exato no mundo — SkillNet Nível 3 é só visão, Basedash/Zapier/Dots são parciais) + desenho do Hermes (25+ projetos, APIs do Brasil, MVP em 6 fases) + junção (3 camadas, dedup, espaço do dia, lote semanal). Rascunho no Muse; instalação no Hermes só com aprovação dele. **Privacidade:** o estado da skill (sinais, propostas, feedback) é dado do usuário e nunca vai para o repositório público; a skill contém os padrões da região dele (Rio/Penha) e o catálogo local dele como exemplo — publicada no SUPER-JARVIS na versão integral por decisão do Marcus (11/12/2026); os padrões regionais servem de exemplo para colegas da mesma região.

## Quando usar (e quando NÃO usar)

**Use quando:**
- O usuário pedir para sugerir espaços ("o que mais dá para montar?", "tem alguma sugestão de espaço?")
- Você notar um tema repetido na conversa (3+ vezes em 14 dias) — clima/chuva, conta de luz, finanças, transporte, notícias
- Um serviço ou conta for mencionado 2+ vezes (Light, Águas do Rio, Vivo, banco)
- A pessoa mencionar um app que ela já usa e que daria para trazer para dentro do Muse (app de tempo, de banco, de notícias)
- Chegar perto de um padrão sazonal (IPVA, IPTU, matrícula, evento anual da igreja/condomínio)
- For montar o espaço do dia (clima + agenda + contas vencendo + notícias) ou propor um espaço compartilhado (família, condomínio)
- Chegar a hora do lote semanal de sugestões (ver passo 5 do workflow)

**NÃO use quando:**
- O usuário já pediu um espaço diretamente ("cria um painel de clima") — isso é construção de espaço, não sugestão; construa sem passar pelo fluxo de proposta
- A sugestão for algo que já existe sem antes propor **melhorar o existente** — duplicar espaço é barulho, não ajuda
- A confiança da proposta for menor que 0,6 — guarde para depois, não proponha
- Já houver 1 sugestão ativa esperando resposta — espere o feedback dela antes de propor outra
- O usuário tiver desligado a skill (kill switch) ou dispensado aquele padrão 3 vezes — respeite o silêncio de 30 dias

## As 3 camadas de percepção

A skill não enxerga só o chat. Ela percebe em 3 camadas — as duas últimas funcionam mesmo que a pessoa nunca peça nada:

| Camada | O que percebe | Exemplo |
|---|---|---|
| **1. Conversa e memória** | Temas e pedidos recorrentes, contas mencionadas, arquivos de contas, hábitos de consulta | "vai chover?" 5x em 14 dias; "conta da Light" 3x; todo dia 7h pergunta o tempo |
| **2. Região** | O que é útil onde a pessoa mora, sem esperar o chat pedir | Rio de Janeiro / Penha: chuva, Light, Águas do Rio, SuperVia/Metrô/BRT, notícias do RJ, alertas da Defesa Civil e do COR-Rio (detalhes em `references/region-rio-penha.md`) |
| **3. Aplicativos que ela já usa** | Apps separados que resolvem uma coisa cada — dá para trazer tudo para dentro do Muse | App de tempo → painel de clima; app de finanças → Finanças; app de notícias → Notícias (a lista completa está em `references/templates.md`) |

## Gatilhos e confiança

| Gatilho | Condição | Cooldown |
|---|---|---|
| Tema recorrente | Mesmo tópico ≥ 3x em 14 dias | 7 dias por tópico |
| Serviço detectado | Entidade (Light, Águas do Rio, banco, operadora) ≥ 2x | 14 dias por provedor |
| Intenção repetida | Mesmo pedido de ação ("me avisa quando vencer") ≥ 2x | 7 dias |
| App identificado | App que a pessoa usa, identificado 1x | 14 dias por app |
| Padrão sazonal | Tópico anual (IPVA, IPTU, matrícula) no mês certo | 30 dias |
| Janela habitual | Horário habitual de consulta (ex.: 7h da manhã) | Respeita o silêncio 00:00–07:00 |

**Regra de ouro: no máximo 1 sugestão ativa por vez.** Se ignorada 3x, pausa de 30 dias para aquele padrão.

**Confiança (0,0–1,0) — como calcular:** começa em 0,5 quando o gatilho dispara; +0,05 por ocorrência acima do mínimo (máx. +0,20); +0,10 se a última ocorrência foi há ≤ 3 dias; +0,10 se o padrão nomeia um provedor concreto (Light, Águas do Rio) em vez de um tema genérico; padrões sazonais começam em 0,55. Teto de 0,95 — nunca 1,0, sempre cabe dúvida. **Só propõe com confiança ≥ 0,6.** O script `scripts/score_proposal.py` calcula isso — não calcule na mão.

**Priorização esforço × ganho (o método do Marcus aplicado à própria skill):** cada template tem `ganho_min_mes` (minutos economizados por mês) e `esforco_min` (minutos para montar). Prioridade = ganho ÷ esforço. O lote semanal ordena por prioridade — o que economiza mais por menos trabalho vai primeiro. Os números dos templates são **estimativas iniciais**; o feedback real calibra (ver `references/templates.md`).

## O workflow

### Passo 1 — Receber os sinais

Os sinais chegam como JSON (esquema em `references/signals-schema.md`): ocorrências contadas da conversa/memória (tema, serviço, intenção, app, data/hora, exemplo da pergunta), mais o contexto (cidade, bairro, espaços que já existem). No Muse, quem conta é o agente, a partir da própria conversa e memória; no Hermes, os sinais chegam pela ponte em JSON (ver `references/mvp-fases.md`).

```bash
# Sinais de exemplo (fixture) — ver o formato exato em references/signals-schema.md
cat > /tmp/sinais.json <<'EOF'
{"user_id": "marcus", "window_days": 14,
 "occurrences": [
   {"kind": "topic", "key": "clima-chuva", "keywords": ["chuva", "vai chover", "temperatura"],
    "timestamps": ["2026-12-06T07:05:00-03:00", "2026-12-07T07:10:00-03:00", "2026-12-08T07:02:00-03:00", "2026-12-09T07:15:00-03:00", "2026-12-10T07:08:00-03:00"],
    "examples": ["vai chover hoje?", "temperatura agora"]},
   {"kind": "service", "key": "light", "provider": "Light",
    "timestamps": ["2026-12-08T19:20:00-03:00", "2026-12-09T18:45:00-03:00", "2026-12-10T09:30:00-03:00"],
    "examples": ["qual o valor da conta da Light?", "vencimento da luz"]}
 ],
 "context": {"city": "Rio de Janeiro", "neighborhood": "Penha"}}
EOF
```

### Passo 2 — Detectar os padrões

Rode a detecção (heurísticas, sem LLM pesado — é o que cabe na VM de 1 GB):

```bash
python3 scripts/detect_patterns.py --signals /tmp/sinais.json --out /tmp/padroes.json
```

O script conta as ocorrências na janela de 14 dias, aplica os gatilhos da tabela acima e devolve os padrões detectados (tema, frequência, primeira e última ocorrência, exemplos). App identificado 1x já vira sinal; padrão sazonal usa a janela anual. **Se nada atingir o gatilho, o passo termina aqui — sem proposta, sem barulho.**

### Passo 3 — Pontuar, deduplicar e ordenar

```bash
python3 scripts/score_proposal.py --patterns /tmp/padroes.json --templates templates/ \
  --state-dir ~/workspace/workspace-suggester-state --out /tmp/propostas.json
```

O script faz, nesta ordem: (1) calcula a confiança de cada padrão; (2) descarta o que ficou abaixo de 0,6; (3) **deduplica** contra os espaços que já existem (lista em `<state-dir>/spaces.json` — se um espaço já cobre ≥ 70% dos tópicos do template, a proposta vira "melhorar o existente" em vez de "criar novo"); (4) respeita cooldowns e o limite de 1 sugestão ativa; (5) ordena por esforço × ganho. A saída é a lista de propostas com título, porquê, evidência, confiança e template.

### Passo 4 — Montar a proposta (com preview)

```bash
python3 scripts/generate_preview.py --proposal /tmp/propostas.json --index 0 --templates templates/
```

A proposta tem sempre: título ("Vi que você pergunta sobre chuva todo dia. Quer um painel de clima?"), porquê ("Você perguntou 5x nos últimos 14 dias, sempre por volta das 7h"), evidência (as perguntas exatas — só o usuário vê), preview do espaço (widgets e fontes) e as ações **[Aceitar] [Editar] [Adiar 7d] [Dispensar]**. O formato exato está em `examples/proposta-exemplo.md` — use-o como modelo, não invente outro.

### Passo 5 — Apresentar no lote semanal (não interromper)

Ajuda certa na hora errada destrói a confiança — por isso as propostas **não interrompem**: elas se juntam e são apresentadas de uma vez, no lote semanal.

```bash
python3 scripts/weekly_batch.py --proposals /tmp/propostas.json \
  --state-dir ~/workspace/workspace-suggester-state --out /tmp/lote-semanal.md
```

O lote ordena por esforço × ganho e ativa **no máximo 1 sugestão por vez**. A apresentação usa o mecanismo de sugestões do **Painel dos Jarvis** (que já existe) — não crie um canal novo. No Hermes, a apresentação vai pela Central de Operações + Telegram (ver `references/mvp-fases.md`).

### Passo 6 — Registrar o feedback

Quando a pessoa responder, registre — o feedback é o que faz a skill aprender:

```bash
python3 scripts/feedback.py aceitar --proposal-id <id> --state-dir ~/workspace/workspace-suggester-state
python3 scripts/feedback.py adiar --proposal-id <id> --days 7 --state-dir ~/workspace/workspace-suggester-state
python3 scripts/feedback.py dispensar --proposal-id <id> --state-dir ~/workspace/workspace-suggester-state
python3 scripts/feedback.py editar --proposal-id <id> --note "trocar Open-Meteo por ..." --state-dir ~/workspace/workspace-suggester-state
```

- **Aceitar** → o espaço é criado (ou melhorado) e entra na lista de espaços existentes (dedup futuro); a aceitação reforça o peso do padrão.
- **Editar** → o ajuste vira "memória de correção" (widget preferido, API preferida) e a proposta é regenerada.
- **Adiar** → reagenda com cooldown de 7 dias.
- **Dispensar** → marca o padrão como ruído ignorado e baixa a confiança de padrões parecidos; 3 dispensas do mesmo padrão = pausa de 30 dias.
- **Ignorar (sem resposta em 48h)** → conta como ruído fraco, sem penalidade forte.

**Comandos de Telegram no Hermes (`@UltronDois_bot`):** o Ultron não tem roteador de comandos — quando o Marcus manda uma destas mensagens no Telegram, o agente lê esta skill e executa o feedback da proposta ativa. Sem `<id>`, usa a ativa em `<state-dir>/active.json`:

```bash
/ws-accept          # = feedback.py aceitar   → gera o espaço em ~/.hermes/workspaces/<id>.md e limpa a ativa
/ws-dismiss         # = feedback.py dispensar → registra a dispensa (3x do mesmo padrão = pausa de 30 dias)
/ws-snooze [N]d     # = feedback.py adiar --days N (padrão 7 quando não diz o N)
/ws-accept <id>     # aceita uma proposta específica, quando houver mais de uma na fila
```

Estado no Hermes: `<state-dir>` = `~/.hermes/skills/workspace-suggester/state`. No aceite, além de rodar `feedback.py aceitar`, escreva o espaço gerado em `~/.hermes/workspaces/<id>.md` (saída de `generate_preview.py` + template). Nunca aceite ou dispense sem ler a proposta ativa primeiro; se não houver proposta ativa, responda que não há sugestão pendente. Sem `--template`/`--pattern-key`, o `feedback.py` resolve sozinho a partir da proposta ativa em `active.json` — o aceite alimenta o dedup mesmo sem os flags.

### Passo 7 — Aprender (local, sem sair da máquina)

Preferências (widget favorito, API preferida, horário de alerta) ficam em `<state-dir>/preferences.json` — só local. Nada do feedback sai da máquina do usuário. Revise os thresholds quando o feedback mostrar erro sistemático (muitas dispensas = threshold alto demais; muitas propostas ignoradas = lote semanal no horário errado).

## Templates e biblioteca

Os templates moram em `templates/` (um YAML por template). A biblioteca nasce de dois catálogos — o da comunidade e os espaços do Marcus como modelos (detalhes em `references/templates.md`):

| Template | Quando sugere | Fonte de dados | Ganho/mês | Esforço |
|---|---|---|---|---|
| `clima-chuva.yaml` | "vai chover?" 3+ vezes | Open-Meteo (grátis, sem chave) | 60 min | 20 min |
| `contas-casa.yaml` | Light/Águas do Rio/telefone 2+ vezes | Infosimples (RPA; **verificar antes de usar** — rota de pesquisa, não confirmada) | 45 min | 40 min |
| `financas.yaml` | Finanças 3+ vezes | Planilha existente / Belvo (opcional) | 60 min | 30 min |
| `transporte-rj.yaml` | SuperVia/Metrô/BRT 3+ vezes | Horários e alertas (verificar) | 40 min | 25 min |
| `saude.yaml` | Saúde 3+ vezes | Health Connect | 30 min | 20 min |
| `rotina-igreja-condominio.yaml` | Condomínio/igreja 3+ vezes | Calendário | 40 min | 25 min |
| `email-triagem.yaml` | E-mail 3+ vezes | Conectores existentes (Gmail/Zimbra) | 50 min | 30 min |
| `documentos-estudos.yaml` | Documentos/estudos 3+ vezes | PDFs e arquivos locais | 30 min | 20 min |
| `espaco-do-dia.yaml` | Vários blocos juntos (clima+agenda+contas+notícias) | Composição dos blocos acima | 90 min | 45 min |

**Ajuste da junção:** o template de rotina/condomínio/igreja **compõe o espaço do dia** — não é um espaço separado. E **não existe RSS do BONO** (era hipotético; foi removido do desenho) — o template de documentos usa PDFs e arquivos locais, nunca um feed inventado.

## Verificar antes de entregar

1. **Rode o smoke test antes de apresentar qualquer proposta nova:** `detect_patterns.py` + `score_proposal.py` com os sinais reais e confira que a confiança calculada bate com a fórmula (base 0,5 + extras, teto 0,95) e que o dedup marcou "melhorar" quando o espaço já existe.
2. **Confira o preview:** gere com `generate_preview.py` e leia — título, porquê, evidência e ações têm que estar certos; evidência mostra as perguntas exatas, sem inventar nenhuma.
3. **Confira o lote:** `weekly_batch.py` ativa no máximo 1 sugestão; se já houver 1 ativa, o lote espera.
4. **Validação mecânica:** `python3 ../skill-creator/scripts/quick_validate.py .` dentro da pasta da skill — tem que dar "Skill is valid!".
5. **Nunca apresente uma proposta sem conferir o estado:** cooldowns, sugestão ativa e lista de espaços existentes têm que estar lidos do `<state-dir>` — não assuma de memória.

## O que NUNCA fazer

- **Nunca criar um espaço sem aceite explícito da pessoa** — a skill sugere; quem cria é a pessoa (ou o agente, depois do aceite).
- **Nunca guardar senha, token ou credencial** — nem no estado, nem nos logs, nem nos templates. A pessoa entra com as credenciais no serviço (Infosimples, banco, etc.).
- **Nunca propor o que já existe sem antes propor melhorar o existente.**
- **Nunca propor com confiança abaixo de 0,6, nem com 1 sugestão ativa pendente.**
- **Nunca interromper na hora** — proposta vai para o lote semanal, não para o meio da conversa.
- **Nunca inventar fonte de dados** — o RSS do BONO não existe; rotas de API marcadas "verificar" só entram depois de confirmadas.
- **Nunca ler chaves, segredos ou dados privados** — nem `.env`, nem `~/.ssh`, nem `~/.aws`, nem credenciais embutidas.
- **Nunca enviar sinal, proposta ou feedback para fora da máquina do usuário** — percepção e aprendizado são locais.
- **Nunca instalar no Hermes sem a decisão do Marcus.** Publicação no repositório: aprovada por ele em 11/12/2026 (versão integral, para os colegas de trabalho).

## Erros comuns

- **Propor clima para quem já tem Tempo e Notícias** — faltou ler `spaces.json` antes de pontuar. Corrija: o dedup roda sempre no passo 3, antes de qualquer proposta.
- **Confiança 1,0** — o teto é 0,95; 1,0 significa que a fórmula foi aplicada errado (provavelmente somou o bônus de recência duas vezes).
- **Sugestão ativa duplicada** — o lote ativou uma segunda proposta enquanto a primeira aguardava. Corrija: `weekly_batch.py` lê `active.json` e trava se houver 1 ativa.
- **Template de contas pedindo senha na skill** — a credencial nunca entra no estado nem no template; o template só diz *como* chamar a API e onde a pessoa digita a senha (na UI do serviço).
- **Proposta sem evidência** — "vi que você pergunta sobre chuva" sem listar as perguntas. Sem evidência, a pessoa não confia; regenere com `generate_preview.py`.
- **Lote semanal no horário de silêncio** — sugestões só vão das 06:30 às 21:30; fora disso, o lote espera.

## Fechamento

Ao terminar, responda em pt-BR, curto: o que foi detectado, qual espaço foi sugerido (ou melhorado), com qual confiança e por quê, e o que falta (aceite da pessoa). Nunca recapitule os passos.

## Decisões registradas

1. **10/12/2026 — Criação v1.0 (rascunho no Muse).** Desenho juntado validado pelo Marcus em 09/12/2026. A skill mora no Muse; a instalação no Hermes (MVP fases 1–6) depende de decisão separada dele. Nada publicado no SUPER-JARVIS.
2. **10/12/2026 — 3 camadas, não só chat.** Região (Rio/Penha) e apps que a pessoa já usa são fontes de percepção independentes do chat — decisão do desenho juntado, não do Hermes (que só via o chat).
3. **10/12/2026 — Dedup antes de propor.** Espaço que já existe vira "melhorar o existente", nunca "criar outro". Lista de espaços do usuário lida do estado, não assumida.
4. **10/12/2026 — Lote semanal, não interrupção.** Uma proposta por vez, apresentada no lote da semana via Painel dos Jarvis. Base: a literatura da pesquisa profunda (ajuda certa na hora errada destrói a confiança).
5. **10/12/2026 — RSS do BONO fora.** Hipotético, não existe — removido do desenho juntado. O template de documentos usa PDFs e arquivos locais.
6. **10/12/2026 — Template de rotina compõe o espaço do dia.** O Template D do Hermes (Rotina/Condomínio/Igreja) não é espaço separado; seus blocos entram no espaço do dia.
7. **10/12/2026 — Rotas de API de contas marcadas "verificar".** Infosimples, HathData e API oficial da Light vieram da pesquisa do Hermes como rotas encontradas, não confirmadas — a skill marca e só usa depois de verificação.
8. **10/12/2026 — Números de ganho/esforço são estimativas iniciais.** Servem para ordenar o lote; o feedback real calibra. Não são medições.
9. **10/12/2026 — Sem documento/planilha como saída.** A skill produz proposta (texto) e espaço (via ferramenta de artefato); o padrão mínimo de documento não se aplica à saída dela.

## Padrão mínimo de documento

Esta skill **não produz documento nem planilha** — a saída dela é a proposta (texto no chat/Painel) e o espaço (construído pela ferramenta de artefato, que tem a própria verificação). Se um dia a skill passar a gerar documento ou planilha, o padrão mínimo passa a valer integralmente: título, caixa padronizada, fórmulas `.xlsx` com vírgula (nunca `;`, que dá Erro:508 no LibreOffice), totais presentes e conferidos por recálculo antes de entregar. Gerar ≠ entregar; conferir ≠ opcional.
