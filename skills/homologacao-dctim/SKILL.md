---
name: "homologacao-dctim"
description: "Deixa sistemas digitais (SD) da Marinha do Brasil no padrão da DCTIM e prepara o pacote de homologação. Use para diagnosticar um sistema contra as normas (DCTIMARINST 33-06B e 30-17, DCTIMBOTEC 31/002/2020 e 30/002/2023, LGPD, e-MAG), corrigir código (senha, bloqueio, HTTPS, cifragem AES, registro de operações, perfis, PostgreSQL, acessibilidade), criar instaladores para qualquer pessoa (Windows .exe, Ubuntu .deb e Oracle Linux/Red Hat .rpm, testados no GitHub Actions) e gerar em Word editável DVS (Anexo B), DAIS (Anexo C), Termo de Aceitação (Anexo G), Formulário LGPD, Anexo A (Resumo de SI), Manual do Usuário, Documentação do Sistema e anexo ao Plano de Contingência. Acione também quando o usuário falar em homologar sistema, DCTIM, CTIM, OM Reguladora, \"sistema feito na OM\", falhas apontadas pela Informática, LGPD em sistema da MB, hospedagem no CLTI, instalador do sistema, ou pedir para revisar ou regenerar esses documentos, mesmo sem citar a norma."
---

# Homologação de Sistemas Digitais na DCTIM

Esta skill reúne o que foi aprendido levando um sistema real (SISFERIAS, do COpAb) do "feito na
OM e hospedado na Vercel" até a versão homologável, com os documentos do ofício. Ela serve para
três tipos de pedido, que costumam vir juntos:

1. **Diagnóstico**: o sistema atende às normas? O que falta?
2. **Adequação**: corrigir o código e testar.
3. **Documentação**: gerar e manter os documentos de homologação.

## Como trabalhar

### 1. Entenda o contexto da OM antes de escrever qualquer coisa

Pergunte (ou extraia da conversa) e registre, porque aparecem em todos os documentos:

- **OM solicitante e desenvolvedora** (ex.: COpAb) e a quem é subordinada (ex.: DAbM).
- **OM Reguladora / OMREL**: dona do assunto na MB (ex.: DPM para pessoal). Ela dá o parecer da
  seção 12 do DVS e encaminha à DCTIM.
- **Quem homologa**: DCTIM (parecer) e CTIM (varredura de vulnerabilidades).
- **Controlador** dos dados (normalmente o Titular da OM) e **Encarregado** pelo tratamento.
  Use o **cargo**, nunca o nome de uma pessoa (o sistema deve ser instalável por outras OM).
- Quem é o "dono" do sistema na OM (área de negócio) e quem é a área de TI (Divisão de Informática).

O que não souber fica **em vermelho** no documento, nunca inventado.

### 2. Diagnóstico

Leia `references/02-requisitos-tecnicos.md` (o checklist completo, item a item, com como testar)
e `references/06-diagnostico-inicial.md` (os problemas que mais aparecem em sistemas feitos na OM:
senha fixa no código, banco exposto ao navegador, chave de API no front-end, hospedagem pública,
dados de todos enviados ao navegador, perfis que só escondem a tela).

Verifique no **código**, não só na tela: cada permissão precisa ser recusada pelo servidor. Entregue o
diagnóstico como tabela "requisito | item da norma | situação | o que fazer", separando:
- o que é do **sistema** (código);
- o que é da **OM** (documentos, certificado do CTIM, Plano de Contingência, HRL, antivírus);
- o que é **recomendação** e não obrigação (SCORE, GitLab da MB, e-MAG).

### 3. Adequação do código

Siga `references/03-padroes-de-implementacao.md`. Ele traz os padrões que passaram na revisão:
- senha bcrypt(SHA-256(id:senha)) com regra de 10 caracteres;
- bloqueio após 5 erros;
- senha provisória com troca obrigatória;
- sessão em cookie HttpOnly/Secure;
- área administrativa com reconfirmação de senha;
- cifragem AES-256-GCM com índice cego;
- registro de operações só de inserção, com usuário de banco de privilégio mínimo;
- perfis hierárquicos verificados no servidor;
- Aviso de Privacidade;
- acessibilidade com axe-core.

