# Biblioteca de templates — de onde vêm os tipos de espaço

A skill não inventa os tipos de espaço do zero: ela aprende com dois catálogos.
Quando um padrão é detectado, ela escolhe o template mais próximo — primeiro
na biblioteca abaixo, depois no catálogo da comunidade.

## 1. Os 9 templates da skill (em `templates/`)

| Template | Quando sugere | Fonte de dados | Ganho/mês | Esforço |
|---|---|---|---|---|
| `clima-chuva.yaml` | "vai chover?" 3+ vezes | Open-Meteo (grátis, sem chave) | 60 min | 20 min |
| `contas-casa.yaml` | Light/Águas do Rio/telefone 2+ vezes | Infosimples (**verificar** — rota de pesquisa) | 45 min | 40 min |
| `financas.yaml` | Finanças 3+ vezes | Planilha existente / Belvo (opcional) | 60 min | 30 min |
| `transporte-rj.yaml` | SuperVia/Metrô/BRT 3+ vezes | Horários e alertas (verificar) | 40 min | 25 min |
| `saude.yaml` | Saúde 3+ vezes | Health Connect | 30 min | 20 min |
| `rotina-igreja-condominio.yaml` | Condomínio/igreja 3+ vezes | Calendário | 40 min | 25 min |
| `email-triagem.yaml` | E-mail 3+ vezes | Conectores existentes (Gmail/e-mail) | 50 min | 30 min |
| `documentos-estudos.yaml` | Documentos/estudos 3+ vezes | PDFs e arquivos locais | 30 min | 20 min |
| `espaco-do-dia.yaml` | Vários blocos juntos / sazonal | Composição dos blocos acima | 90 min | 45 min |

Os números de ganho/esforço são **estimativas iniciais** para ordenar o lote
semanal (prioridade = ganho ÷ esforço). O feedback real calibra — não são
medições. Ajuste da junção: o template de rotina **compõe o espaço do dia**,
não é espaço separado; e **não existe RSS de boletim** (era hipotético).

## 2. A lista — aplicativo que a pessoa usa hoje → espaço no Muse

| Coisa | App que ela usa hoje | Espaço no Muse | Fonte de dados |
|---|---|---|---|
| Clima e chuva | app de tempo | Painel de clima | Open-Meteo (grátis, sem chave) |
| Finanças | app do banco / app de finanças | Finanças **(já existe!)** | Planilha, Belvo |
| Notícias | app de notícias | Notícias **(já existe no Tempo e Notícias)** | Feeds de notícias |
| Contas de luz/água/telefone | site/app da Light, Águas do Rio, operadora | Contas da casa | Infosimples |
| Agenda | Google Agenda | Calendário **(já existe!)** | Google Calendar |
| Transporte | SuperVia, MetrôRio, BRT | Transporte RJ | Horários e alertas |
| Saúde | Apple Health | Saúde | Health Connect |
| Compras e listas | app de mercado | Lista de compras | — |
| Igreja e condomínio | grupos de WhatsApp | Rotina (em parte já existe) | Calendário |
| E-mail | e-mail / Gmail | Triagem de e-mail | — |
| Documentos e estudos | boletins, PDFs | Estudos / boletins | — |

## 3. Catálogo da comunidade (Meta Espaços, lançamento 06/11/2026)

Os tipos que a comunidade já provou que funcionam — o cardápio de onde a
skill tira novos templates quando o padrão não casa com nenhum dos 9 acima:

- **Rastreadores** — shopping (presentes, listas de desejo, Marketplace), música (lançamentos e shows), pedidos de loja (pedidos, mensagens, envios), cotações, lista de restaurantes.
- **Planejadores** — viagem (voos, hotel, reservas, roteiro), casamento (RSVP, fornecedores, tarefas), escola (eventos dos filhos), clientes de freelancer (projetos, prazos, faturas), estúdio de podcast (ideias, pesquisa, roteiros).
- **Rotina e diversão** — jogo diário de palavras, trivia, jogo de churrasco, painel de controle da casa, quadro de revisão da manhã/noite (tarefas + calendário).
- **Padrão "revisão do dia"** (comunidade, Zenn): uma tela central de manhã e à noite com o estado do dia — tarefas e calendário — e só o resumo chega no chat.

## 4. Os 5 espaços do Marcus (catálogo local — modelos e dedup)

1. **Finanças** — painel de finanças da família (renda, faturas, dívidas, contas, alertas).
2. **Calendário** — compromissos da semana, aniversários e tarefas do Asana.
3. **Tempo e Notícias** — clima e notícias da Penha, RJ.
4. **Pendências** — lista de tarefas vindas do WhatsApp e do e-mail.
5. **Painel dos Jarvis** — painel do trabalho do Jarvis, com tarefas e sugestões.

**Como a skill usa os dois catálogos:**
- O catálogo da **comunidade** é o cardápio de tipos: quando um padrão é detectado, a skill escolhe o tipo comunitário mais próximo (ex.: detectou "viagem" → sugere o planejador de viagem).
- Os espaços do **Marcus** são o catálogo local: a skill aprende com eles o que já existe (**deduplicação**) e usa eles como modelo — o Tempo e Notícias dele, por exemplo, vira o template de "clima + notícias" para qualquer pessoa da região.
- Os espaços dele também mostram o que a skill **não** precisa propor de novo: Finanças, Calendário e Tempo e Notícias já existem; Pendências e Painel dos Jarvis também.

## 5. Regras de dedup (o que o `score_proposal.py` aplica)

1. Antes de propor, ler `<state-dir>/spaces.json` (nome + tópicos de cada espaço existente).
2. Se um espaço já cobre ≥ 70% dos tópicos do template, a proposta vira **"improve"** (melhorar o existente) — nunca "create".
3. A proposta "improve" diz o que melhorar (ex.: "o Finanças já existe; sugiro adicionar o alerta de vencimento do cartão").
4. Espaço aceito entra em `spaces.json` — o dedup do futuro conta com ele.
5. Se a pessoa dispensar a melhoria 3x, o template entra em pausa de 30 dias como qualquer padrão.
