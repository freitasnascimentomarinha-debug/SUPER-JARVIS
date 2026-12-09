---
name: obsidian-note-formatter
allowed-tools: Read, Write, env
description: Formatar saídas de pesquisa e estudo do agente de pesquisa para o Obsidian, injetando frontmatter com título, data, fonte, tags e links wiki, gravando na área de staging para o agente principal importar no cofre, sem nunca escrever no espelho nem no cofre.
---

> **Baseline do SkillSpector:** os achados aceitos desta skill estão documentados com o motivo no arquivo de baseline que acompanha a skill; re-escanear passando o baseline ao scanner para ver só achados novos.

# Obsidian Note Formatter — Agente → Obsidian

Skill leve (**stdio, stdlib-only, sem rede, sem modelo pesado**) que pega as
saídas de pesquisa/estudo do agente de pesquisa no `outbox/` da VM, injeta frontmatter
Obsidian e grava numa área de **staging** — de onde o agente principal importa para o
cofre de notas. Resolve o problema do "espelho só-leitura": as notas saem
prontas para importar, sem o agente de pesquisa tocar no cofre nem no espelho.

## Quando usar (e quando NÃO usar)

| Situação | Usar `obsidian-note-formatter`? | O que fazer |
|---|---|---|
| Após gerar `pesquisa-dia-*.md` ou `estudo-*.md` no outbox | **Sim** | Rodar o formatador (lote ou arquivo único) e conferir a saída no staging |
| Outro `.md` do outbox que deva virar nota do cofre | **Sim** | Tipo `outros`; frontmatter mínimo (título, data, fonte, tag `agente`) |
| Arquivo `urgent-*.md` (alerta do ops_feed) | **Não** | Alerta não é nota: nunca formatar nem levar ao cofre |
| Arquivo que já tem `formatted_by: obsidian-note-formatter` | **Não** | Já formatado: pular (ver "Como evitar duplicatas") |
| Ler ou escrever no espelho `~/espelho/` | **Não** | Espelho é **só-leitura**; o formatador nunca escreve lá |
| Escrever direto no cofre de notas | **Não** | O agente de pesquisa **nunca** escreve no cofre; só o agente principal importa do staging |

## Arquivos que ela processa

Fonte: `~/outbox/` (topo do diretório; sem recursão).

| Padrão | Tipo (`type`) | Tags | Título/data |
|---|---|---|---|
| `pesquisa-dia-AAAA-MM-DD-HHMM.md` | `pesquisa` | `pesquisa`, `agente` | H1 do arquivo; data e hora do nome |
| `resumo-pesquisa-dia-*.md` | `pesquisa` | `pesquisa`, `resumo`, `agente` | H1 do arquivo; data do nome |
| `estudo-*.md` | `estudo` | `estudo`, `agente` | H1 do arquivo; data do nome ou do H1 |
| Qualquer outro `*.md` do outbox | `outros` | `agente` | H1 do arquivo; data de modificação do arquivo |
| `urgent-*.md`, não-`.md`, já formatados | — (ignorado) | — | — |

Regras de extração:

1. **Título:** primeiro H1 (`# ...`) do corpo, sem a marcação. Sem H1,
   usa o nome do arquivo sem extensão, com `-`/`_` trocados por espaço.
2. **Data:** do nome do arquivo (`AAAA-MM-DD`) quando houver; senão, do
   primeiro `AAAA-MM-DD` do H1; senão, da data de modificação do arquivo.
3. **Fonte (`source`):** `agente-pesquisa-dia`, `agente-estudo` ou
   `agente-outbox`, conforme o padrão acima.
4. **Links wiki (`related:`):** varredura do corpo por tópicos conhecidos
   (tabela em `references/frontmatter-schema.md`: Anthropic,
   Claude, Antigravity, Codex, Obsidian, Skills, OpenRouter, Oracle
   Cloud, agente de pesquisa, etc.). Só entra o tópico que **aparece de fato** no
   corpo; no máximo 8, por relevância (mais citado primeiro; empate em
   ordem alfabética). Sem tópico óbvio, o campo
   fica vazio (`related: []`) — nunca inventar link.
5. **Corpo original:** preservado **byte a byte**. O formatador só
   **adiciona** frontmatter no topo e, quando houver `related`, uma seção
   `## Links relacionados` no fim com os `[[links]]`. Nada no meio do
   corpo é editado, reordenado ou resumido.

## Frontmatter injetado

```yaml
---
title: "Pesquisa do Dia — 2026-12-09 11:00"
date: 2026-12-09
source: agente-pesquisa-dia
type: pesquisa
tags:
  - pesquisa
  - agente
related:
  - Anthropic
  - Anthropic
  - Skills
formatted_by: obsidian-note-formatter
formatted_at: 2026-12-09T17:50:00-03:00
original_file: pesquisa-dia-2026-12-09-1100.md
---
```