Há código real e testado em `assets/codigo-referencia/` (Node/Express/PostgreSQL/React). Em outra
stack, use-o como especificação do comportamento.

Para cada mudança, siga `references/04-testes-e-entrega.md`:
- testes de API para cada regra e cada recusa;
- teste de navegador com 5 contas fictícias percorrendo todas as telas;
- verificação de acessibilidade;
- teste de atualização a partir da versão anterior com dados.

Só diga que está pronto com os testes passando, e diga os números.

### 4. Documentos

Leia `references/01-processo-e-documentos.md`. Ele explica:
- o processo da 33-06B;
- a lista do que vai com o ofício;
- quem assina cada documento;
- o que cada seção pede;
- os itens que confundem (DAIS 2.3.2/2.3.3, Formulário LGPD, Anexo A).

**Os 7 documentos do ofício** (mais o ofício da OM, pela cadeia de comando):

| # | Documento | Norma |
|---|---|---|
| 1 | DVS – Documento de Visão de Software | DCTIMARINST 33-06B, Anexo B |
| 2 | Formulário de Desenvolvimento em Conformidade com a LGPD | DCTIMARINST 30-17, Anexo |
| 3 | DAIS – Arquitetura, Infraestrutura e Sustentação | DCTIMARINST 33-06B, Anexo C |
| 4 | Resumo de Definições de SI (Anexo A) | DCTIMBOTEC 31/002/2020 |
| 5 | Termo de Aceitação de SD | DCTIMARINST 33-06B, Anexo G |
| 6 | Manual do Usuário | documentação do usuário (DAIS 3.2) |
| 7 | Documentação do Sistema (instalação + conformidade) | documentação do sistema (DAIS 3.2) |

Fora do ofício, mas exigido pela DCTIMARINST 30-17, item 4.2: o **anexo ao Plano de Contingência**
da OM (resposta a incidentes e recuperação de desastres). Ele fica na OM.

**Como gerar:** os modelos ficam em `scripts/gerador/` (docx-js). Estão preenchidos com o SISFERIAS
como exemplo completo.
1. Copie a pasta para o trabalho.
2. Reescreva o conteúdo para o novo sistema, mantendo as seções do modelo oficial.
3. Rode `NODE_PATH=$(npm root -g) node gerar.js <pasta-saida>`. Precisa do pacote `docx` instalado.

O passo a passo, a convenção de marcação e a conversão para PDF estão em
`references/05-gerador-de-documentos.md`. Os PDFs dos modelos oficiais em branco estão em
`assets/modelos-oficiais/`, e os documentos prontos do SISFERIAS em `assets/exemplo-sisferias/`.
Abra-os para ver o resultado esperado.

Regras de redação que evitam devolução:
- **Descreva só o que o sistema faz de verdade.** Leia o código antes de escrever funcionalidades.
  Se o usuário pedir algo que não existe ("integrado ao SIGAD", "detecta papeleta sem assinatura"),
  escreva a versão exata e explique por quê: o avaliador vai pedir a prova da integração.
- Não use "SOA" para uma API REST comum: isso enquadra o projeto na MDS-MB-SOA, com artefatos extras.
- Cargos, não nomes. Prazos e números sugeridos ficam em vermelho até a OM confirmar.
- Versão do sistema e números de testes iguais em todos os documentos e na tela de login.
- Antes de entregar, rode `python3 scripts/campos_vermelhos.py *.docx` para listar o que falta preencher.
  Para a versão final, use `--limpar` no arquivo já preenchido.

### 5. Instalação para qualquer pessoa

