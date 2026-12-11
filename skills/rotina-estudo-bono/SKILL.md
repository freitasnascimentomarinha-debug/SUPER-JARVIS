---
name: "rotina-estudo-bono"
description: "Rotina diária de estudo do BONO (Boletim de Ordens e Notícias da Marinha): ler a edição do dia + uma edição antiga em backfill, arquivar a nota de estudo no cofre Obsidian e atualizar o controle de edições lidas. Login com NIP + data de nascimento + CAPTCHA, sem armazenar credenciais."
---

# Rotina diária de estudo do BONO

> **v1 — instalada em 07/12/2026 (fábrica de skills, candidata 5 de 5, aprovada
> pelo Marcus — "Instala tudo", 07/12/2026 23:52).**
> Skill de trabalho (COpAb): publicada no repositório SUPER-JARVIS para os colegas de trabalho (decisão do Marcus, 11/12/2026).
> Rotina do Jarvis (Muse): o cron e a leitura são do Jarvis. **Não copiar
> para o Claude.**

Rotina do Marcus (COpAb): ler o Boletim de Ordens e Notícias (BONO) da
Marinha todo dia útil, estudar e arquivar no Obsidian, construindo o
conhecimento da Marinha do Jarvis. Responder em português do Brasil.

## O que a rotina faz (a cada execução)

1. Lê a **edição do BONO do dia** (a mais recente publicada).
2. Lê **UMA edição antiga em backfill** (uma por dia, andando para trás).
3. Escreve uma **nota de estudo no cofre Obsidian** para cada edição lida.
4. Atualiza o **arquivo de controle** marcando a edição como lida.
5. Registra o progresso no **log diário** e avisa o Marcus com um resumo curto.

## Arquivos da rotina (caminhos reais)

| Arquivo | Papel |
|---|---|
| `~/workspace/goals/saber-tudo-da-marinha-bono-e-obsidian/hidden_files/bono-lidos.md` | Controle: o que já foi lido, qual é a próxima edição. **Nunca reler uma edição marcada aqui.** |
| `~/workspace/memoria-marcus/estudos/estudo-bono-AAAA-MM-DD-n<NNN>.md` | Nota de estudo de cada edição lida (cofre Obsidian, cópia local). |
| `~/workspace/goals/saber-tudo-da-marinha-bono-e-obsidian/GOAL.md` | Meta `saber-tudo-da-marinha-bono-e-obsidian` (goal_2b354fbced36): setup e decisões. |
| `~/memory/AAAA-MM-DD.md` | Log diário: registrar o progresso de cada execução. |
| Cron `estudo-diario-bono-obsidian` | Seg–sex, ~08:42 -03. Dispara esta rotina. |

## Passo 1 — Descobrir a próxima edição (ler o controle primeiro)

**Antes de abrir o navegador**, ler `bono-lidos.md` na íntegra.

- **Edição do dia:** a mais recente publicada no site na hora da leitura.
  Se não houver edição nova (fim de semana ou feriado), registrar isso no
  log e seguir só com o backfill.
- **Backfill:** a edição imediatamente anterior à última marcada como lida
  no backfill. Ordem do backfill (decisão do Marcus, 06/12/2026): **primeiro
  todas as de 2026** (da mais recente para a mais antiga), **depois 2025**,
  **depois 2024**. O BONO sai só em dias úteis.
- **Estado em 07/12/2026:** lidas Nº 230 (07/12/2026) e Nº 229 (04/12/2026).
  Próxima do backfill: edição imediatamente anterior à Nº 229 — esperado
  03/12/2026 (quinta-feira), presumivelmente Nº 228.

**Não assumir número de edição nem view ID.** Os view IDs não seguem a
ordem das edições (fato verificado: Nº 230 → `issue/view/638`;
Nº 229 → `issue/view/639` — o ID sobe quando o número desce). Confirmar
número, data e view ID **na lista de edições do site** antes de abrir a
edição. Se a edição esperada não existir ou não estiver acessível, não pular
para outra data por conta própria: registrar e avisar o Marcus.