Esquema completo dos campos, regras de citação YAML e exemplos por tipo:
`references/frontmatter-schema.md`.

## Onde grava a saída (staging)

```
~/obsidian-staging/
├── pesquisa/
│   └── pesquisa-dia-2026-12-09-1100.md   # mesmo nome do original
├── estudo/
│   └── estudo-exemplo-2026-12-07.md
├── outros/
│   └── <arquivo>.md
└── .formatted.json                        # registro dos já processados
```

- O nome do arquivo de saída é **sempre igual** ao original (nunca
  renomeia, nunca sobrescreve o original no outbox).
- O agente principal importa do staging para o cofre
  (`~/cofre/`, na VM do agente principal): copia o `.md` para a
  pasta certa do cofre e confere o frontmatter. Contrato de importação e
  layout do staging: `references/staging-layout.md`.
- O agente de pesquisa **nunca** apaga arquivos do staging sozinho; limpeza só por
  decisão do agente principal.

## Como evitar duplicatas

Duas travas, independentes (basta uma para pular):

1. **Marcador no frontmatter:** se o arquivo de origem já contém
   `formatted_by: obsidian-note-formatter`, o formatador pula
   (`SKIP already-formatted`). É o mesmo marcador que o script grava na
   saída — formatar a saída de novo é impossível por construção.
2. **Registro `.formatted.json`:** no staging, um JSON com um registro por
   arquivo processado: `sha256` do original, arquivo de saída e
   `formatted_at`. Se o `sha256` do original já está no registro, o
   formatador pula (`SKIP already-processed`), mesmo que o marcador tenha
   sido removido. Se o original **mudou** (novo `sha256`), formata de novo
   e grava a saída como `<nome>-<AAAAMMDD-HHMM>.md` (nunca sobrescreve a
   versão anterior).

## Como rodar

Script: `scripts/format_note.py` — **Python 3 stdlib-only** (sem PyYAML,
sem dependências, sem rede). Roda na VM do agente de pesquisa (1 GB RAM) sem pesar.

```bash
# Um arquivo (origem nunca é alterada; saída vai para o staging)
python3 scripts/format_note.py ~/outbox/pesquisa-dia-2026-12-09-1100.md

# Lote: todo o outbox (pula urgent-*, não-.md e já formatados)
python3 scripts/format_note.py --batch

# Só mostrar o que seria feito, sem gravar nada
python3 scripts/format_note.py --batch --dry-run

# Testar fora da VM (staging em outro lugar)
python3 scripts/format_note.py <arquivo.md> --out-dir /tmp/staging-teste
```

Saída do script (uma linha por arquivo): `OK`, `SKIP <motivo>` ou
`FAIL <erro>`, com caminho de origem e de destino. Em lote, fecha com
`resumo: N ok, M pulados, K falhas`. `FAIL` nunca apaga nem altera o
original: o original no outbox fica intacto para tentar de novo.

## Verificação antes de avisar o agente principal

1. O arquivo de saída existe no staging, no subdiretório do tipo certo.
2. O frontmatter abre e fecha com `---` e parseia como YAML válido
   (campos `title`, `date`, `source`, `type`, `tags`,
   `formatted_by: obsidian-note-formatter`).
3. O corpo original está intacto dentro da saída (comparar com o original:
   todo o corpo aparece, byte a byte, entre o frontmatter e a seção final).
4. O registro `.formatted.json` tem a entrada do arquivo (com `sha256`).
5. Rodar 2x seguidas: a 2ª rodada tem que dar `SKIP` em tudo (idempotência).

## Travas de segurança obrigatórias

- **Nunca** escrever em `~/espelho/` (espelho só-leitura) nem no
  cofre de notas (`~/cofre/` fica na VM do agente principal).
- **Nunca** modificar, mover ou apagar o arquivo original no outbox.
- **Nunca** colocar credenciais, senhas, chaves, NIP ou dado privado nos
  arquivos da skill, no frontmatter ou nas notas geradas. Se o original
  contiver dado sensível, o formatador não o remove — avisar o agente principal e
  **não** importar a nota.
- **Nunca** criar agentes custom no Antigravity (queimam 4x a cota).
- **Nunca** pedir ao agente de pesquisa para reproduzir arquivo grande pela ponte
  (transporte de arquivo é `scp` byte-exato; a ponte serve para verificar).
- **Nunca** inventar título, data, fonte ou link wiki: sem H1, usa o nome
  do arquivo; sem tópico no corpo, `related: []`.
- Sem rede, sem escrita fora do staging (só o registro `.formatted.json`,
  dentro do próprio staging).
