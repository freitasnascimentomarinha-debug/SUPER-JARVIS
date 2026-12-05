# Workflow do trio: Muse + Claude + Antigravity

**Data:** 2026-12-05 · **Status:** desenho aprovado pelo usuário em princípio (ele propôs os papéis; Muse pensou e concordou, com motivos). Se o conselheiro estiver indisponível (limite semanal), vale o modo interino Muse + Antigravity.

## A decisão (resumo)

- **Muse — Orquestrador.** Decide, coordena, fala com o usuário.
- **Claude — Conselheiro imediato.** Pensa junto, revisa o que é importante, segunda opinião.
- **Antigravity (agy) — Os braços.** Executa: código, scripts, automação, subagentes, enxame.
- Formato: **hub-and-spoke** (tudo passa pelo Muse), não um comitê — o Muse decide, eles executam e aconselham, o Muse traz o resultado para o usuário.

## Por que cada um nesse papel

| | Por que |
|---|---|
| **Muse, orquestrador** | É o único com o quadro completo: conversa com o usuário, memória, preferências, arquivos, agenda, skills. É o único que fala com o usuário. Claude e agy são motores que o Muse aciona — nenhum dos dois conhece o usuário. |
| **Claude, conselheiro** | É o mais inteligente dos três para pensar fundo. Mas não tem memória do usuário e tem limite semanal — por isso não orquestra: ele aconselha quando chamado. |
| **Antigravity, braços** | É grátis (Starter Quota, Gemini 4 Hydrogen) e executa bem: código, scripts, automação, subagentes e `/swarm`. Mas precisa de brief claro e de verificação — não decide sozinho o que importa. |

## Como a gente se conversa (canais — todos verificados)

- **Usuário ↔ Muse:** WhatsApp (áudio). Só o Muse fala com o usuário.
- **Muse → Antigravity:** `agy -p "tarefa"` (headless, não interativo) — **TESTADO 2026-12-05: respondeu "canal ok" em ~7s**, com o login salvo, sem código. Para trabalho longo, sessão interativa no tmux (`agy-login`). **Antigravity → Muse:** saída do comando + transcripts em `~/.gemini/antigravity-cli/brain/.../transcript.jsonl` — o Muse lê o resultado.
- **Muse → Claude:** Claude Code na VM (`claude -p "tarefa"`, headless), com o login da conta do usuário; respeitar o limite semanal do plano. **Claude → Muse:** saída do comando.
- **Antigravity ↔ Claude:** não conversam direto — o Muse repassa (brief e resultado). Se um dia precisar, existe a ponte `agent-intern` (MCP), mas o desenho é hub-and-spoke: sem complicar.
- **Dentro do Antigravity:** `/swarm` (coordenador + workers + verificador + monitor) para trabalho paralelo divisível — o Muse dá UMA tarefa + o critério de verificação.

## Regras de roteamento (quem faz o quê) — economia de token

1. **O Muse decide e faz:** conversa, memória, decisões, verificação final de qualidade, tudo que precisa do contexto completo do usuário.
2. **Claude Sonnet 5.5 (barato, econômico):** tarefas simples — rascunhos rápidos, revisões simples, resumos, perguntas diretas.
3. **Claude Opus 5.5 (para pensar):** só o que exige pensar fundo — arquitetura, bug difícil, estratégia, revisão cética de decisão importante.
4. **Antigravity (Hydrogen, grátis):** execução — escrever/rodar código, scripts, automação, trabalho com arquivos, subagentes de pesquisa, `/swarm` em trabalho divisível. **NÃO faz:** imagem (erro 500 no plano grátis), vídeo, decisões finais, nem nada que precise do contexto privado do usuário (o Muse passa só o que ele precisa).
5. **Escalada:** agy travou → Muse tenta uma vez com brief mais claro → Claude (Sonnet; Opus só se for difícil). Nunca gastar Opus no que o Hydrogen resolve.
6. **Trava de cota:** agy tem cota semanal não publicada — enxame só em trabalho divisível, pequeno primeiro, medir o gasto. Claude tem limite semanal — Sonnet por padrão, Opus só para "pensar". O Muse também tem limite — orquestração enxuta.

## Modo interino (enquanto o conselheiro estiver indisponível): Muse + Antigravity

- O assento do conselheiro está vazio: o Muse cobre com o próprio raciocínio — e diz honestamente quando uma tarefa realmente pede o Opus (ela fica estacionada até o conselheiro voltar, não improvisada).
- O Antigravity já executa: código, scripts, automação, subagentes.
- Quando o Claude voltar, nada muda na estrutura — só o assento do conselheiro se preenche.

## Exemplos práticos (trabalho do usuário)

- **Documentos/PDF/Excel/Word:** Muse desenha a estrutura → agy executa conversões/scripts → Claude revisa os importantes (Opus nos críticos).
- **Slides:** Muse desenha a narrativa → agy monta → Claude revisa.
- **Skills para IA:** Muse desenha a skill → agy escreve/testa o código → Claude revisa o desenho (Sonnet nas simples, Opus nas difíceis).
- **Vídeos/imagens:** Muse dirige + Flow (vídeo grátis) e Gemini no navegador (imagem grátis) — o agy não faz imagem; Claude pode revisar roteiros/prompts.
- **Pesquisa (detetive):** Muse coordena pesquisadores em paralelo (subagentes próprios + subagentes do agy), Claude faz a revisão cética nas decisões grandes.

## Próximo passo

Quando o conselheiro voltar, o Muse faz a primeira tarefa do trio de verdade — uma tarefa pequena, com os três papéis acionados — e mede o que funcionou. Até lá, Muse + Antigravity já trabalham no fluxo.
