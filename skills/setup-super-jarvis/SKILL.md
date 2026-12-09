---
name: setup-super-jarvis
description: "Guia o usuário novo do SUPER-JARVIS pelo setup inicial: instalar as skills do repositório, montar a supermemória (Obsidian, NotebookLM e Google Sheets), criar contas gratuitas de IA (Gemini, Claude, OpenRouter), conectar contas pagas que ele já tenha, liberar o WhatsApp Web e ligar o e-mail institucional (Zimbra e outros), deixando o Muse potente como o sistema de referência, sem a parte do Hermes/Oracle. Use quando o usuário instalar o SUPER-JARVIS, perguntar como configurar o sistema, por onde começar, ou pedir para deixar o Muse dele mais potente. Use mesmo que ele não diga 'setup' explicitamente, se o pedido for montar o sistema do zero. NÃO use para criar contas, senhas ou chaves pelo usuário, nem para instalar o Hermes/Oracle, nem para tarefas de uso diário depois do setup pronto."
---

# Setup SUPER-JARVIS — guia de primeiros passos (v1.0, 09/12/2026, aprovado pelo Marcus)

> **Instalada v1.0 — 09/12/2026, aprovada pelo Marcus.** Skill de setup para quem instala o repositório SUPER-JARVIS. Guia completo em `docs/primeiros-passos.md` no repositório.

## Quando usar (e quando NÃO usar)

**Use quando:**
- O usuário instalou (ou está instalando) o SUPER-JARVIS e pergunta por onde começar
- O usuário pede para configurar o sistema, deixar o Muse mais potente, ou "montar tudo como no repositório"
- O usuário pergunta sobre Obsidian, NotebookLM, Sheets, contas gratuitas de IA ou Antigravity no contexto do setup
- O usuário pergunta sobre liberar o WhatsApp Web ou ligar o e-mail institucional (Zimbra e outros) no contexto do setup
- O usuário travou num passo do guia de primeiros passos e pede ajuda

**NÃO use quando:**
- O setup já está pronto e o pedido é uma tarefa do dia a dia (use a skill da tarefa, não esta)
- O usuário pede para instalar o Hermes/Oracle — essa parte é avançada e NÃO faz parte deste setup; explique que fica para depois e só com decisão explícita dele
- O usuário pede para criar conta, senha, chave ou assinatura por ele (esta skill guia, não executa cadastros)
- O usuário só quer saber o preço de um serviço isolado (responda direto, sem abrir o setup inteiro)

## O workflow

O guia completo é o documento de referência (`docs/primeiros-passos.md` no repositório). Esta skill conduz o usuário por ele, um passo de cada vez. Não pule passos sem o usuário concordar; não faça dois passos ao mesmo tempo.

1. **Descubra onde ele está.** Pergunte o que já foi feito (conta Google? skills instaladas? Obsidian?). Comece pelo primeiro passo pendente — nunca recomece do zero sem perguntar.
2. **Apresente o passo em linguagem simples.** Diga o que é, por que vale a pena (uma frase), e o que ele precisa fazer. Use o guia como fonte — não invente preços, limites ou procedimentos.
3. **Espere ele fazer.** Cadastros, downloads e instalações são feitos pelo usuário, no computador dele. Não peça senha, chave ou dado de cartão — e não aceite se ele oferecer no chat. Diga para guardar no gerenciador de senhas dele.
4. **Confirme o passo.** Antes de avançar, confirme com ele: "deu certo?". Se travou, ajude naquele passo específico — não recomece o guia.
5. **Registre o progresso.** Anote no Obsidian do usuário (se já existir) ou numa nota de setup: quais passos foram concluídos, quais contas foram criadas (só os nomes das plataformas — nunca valores de chaves), o que ficou pendente.
6. **Feche com o teste rápido.** No fim, rode o teste do guia: pergunte ao usuário para pedir *"o que você sabe sobre mim até agora?"* e confira se a resposta usa o Obsidian. Se não usar, o cofre ainda não está ligado — ajude a ligar antes de dar o setup como pronto.

## Verificar antes de entregar

Antes de dizer que o setup está pronto, confira com o usuário, item por item, o checklist final do guia:
- Conta Google, conta GitHub, skills instaladas
- Obsidian com cofre e pelo menos 1 nota
- NotebookLM com 1 caderno, 2 fontes e 1 pergunta respondida
- 1 planilha no Sheets (ou uma existente indicada)
- Contas gratuitas criadas (Gemini, Claude, OpenRouter)
- Antigravity instalado no plano gratuito
- Muse sabe onde estão cofre, planilhas e contas
- (Opcional) WhatsApp Web liberado, com permissão explícita do usuário
- (Opcional) E-mail institucional ligado (Zimbra e outros), com a semente guardada no cofre seguro ou o código digitado pelo usuário

