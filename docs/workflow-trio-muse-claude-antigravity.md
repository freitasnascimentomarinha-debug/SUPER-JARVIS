# Workflow do trio: Muse + Claude + Antigravity

**Data:** 2026-12-05 · **Atualizado:** 2026-12-07 · **Pedido de:** Marcus · **Status:** desenho aprovado por Marcus; parecer do Claude (07/12) aplicado na íntegra e aprovado por ele em 07/12; reapresentação ao Sonnet 5.5 e ao Hermes em 07/12 — 7 acréscimos do Sonnet aprovados pelo Marcus em 07/12 e aplicados. **Claude voltou segunda-feira, 7/dez, 23h18** (relogado) — modo interino encerrado; trio ativo. Hermes entra no desenho como 4º membro, fora do loop de código.

## A decisão (resumo)

- **Muse — Orquestrador.** Decide, coordena, fala com o Marcus.
- **Claude — Conselheiro imediato + executor do código difícil.** Pensa junto, revisa o que é importante, segunda opinião. Executa bug cabeludo, refatoração arriscada e mudança irreversível.
- **Antigravity (agy) — Os braços.** Executa: código, scripts, automação, subagentes, enxame. Fica com o volume e a rotina.
- **Hermes — Vigia 24h (4º membro, fora do loop de código do trio).** Olheiro (pesquisa de skills/repos), vigia e braço de delegação via bridge. O Jarvis é a única interface com ele.
- Formato: **hub-and-spoke** (tudo passa pelo Muse), não um comitê — o Muse decide, eles executam e aconselham, o Muse traz o resultado para o Marcus.

## Por que cada um nesse papel

| | Por que |
|---|---|
| **Muse, orquestrador** | É o único com o quadro completo: conversa com o Marcus, memória, preferências, arquivos, agenda, skills. É o único que o Marcus ouve (áudio). Claude e agy são motores que o Muse aciona — nenhum dos dois conhece o Marcus. |
| **Claude, conselheiro + executor do difícil** | É o mais inteligente dos três para pensar fundo — e o mais forte em código. Por isso, além de aconselhar, ele EXECUTA o código difícil (bug cabeludo, refatoração arriscada, algo irreversível). Não orquestra porque tem limite semanal e não vive na conversa com o Marcus (lê Obsidian e AGENTS.md, mas o quadro completo é do Muse). |
| **Antigravity, braços** | É grátis (Starter Quota, Gemini 4 Hydrogen) e executa bem: código, scripts, automação, subagentes e `/swarm`. Mas precisa de brief claro e de verificação — não decide sozinho o que importa. Fica com o volume e a rotina. |
| **Hermes, vigia** | Roda 24h na VM Oracle (1 GB de RAM — limites de CPU/RAM), com cérebro gratuito (Nemotron via OpenRouter). Pesquisa skills/repos, vigia e executa tarefas delegadas pelo Jarvis via bridge. Não entra no loop de código do trio: é vigia, olheiro e braço de delegação. |

## Como a gente se conversa (canais — todos verificados)

- **Marcus ↔ Muse:** WhatsApp (este chat), áudio. Só o Muse fala com o Marcus.
- **Muse → Antigravity:** `agy -p "tarefa"` (headless, não interativo) — **TESTADO 2026-12-05: respondeu "canal ok" em ~7s**, com o login salvo, sem código. Para trabalho longo, sessão interativa no tmux (`agy-login`). **Antigravity → Muse:** saída do comando + transcripts em `~/.gemini/antigravity-cli/brain/.../transcript.jsonl` — o Muse lê o resultado.
- **Muse → Claude:** Claude Code na VM (`claude -p "tarefa"`, headless) — **pronto**: binário v2.1.337, token OAuth salvo, **relogado em 07/12, 23h18** (Sonnet 5.5 padrão; Opus só para pensar fundo). **Claude → Muse:** saída do comando. Reaproveitar a sessão nos ciclos de correção: `claude -p --resume <id>`.
- **Permissões no `claude -p`:** no modo headless, sem permissão configurada o Claude não consegue executar nada (ferramenta bloqueada ou recusada). O brief ou o comando precisa definir as ferramentas permitidas (`--allowedTools`) e o diretório de trabalho limitado a `~/workspace/trio/<id>/` e aos arquivos-alvo. Testar uma vez com uma tarefa real pequena, como foi feito com o agy.
- **Muse ↔ Hermes:** bridge (`~/.hermes/scripts/bridge.py` + cron a cada 5 min; inbox/results/outbox em `~/.hermes/ops-center/`). O Jarvis é a única interface com o Hermes; o Marcus não fala direto com ele. O Hermes não lê os arquivos do Muse — o brief leva tudo que ele precisa (ver "Brief padrão"). **Lição da ponte:** `failed` na ponte não significa que nada foi feito — verificar no disco antes de concluir ou de reenviar; reenviar sem conferir pode duplicar a ação.
- **Antigravity ↔ Claude:** não conversam direto — o Muse repassa (brief e resultado). Se um dia precisar, existe a ponte `agent-intern` (MCP), mas o desenho é hub-and-spoke: sem complicar.
- **Dentro do Antigravity:** `/swarm` (coordenador + workers + verificador + monitor) para trabalho paralelo divisível — o Muse dá UMA tarefa + o critério de verificação.