## Passo 2 — Abrir o BONO no navegador

- Site: https://bono.marinha.mil.br/bono/
- **Navegador Environment 2, perfil default.** (Em 06/12/2026 o
  Environment 1 travou na verificação "Confirme que é humano" da Cloudflare
  em loop; no Environment 2 a página de login abriu de primeira. Se o
  Environment 2 travar igual, trocar de ambiente e tentar de novo; se nenhum
  passar, encerrar e avisar o Marcus.)
- A sessão do login de 06/12/2026 pode ainda estar válida. Se estiver,
  seguir direto para a leitura.

## Passo 3 — Login (sem armazenar credenciais)

O login pede **NIP + data de nascimento + CAPTCHA** (imagem).

- **Os valores de NIP e data de nascimento NÃO são armazenados em lugar
  nenhum.** Não estão em nenhum arquivo, memória ou log — e nunca devem ser
  escritos em nenhum deles.
- **Se a sessão expirou e o site pedir login:** NÃO inventar NIP, data de
  nascimento ou qualquer dado. Avisar o Marcus na conversa pedindo que ele
  passe os dados novamente e **encerrar a execução sem ler nada**.
- O CAPTCHA é resolvido na hora, no navegador, pelo agente que estiver com
  o navegador aberto.
- O login bem-sucedido abre o "BONO do Dia" (a edição mais recente).

## Passo 4 — Ler a edição (só a seção GERAL)

- **Ler SÓ a seção GERAL.** É o que a rotina cobre; as outras seções ficam
  fora.
- Para cada tópico, anotar: órgão, tema, nomes completos, cargos, datas,
  horários, números de portaria/publicação — **exatos, como estão no BONO**.
  Não resumir a ponto de perder o dado; não inventar dado que não está lá.
- Extrair com atenção o que muda na rotina do Marcus (COpAb / Secretaria do
  Vice-Diretor): transmissões/assunções de cargo, revisões de publicações e
  portarias (número, o que muda), mudanças de uniforme, aniversários de OM,
  cursos/estágios e **prazos**. Isso vai para o fechamento do aviso a ele.

## Passo 5 — Escrever a nota de estudo no Obsidian

Para **cada edição lida**, criar um arquivo em
`~/workspace/memoria-marcus/estudos/` com o nome:

```
estudo-bono-AAAA-MM-DD-n<NNN>.md
```

(ex.: `estudo-bono-2026-12-04-n229.md`)

Modelo exato — validado contra a nota real da Nº 229:

```markdown
# Estudo BONO — Nº <NNN>, DD/MM/AAAA

**Fonte:** BONO (Boletim de Ordens e Notícias da Marinha), edição Nº <NNN>, de DD/MM/AAAA — https://bono.marinha.mil.br/bono/issue/view/<ID>. Lida em DD/MM/AAAA (backfill; a edição do dia, Nº <NNN>, de DD/MM/AAAA, já tinha sido lida em DD/MM/AAAA). Só a seção GERAL.
**Verificado por Jarvis:** login com os dados do Marcus; edição confirmada como a imediatamente anterior à Nº <NNN>.

## Tópicos por órgão
- **<Órgão>** — <tema>: <fato com nomes, datas e números exatos>.

## Para o estudo (o que guardar)
- <fato que vale guardar: cargo, norma ou prazo>
- <fato que vale guardar>
- <fato que vale guardar>
```

Regras do formato:
- Título: `# Estudo BONO — Nº <NNN>, DD/MM/AAAA`.
- Linha **Fonte:** sempre com número, data, URL completa com o view ID e a
  data da leitura; indicar se é backfill e qual é a edição do dia já lida.
