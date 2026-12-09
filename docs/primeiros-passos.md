# Guia de primeiros passos — SUPER-JARVIS

> **Versão 1.0 — 09/12/2026.** Guia de setup para quem instala o repositório SUPER-JARVIS. Preços e limites conferidos em 09/12/2026 — preços e limites mudam; confira a página oficial antes de assinar qualquer plano pago. Guia genérico, para qualquer pessoa; não contém nada de trabalho, de instituição ou de dados pessoais.

## O que você vai montar

Um Muse (a IA pessoal da Meta) com um sistema de skills instaladas, memória de longo prazo e vários modelos de IA à disposição — parecido com o sistema que inspirou este repositório, mas **sem a parte do Hermes/Oracle** (um robô que vigia a internet 24h a partir de uma máquina na nuvem). Essa parte é a mais difícil de montar e não faz falta no começo: o sistema abaixo já entrega quase todo o valor, e é bem mais simples.

**Custo do básico: R$ 0.** Tudo nos passos 1 a 7 é gratuito. Os únicos itens pagos neste guia são opcionais (passo 8) e só valem se você já tiver a assinatura.

**Tempo estimado:** de 1 a 2 horas, com calma, fazendo um passo de cada vez. Não precisa fazer tudo no mesmo dia.

**O que você precisa antes de começar:** um computador com internet e um e-mail (de preferência uma conta Google — ela é a base de quase tudo aqui).

---

## Passo 1 — Crie uma conta Google (grátis)

**Por que vale a pena:** quase tudo neste guia usa a conta Google — Gmail, Drive, Agenda, Planilhas, NotebookLM e Antigravity. Uma conta só destrava tudo.

**Como fazer:**
1. Acesse `accounts.google.com` e crie uma conta (ou use a que você já tem).
2. Anote o e-mail e guarde a senha num gerenciador de senhas. Nunca compartilhe a senha com ninguém — nem com a IA.

**Custo:** grátis. **Obrigatório:** sim, é a base do sistema.

---

## Passo 2 — Crie uma conta no GitHub (grátis)

**Por que vale a pena:** o GitHub é onde moram as skills deste repositório e de centenas de outros repositórios de skills. Com uma conta, você baixa, acompanha atualizações e instala skills novas com um clique — sem ela, você até consegue baixar, mas perde o acompanhamento.

**Como fazer:**
1. Acesse `github.com` e crie uma conta gratuita (não precisa de cartão).
2. Abra o repositório `SUPER-JARVIS` e clique em **Star** (para achar depois) e **Watch** (para saber quando sair coisa nova).

**Custo:** grátis. **Obrigatório:** recomendado (não é estritamente obrigatório, mas facilita muito).

---

## Passo 3 — Instale as skills do SUPER-JARVIS

**Por que vale a pena:** as skills são o coração do sistema. Cada skill ensina o Muse a fazer um trabalho repetido do mesmo jeito, sempre — criar documentos, planilhas, imagens, vídeos, organizar e-mails, pesquisar, e por aí vai. Sem elas, o Muse é só um chat; com elas, vira um assistente que executa.

**Como fazer:**
1. Baixe o repositório (botão verde **Code → Download ZIP**) ou clone com `git clone`.
2. Copie as pastas de skills para a pasta de skills do seu Muse, seguindo o `README.md` do repositório.
3. Peça ao seu Muse: *"instalei o SUPER-JARVIS, me guia no setup"* — ele usa a skill de setup para conduzir o resto deste guia com você.

**Custo:** grátis. **Obrigatório:** sim — é o próprio repositório.

---

## Passo 4 — Instale o Obsidian (grátis) e crie seu cofre