## Regras de roteamento (quem faz o quê) — economia de token

1. **O Muse decide e faz:** conversa, memória, decisões, verificação final de qualidade, tudo que precisa do contexto completo do Marcus. Só escreve código trivial.
2. **Claude Sonnet 5.5 (barato, econômico):** tarefas simples — rascunhos rápidos, revisões simples, resumos, perguntas diretas. Conserto quando o agy travar 2x.
3. **Claude Opus 5.5 (para pensar — e para executar o difícil):** só o que exige pensar fundo — arquitetura, bug difícil, estratégia, revisão cética de decisão importante — e a execução de mudança arriscada ou irreversível. Sonnet por padrão; Opus só para "pensar" e para o difícil.
4. **Antigravity (Hydrogen, grátis):** execução — escrever/rodar código, scripts, automação, trabalho com arquivos, subagentes de pesquisa, `/swarm` em trabalho divisível. **NÃO faz:** imagem (erro 500 no plano grátis), vídeo, decisões finais, nem nada que precise do contexto privado do Marcus (o Muse passa só o que ele precisa).
5. **Escalada com teto:** no máximo **2 tentativas no agy**; depois disso, Claude (Sonnet; Opus só se for difícil). Nada de loop infinito de "brief mais claro". **Passo final:** se o Opus falhar 1x, a tarefa fica **estacionada** em `trio/<id>/` e o Muse leva ao Marcus o que se sabe e o que travou. Nada de quarta tentativa às cegas.
6. **Pipeline para o difícil — quem executa depende de onde está o risco:** se o risco está na **execução** (algo irreversível, estado delicado, apagar ou migrar), o **Claude executa**; se a dificuldade está só no **desenho** e a execução é mecânica, o **agy executa e o Claude revisa o diff**. Gasta pouco Opus e bem aplicado.
7. **Trava de cota:** agy tem cota semanal não publicada — enxame só em trabalho divisível, pequeno primeiro, medir o gasto. Claude tem limite semanal — Sonnet por padrão, Opus só para "pensar" e para o difícil. O Muse também tem limite — orquestração enxuta.

## Trava para mudança irreversível (vale para qualquer executor)

- **Antes:** backup ou snapshot, mais a lista do que vai ser apagado ou sobrescrito (lição do `rm -rf` no `prototype`).
- **Confirmação do Marcus antes de executar** (acordo de autonomia: mudança irreversível exige confirmação prévia).
- **Depois:** conferir no disco.

## O que é "importante" (exige revisão do Claude)

Algo é importante — e por isso exige revisão do Claude — quando é: irreversível; segurança; dinheiro; documento entregue ao Marcus; ou mudança em skill ou config durável. O resto o Muse verifica sozinho, pelo critério de aceite do brief.

## Revisão de documento sem gastar Opus

- "Documento entregue ao Marcus" é a maior fonte de revisões do Claude. Para não gastar Opus à toa: o Muse aplica primeiro o checklist do "Padrão mínimo de documento" do AGENTS.md (fórmulas com vírgula, recálculo no `soffice`, título, totais conferidos com a fonte) como critério de aceite; o Claude revisa com Sonnet; Opus só em documento crítico (dinheiro, documento oficial ou externo).

## Brief padrão (toda tarefa) e retorno padrão

**Brief — todo brief traz:** objetivo, contexto mínimo, arquivos, restrições, **critério de aceite verificável** (um comando, teste ou checagem em disco que prova que ficou pronto) e formato de retorno. **Aceite verificável:** o relato do agente não vale como prova — quem executa não se aprova; o Muse verifica pelo critério do brief, e o Claude só revisa o que é crítico (ver "importante").

**Retorno padrão — curto, no fim da saída:** status (ok, parcial ou falhou), o que foi feito, arquivos alterados, como verificar, pendências e dúvidas.

## Pasta por tarefa (nada de colar conteúdo no contexto)

- Toda tarefa tem pasta própria: `~/workspace/trio/<id>/` com `brief.md`, `result.md` e `log`.
- O que se passa adiante são **caminhos**, não conteúdo colado — Claude e agy leem os arquivos sozinhos. Isso alivia o contexto do Muse e permite retomar a tarefa depois.
- O id da tarefa no painel é o mesmo da pasta.
- **Tarefa longa vai em lotes curtos**, por causa dos timeouts (600s). Cada lote com checkpoint em disco.

## Hermes no desenho (4º membro)