- `## Tópicos por órgão`: um bullet por órgão, órgão em negrito + tema.
  Exemplos reais da Nº 229: Comandante da Marinha (assunção DGDNTM);
  Comando da Força Aeronaval (duas transmissões de cargo); CAAML (Portaria
  nº 39/CAAML, 2ª Revisão da CAAML-1114, classe "BRAVO-UNO", 10h de controle
  real para CAT classe "CHARLIE"); Adidância Naval na Índia (uniforme Grupo
  Azul a partir de 01/12/2026); Capitania dos Portos de Santa Catarina;
  Capitania Fluvial de Minas Gerais (8º aniversário).
- `## Para o estudo (o que guardar)`: 2 a 4 bullets com os fatos que valem
  guardar (cargos, normas, prazos) — não repetir a seção inteira.
- Não editar MEMORY.md. Não criar nota para edição não lida.

## Passo 6 — Atualizar o arquivo de controle

Em `bono-lidos.md`, acrescentar a edição em "Lidas" e atualizar a linha de
próxima do backfill:

```markdown
- [x] **Nº <NNN> — DD/MM/AAAA** (issue/view/<ID>) — lida em DD/MM/AAAA (backfill). Resumo no cofre Obsidian: estudos/estudo-bono-AAAA-MM-DD-n<NNN>.md.
- [ ] *(próxima do backfill: edição imediatamente anterior à Nº <NNN>)*
```

- Para a edição do dia, a linha é a mesma, sem "(backfill)" — e com o
  destino real do resumo (cofre Obsidian ou log diário, conforme onde ficou).
- **Exceção registrada:** o resumo da Nº 230 ficou no log diário
  `~/memory/2026-12-06.md`, não no cofre. Não duplicar retroativamente sem
  o Marcus pedir.
- Conferir depois de escrever: a edição marcada tem nota correspondente
  (arquivo existe, número/data/view ID batem) e a próxima do backfill é a
  edição imediatamente anterior à última lida.

## Passo 7 — Registrar e avisar

1. Registrar o progresso no log diário `~/memory/AAAA-MM-DD.md` (edições
   lidas, números e datas, 2 ou 3 destaques).
2. Avisar o Marcus na conversa com um resumo curto do que foi lido (número e
   data da edição + 2 ou 3 destaques). **Se nada novo foi lido, ficar em
   silêncio.**

## O que fazer quando algo dá errado

| Situação | O que fazer |
|---|---|
| Sessão expirou, site pede login | Não inventar dados. Pedir os dados ao Marcus e **encerrar sem ler nada**. |
| Cloudflare trava em loop ("Confirme que é humano") | Trocar de ambiente de navegador (Environment 1 ↔ 2). Se nenhum passar, encerrar e avisar. |
| Não há edição nova no dia | Registrar no log e seguir só com o backfill. |
| Edição esperada do backfill não existe / não abre | Não pular para outra data. Registrar no log, avisar o Marcus; a próxima execução tenta a mesma regra. |
| Site fora do ar | Registrar no log, avisar o Marcus, encerrar. Tentar de novo só na próxima execução do cron. |
| Edição já marcada como lida aparece como "nova" | **Não reler.** O controle manda: o que está marcado, está lido. |

## O que NUNCA fazer

- **Inventar** NIP, data de nascimento, número de edição, data ou view ID.
- **Armazenar** NIP ou data de nascimento em arquivo, memória, log ou
  qualquer outro lugar — nem temporariamente.
- **Subir** documento, nota ou resumo de trabalho do BONO para NotebookLM,
  Google ou qualquer serviço externo. O BONO é documento de trabalho da
  Marinha; o conhecimento fica no cofre local e no NotebookLM só se o Marcus
  pedir explicitamente, com material sanitizado.
- Reler uma edição já marcada em `bono-lidos.md`.
- Ler outra seção além da GERAL sem o Marcus pedir.
- Copiar esta skill para o Claude: a rotina e o cron são do Muse de cada usuário.

## Padrão mínimo de documento (obrigatório)

Regra do Marcus (07/12/2026): nunca entregar arquivo sem título, sem caixa
padronizada, sem fórmulas funcionando e sem totais conferidos. Para as notas
de estudo desta rotina, isso significa:

1. **Título** na nota (`# Estudo BONO — Nº <NNN>, DD/MM/AAAA`) e nome de
   arquivo no padrão `estudo-bono-AAAA-MM-DD-n<NNN>.md`.
2. **Caixa padronizada:** nomes de órgãos e cargos como estão no BONO;
   siglas da Marinha preservadas (DGDNTM, CAAML, CIAAN, CFMG…).
3. **Números e datas conferidos contra a fonte:** número da edição, data,
   view ID, números de portaria e datas de eventos — todos copiados do BONO,
   nunca de memória.
4. **Nunca entregar arquivo sem abrir/conferir de volta.** Gerar ≠ entregar;
   conferir ≠ opcional. Antes de marcar a edição como lida no controle,
   reabrir a nota e conferir se número, data e view ID batem com o controle
   e com a URL lida.

## Erros comuns

- **Assumir o view ID da próxima edição** (ex.: achar que depois de 639 vem
  640). Os view IDs não seguem a ordem das edições — Nº 230 é 638 e Nº 229
  é 639. Ler sempre na lista de edições do site.
- **Assumir o número da próxima edição** (ex.: achar que antes da Nº 229 vem
  a Nº 228 sem conferir). O esperado é 228, mas só o site confirma.
- **Inventar NIP/data de nascimento quando a sessão expira** — o erro mais
  grave da rotina. Sem os dados do Marcus, a execução encerra.
- **Ler outra seção além da GERAL** e misturar no resumo — a rotina cobre só
  a GERAL.
- **Marcar como lida antes de escrever a nota** — a ordem é: ler, escrever a
  nota, conferir a nota, só então marcar no controle.
- **Esquecer o backfill** e ler só a edição do dia (ou vice-versa). Cada
  execução faz as duas leituras.
- **Subir nota do BONO para serviço externo** ao "destilar método" — nunca.
  O material de trabalho da Marinha não sai do cofre local.
- **Duplicar a nota da Nº 230 no cofre** — o resumo dela já existe no log
  diário 2026-12-06; duplicar cria duas fontes que divergem.

## Fechamento (resposta ao usuário)

Curto, em português: número e data da(s) edição(ões) lida(s), 2 ou 3
destaques (o que muda na rotina dele, prazos, normas novas) e, se houver,
lista objetiva do que exige decisão ou dado dele (ex.: sessão expirada e
dados de login pedidos de novo, edição esperada não encontrada). Não
recapitular os passos.

---

## Decisões registradas

1. **Ordem do backfill (Marcus, 06/12/2026):** primeiro todas as de 2026
   (da mais recente para a mais antiga), depois 2025, depois 2024. Motivo
   dele: os BONOs deste ano são mais importantes que os de 25 e 24.
2. **Só a seção GERAL** é lida e arquivada (prática desde a Nº 230).
3. **NIP e data de nascimento nunca armazenados** — se a sessão expirar,
   pedir os dados ao Marcus de novo (decisão de setup, 06/12/2026).
4. **Navegador Environment 2, perfil default** (06/12/2026: Environment 1
   travou na Cloudflare em loop; Environment 2 abriu o login de primeira).
5. **Resumo da Nº 230 fica no log diário** 2026-12-06 (não duplicar no
   cofre sem o Marcus pedir).
6. **Skill de trabalho, no repositório para os colegas** — rotina e cron são do Muse de cada usuário; publicada no SUPER-JARVIS por decisão do Marcus (11/12/2026), que substituiu a decisão da fábrica de 07/12/2026. Não vai para o Claude: a rotina e o cron são do Muse.
7. **Teste offline 07/12/2026:** consistência do controle, próxima edição e
   formato da nota validados (relatório em
   `~/workspace/fabrica-skills-2026-12-07/rotina-estudo-bono-teste.md`).
   Leitura ao vivo não testada — fica para a próxima execução do cron, com
   os dados do Marcus.
