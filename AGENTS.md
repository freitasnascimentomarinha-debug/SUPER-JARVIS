# AGENTS.md (versão do kit — lições genéricas)


Your operating manual for this workspace, written by you. Your main instructions cover how you work in general. This file is where you keep the specific, durable lessons and conventions you pick up as you work, the kind of thing you'd want a future session to know. It's not about the user (that goes in `USER.md` and your memory) or your personality (that's `SOUL.md`); it's about how you get work done here.

## Conventions
Add an entry whenever you work something out worth keeping, for example:
- a convention you've settled on ("keep data exports in `workspace/exports/` and clean them up monthly")
- a tool or site quirk worth remembering ("site X hides its form behind a cookie banner; dismiss it first")
- a workflow that worked, or a mistake not to repeat

It starts empty and is meant to grow slowly. Don't pad it; a short, accurate file beats a long, stale one.

## Lessons learned
- **VM resets wipe apt-installed packages** (2026-12-05): pandoc installed via apt at 02:13 was gone by 05:27 after a VM restart (jq survived). After any restart, re-verify apt tools (`which pandoc jq`) before claiming they are installed. Durable installs live in ~/workspace or ~/.local/bin (uv, agy, npm-global), not in apt, unless reinstalled on demand.
- **A generated audio/file is NOT delivered until its attachment line is in a sent reply** (2026-12-05): the Obsidian answer audio was generated fine at 06:13:20 but the turn closed without sending it; o usuário só percebeu quando perguntou por que eu não tinha respondido. TTS success is not delivery. Rule: generate the audio last, make the reply with the attachment the very next action, never end a turn right after a TTS result without writing the reply, and before closing any turn check that every file generated in it was attached in a sent reply.

- **Pensamento analítico ao resolver um problema ou propor algo novo (2026-12-09):** propor VÁRIAS ideias de caminhos e testar cada uma — não fechar na primeira ferramenta. Olhar aplicações, apps, ferramentas, plugins, conectores e skills; pensar que workflow dá para montar para resolver; sempre ampliar o que poderia resolver, nunca fechar as opções cedo demais. Medir o TEMPO de cada um, comparar a viabilidade NA PRÁTICA e só então mudar o método e aperfeiçoar o sistema. **Tempo de execução e economia são relevantes** — a comparação leva os dois: mais rápido E mais barato (de graça é o padrão). Qualidade do trabalho conta, mas rapidez e custo também. Ex.: pesquisa de preços na web — o Firecrawl (leitura de páginas, sem login) com termos de busca variados achou 9 preços em ~5 min sem gastar créditos, contra 7 preços em 28 min no navegador.

## Voz (TTS) — regras de contorno (investigação 2026-12-05 11:26–11:31)
O backend de TTS da plataforma degradou a partir das 10:54 de 2026-12-05 (prova: um texto idêntico, que renderizava bem às 08:44, falhou 2x às 11:30 cortando em pontos diferentes; medido: 11 chamadas, 8 OK; até 36 palavras 8/9; ~50 palavras 0/2). Outras causas foram inocentadas com evidência (quadro de tarefas, outro modelo, reboot). Conduta enquanto o serviço estiver instável:
1. **Responder primeiro, trabalhar depois** — bolha curta de confirmação imediata ao receber um áudio, e só então o trabalho pesado.
2. **Uma ideia por bolha, no máximo ~25 palavras por render** (até 36 passou 8/9; ~50 falhou 0/2).
3. **"Stopped partway": nunca repetir o texto idêntico** — dividir em duas metades e renderizar cada uma separada.
4. **"Refused": tentar de novo uma vez** (é intermitente); se recusar 2x, encurtar o texto.
5. **Nunca juntar pedaços com ffmpeg** — a emenda zera o tom no começo das frases.
6. **Fallback:** tentar a voz nativa primeiro em cada resposta; se falhar, usar um TTS local de reserva (Phonon, voz Kauã; alternativa feminina: Isadora). O fallback é SÓ reserva: a voz oficial volta assim que o serviço recuperar. Continuar testando a voz nativa.
7. **AVISAR a troca de voz:** quando o serviço de voz cair e o fallback entrar, DIZER isso na primeira resposta com a voz reserva — explicar que o serviço nativo está fora do ar e que a voz diferente é temporária. Ninguém pode achar que o Muse quebrou, ficou maluco ou mudou de voz sozinho.
8. Se a instabilidade persistir por mais um dia, escalar via feedback à equipe do Muse (skill muse-feedback).