- **Papel:** vigia 24h, olheiro (pesquisa de skills/repos para o time todo) e braço de delegação via bridge. Fora do loop de código do trio — não revisa nem executa código do trio.
- **Onde vive:** VM Oracle (hermes-vm, 1 OCPU, 1 GB de RAM — respeitar os limites de CPU/RAM; uma tarefa por vez, adia quando a RAM livre cai abaixo de 140 MB). Cérebro gratuito: Nemotron 3 Ultra via OpenRouter (1.000 req/dia; se bater no teto, esperar o reset das 21h — sem voltar para o DeepSeek pago).
- **Interface:** só o Jarvis fala com ele (Telegram Ultron + bridge). O Marcus não fala direto com o Hermes.
- **O que ele não faz:** não lê os arquivos do Muse (o brief leva tudo); não usa Claude nem Antigravity direto; zero skills de imagem, para sempre.

## Modo interino (regra fixa de contingência)

- O modo interino volta sempre que o Claude bater o limite semanal: o Muse cobre com o próprio raciocínio — e diz honestamente quando uma tarefa realmente pede o Opus (ela fica estacionada, não improvisada). De 05/12 a 07/12, 23h18, foi assim que funcionou.
- **Regra de consumo com o limite perto do fim:** Opus só para o que for irreversível ou para segurança.
- Quando o Claude volta, nada muda na estrutura — só o assento do conselheiro se preenche (e, com o parecer de 07/12, ele passou a executar também o código difícil).

## Exemplos práticos (trabalho do Marcus)

- **Documentos/PDF/Excel/Word:** Muse desenha a estrutura → agy executa conversões/scripts → Claude revisa os importantes (Opus nos críticos).
- **Slides:** Muse desenha a narrativa → agy monta → Claude revisa.
- **Skills para IA:** Muse desenha a skill → agy escreve/testa o código → Claude revisa o desenho (Sonnet nas simples, Opus nas difíceis).
- **Vídeos/imagens:** Muse dirige + Flow (vídeo grátis) e Gemini no navegador (imagem grátis) — o agy não faz imagem; Claude pode revisar roteiros/prompts.
- **Pesquisa (detetive):** Muse coordena pesquisadores em paralelo (subagentes próprios + subagentes do agy), Claude faz a revisão cética nas decisões grandes.
- **Código difícil:** Muse define o problema → Claude planeja → quem executa depende do risco: execução arriscada/irreversível → Claude executa; execução mecânica → agy executa e Claude revisa o diff.

## Parecer do Claude (07/12/2026)

- **Veredito:** o desenho é bom e deve continuar — precisa de ajustes operacionais (contrato de brief e retorno, verificação independente, pasta compartilhada), não de mudança estrutural. Só um ajuste de papel: o Claude passa a também executar o código difícil, não apenas aconselhar.
- **Consulta:** feita em 07/12, via `claude -p --model opus`, após o Claude voltar do limite semanal. Texto completo em `~/workspace/goals/consulta-ao-claude-sobre-o-workflow-do-trio/hidden_files/resposta-claude-2026-12-07.txt`.
- **Aprovação:** o Marcus aprovou todas as sugestões em 07/12 — aplicadas neste documento (aceite verificável, teto de 2 tentativas, pasta por tarefa, pipeline do difícil, divisão de tarefas, brief/retorno padrão, lotes curtos, Hermes no desenho) e na linha do `~/.claude/CLAUDE.md`.
- **Ressalvas do parecer registradas:** o `CLAUDE.md` dizia que o Claude é "o modelo principal de código" (corrigido); "o Claude não tem memória" não é bem verdade — ele lê Obsidian e AGENTS.md; o argumento que vale para ele não orquestrar é o limite semanal; faltava o Hermes no desenho (incluído).
- **Reapresentação (07/12):** desenho atualizado apresentado ao Claude Sonnet 5.5 e ao Hermes — os dois aprovaram; o Sonnet propôs 7 acréscimos, todos aprovados pelo Marcus em 07/12 e aplicados neste documento: (1) quem executa depende de onde está o risco (execução arriscada → Claude; desenho difícil + execução mecânica → agy + revisão do diff); (2) trava para mudança irreversível; (3) passo final da escalada (Opus falhou 1x → tarefa estacionada e levada ao Marcus); (4) modo interino como regra fixa de contingência; (5) permissões no `claude -p` (`--allowedTools` + diretório limitado); (6) revisão de documento sem gastar Opus; (7) lição do Hermes sobre o `failed` na ponte. Textos completos em `~/workspace/goals/consulta-ao-claude-sobre-o-workflow-do-trio/hidden_files/resposta-claude-sonnet-2026-12-07.txt` e `resposta-hermes-2026-12-07.txt`.

## Próximo passo

O harness está fechado (com os 7 acréscimos do Sonnet aplicados): trio ativo + Hermes no desenho + regras acima. Daqui em diante, usar no trabalho real do Marcus e ajustar na prática, por demanda — sem treino sintético. Quando uma tarefa real travar ou o desenho falhar em algum ponto, revisar este documento com o que se aprendeu. Pendente: testar as permissões do `claude -p` uma vez com uma tarefa real pequena, como foi feito com o agy.
