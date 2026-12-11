# jarvis-kit

Kit de skills e configurações do Muse do Marcus, montado para os colegas de trabalho dele no COpAb (e da igreja, para as skills da IPB) incorporarem no Muse deles.

> **Este kit transfere capacidades, não identidade.** Ele NÃO contém a alma do Muse do Marcus (SOUL.md), nem a voz dele, nem a memória, nem as contas, nem o conhecimento do WhatsApp e do Zimbra dele. O Muse de quem instalar vai continuar sendo o Muse dele — com a própria personalidade, a própria voz, as próprias contas e a própria memória.

## O que tem dentro

| Pasta / arquivo | O que é |
|---|---|
| `skills/` | 459 skills prontas para usar: documentos, planilhas e PDF, slides, Canva, vídeos, imagens, automação, pesquisa, tutoria, inglês, NotebookLM, Firecrawl, orquestração de agentes — e as skills de trabalho da Marinha (BONO, minutas, consolidação de metas, catalogação, homologação, pesquisa de preços, escalas de serviço — SisEscala — e e-mail de trabalho no Zimbra) e da igreja (EBD, sermões, panfletos, conteúdo reformado). Cada skill é uma pasta com um `SKILL.md` (o manual que o Muse segue). |
| `docs/primeiros-passos.md` | Guia de primeiros passos: como montar o sistema do zero (conta Google, GitHub, skills, Obsidian, NotebookLM, Sheets, contas grátis e pagas de IA, Antigravity, WhatsApp Web e e-mail institucional) — tudo grátis no básico, sem a parte do Hermes/Oracle. A skill `setup-super-jarvis` guia o setup passo a passo. |
| `docs/como-configurar.md` | Guia de configuração de trabalho (COpAb): como ligar o BONO, o Zimbra, a pesquisa de preços e o AtaCotada — tudo com as credenciais de quem está configurando, nunca as do Marcus. |
| `docs/sistema-jarvis-hermes.md` | Como ficou resolvido o sistema: o trio, a relação Jarvis ↔ Hermes, o olheiro, o programa de estudos e as skills de design e vídeo absorvidas em 06/12/2026. |
| `docs/workflow-trio-muse-claude-antigravity.md` | O desenho do trio: Muse como orquestrador, Claude como conselheiro imediato e Antigravity como braços executores gratuitos — com canais, regras de roteamento e economia de tokens. |
| `docs/improvements/` | O kit de operações (Fase 0): registro de melhorias, checagens de regressão, inventário de ativos, registro de adoção, registro de entregas, alvos de pesquisa e política de ciclo de vida append-only. |
| `orquestracao/` | O quadro de tarefas da orquestração: `README.md` com as regras (maker/checker, timeout de 30 min, nada em nome do usuário sem aprovação) e `members.json` com os papéis do trio. O quadro em si (`board.jsonl`) começa vazio — é você quem preenche com as suas tarefas. |
| `AGENTS.md` | Lições genéricas de operação (ex.: reinício da VM apaga pacotes instalados via apt; um arquivo gerado só está entregue quando vai anexado na resposta). |

## Comece por aqui

**Novo no kit? Leia o guia de primeiros passos: [`docs/primeiros-passos.md`](docs/primeiros-passos.md).** Ele mostra a ordem certa de montar tudo, do zero ao sistema ligado — conta Google, GitHub, skills, Obsidian, NotebookLM, Sheets, contas gratuitas (e pagas, se você já tiver) de IA, Antigravity, WhatsApp Web e e-mail institucional. Depois de instalar as skills, peça ao seu Muse: *"instalei o SUPER-JARVIS, me guia no setup"* — a skill `setup-super-jarvis` conduz o guia com você, um passo de cada vez.

## O que NÃO tem (de propósito)

- **A alma (SOUL.md) e a voz:** a personalidade e a voz do Muse do Marcus ficam com ele. O Muse de quem instalar tem a própria alma e a própria voz.
- **O conhecimento do WhatsApp e do Zimbra dele:** mensagens, e-mails, contatos, contas, credenciais e a semente do autenticador (TOTP) ficam fora do kit. A skill de e-mail de trabalho (`email-trabalho-marcus`) está no kit com placeholders — troque `<seu-email>`, `<seu nome>`, `<seu ramal>` e `<seu telefone>` pelos seus antes de usar.
- **Memória, diário e dados pessoais:** nada de `MEMORY.md`, notas de memória, telefone, endereço, e-mails, CPFs ou credenciais. Todos os arquivos foram verificados antes da publicação.
- **O quadro de tarefas dele** (`board.jsonl`): as tarefas do Marcus não vêm junto — o quadro começa vazio.

## Como instalar no Muse de quem instalar

### Opção A — copiar as skills (mais simples)

1. Baixe ou clone este repositório.
2. Copie as pastas de `skills/` para `~/workspace/custom-skills/` no Muse de quem instalar.
3. Peça ao Muse para procurar as skills (ele indexa sozinho). Pronto: ele passa a saber usar cada uma.

### Opção B — importar via Agentman

1. No Agentman, crie uma skill nova e cole o conteúdo do `SKILL.md` da skill que quiser.
2. Repita por skill. (O importador do GitHub não aceita repositórios com muitos arquivos — por isso é um por vez.)

### Depois de instalar

1. **Leia o workflow do trio** (`docs/workflow-trio-muse-claude-antigravity.md`) e diga ao Muse quais papéis valem para você: ele pode ser o orquestrador, com Claude e Antigravity ajudando — ou só ele, no começo.
2. **Comece o quadro** (`orquestracao/README.md`): crie um `board.jsonl` com as suas tarefas (pronta / em andamento / travada / feita).
3. **Use o kit de operações** (`docs/improvements/`): registre o que der errado e o que melhorar — é assim que o Muse fica mais afiado com o tempo.
4. **Conecte as CONTAS DE QUEM INSTALAR:** Google, Canva, GitHub, WhatsApp e o que mais usar. As contas do Marcus NÃO vêm no kit — cada Muse conecta as contas do seu próprio usuário.
5. **Configure o trabalho** (`docs/como-configurar.md`): BONO, Zimbra, pesquisa de preços e AtaCotada — com as suas credenciais, nunca as do Marcus.

## Licença e origem

Skills importadas de catálogos públicos mantêm a licença e a origem indicadas em cada `SKILL.md`. As skills autorais do Marcus estão aqui para uso pessoal de quem instalar — não para revenda.
