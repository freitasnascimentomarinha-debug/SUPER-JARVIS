# Lições aprendidas (SISFERIAS, versões 2.0 a 3.1.5)

Cada item aconteceu de verdade. Leia antes de mexer num sistema parecido.

## Escopo e decisões
- **Comece pelas normas, não pela tecnologia preferida.** A primeira migração foi para SQLite ("mais
  simples de instalar"), e depois descobrimos que a 30/002 exige PostgreSQL. Foi refeita. O PostgreSQL
  embutido manteve a instalação simples.
- **Pergunte as decisões de negócio que mudam permissões.** Exemplos: quem desbloqueia senhas
  (só o setor de pessoal ou também o encarregado), se o admin pode editar o registro de quem está
  bloqueado, se a exclusão de usuário apaga os registros dele. Recomende a opção mais segura e mais
  fácil de explicar à DCTIM.
- **Cada restrição nova cria uma necessidade.** Na 3.0.5, o encarregado perdeu a área
  administrativa e, junto, os únicos atalhos para editar e imprimir os registros do setor. Isso só
  foi visto na versão seguinte. Ao restringir, pergunte por onde o perfil faz agora o trabalho
  legítimo.
- **Perfis intermediários aparecem.** Diretor e vice precisavam ver tudo sem administrar. Foi criado
  o perfil de consulta (`read_only`). Pense nisso desde o início: gestor, consulta, encarregado e
  usuário.

## Código
- **Atualização sem trancar ninguém fora**: ao restringir a área administrativa a um subgrupo, as
  instalações antigas podem não ter ninguém nesse subgrupo. Corrija ao iniciar, não só numa migração:
  backups importados e dados migrados depois da migração também podem gerar a situação.
- **Colunas novas**: migração idempotente **e** definição no esquema usado por importação e
  exportação. Teste a migração de versões antigas.
- **Race condition em modal**: o Aviso de Privacidade abria antes dos dados chegarem e mostrava o
  Encarregado genérico. Use um estado "carregando" e espere por ele no teste (`data-loaded`).
- **Dados de outras pessoas no payload**: a tela escondia, mas a API mandava. Teste o JSON, não a
  tela.
- **Pasta de rede lenta travando o servidor**: a cópia de backup precisa de tempo limite e de rodar
  em segundo plano.
- **Impressão sem internet**: a janela de impressão usava CDN e saía sem layout na rede interna.
- **Paleta para acessibilidade**: escurecer as cores resolve o contraste, mas pode piorar a
  identidade visual e o calendário. Mostre prints antes e depois e deixe o usuário decidir.
- **`npm install` pode reescrever o lockfile** (ex.: remover entradas opcionais de outra
  plataforma). Confira o diff do lock e se as dependências opcionais do pacote de Windows continuam lá.

## Testes
- **Teste de tela sobre `dist/` antigo**: sempre `npm run build` antes do teste de navegador.
- **Não edite durante a bateria.**
- **Fixtures repetidas**: um teste novo que cadastra "Eva" quebrou um teste posterior que também
  cadastrava "Eva". Use nomes, e-mails e NIPs únicos por bloco.
- **"Flake" não é causa.** Quando falhou, era seletor errado, build antigo ou condição de corrida
  real.
- **O que não dá para testar no ambiente** (serviço do Windows, varredura do CTIM, Docker sem acesso
  ao Hub): diga explicitamente e peça a conferência à TI.

## Documentos
- **Só escreva o que existe.** "Integrado ao SIGAD" quando só se digita o NUP gera pedido de
  documentação de integração. "Detecta papeleta sem assinatura" quando detecta "parcela iniciada sem
  NUP" é afirmação falsa. Escreva a versão exata e explique ao usuário.
- **"SOA" enquadra na MDS-MB-SOA.** Use "arquitetura em camadas com API REST própria".
- **Encarregado de dados**: cargo e contato institucional, configuráveis no sistema. Nunca o nome de
  uma pessoa.
- **Mantenha a coerência**: a mesma versão, os mesmos números de testes e os mesmos perfis em DVS,
  DAIS, Anexo A, Manual e tela de login. Cada mudança de comportamento leva à regeneração de todos.
- **Prazos sugeridos ficam em vermelho** (atendimento, recuperação, ANPD), até a OM confirmar.
- **Os PDFs saem com vermelho**: servem para conferência. O definitivo sai do Word preenchido.
- **O formato oficial importa**: quando o usuário trouxer os modelos oficiais, mantenha as seções,
  a numeração e os campos, mesmo que já exista um rascunho com outra estrutura.

## Comunicação com o usuário
- Explique em linguagem simples o que é cada item (e-MAG, 2.3.2, RIPD). O usuário é da área
  administrativa, não de TI.
- Diga sempre **qual versão instalar** e o passo a passo de atualização mantendo os dados.
- Separe o que é do sistema do que é da OM (assinaturas, certificado, Plano de Contingência, HRL,
  antivírus, GitLab).
- Ofereça a próxima melhoria só quando ela evita um problema real na homologação.
- **Horários:** o ambiente usa UTC. Fale no horário do usuário (Brasília = UTC−3) ao dizer "confiro às HH:MM".
- **Esperas longas:** se uma verificação passou muito do tempo normal, investigue logo (cancele, ponha limite
  de tempo e diagnóstico) em vez de só esperar.

## Instaladores e plataformas (3.1.0)
Detalhes em `08-instaladores.md`.
- **O que não foi testado na plataforma real não funciona.** O `.zip` do Windows foi distribuído por várias
  versões sem nunca ter rodado num Windows. Quando o teste real entrou no CI, apareceram dois defeitos no banco
  embutido. Teste cada plataforma que você entrega.
- **Processos filhos no Windows:** não espere o evento `close` de um processo que inicia um servidor em
  segundo plano (`pg_ctl start`), porque o servidor herda a saída. Use `exit`.
- **Permissões no Windows:** não crie de antemão a pasta que o initdb (ou outro programa com token restrito)
  precisa ajustar.
- **CI sem limite de tempo trava calado.** Use `timeout-minutes` sempre e mostre os logs na falha.
- **Ambiente de teste com internet:** um teste que dependia de "o ambiente não tem internet" passou a falhar
  quando o ambiente ganhou internet. Simule a ausência dentro do próprio teste. Mas `context.route` do
  Playwright quebra janelas abertas por `window.open` com `document.write`. Faça o bloqueio num navegador
  separado, abrindo o HTML com `setContent`.

## Funcionalidades geradas no navegador
- **Documento Word baixado pela tela** (requerimento):
  - biblioteca `docx` carregada por `import()` só quando o usuário pede, para não pesar a tela;
  - imagem (brasão das Armas Nacionais, domínio público) como asset do build;
  - download por `Blob` e `URL.createObjectURL`;
  - geração registrada na auditoria;
  - teste: o e2e captura o download, abre o `.docx` com `unzip -p arquivo word/document.xml` e confere o texto.

  Código em `assets/codigo-referencia/front/requerimento.ts` e `RequerimentoModal.tsx`.
- **Regras de negócio com data** (ex.: exercício de pagamento de dezembro a novembro): confirme com o usuário
  usando uma tabela de exemplos antes de publicar. O exemplo que o usuário mandou pode ter erro de digitação.
  Deixe o campo editável.


## Dados de pessoas reais
- **Nunca reaproveite dados do modelo que o usuário enviar** (nome, NIP, NUP de um requerimento ou de uma
  papeleta de verdade) em telas do manual, testes, exemplos de campo ou comentários de código. Um nome
  inventado pode coincidir com o de um militar real: use nomes e números claramente fictícios
  ("Carlos Exemplo da Silva", NIP 12345678, NUP 12345.000001/2026-01).
- Antes de entregar capturas e documentos, procure no código, nos testes, nos scripts de captura e nos textos
  dos .docx os nomes e números dos modelos recebidos.

## Sessão de 06/11/2026 (versões 3.1.1 a 3.1.5)
- **Mostre, não descreva.** "Como ficou o instalador?": tire fotos reais numa máquina Windows do GitHub
  (workflow de capturas) em vez de descrever. A foto revelou que a tela de boas-vindas nem aparecia.
- **Dados reais nos exemplos:** um nome de militar real foi parar no manual porque o script de capturas
  reaproveitou dados do modelo enviado pelo usuário. Nomes e números claramente fictícios sempre
  (ver "Dados de pessoas reais").
- **Reescrever o histórico do Git é destrutivo e foi bloqueado pela proteção do ambiente.** Quando houver
  dado sensível no histórico, recomende primeiro a solução simples: trocar os dados no código e
  publicar uma versão nova. Só reescreva com autorização explícita. Explique o que não se resolve:
  os PRs antigos guardam as versões anteriores, e os pacotes já publicados também.
- **Regra de negócio já confirmada, contestada depois:** não mude o código de imediato. Mostre a tabela
  de exemplos, lembre a confirmação anterior e pergunte com opções claras. No caso do 13º, o usuário
  tinha se confundido, e a regra continuou a mesma.
- **"Baixei o projeto e não achei o instalador":** o "Download ZIP" traz só o código. Instaladores
  ficam na Release. Links diretos fixos e um `*-completo.zip` resolveram (ver 08-instaladores.md §8).
- **O usuário testa em casa** (Wi-Fi, celular, notebook que é desligado). Ajude pela conversa, mas
  mantenha os documentos oficiais voltados à rede da OM.
- **"Desliguei e o sistema não voltou":** trava do banco e Inicialização rápida do Windows (ver
  08-instaladores.md §7). Ele voltou sozinho depois de ~20 min porque o supervisor tenta de novo com
  espera crescente até 5 min. Explique isso ao usuário: não é lentidão do PC.
- **O Manual vai junto com o sistema:** o PDF fica em `docs/` no repositório e entra no pacote.
  Ao atualizar o Manual, troque também esse PDF antes de publicar.
- **Padronização visual pedida pelo usuário** (ex.: botões do Painel): mude só o que foi pedido ("deixe
  o do Diagnóstico como está") e mostre o print.