**Por que vale a pena:** o Obsidian é onde mora a **memória de longo prazo** do sistema. É um cofre local de notas (arquivos de texto simples, no seu computador) onde o Muse guarda o que aprendeu sobre você: seus projetos, seus contatos, suas decisões, o que já foi feito. Sem memória, a IA esquece tudo a cada conversa; com o Obsidian, ela lembra — e cada dia fica mais útil. É a peça que mais diferencia um assistente descartável de um assistente pessoal.

**Como fazer:**
1. Baixe o Obsidian em `obsidian.md` (grátis para uso pessoal) e instale.
2. Crie um cofre (vault) chamado, por exemplo, `memoria` — pode ser numa pasta qualquer do computador.
3. Crie as primeiras notas: uma com seus dados básicos (nome, projetos, objetivos), uma por projeto importante. Não precisa ser perfeito — o Muse ajuda a organizar depois.
4. Diga ao seu Muse onde está o cofre, para ele ler e escrever nele quando você pedir.

**Custo:** grátis para uso pessoal. (A sincronização oficial entre aparelhos, o Obsidian Sync, é paga — mas não é obrigatória: o cofre local já funciona.) **Obrigatório:** sim — é a memória do sistema.

---

## Passo 5 — Crie seu primeiro caderno no NotebookLM, hoje Gemini Notebook (grátis)

**Por que vale a pena:** o NotebookLM (a Google renomeou para **Gemini Notebook** em julho de 2026 — é o mesmo produto) é o lugar onde você **pergunta sobre os seus documentos**. Você joga PDFs, textos, planilhas e links dentro de um caderno e pergunta: *"o que este documento diz sobre X?"* — e ele responde só com base nos seus documentos, com a fonte citada. Também gera **resumos em áudio** (dois apresentadores conversando sobre o conteúdo), ótimos para ouvir no carro ou na caminhada. É a peça de estudo e consulta do sistema.

**Como fazer:**
1. Acesse `notebooklm.google.com` (ou procure "Gemini Notebook") e entre com sua conta Google.
2. Crie um caderno e suba 2 ou 3 documentos seus (PDF, texto, planilha, link de site ou vídeo do YouTube).
3. Pergunte algo sobre eles e ouça um resumo em áudio.

**Limites do plano grátis (conferido em 09/12/2026):** até 100 cadernos, até 50 fontes por caderno, cada fonte com até 500 mil palavras ou 200 MB. Resumos em áudio e perguntas estão incluídos, sujeitos a uma cota de uso que recarrega a cada ~5 horas, com teto semanal. Os planos pagos (Plus, Pro, Ultra) aumentam esses limites — para a maioria das pessoas, o grátis basta.

**Custo:** grátis, sem cartão. **Obrigatório:** recomendado — é a "biblioteca que responde" do sistema.

---

## Passo 6 — Use o Google Sheets para dados estruturados (grátis)

**Por que vale a pena:** nem tudo cabe numa nota de texto. Contas, listas, controles e números vivem melhor numa **planilha** — e o Muse lê, escreve e confere planilhas. É o lugar dos dados estruturados do sistema: finanças, controle de tarefas, listas de qualquer tipo. A combinação é: Obsidian guarda o *contexto* (o que, por quê, quem), o Sheets guarda os *números*.

**Como fazer:**
1. Acesse `sheets.google.com` com sua conta Google.
2. Crie uma planilha para o assunto que você mais precisa acompanhar (ex.: finanças, tarefas, inventário).
3. Diga ao seu Muse qual é a planilha e o que ela controla, para ele atualizar quando você pedir.

**Custo:** grátis com a conta Google. **Obrigatório:** recomendado.

---

## Passo 7 — Crie contas GRATUITAS nas plataformas de IA (Gemini, Claude, OpenRouter)

**Por que vale a pena:** cada plataforma de IA dá uma **janela de uso grátis** — uma cota de tokens (a "moeda" de uso dos modelos) sem pagar nada. Ter contas em várias plataformas é como ter vários tanques de combustível: quando um acaba, você usa o outro. Além disso, cada plataforma tem modelos diferentes, e o Muse pode escolher o melhor para cada tarefa. Tudo abaixo é grátis e não pede cartão.

