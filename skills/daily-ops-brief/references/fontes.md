# Fontes do brief — como ler cada uma

## 1. Boletim — só via notas de estudo no cofre (NUNCA login)

- **Onde:** pasta configurada com `--bulletin-dir` (ex.: `~/cofre/boletim/`),
  arquivos que casem com `--bulletin-glob` (padrão: `*.md`).
- **Como:** pegar a nota com a maior data de modificação; o título (primeiro
  H1) e até 3 bullets do corpo vão para o brief.
- **PROIBIDO:** fazer login na fonte do boletim. O agente que gera o brief
  não tem credenciais dessa fonte e nunca deve tê-las. Se a nota do dia
  ainda não existir no cofre, o brief diz qual é a última arquivada.
- **Se não configurado:** a seção do boletim diz que não foi configurado e
  o brief segue sem ela.

## 2. E-mail — Gmail (Gmail-only)

- **Como:** o agente principal (ou a skill de Google Workspace) coleta os
  não lidos das últimas 24h (máx. 5: remetente + assunto) e entrega como
  JSON (`--email-json`). Exige OAuth já autorizado — **nunca** verificar o
  conteúdo do token, só se o comando funciona.
- **Gmail-only:** esta skill não usa IMAP nem outro cliente de e-mail. Se o
  Gmail falhar, a seção fica vazia e o brief segue.
- **Regra:** o brief só lê. Nunca enviar, responder, encaminhar ou marcar
  como lido.
- **Se não coletado:** seção de e-mail vazia + `FALHOU` em `Fontes`, e o
  brief segue.

## 3. Calendário — Google Agenda

- O agente principal coleta os eventos de hoje (e amanhã, só se houver
  conflito ou preparo) e entrega como JSON (`--calendar-json`).
- **Se não coletado:** seção vazia + `FALHOU` em `Fontes`, e o brief segue.

## 4. Notas recentes do cofre — só leitura

- `--vault` — arquivos `.md` modificados nas últimas 24h (máx. 5, título +
  1 linha). Nunca escrever no cofre.
- Notas que sempre valem checar: as listas de pendências configuradas e a
  pasta de boletim (a mais recente).

## 5. Pendências — listas configuráveis

- Cada lista é um arquivo `.md` com seção `## Pendências`, passado com
  `--pending "Rótulo:caminho"` (repetível). Ex.: `--pending "Casa:~/cofre/casa.md"`.
- Datas nos próximos 14 dias citadas nessas notas entram no brief com a
  data; as dos próximos 7 dias vão também para `Precisa da sua ação`.
- **Como escrever as suas listas:** um arquivo por área da sua vida
  (ex.: Casa, Trabalho, Comunidade, Família), cada um com uma seção
  `## Pendências` em bullets curtos, um por linha, começando com o verbo
  da ação quando houver ("Enviar…", "Confirmar…", "Pagar…").

## 6. Resumo da noite (opcional)

- Se houver um script de digest das saídas dos crons da madrugada, rodar
  para incluir o que foi produzido de noite. Se não houver nada novo ou o
  script falhar, pular sem drama.

## Dedup

- O padrão de marca d'água (watermark): registrar o que já foi visto e só
  reportar o novo. O brief aplica o mesmo padrão no estado
  `<state-dir>/last-brief.json` (atualizado por `scripts/build_brief.py`):
  última data, fontes e status. Item já briefado não volta no dia
  seguinte, salvo pendência em aberto ou evento de hoje.