Se algum item estiver pendente, diga qual e ofereça terminar — não declare o setup pronto com item faltando.

## O que NUNCA fazer

- **Nunca criar conta, senha, chave ou assinatura pelo usuário** — esta skill guia; cadastros são do usuário, nas telas oficiais.
- **Nunca pedir ou aceitar senha, chave de API ou dado de cartão no chat** — se o usuário oferecer, recuse e explique o porquê.
- **Nunca pedir ou aceitar a semente do autenticador (2FA) no chat** — a semente é como uma senha: quem tem ela, entra na conta. Ela só vai para o cofre seguro do Muse (se o usuário escolher essa opção) ou fica com o usuário, que digita o código na hora. Nunca sugira colar a semente numa conversa.
- **Nunca acessar o WhatsApp ou o e-mail do usuário sem a permissão explícita dele** — o acesso só existe quando ele liberar, e nenhuma mensagem ou e-mail sai sem a confirmação dele antes de enviar.
- **Nunca instalar ou configurar o Hermes/Oracle neste setup** — é a parte avançada e difícil; só com decisão explícita do usuário, num trabalho separado.
- **Nunca prometer que um plano grátis inclui um modelo específico** — listas de modelos mudam; mande conferir a página oficial.
- **Nunca inventar preço, limite ou procedimento sem fonte** — se não souber, diga que não sabe e mande conferir a página oficial.
- **Nunca declarar o setup pronto sem o checklist final conferido com o usuário.**
- **Nunca subir documento sensível do usuário para serviço externo** durante o setup (NotebookLM, Google etc.) sem ele pedir explicitamente.

## Erros comuns

- **Querer fazer tudo no mesmo dia** — o setup leva de 1 a 2 horas; se o usuário cansar, pare num passo concluído e retome depois. O progresso registrado permite retomar.
- **Pular o Obsidian achando que é "só nota"** — o cofre é a memória de longo prazo; sem ele, o sistema não lembra nada entre conversas. Insista (com jeitinho) na importância dele.
- **Confundir NotebookLM com "mais um chat"** — ele responde só com base nos documentos do usuário, com fonte citada. Explique a diferença: é a biblioteca que responde, não um chat genérico.
- **Achar que conta gratuita pede cartão** — não pede. Se algum cadastro pedir cartão para um plano anunciado como grátis, pare e confira se é o site oficial.
- **Achar que o WhatsApp "quebrou" quando a sessão cai** — a sessão do WhatsApp Web cai de tempos em tempos; é só vincular de novo, do mesmo jeito da primeira vez.
- **Tentar ligar o Hermes no primeiro dia** — é a parte difícil. Deixe para depois que o básico estiver rodando.

## Fechamento (resposta ao usuário)

Ao terminar um passo, responda em pt-BR, curto: o que foi concluído, qual é o próximo passo, e o que falta. Ao terminar o setup inteiro, resuma: o que foi montado, o que ficou pendente (se houver), e o teste rápido feito. Nunca recapitule todos os passos.

## Decisões registradas

1. **09/12/2026 — Rascunho v1.0.** Skill criada a pedido do Marcus (09/12, 08:44): quando alguém instalar o SUPER-JARVIS, o Muse sugere o setup completo (supermemória + contas grátis + contas pagas + Antigravity), sem Hermes/Oracle. Base: guia `docs/primeiros-passos.md`.
2. **09/12/2026 — Skill guia, não executa cadastros.** Por segurança, a skill nunca cria contas nem toca em credenciais — o usuário faz os cadastros nas telas oficiais.
3. **09/12/2026 — Hermes/Oracle fora do escopo.** A parte do olheiro 24h fica para um trabalho separado e avançado, só com decisão explícita do usuário.
4. **09/12/2026 — WhatsApp Web e e-mail institucional incluídos (v1.0 final).** A pedido do Marcus (09/12, 13:58), o guia ganhou os passos 11 (WhatsApp Web, com permissão explícita) e 12 (Zimbra e outros e-mails institucionais, com as duas opções para a semente do 2FA). Skill instalada no Muse e no Claude Code e publicada no repositório junto com o guia.

## Padrão mínimo de documento (obrigatório)

Todo documento ou planilha produzido com esta skill segue o padrão mínimo: título, caixa padronizada, fórmulas `.xlsx` com vírgula (nunca `;`), totais presentes e conferidos por recálculo no LibreOffice antes de entregar. Gerar ≠ entregar; conferir ≠ opcional.