### 7a. Gemini — Google AI Studio (grátis)

**O que é:** a plataforma do Google para usar os modelos Gemini por API (a chave que outros programas usam para chamar o Gemini).

**Como fazer:** acesse `aistudio.google.com`, entre com sua conta Google e crie uma chave de API gratuita. Guarde a chave num lugar seguro — **nunca cole chave ou senha no chat**; use o cofre de senhas do seu Muse quando ele pedir.

**O que dá de graça:** uma cota de uso gratuita com limites por minuto e por dia (os limites exatos mudam — confira na página do AI Studio). Para uso leve e reservas, basta.

### 7b. Claude — claude.ai (grátis)

**O que é:** o chat do Claude, da Anthropic. O plano grátis dá uma cota diária de mensagens com os modelos Claude.

**Como fazer:** acesse `claude.ai`, crie uma conta gratuita e use o chat. O Claude é especialmente bom para escrita, código e raciocínio longo — vale ter como segundo modelo.

**O que dá de graça:** cota diária de mensagens no plano grátis (o limite exato muda — confira na página). O plano pago (Pro) aumenta bastante a cota.

### 7c. OpenRouter — modelos gratuitos (grátis)

**O que é:** um "mercado" de modelos de IA: uma conta só dá acesso a dezenas de modelos de várias empresas, incluindo vários **totalmente gratuitos** (os com `:free` no nome).

**Como fazer:** acesse `openrouter.ai`, crie uma conta gratuita e gere uma chave. Use os modelos gratuitos para tarefas do dia a dia; quando precisar de um modelo pago, você decide na hora.

**O que dá de graça:** os modelos `:free` não cobram nada, com um limite diário de requisições. É a reserva mais barata que existe — literalmente de graça.

**Custo:** grátis, sem cartão. **Obrigatório:** recomendado — é o que dá fôlego ao sistema quando uma plataforma acaba a cota.

---

## Passo 8 — Contas PAGAS que você já tenha (opcional)

**Por que vale a pena:** se você já assina algum plano pago, conecte-o — a cota é maior, os modelos são melhores e o sistema fica mais potente sem custo novo (você já paga).

- **Claude Pro ou Max:** mais mensagens por dia e modelos mais capazes. Conecte no Muse e no Claude Code.
- **ChatGPT Plus:** acesso ao GPT com cota maior.
- **Google AI Pro / Ultra:** aumenta os limites do Gemini, do NotebookLM e do Antigravity.
- **Qualquer outro que você já assine:** vale conectar, desde que a plataforma tenha integração com o Muse.

**Regra de ouro:** não assine nada novo só para montar o sistema — o básico grátis já funciona. Só conecte o que você **já paga**. E nunca passe senha, chave ou dado de cartão no chat: a conexão é feita nas telas oficiais de cada serviço, ou pelo cofre seguro do Muse.

**Custo:** o que você já paga. **Obrigatório:** não — opcional.

---

## Passo 9 — Instale o Antigravity grátis (braço de execução)

**Por que vale a pena:** o Antigravity (do Google) é o **braço de execução** do sistema: um aplicativo que roda agentes de IA para escrever código e executar tarefas de conhecimento, em paralelo, no seu computador. Enquanto o Muse planeja e organiza, o Antigravity executa — inclusive com vários agentes ao mesmo tempo. É o que transforma "o Muse sabe fazer" em "está feito".

**Como fazer:**
1. Baixe o Antigravity em `antigravity.google` e instale com sua conta Google.
2. Comece pelo plano individual gratuito. Use-o para tarefas de código e execução; peça ao Muse para delegar a ele quando a tarefa for de execução.

