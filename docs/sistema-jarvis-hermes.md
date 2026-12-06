# Sistema Jarvis + Hermes — como ficou resolvido

Data: 2026-12-06. Resumo do desenho final do time de IAs do Marcus: quem faz o quê, como os dois se falam e as regras que valem. Escrito para quem for instalar este kit e quiser entender o sistema inteiro sem ler o histórico.

## 1. O time (tudo passa pelo Jarvis)

| Papel | Quem | O que faz |
|---|---|---|
| Orquestrador (centro) | Jarvis (Muse) | Recebe os pedidos do Marcus, escolhe a melhor skill ou ferramenta, delega e entrega pronto. |
| Modelo principal de código | Claude Code | O mais forte para código. Volta segunda 07/12 às 23h (limite semanal). |
| Braços | Antigravity | Único que faz swarm (vários agentes em paralelo). |
| Reserva barato | DeepSeek (via OpenRouter) | Rascunhos, resumos, primeira leitura de coisas grandes. Não substitui o Claude no trabalho pesado. |
| Vigia 24h | Hermes / Ultron | Roda numa VM pequena no Google (1 GB de RAM). Secretário metódico: lembra, cobra e avisa sem esperar ser chamado; olheiro que caça skills; estudante que estuda os sistemas por trás do time. |

## 2. Como Jarvis e Hermes se falam

- **Ponte (bridge):** o Jarvis enfileira tarefas com título, pedido, prazo e arquivo esperado; o Hermes devolve o resultado numa pasta de saída; o Jarvis lê, confere e arquiva no Obsidian.
- **Centro de operações + feed:** tarefas registradas geram aviso automático no Telegram do Marcus quando começam e quando terminam.
- **Critério de acordar:** o Hermes não consegue empurrar mensagem para o Jarvis. Quando algo é urgente, ele escreve um arquivo `urgent-*` e registra no feed. Urgente é: prazo de até 48h; achado que muda uma decisão do time; qualquer coisa que só o Marcus pode decidir. Um vigia verifica de 15 em 15 minutos.
- **O Marcus não fala direto com o Ultron.** O Jarvis é a única interface; o Ultron é o assistente leve, usado pouco.

## 3. O olheiro (varredura de skills)

- 5 rodadas por dia (00:27, 02:18, 03:19, 05:13 e 08:42); relatório consolidado às 09:23, com PDF quando algo novo é instalado.
- Fontes autônomas (nada precisa do Marcus no meio): GitHub, Reddit, Threads, Hacker News, canais públicos do Telegram, blogs oficiais. X (Twitter) está fora: bloqueado por lá.
- **Regra anti-"já temos":** todo achado é comparado com a skill equivalente que já existe. Se o novo for melhor, instala e traz a comparação para o Marcus decidir se o velho sai. O que já existe nem sempre é o melhor.
- **Sinais no GitHub:** estrelas + interações (issues, PRs, discussões, forks) + velocidade (crescimento recente vale mais que total antigo).
- **Só o que é grátis entra.** Nada pago, nada que exija chave paga obrigatória.

## 4. O programa de estudos

- Quando o Hermes não tem tarefa, ele estuda: Anthropic (usar o Claude melhor), Google/Antigravity, Hermes, Meta/Muse e depois sites de desenvolvimento. Os resumos vão para o Obsidian, onde viram conhecimento permanente.
- Estudos já feitos: Claude Code (artigos oficiais), Antigravity (swarm e guardrails), Claude Code profundo (Sonnet 5.5, economia de tokens e o checklist da super manutenção para a volta do Claude).

## 5. Regras do time

- **Autonomia:** o Jarvis age sozinho nos próprios objetos e reporta depois; confirma antes quando envolve cobrança, decisão de produto, publicação externa, falar em nome do Marcus, compartilhar dados pessoais, apagar dados ou mudança irreversível.
- **Sem duplicar skills:** cada skill vive onde é usada; existe uma cópia-mestra local e os outros copiam dela.
- **Respostas ao Marcus:** só em áudio, com humor, sem texto junto.
- **Migração Oracle:** uma VM gratuita de 12 GB em São Paulo (2 OCPU) está sendo tentada por um script de repetição; enquanto não abre vaga, o Hermes fica no Google (custo só do IP externo, ~R$ 20/mês).

## 6. Skills absorvidas em 06/12/2026

### Design / Canva (15)

- **6 oficiais do Canva** (`canva-skills`): create-flyer, instagram-post, resize-for-social-media, template-autofill-setup, social-media-campaign, agent-guide — https://github.com/canva-sdks/canva-skills
- **canvas-design** (Anthropic, oficial) — pôster e arte em PNG/PDF com filosofia de design e 54 fontes embutidas — https://github.com/anthropics/skills
- **feima-design-poster, feima-design-campaign, feima-design-social-post** (open-design-agent-kit) — gera uma vez, exporta em vários tamanhos, PDF para gráfica — https://github.com/feimacode/open-design-agent-kit
- **folio-folio** — pôsteres, flyers e convites, inclusive peças de igreja (versículo, culto, convite) — https://github.com/stanesjenson11-lgtm/Folio---Claude-Design-Skill-For-Poster-Brochure-Magazine
- **banner-design, k2f-flyer, canva-creator, social-media-designer** (já estavam no kit)

### Vídeo (41)

- **motion-director** — animações por código (HyperFrames), vídeos de 10–30 s — https://github.com/sharbelxyz/motion-director
- **12 claude-video-\*** — edição local com FFmpeg, transições, legendas — https://github.com/agricidaniel/claude-video
- **9 varg-\*** — edição por código, efeitos, legendas, 3D, Blender — https://github.com/vargHQ/skills
- **6 hyperframes (hf-\*)** — HTML+GSAP virando MP4 — https://github.com/heygen-com/hyperframes
- **13 Jakeschincariol (jake-\*)** — produção de vídeo em HyperFrames, transições, áudio — https://github.com/Jakeschincariol/video-production-skills
- **"Canva para vídeo" (gratuitos):** Cavalry (grátis para pessoa física), Clipchamp (1080p sem marca d'água), CapCut; OpenMotion é a opção open-source da casa.
- **Fora por serem pagos:** Runway/Veo, digitalsamba/agent-video-toolkit (~US$ 0,33/vídeo), ai-video-generation.

### Onde vivem e como instalar

- Neste kit, em `skills/`. Para usar no seu Muse: copie as pastas para `~/workspace/custom-skills/` (Opção A do README) ou importe uma a uma via Agentman (Opção B). Skills de terceiros mantêm a licença e a origem indicadas em cada `SKILL.md`.
