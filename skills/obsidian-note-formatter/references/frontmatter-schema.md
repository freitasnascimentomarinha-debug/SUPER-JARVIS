# Esquema do frontmatter injetado

## Campos (todos no topo do arquivo, entre `---` e `---`)

| Campo | Tipo | Obrigatório | Origem / regra |
|---|---|---|---|
| `title` | string | Sim | Primeiro H1 do corpo, sem a marcação `#`. Sem H1, nome do arquivo sem extensão, com `-`/`_` virando espaço. Sempre citado com aspas duplas se contiver `:`, `#` ou começar com caractere especial (o script cita sozinho). |
| `date` | `AAAA-MM-DD` | Sim | Do nome do arquivo quando houver data; senão, do primeiro `AAAA-MM-DD` do H1; senão, da data de modificação do arquivo. |
| `source` | string | Sim | `agente-pesquisa-dia`, `agente-estudo` ou `agente-outbox` (ver tabela de padrões no `SKILL.md`). |
| `type` | enum | Sim | `pesquisa`, `estudo` ou `outros`. |
| `tags` | lista | Sim | Por tipo: `pesquisa` → `[pesquisa, agente]`; `resumo-pesquisa-dia` → `[pesquisa, resumo, agente]`; `estudo` → `[estudo, agente]`; `outros` → `[agente]`. Em YAML, lista com `- ` por linha (sem `#` — o Obsidian entende a lista como tags). |
| `related` | lista | Sim | Nomes de páginas wiki detectadas no corpo (tabela abaixo). Vazio vira `related: []`. Nunca inventar: só entra o tópico que aparece de fato no corpo. |
| `formatted_by` | string | Sim | Sempre `obsidian-note-formatter`. É o marcador anti-duplicata: arquivo com esse campo é pulado. |
| `formatted_at` | ISO-8601 `-03:00` | Sim | Data-hora da formatação, ex.: `2026-12-09T17:50:00-03:00`. |
| `original_file` | string | Sim | Nome exato do arquivo de origem no outbox, ex.: `pesquisa-dia-2026-12-09-1100.md`. |

## Tópicos → páginas wiki (`related`)

Detecção por palavra inteira, sem diferenciar maiúsculas/minúsculas, no
corpo da nota. Máximo 8, por relevância (mais citado primeiro; empate em
ordem alfabética).

| Termo no corpo | Página wiki |
|---|---|
| anthropic | Anthropic |
| claude | Claude |
| antigravity | Antigravity |
| codex | Codex |
| deepseek | DeepSeek |
| obsidian | Obsidian |
| skills | Skills |
| openrouter | OpenRouter |
| oracle | Oracle Cloud |
| whatsapp | WhatsApp |
| telegram | Telegram |
| nemotron | Nemotron |
| nvidia | NVIDIA |

A lista vive no script (`TOPIC_LINKS` em `scripts/format_note.py`).
Para acrescentar um tópico: adicionar uma linha no dicionário e nesta
tabela, na mesma mudança.

## Seção final `## Links relacionados`

Quando `related` não está vazio, o script acrescenta no fim do arquivo:

```markdown
## Links relacionados
- [[Anthropic]]
- [[Skills]]
```

É a única adição ao corpo além do frontmatter. Se o corpo já contiver
uma seção `## Links relacionados`, o script não duplica — nesse caso ele
só injeta o frontmatter (o `related:` do frontmatter continua valendo).

## Exemplos

### Pesquisa do dia

```yaml
---
title: "Pesquisa do Dia — 2026-12-09 11:00 (Rodada da Manhã)"
date: 2026-12-09
source: agente-pesquisa-dia
type: pesquisa
tags:
  - pesquisa
  - agente
related:
  - Anthropic
  - Claude
  - Anthropic
  - Skills
formatted_by: obsidian-note-formatter
formatted_at: 2026-12-09T17:50:00-03:00
original_file: pesquisa-dia-2026-12-09-1100.md
---
```

### Estudo

```yaml
---
title: "Estudo 3 — Modelos de linguagem (exemplo)"
date: 2026-12-07
source: agente-estudo
type: estudo
tags:
  - estudo
  - agente
related:
  - Anthropic
  - Claude
  - Anthropic
formatted_by: obsidian-note-formatter
formatted_at: 2026-12-07T18:00:00-03:00
original_file: estudo-exemplo-2026-12-07.md
---
```

### Outro arquivo do outbox (sem tópico óbvio)

```yaml
---
title: "Anotacao solta"
date: 2026-12-09
source: agente-outbox
type: outros
tags:
  - agente
related: []
formatted_by: obsidian-note-formatter
formatted_at: 2026-12-09T17:50:00-03:00
original_file: anotacao-solta.md
---
```

## Regras de citação YAML

O script cita valores com aspas duplas quando necessário (dois-pontos,
`#`, colchetes, início com `-`/`?`/`:`, valor parecido com número ou
booleano, espaço no início/fim). Título com `:` — caso comum
("Pesquisa do Dia — 2026-12-09 11:00") — sai citado automaticamente.
Nunca escrever frontmatter à mão sem conferir que ele parseia
(`python3 -c "import yaml; yaml.safe_load(...)"`).