**Limites do plano grátis (conferido em 09/12/2026):** plano individual a US$ 0, com uma cota de agentes que recarrega semanalmente e conclusões de código (Tab) ilimitadas. Os modelos incluídos no grátis são os Gemini; os modelos Claude (Sonnet/Opus 5.5) ficam atrás dos planos pagos (Pro, US$ 19,99/mês). **Atenção:** a lista de modelos do plano grátis muda com frequência — confira na página oficial antes de contar com um modelo específico.

**Custo:** grátis. **Obrigatório:** recomendado — é o executor do sistema.

---

## Passo 10 — Ligue tudo no Muse

**Por que vale a pena:** as peças só viram sistema quando o Muse sabe que elas existem e onde estão. Este passo é uma conversa, não uma instalação.

**Como fazer — diga ao seu Muse:**
1. *"Instalei o SUPER-JARVIS. Me guia no setup."* — ele usa a skill de setup para conferir cada passo com você.
2. Onde está seu cofre do Obsidian e o que ele deve guardar lá.
3. Quais planilhas do Sheets ele deve acompanhar.
4. Quais contas de IA você criou (só os nomes das plataformas — **nunca as chaves no chat**).
5. Se conectou alguma conta paga, qual é.

Depois disso, o Muse passa a **sugerir** sozinho: quando você pedir algo, ele lembra de olhar o Obsidian, de consultar o NotebookLM, de conferir a planilha, de escolher o modelo com cota livre. É aí que o sistema começa a parecer "inteligente".

**Custo:** grátis. **Obrigatório:** sim — é o passo que liga tudo.

---

## Passo 11 — Deixe o Muse acessar seu WhatsApp Web (opcional, só com sua permissão)

**Por que vale a pena:** com acesso ao seu WhatsApp, o Muse vira seu secretário de mensagens: ele lê as conversas, responde por você, manda recados e avisa quando chega algo importante — sem você precisar ficar colado no celular. É o passo que mais faz o sistema parecer "um assistente de verdade", porque o WhatsApp é onde a vida acontece.

**Como liberar o acesso:**
1. Diga ao seu Muse que você quer liberar o WhatsApp.
2. Ele abre o WhatsApp Web no navegador dele (uma página do WhatsApp, no computador).
3. Você vincula a sua conta: o WhatsApp Web mostra um código para digitar no seu celular, ou um QR Code para apontar a câmera — siga o que aparecer na tela. É o mesmo processo de vincular o WhatsApp Web num computador qualquer.
4. Pronto: a partir daí o Muse enxerga suas conversas e pode agir nelas — **só com a sua permissão, e só quando você pedir**.

**O que ele pode fazer com o acesso:**
- Ler as conversas e resumir o que chegou (por exemplo: "o que tem de pendente no grupo da família?").
- Responder por você, com as suas palavras, quando você pedir — ele mostra o texto antes de enviar, e só envia depois que você aprovar.
- Mandar um recado para uma pessoa ou grupo, sempre uma mensagem de cada vez, e confirmar que foi entregue.

**Avisos importantes:**
- **A sessão pode cair de tempos em tempos.** É normal: o WhatsApp Web desvincula sozinho de vez em quando, e aí é só vincular de novo, do mesmo jeito.
- **O Muse nunca manda nada por conta própria.** Nenhuma mensagem sai sem você pedir ou aprovar. Ele não responde ninguém sozinho.
- **Suas mensagens continuam sendo suas.** O acesso é só para o Muse trabalhar para você — ele não compartilha suas conversas com ninguém.

**Custo:** grátis. **Obrigatório:** não — opcional, mas é o passo que mais muda o dia a dia.

---

## Passo 12 — Deixe o Muse acessar seu e-mail institucional (Zimbra e outros, opcional)

**Por que vale a pena:** muita gente tem um e-mail do trabalho ou da instituição — por exemplo, um **Zimbra** ou outro sistema de e-mail institucional — que não é o Gmail pessoal. Com acesso a ele, o Muse lê os e-mails, aprende o seu jeito de escrever, redige respostas por você e organiza tudo: contatos, e-mails, orçamentos e anexos. É como ter um secretário que conhece o seu trabalho.