"Qualquer um consegue instalar" é argumento forte para a homologação e para outras OM adotarem o sistema.
Entregue instalador para Windows (.exe), Ubuntu (.deb) e, se a OM usar, Oracle Linux/Red Hat (.rpm), com runtime e banco embutidos, serviço,
firewall e senha inicial. Os dados nunca são apagados. Tudo é testado de verdade nas duas plataformas no CI
antes de publicar. Veja `references/08-instaladores.md` e o código em `assets/codigo-referencia/instaladores/`.

### 6. Entrega e acompanhamento

- Mande Word editável **e** PDF. Os PDFs saem com os campos em vermelho e servem para conferência;
  a OM preenche o Word, exporta e assina digitalmente.
- A versão instalada no servidor de homologação precisa ser a mesma que os documentos descrevem.
  Sempre diga qual versão instalar e como atualizar mantendo os dados.
- A cada mudança de código que altere o comportamento descrito, atualize os documentos e regenere
  todos. Também atualize as capturas do manual se a tela mudou, e o PDF do manual que vai no instalador.
- Pedido de "todos os documentos": entregue o **pacote organizado** (roteiro, pasta Word e pasta PDF),
  com a contagem dos campos em vermelho por documento. Veja `references/05-gerador-de-documentos.md`.
- **Nunca** use nome, NIP ou NUP de modelos reais em telas, testes ou documentos. Exemplos sempre
  claramente fictícios.

## Arquivos desta skill

| Caminho | Quando ler |
|---|---|
| `references/01-processo-e-documentos.md` | Processo 33-06B, papéis das OM, conteúdo de cada documento, assinaturas, itens confusos |
| `references/02-requisitos-tecnicos.md` | Checklist de cada norma com como atender e como verificar; respostas do Anexo A; inventário LGPD |
| `references/03-padroes-de-implementacao.md` | Como implementar cada requisito (padrões e armadilhas) |
| `references/04-testes-e-entrega.md` | Testes que convencem, verificação antes de publicar, versões e atualização |
| `references/05-gerador-de-documentos.md` | Uso dos scripts de geração (docx-js, PDF, capturas do manual, Documentação do Sistema) |
| `references/06-diagnostico-inicial.md` | Problemas típicos de sistemas feitos na OM e como responder à Divisão de Informática |
| `references/07-licoes-aprendidas.md` | Erros que já aconteceram e como evitá-los |
| `references/08-instaladores.md` | Instaladores Windows (.exe, Inno Setup) e Ubuntu (.deb), pacote com Node embutido, testes reais no GitHub Actions, download com um clique, fotos do assistente, acesso pela rede |
| `scripts/gerador/` | Geradores dos documentos (exemplo SISFERIAS) |
| `scripts/documentacao/` | Capa, CSS e impressão em PDF da Documentação do Sistema; `roteiro-homologacao.md` (modelo do LEIA-ME do pacote final) |
| `scripts/medir-cabecalho-exemplo.mjs` | Mede sobreposição no cabeçalho em várias larguras e tira os prints (Playwright) |
| `scripts/capturas-manual-exemplo.mjs` | Exemplo de captura automática das telas para o manual (Playwright, dados fictícios) |
| `scripts/campos_vermelhos.py` | Lista ou limpa os campos em vermelho dos .docx |
| `assets/modelos-oficiais/` | PDFs oficiais em branco: Anexos B, C e G da 33-06B; anexo da 30-17 |
| `assets/exemplo-sisferias/` | Os 8 documentos prontos do SISFERIAS e o CONFORMIDADE.md de exemplo |
| `assets/codigo-referencia/` | Código de referência: autenticação, cifragem, registro de operações, TLS, backup, acessibilidade, testes, CI, instaladores (`instaladores/`), documento Word gerado no navegador (`front/requerimento.ts`), cabeçalho responsivo (`front/Header.tsx`), trava do banco após queda (`server`/`instaladores/pgembed.js`, `testes/trava-banco.test.mjs`) |
