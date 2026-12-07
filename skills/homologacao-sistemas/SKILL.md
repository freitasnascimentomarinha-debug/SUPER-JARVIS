---
name: "homologacao-sistemas"
description: "Leva um sistema digital interno ao padrão de homologação da sua organização e prepara o pacote de homologação. Use para diagnosticar um sistema contra as normas aplicáveis (segurança, privacidade/LGPD, acessibilidade), corrigir o código (senha, bloqueio, HTTPS, cifragem, registro de operações, perfis, banco de dados), criar instaladores para qualquer pessoa (Windows .exe e Linux .deb/.rpm, testados em CI) e gerar em formato editável os documentos do pacote: visão do software, arquitetura/infraestrutura/sustentação, termo de aceitação, formulário de privacidade, resumo de segurança, manual do usuário, documentação do sistema e anexo ao plano de contingência. Acione também quando o usuário falar em homologar sistema, adequar sistema a norma, ou pedir para revisar ou regenerar esses documentos."
---

# Homologação de Sistemas Digitais Internos

Esta skill reúne o método para levar um sistema feito internamente ("feito na
unidade e hospedado em ambiente público ou improvisado") até a versão
homologável, com os documentos do ofício. Ela serve para três tipos de pedido,
que costumam vir juntos:

1. **Diagnóstico**: o sistema atende às normas? O que falta?
2. **Adequação**: corrigir o código e testar.
3. **Documentação**: gerar e manter os documentos de homologação.

**Adaptação obrigatória:** os nomes das normas, dos documentos e dos órgãos
abaixo são genéricos. Substitua-os pelos da norma de homologação da sua
organização (e pelos modelos oficiais dela) antes de usar a skill. Nada aqui
pressupõe uma norma, um órgão ou um sistema específicos.

## Como trabalhar

### 1. Entenda o contexto da organização antes de escrever qualquer coisa

Pergunte (ou extraia da conversa) e registre, porque aparecem em todos os
documentos:

- **Unidade solicitante e desenvolvedora** e a quem é subordinada.
- **Unidade reguladora**: dona do assunto na organização. Ela dá o parecer
  técnico e encaminha ao órgão homologador.
- **Quem homologa**: o órgão que emite o parecer e o que faz a varredura de
  vulnerabilidades.
- **Controlador** dos dados (normalmente o titular da unidade) e
  **Encarregado** pelo tratamento. Use o **cargo**, nunca o nome de uma pessoa
  (o sistema deve ser instalável por outras unidades).
- Quem é o "dono" do sistema na unidade (área de negócio) e quem é a área de
  TI.

O que não souber fica **marcado como pendente** no documento, nunca inventado.

### 2. Diagnóstico

Monte o checklist completo das normas aplicáveis (segurança, privacidade e
proteção de dados, acessibilidade) e verifique item a item, com como testar
cada um. Os problemas que mais aparecem em sistemas feitos internamente:

- senha fixa no código;
- banco de dados exposto ao navegador;
- chave de API no front-end;
- hospedagem pública sem controle de acesso;
- dados de todos os usuários enviados ao navegador;
- perfis que só escondem a tela (sem verificação no servidor).

Verifique no **código**, não só na tela: cada permissão precisa ser recusada
pelo servidor. Entregue o diagnóstico como tabela "requisito | item da norma |
situação | o que fazer", separando:

- o que é do **sistema** (código);
- o que é da **organização** (documentos, certificado de varredura,
  plano de contingência, antivírus);
- o que é **recomendação** e não obrigação.

### 3. Adequação do código

Padrões que costumam passar na revisão:

- senha com hash forte (ex.: bcrypt) e regra de tamanho mínimo;
- bloqueio após 5 tentativas com erro;
- senha provisória com troca obrigatória no primeiro acesso;
- sessão em cookie HttpOnly/Secure;
- área administrativa com reconfirmação de senha;
- cifragem de dados sensíveis (ex.: AES-256-GCM com índice cego);
- registro de operações só de inserção, com usuário de banco de privilégio
  mínimo;
- perfis hierárquicos verificados no servidor;
- Aviso de Privacidade;
- acessibilidade verificada com ferramenta automatizada (ex.: axe-core).

Para cada mudança, teste de verdade:

- testes de API para cada regra e cada recusa;
- teste de navegador com 5 contas fictícias percorrendo todas as telas;
- verificação de acessibilidade;
- teste de atualização a partir da versão anterior com dados.

Só diga que está pronto com os testes passando, e diga os números.

### 4. Documentos

**Os documentos do pacote** (mais o ofício da unidade, pela cadeia de comando):

| # | Documento | Conteúdo |
|---|---|---|
| 1 | Documento de Visão do Software | o que o sistema faz, para quem, em que contexto |
| 2 | Formulário de Conformidade com a LGPD | base legal, dados tratados, direitos dos titulares |
| 3 | Arquitetura, Infraestrutura e Sustentação | arquitetura, hospedagem, sustentação |
| 4 | Resumo de Definições de Segurança | controles de segurança da informação |
| 5 | Termo de Aceitação | aceite formal do sistema |
| 6 | Manual do Usuário | uso do sistema, passo a passo |
| 7 | Documentação do Sistema | instalação + conformidade |

Fora do pacote, mas normalmente exigido: o **anexo ao Plano de Contingência**
da unidade (resposta a incidentes e recuperação de desastres). Ele fica na
unidade.

**Como gerar:** monte os modelos a partir dos modelos oficiais da sua
organização (em branco), mantendo as seções do modelo oficial, e preencha com
o conteúdo do sistema. Use um gerador (ex.: script que produz .docx editável)
para manter todos os documentos consistentes.

Regras de redação que evitam devolução:

- **Descreva só o que o sistema faz de verdade.** Leia o código antes de
  escrever funcionalidades. Se o usuário pedir algo que não existe
  ("integrado ao sistema X", "detecta documento sem assinatura"), escreva a
  versão exata e explique por quê: o avaliador vai pedir a prova da
  integração.
- Não use jargão de arquitetura (ex.: "SOA") para uma API comum: isso pode
  enquadrar o projeto num padrão com artefatos extras.
- Cargos, não nomes. Prazos e números sugeridos ficam marcados como pendentes
  até a unidade confirmar.
- Versão do sistema e números de testes iguais em todos os documentos e na
  tela de login.
- Antes de entregar, liste o que falta preencher em cada documento.

### 5. Instalação para qualquer pessoa

"Qualquer um consegue instalar" é argumento forte para a homologação e para
outras unidades adotarem o sistema. Entregue instalador para Windows (.exe) e
Linux (.deb e, se a organização usar, .rpm), com runtime e banco embutidos,
serviço, firewall e senha inicial. Os dados nunca são apagados. Tudo é testado
de verdade nas plataformas no CI antes de publicar.

### 6. Entrega e acompanhamento

- Mande o formato editável **e** PDF. Os PDFs saem com os campos pendentes
  marcados e servem para conferência; a unidade preenche o editável, exporta
  e assina digitalmente.
- A versão instalada no servidor de homologação precisa ser a mesma que os
  documentos descrevem. Sempre diga qual versão instalar e como atualizar
  mantendo os dados.
- A cada mudança de código que altere o comportamento descrito, atualize os
  documentos e regenere todos. Também atualize as capturas do manual se a
  tela mudou, e o PDF do manual que vai no instalador.
- Pedido de "todos os documentos": entregue o **pacote organizado** (roteiro,
  pasta editável e pasta PDF), com a contagem dos campos pendentes por
  documento.
- **Nunca** use nome, identificador pessoal ou número de processo reais em
  telas, testes ou documentos. Exemplos sempre claramente fictícios.