**Como fazer:**
1. Diga ao seu Muse qual é o sistema de e-mail (por exemplo, Zimbra) e o endereço do webmail (a página onde você entra no e-mail pelo navegador).
2. Ele abre o webmail e pede para você fazer o login — você digita a sua senha na tela oficial do serviço (nunca no chat).
3. Depois do login, ele lê os e-mails e começa a aprender o seu jeito de escrever: como você cumprimenta, como fecha, o que você costuma responder.

**O que ele pode fazer com o acesso:**
- Ler os e-mails recebidos e enviados e resumir o que precisa da sua atenção.
- Aprender o seu estilo de escrita e redigir respostas no seu tom — **sempre mostrando o texto antes, e só enviando depois que você confirmar**.
- Organizar contatos (quem é quem, qual o e-mail de cada um), e-mails por assunto, orçamentos e anexos, para você achar tudo rápido depois.

**A questão da semente (autenticação em dois fatores):** muitos e-mails institucionais pedem, além da senha, um código que muda a cada 30 segundos, gerado por um aplicativo autenticador no celular. Para o Muse entrar sozinho nesse e-mail, ele precisa gerar esse código na hora do login — e para isso ele precisa da **semente**, que é o código secreto por trás do aplicativo autenticador. A semente é como uma senha: quem tem ela, entra na conta. Você tem duas opções:
1. **Entregar a semente ao Muse por um meio seguro:** o Muse tem um armazenamento seguro (o cofre de credenciais) onde a semente fica guardada, sem aparecer em conversa nenhuma. **Nunca cole a semente no chat** — conversa de chat não é lugar de senha.
2. **Guardar a semente com você:** você não entrega nada ao Muse. Cada vez que ele precisar entrar no e-mail, ele avisa e você digita o código do seu aplicativo autenticador na hora. Dá um pouco mais de trabalho, mas nada sai do seu celular.

Qualquer uma das duas funciona — escolha a que deixar você mais tranquilo. E lembre: o Muse nunca envia, responde, apaga ou move e-mail nenhum sem a sua confirmação.

**Custo:** grátis. **Obrigatório:** não — opcional, só se você tiver um e-mail institucional e quiser essa ajuda.

---

## Checklist final — como saber se deu certo

Marque cada item e confira com o Muse:

- [ ] Conta Google criada e funcionando
- [ ] Conta GitHub criada; repositório SUPER-JARVIS marcado com Star
- [ ] Skills do repositório instaladas no Muse
- [ ] Obsidian instalado, com um cofre criado e pelo menos 1 nota
- [ ] NotebookLM com 1 caderno e pelo menos 2 fontes, e 1 pergunta respondida
- [ ] 1 planilha no Google Sheets criada (ou uma existente indicada ao Muse)
- [ ] Conta no Google AI Studio (Gemini) criada
- [ ] Conta no claude.ai criada
- [ ] Conta no OpenRouter criada
- [ ] (Opcional) Conta paga conectada, se você já tiver alguma
- [ ] Antigravity instalado no plano gratuito
- [ ] Muse sabe onde estão cofre, planilhas e contas (passo 10 feito)
- [ ] (Opcional) WhatsApp Web liberado para o Muse, com permissão explícita (passo 11)
- [ ] (Opcional) E-mail institucional (Zimbra ou outro) ligado ao Muse, com a semente guardada no cofre seguro ou o código digitado por você (passo 12)

**Teste rápido de que está tudo ligado:** peça ao Muse *"o que você sabe sobre mim até agora?"*. Ele deve responder usando o que está no Obsidian — se responder só com o que está na conversa, o cofre ainda não está ligado. Peça para ele corrigir.

---

## Tabela de custos (resumo)

| Item | Custo | Obrigatório? |
| --- | --- | --- |
| Conta Google | Grátis | Sim |
| Conta GitHub | Grátis | Recomendado |
| Skills do SUPER-JARVIS | Grátis | Sim |
| Obsidian (uso pessoal) | Grátis | Sim |
| NotebookLM / Gemini Notebook | Grátis | Recomendado |
| Google Sheets | Grátis | Recomendado |
| Gemini — Google AI Studio | Grátis | Recomendado |
| Claude — claude.ai | Grátis | Recomendado |
| OpenRouter (modelos `:free`) | Grátis | Recomendado |
| Antigravity (plano individual) | Grátis | Recomendado |
| WhatsApp Web (acesso do Muse) | Grátis | Não (opcional) |
| E-mail institucional (Zimbra e outros) | Grátis | Não (opcional) |
| Contas pagas que você já tenha | O que você já paga | Não (opcional) |

**Total do básico: R$ 0.** Nenhum passo deste guia exige cartão de crédito.

---

## O que fica para depois (avançado, opcional)

- **Hermes / Oracle (o "olheiro" 24h):** um agente que roda dia e noite numa máquina gratuita na nuvem (Oracle Cloud), pesquisando skills novas e trazendo ideias. É a parte mais difícil do sistema original — exige criar conta na nuvem, subir uma máquina virtual e configurar o agente. **Não faz falta no começo.** Deixe para quando o básico estiver rodando e você quiser o próximo nível.
- **Fábrica de skills:** depois que o sistema estiver no ar, você pode pedir ao Muse para transformar trabalhos repetidos em skills novas — o repositório já inclui a skill de criação e o fluxo da fábrica. Comece usando as skills prontas; criar as suas é o passo seguinte.
- **Automações e conectores extras:** Gmail, Agenda, Drive e outros conectores do Muse podem ser ligados depois, um de cada vez, conforme a necessidade.

---

## Avisos importantes

- **Nunca compartilhe senhas, chaves de API ou dados de cartão no chat.** Conexões são feitas nas telas oficiais de cada serviço, ou pelo cofre seguro do Muse. Se alguém (ou alguma IA) pedir sua senha no chat, não envie.
- **Contas gratuitas não pedem cartão.** Se algum cadastro pedir cartão de crédito para um plano anunciado como grátis, pare e confira se você está no site oficial.
- **Preços e limites mudam.** Os números deste guia foram conferidos em 09/12/2026. Antes de assinar qualquer plano pago, confira a página oficial do serviço.
- **Seus documentos são seus.** O NotebookLM e o Obsidian trabalham com os seus arquivos — não suba documento sensível (trabalho, dados pessoais) para nenhum serviço sem pensar antes se aquele serviço deve ter acesso a ele.
- **Um passo de cada vez.** Se travar em algum passo, peça ao Muse para ajudar naquele passo específico — não precisa refazer tudo.

---

## Fontes (conferido em 09/12/2026)

- NotebookLM / Gemini Notebook — plano grátis (100 cadernos, 50 fontes por caderno, resumos em áudio incluídos, cota de uso com recarga a cada ~5h): página de planos do Google e guias verificados contra o Help Center em 06/12/2026. Nome "Gemini Notebook" desde julho/2026 (mesmo produto).
- Antigravity — plano individual US$ 0, cota semanal, Tab ilimitado; modelos Gemini no grátis, Claude atrás do pago; Pro US$ 19,99/mês: página de preços do Google e revisões de novembro/2026.
- Gemini (Google AI Studio), Claude (claude.ai) e OpenRouter — existência de nível gratuito: conhecimento geral das plataformas; limites exatos não fixados neste guia porque mudam — conferir na página oficial de cada uma.
- Obsidian — gratuito para uso pessoal, cofre local: site oficial do Obsidian.

---

*Versão 1.0 — 09/12/2026. Publicado no repositório SUPER-JARVIS.*
