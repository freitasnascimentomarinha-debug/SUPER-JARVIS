const path = require('path');
const { P, C, H1, H2, B, N, BR, SP, table, signatures, image, build, CONTENT_W, runs } = require('./lib');

const OM = 'Centro de Operações do Abastecimento (COpAb)';
const DATA = '[[Rio de Janeiro]], [[____]] de [[__________]] de [[2026]]';
const X = '**X**';

const sumario = [
  '1 Arquitetura', '1.1 Introdução', '1.2 Visão de Integração', '1.3 Visão de Banco de Dados', '1.4 Visão de Requisitos de Tamanho e Desempenho',
  '1.5 Visão de Requisitos de Segurança', '1.6 Outros Requisitos Não Funcionais e Especificação Suplementar', '2 Infraestrutura',
  '2.1 Análise Prévia das Necessidades de Infraestrutura', '    2.1.1 Requisitos não-funcionais', '    2.1.2 Necessidades e Problemas',
  '    2.1.3 Soluções Propostas', '    2.1.4 Estudo de Viabilidade das Soluções Propostas', '2.2 Levantamento da Infraestrutura Atual',
  '    2.2.1 Ativos Existentes', '    2.2.2 Ativos Insuficientes', '    2.2.3 Estudo de Aproveitamento dos Ativos Insuficientes', '    2.2.4 Ativos Inexistentes',
  '2.3 Ambiente de Homologação', '    2.3.1 Parecer da preparação do ambiente de homologação', '    2.3.2 Validação dos itens homologados: infraestrutura e segurança',
  '    2.3.3 Parecer de Liberação', '3 Sustentação', '3.1 Requisitos de Hospedagem', '3.2 Requisitos de Manutenibilidade',
];

const approval = (extraPosto = true) => [
  C('**APROVAÇÃO**', { size: 24, keepNext: true }),
  C('', { keepNext: true }),
  signatures([
    ['**Área Requisitante**', '', '', '_____________________________', '[[<Nome>]]', '[[<Posto/CQ>]]', '[[<Cargo>]] – COpAb'],
    ['**Área de TI**', '', '', '_____________________________', '[[<Nome>]]', '[[<Posto/CQ>]]', '[[<Cargo>]] – [[<Divisão de Informática do COpAb>]]'],
  ]),
  ...SP(1),
  C(DATA),
  C('**CIÊNCIA**', { size: 24, keepNext: true }),
  C('Contratada (quando aplicável)', { keepNext: true }),
  C('Não aplicável — desenvolvimento pela própria OM.'),
];

// Formulário de hospedagem: seções com título e linhas [rótulo, valor] (ou pares lado a lado).
const W2 = Math.floor(CONTENT_W / 2);

// Formulário de hospedagem em uma única tabela de 2 colunas (títulos de seção mesclados).
const Dx = require('docx');
function form(items) {
  const bdr = { style: Dx.BorderStyle.SINGLE, size: 4, color: '808080' };
  const borders = { top: bdr, bottom: bdr, left: bdr, right: bdr };
  const pc = (lines, w, o = {}) => new Dx.TableCell({
    width: { size: w, type: Dx.WidthType.DXA }, borders, columnSpan: o.span,
    shading: o.fill ? { fill: o.fill, type: Dx.ShadingType.CLEAR, color: 'auto' } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: lines.map(l => new Dx.Paragraph({ children: runs(l, { size: 20 }), keepNext: o.keepNext,
      alignment: o.center ? Dx.AlignmentType.CENTER : Dx.AlignmentType.LEFT, spacing: { after: 40 } })),
  });
  const rows = items.map(([k, a, b, c, d]) => new Dx.TableRow({ cantSplit: true, children:
    k === 'sec' ? [pc([`**${a}**`], CONTENT_W, { span: 2, fill: 'D9E2F3', center: true, keepNext: true })]
    : k === 'row1' ? [pc([`**${a}**`, b], CONTENT_W, { span: 2 })]
    : [pc([`**${a}**`, b], W2), pc([`**${c}**`, d], CONTENT_W - W2)] }));
  return new Dx.Table({ width: { size: CONTENT_W, type: Dx.WidthType.DXA }, columnWidths: [W2, CONTENT_W - W2], rows });
}

const children = [
  ...SP(4),
  C('**' + OM + '**', { size: 28 }),
  C('**SISFERIAS**', { size: 32 }),
  C('Sistema de Planejamento e Controle de Férias', { size: 26 }),
  ...SP(2),
  C('**Documento de Arquitetura, Infraestrutura e Sustentação de Software (DAIS)**', { size: 28 }),
  ...SP(2),
  C('Versão do Documento 1.0', { size: 20 }),
  C('Data de Publicação: [[____/____/2026]]', { size: 20 }),
  BR(),

  C('**Sumário**', { size: 24 }),
  ...sumario.map(s => P(s, { after: 40, align: undefined })),
  BR(),

  H1('1. Arquitetura'),
  H2('1.1 Introdução'),
  P('Este Documento de Arquitetura de Software, Infraestrutura e Sustentação (DAIS) apresenta a arquitetura do SISFERIAS, sistema de planejamento e controle de férias do efetivo do COpAb, a infraestrutura necessária à sua hospedagem na rede interna da OM e os requisitos de sustentação. Complementa o Documento de Visão (DVS, Anexo B).'),
  P('O SISFERIAS adota arquitetura em camadas — interface web, servidor de aplicação e banco de dados —, com API REST/JSON própria usada apenas pela interface do sistema, conforme a recomendação do item 3.2 da DCTIMBOTEC 30/002/2023. O sistema não publica nem consome serviços de outros sistemas e não é uma solução orientada a serviços (SOA); por isso, a MDS-MB-SOA (Anexo F da DCTIMARINST 33-06B) não se aplica.'),

  H2('1.2 Visão de Integração'),
  P('O sistema não se integra tecnicamente a outros sistemas da MB ou externos. Em relação ao SIGAD, apenas registra o NUP do processo aberto naquele sistema, informado pelo usuário, para controlar o trâmite das papeletas. Os atores são os usuários (militares e servidores civis), que lançam e consultam as próprias férias, e os administradores, com visão global (Direção e Departamento de Pessoal) ou restrita ao setor (encarregados de divisão), que definem prazos, acompanham os lançamentos e gerem contas. O acesso ocorre exclusivamente pela rede interna, por navegador, sem instalação nas estações.', { keepNext: true }),
  image(path.join(__dirname, 'arquitetura.png'), 620, 318),
  C('Figura 1 – Componentes do SISFERIAS e seus relacionamentos', { size: 18, italics: true }),
  table([
    ['Camada / componente', 'Tecnologia', 'Responsabilidade'],
    ['Interface web', 'React 19, TypeScript, Vite', 'Telas de lançamento, painel, calendário, trâmite, papeleta e administração'],
    ['Servidor de aplicação', 'Node.js 22, Express 5', 'API REST/JSON, autenticação, perfis, regras de negócio, cifragem dos dados pessoais, auditoria e registro de operações, backups'],
    ['Banco de dados', 'PostgreSQL 17', 'Armazenamento dos dados; aceita apenas conexões locais'],
  ], [2400, 2600, CONTENT_W - 5000], { header: true }),
  P('**Padrões de integração:** não aplicáveis, pois não há integração. A comunicação entre navegador e servidor usa HTTPS (TLS 1.2 ou superior) com mensagens JSON; entre servidor e banco, o protocolo nativo do PostgreSQL na própria máquina.', { before: 120 }),

  H2('1.3 Visão de Banco de Dados'),
  P('O modelo de dados é próprio do sistema e não se integra ao modelo de dados corporativo da MB.'),
  P('**Visão conceitual:** um usuário (militar ou servidor) possui uma conta de acesso e um perfil; cada perfil possui lançamentos de férias; a administração mantém as configurações (prazos), os avisos e recebe sugestões; toda alteração gera registro de auditoria e toda operação gera registro de operação.'),
  P('**Visão lógica (tabelas):**', { after: 60 }),
  table([
    ['Tabela', 'Conteúdo'],
    ['auth_users', 'Credenciais de acesso (senha com bcrypt), tentativas erradas, bloqueio e troca obrigatória de senha'],
    ['sessions', 'Sessões ativas (identificador aleatório e validade)'],
    ['profiles', 'Dados do usuário: nome, NIP, e-mail, setor, perfil (dados pessoais cifrados)'],
    ['employees', 'Lançamentos de férias: parcelas com NUP, setor, categoria, posto, foto e justificativa (dados pessoais cifrados)'],
    ['system_settings', 'Configurações e prazo final de lançamento'],
    ['notices / suggestions', 'Avisos da administração e sugestões dos usuários'],
    ['print_preferences', 'Dados da papeleta: endereço e contato nas férias, observações e autoridades assinantes'],
    ['audit_logs', 'Auditoria das alterações nos lançamentos (somente inclusão)'],
    ['operation_log', 'Registro de todas as operações (somente inclusão)'],
    ['app_meta / schema_migrations', 'Controle de versão do banco e impressão digital da chave de criptografia'],
  ], [2800, CONTENT_W - 2800], { header: true, firstColBold: true }),
  P('**Visão física:** PostgreSQL 17, banco "sisferias", codificação UTF-8. Três usuários de banco com senhas aleatórias: superusuário (somente administração do banco), dono do banco (criação das tabelas nas atualizações de versão) e usuário da aplicação (somente leitura e gravação de dados, sem permissão de alterar ou apagar os registros de auditoria e de operações). Os dados pessoais são cifrados na aplicação (AES-256-GCM) antes de gravados; buscas por NIP e e-mail usam índices HMAC.', { before: 120 }),

  H2('1.4 Visão de Requisitos de Tamanho e Desempenho'),
  table([
    ['Critério', 'Previsão'],
    ['Capacidade de armazenamento', 'Inferior a 1 GB ao longo de vários anos (dados em texto)'],
    ['Crescimento dos dados', 'Cerca de um lançamento por usuário por ano, mais registros de operações'],
    ['Usuários simultâneos', 'Até 100, no período de lançamento'],
    ['Processos simultâneos', 'Um processo do servidor de aplicação e o banco de dados'],
    ['Localização dos usuários', 'Estações da rede interna do COpAb'],
    ['Volume de consulta / escrita', 'Baixo; predominância de consultas, com picos no período de lançamento'],
    ['Sazonalidade', 'Concentração no período anual de lançamento definido pela administração'],
    ['Tempo máximo de resposta', 'Inferior a 2 segundos'],
  ], [3200, CONTENT_W - 3200], { header: true, firstColBold: true }),

  H2('1.5 Visão de Requisitos de Segurança'),
  B('**Perfis de acesso:** usuário (o servidor entrega somente os próprios dados pessoais; dos demais, apenas datas e categorias para os indicadores gerais) encarregado de setor (vê e altera somente o efetivo do próprio setor, sem acesso à área de Segurança), Direção – consulta (vê toda a OM, sem alterar dados de outras pessoas nem acessar a Segurança) e administrador com Visão Global (Departamento de Pessoal), único que gerencia contas, senhas, prazos, exportação e auditoria; tudo aplicado no servidor. Área de Segurança com nova confirmação de senha, válida por 15 minutos.'),
  B('**Critérios de senha:** mínimo de 10 caracteres, com letra maiúscula, letra minúscula, número e caractere especial; bloqueio após 5 tentativas erradas; limite de tentativas por computador de origem; troca obrigatória de senha provisória; armazenamento com bcrypt (custo 12).'),
  B('**Protocolos seguros:** HTTPS (TLS 1.2 ou superior) com certificado do CTIM e HSTS; cookie de sessão HttpOnly; páginas sem armazenamento em cache; login somente por POST.'),
  B('**Criptografia:** dados pessoais cifrados com AES-256-GCM no banco e nos backups; chave fora do banco, conferida a cada inicialização.'),
  B('**Validação de entradas:** o servidor confere senhas, imagens, tamanho dos campos e parcelas de férias (datas válidas, início antes do término, soma dentro do direito), sem depender da tela; consultas ao banco sempre parametrizadas.'),
  B('**Restrição de acesso a dados:** banco aceita apenas conexões locais; usuário de banco da aplicação com privilégios mínimos.'),
  B('**Registros (logs):** auditoria das alterações e registro de todas as operações (usuário, data/hora, computador de origem, operação e resultado), inclusive tentativas recusadas; registros do PostgreSQL de conexões e alterações de estrutura.'),

  H2('1.6 Outros Requisitos Não Funcionais e Especificação Suplementar'),
  B('Conformidade: LGPD, DCTIMARINST 30-17, DCTIMARINST 33-06B, DGMM-0540, DCTIMBOTEC 31/002/2020 e 30/002/2023.'),
  B('Codificação UTF-8; textos em português; interface adaptável a diferentes tamanhos de tela.'),
  B('Navegadores suportados: Microsoft Edge, Google Chrome e Mozilla Firefox atualizados.'),
  B('Acessibilidade conforme o e-MAG (WCAG 2.1, níveis A e AA): todas as telas verificadas com ferramenta automática (axe-core), sem violações; a verificação faz parte dos testes automáticos de cada versão. Rótulos associados aos campos, botões com nome acessível, contraste mínimo de 4,5:1, navegação por teclado e textos alternativos nas imagens.'),
  B('Ambiente de homologação separado do de produção, com dados fictícios e faixa de aviso na tela.'),
  B('Documentação: Manual do Usuário, Guia de Instalação, Leia-me e Documento de Conformidade.'),

  H1('2. Infraestrutura'),
  H2('2.1 Análise Prévia das Necessidades de Infraestrutura'),
  H2('2.1.1 Requisitos não-funcionais'),
  B('Disponibilidade em dias úteis, no horário de expediente; indisponibilidade aceitável fora do expediente para manutenção.'),
  B('Consultas e gravações com resposta inferior a 2 segundos.'),
  B('Registro de todas as operações de administradores e usuários.'),
  B('Servidor com no mínimo 2 vCPU, 4 GB de RAM e 20 GB de disco livre.'),
  B('Backup diário com cópia em pasta de rede e recuperação em até [[4]] horas.'),
  H2('2.1.2 Necessidades e Problemas'),
  B('Necessidade de um servidor na rede interna para hospedar o sistema, sem exposição à internet.'),
  B('Necessidade de certificado digital emitido pelo CTIM para acesso por HTTPS sem alertas no navegador.'),
  B('Necessidade de pasta de rede para guardar cópia dos backups fora do servidor.'),
  B('Risco de indisponibilidade por se tratar de servidor único (mitigado por backups e restauração documentada).'),
  H2('2.1.3 Soluções Propostas'),
  N('**Solução 1 – Servidor da própria OM:** instalação do pacote do SISFERIAS (com PostgreSQL embutido) em servidor da rede interna do COpAb, administrado pela Divisão de Informática.', 'nums'),
  N('**Solução 2 – Banco no CLTI:** servidor de aplicação na OM e banco de dados em servidor PostgreSQL mantido pelo CLTI, se assim orientado.', 'nums'),
  H2('2.1.4 Estudo de Viabilidade das Soluções Propostas'),
  table([
    ['Solução', 'Facilidade', 'Custo', 'Parecer'],
    ['1 – Servidor da OM', 'Alta: instalação por pacote único; sem dependência externa', 'Nenhum (ativos existentes e software livre)', 'Recomendada'],
    ['2 – Banco no CLTI', 'Média: depende de criação de banco e usuários pelo CLTI', 'Nenhum para a OM', 'Alternativa, se orientado pela área de TI'],
  ], [2200, 3200, 2300, CONTENT_W - 7700], { header: true }),
  P('[[<Parecer da área de infraestrutura (Divisão de Informática) sobre a solução escolhida>]]', { before: 120 }),

  H2('2.2 Levantamento da Infraestrutura Atual'),
  H2('2.2.1 Ativos Existentes'),
  B('Servidor [[<identificação, sistema operacional, CPU, RAM e disco>]] da rede interna do COpAb.'),
  B('Rede interna (RECIM) e estações dos usuários com navegador atualizado.'),
  B('Pasta de rede para cópia dos backups: [[<caminho da pasta de rede>]].'),
  H2('2.2.2 Ativos Insuficientes'),
  P('Nenhum identificado [[<confirmar com a Divisão de Informática>]].'),
  H2('2.2.3 Estudo de Aproveitamento dos Ativos Insuficientes'),
  P('Não se aplica.'),
  H2('2.2.4 Ativos Inexistentes'),
  B('Certificado digital do servidor, a ser solicitado ao CTIM.'),

  H2('2.3 Ambiente de Homologação'),
  H2('2.3.1 Parecer da preparação do ambiente de homologação'),
  P('O ambiente de homologação é uma instalação separada do SISFERIAS, configurada como "homologação": exibe faixa amarela de aviso em todas as telas e é carregado apenas com dados fictícios, gerados por comando próprio do sistema. Nenhum dado pessoal real é usado nesse ambiente.'),
  table([
    ['Procedimento de acesso ao SD em seu ambiente de homologação:', 'https://[[<servidor de homologação>]]:[[3000]], com contas de teste fornecidas à DCTIM [[<informar>]]'],
    ['Sistemas de salvamento (backup) e recuperação previstos:', 'Backup automático diário (30 versões), backups antes de importações e exclusões, cópia em pasta de rede, restauração por comando próprio'],
    ['1) Requisitos de projeto atendidos:', 'Conforme DVS (Anexo B) e Documento de Conformidade (CONFORMIDADE.md)'],
    ['2) Arquitetura do sistema e da rede empregada:', 'Arquitetura em camadas (item 1.2); servidor único na rede interna'],
    ['3) Topologia empregada:', 'Cliente-servidor: estações → servidor de aplicação (HTTPS) → banco de dados local'],
    ['4) Arquitetura dos programas / código:', 'Interface React/TypeScript; servidor Node.js/Express organizado em módulos (autenticação, API, banco, cifragem, backup, registro de operações)'],
    ['5) Partes dependentes do hardware e software:', 'Binários do PostgreSQL específicos para Windows ou Linux de 64 bits (incluídos no pacote de cada plataforma)'],
    ['6) Protocolos utilizados:', 'HTTPS (TLS 1.2+), HTTP/JSON e protocolo do PostgreSQL (somente local)'],
    ['7) Resultados de testes de aceitação:', '56 de 56 testes automáticos (API, trava do banco e senha provisória) e 253 de 253 verificações de ponta a ponta aprovadas na versão 3.1.7 (inclui acessibilidade e restrição do encarregado de setor e da Direção)'],
    ['8) Tipo de licenciamento:', 'Software livre (MIT, PostgreSQL License e Apache 2.0); código-fonte de propriedade da MB'],
    ['9) Capacidade de escalonamento:', 'Atende ao efetivo da OM com folga; pode usar PostgreSQL externo (CLTI) se necessário'],
    ['10) Suporte para manutenção e desenvolvimento de soluções:', '[[<Setor/militar responsável>]] do COpAb, com apoio da Divisão de Informática'],
    ['11) Necessidades tecnológicas da solução:', 'Servidor na rede interna e certificado digital do CTIM'],
  ], [4000, CONTENT_W - 4000], { firstColBold: true, firstColFill: true }),
  P('**Documentação anexada:**', { before: 120, after: 60 }),
  P(`( ${X} ) Documentação do sistema;`, { indent: 567, after: 40 }),
  P(`( ${X} ) Documentação do usuário; e`, { indent: 567, after: 40 }),
  P(`( ${X} ) Termo de aceitação do SD.`, { indent: 567 }),
  table([
    ['Requisitos de segurança envolvidos na utilização do SD via RECIM:', 'Acesso somente pela rede interna, por HTTPS com certificado do CTIM; porta [[3000]] liberada apenas na rede interna; sem acesso à internet'],
    ['Procedimento de acesso e IP do Servidor onde o SD será hospedado:', '[[<IP / nome do servidor de produção>]]; acesso administrativo ao servidor restrito à Divisão de Informática'],
  ], [4000, CONTENT_W - 4000], { firstColBold: true, firstColFill: true }),

  H2('2.3.2 Validação dos itens homologados: infraestrutura e segurança'),
  P('Itens a homologar. A coluna da direita é preenchida pela **Divisão de Informática do COpAb** na verificação prévia, feita no servidor de homologação antes do envio, conforme o Caso de Teste de Instalação. A verificação oficial é feita pelo **CTIM/DCTIM** durante a homologação, inclusive com a varredura de vulnerabilidades.'),
  table([
    ['Item a homologar', 'Verificado pela área de TI da OM em [[__/__/____]]'],
    ['Acesso somente pela rede interna, por HTTPS com certificado do CTIM', '[[( ) OK  ( ) Ressalva]]'],
    ['Regra de senha (10 caracteres, maiúscula, minúscula, número, especial)', '[[( ) OK  ( ) Ressalva]]'],
    ['Bloqueio da conta após 5 tentativas erradas e desbloqueio pelo administrador', '[[( ) OK  ( ) Ressalva]]'],
    ['Troca obrigatória de senha provisória', '[[( ) OK  ( ) Ressalva]]'],
    ['Dados pessoais cifrados no banco e nos backups', '[[( ) OK  ( ) Ressalva]]'],
    ['Registro de operações (usuário, data/hora, origem, operação, resultado) não alterável', '[[( ) OK  ( ) Ressalva]]'],
    ['Perfis de acesso e área de Segurança com reconfirmação de senha', '[[( ) OK  ( ) Ressalva]]'],
    ['Backup diário, cópia em rede e teste de restauração', '[[( ) OK  ( ) Ressalva]]'],
    ['Banco de dados aceitando apenas conexões locais', '[[( ) OK  ( ) Ressalva]]'],
    ['Acessibilidade (e-MAG / WCAG 2.1 AA): verificação automática sem violações', '[[( ) OK  ( ) Ressalva]]'],
  ], [CONTENT_W - 2400, 2400], { header: true }),

  H2('2.3.3 Parecer de Liberação'),
  P('A ser preenchido **após a homologação**, pela área de TI, descrevendo o ambiente de produção liberado: servidor, endereço de acesso, data de início da operação e eventuais ressalvas.', { italics: true }),
  ...SP(3),
  ...SP(1),
  ...approval(),
  BR(),

  H1('3. Sustentação'),
  H2('3.1 Requisitos de Hospedagem'),
  P('Formulário com os requisitos de hospedagem da solução:'),
  form([
    ['sec', 'IDENTIFICAÇÃO'],
    ['row1', 'NOME DO SISTEMA:', 'SISFERIAS — Sistema de Planejamento e Controle de Férias'],
    ['row1', 'DESCRIÇÃO:', 'Planejamento, lançamento, acompanhamento e impressão da papeleta de férias do efetivo do COpAb'],
    ['row1', 'ARQUITETURA DO SISTEMA:', 'Em camadas: interface web (React) + servidor de aplicação (Node.js/Express, API REST/JSON própria) + banco de dados PostgreSQL local'],
    ['row1', 'EQUIPE RESPONSÁVEL (informe telefone e e-mail):', '[[<Posto Nome – ramal – e-mail>]]; Divisão de Informática do COpAb [[<ramal – e-mail>]]'],
    ['sec', 'ESCOPO DE PUBLICAÇÃO'],
    ['row1', 'ENDEREÇO WWW (URL):', 'https://[[<nome do servidor>]]:[[3000]]'],
    ['row1', 'O SERVIÇO DE PUBLICAÇÃO SERÁ:', `[    ] INTERNET        [ ${X} ] INTRANET`],
    ['sec', 'TECNOLOGIAS ENVOLVIDAS'],
    ['row1', 'SISTEMA OPERACIONAL:', '[[<Windows Server / Linux – versão do servidor da OM>]]'],
    ['row1', 'LINGUAGENS DE PROGRAMAÇÃO:', 'TypeScript e JavaScript (Node.js 22)'],
    ['row1', 'BANCO DE DADOS (informe a collection definida para o banco):', 'PostgreSQL 17 – codificação UTF8, collation "C"'],
    ['row1', 'COMPONENTES DE TERCEIROS:', 'Express 5, pg, bcryptjs, node-forge, React 19, React Router, Recharts, Lucide (todos software livre)'],
    ['sec', 'CONFIGURAÇÃO E SERVIÇOS AUTOMATIZADOS'],
    ['row1', 'PLANO DE BACKUP ESPECÍFICO:', 'Backup automático diário do sistema (30 versões) com cópia em pasta de rede [[<caminho>]]; backup da chave de criptografia guardado fora do servidor'],
    ['row1', 'TAREFAS AGENDADAS:', 'Backup diário executado pelo próprio sistema; serviço do sistema iniciado com o servidor'],
    ['row1', 'CONFIGURAÇÕES REGIONAIS:', 'Português (Brasil); fuso horário America/Sao_Paulo'],
    ['sec', 'INFRAESTRUTURA'],
    ['row2', 'REQUISITO MÍNIMO PARA MEMÓRIA:', '4 GB', 'REQUISITO MÍNIMO PARA CPU:', '2 vCPU (64 bits)'],
    ['row2', 'VOLUME OCUPADO EM DISCO (sistema):', 'Até 500 MB (pacote com Node.js e PostgreSQL)', 'VOLUME OCUPADO EM DISCO (dados):', 'Inferior a 1 GB (incluindo backups)'],
    ['row2', 'VOLUME DE ACESSO POR HTTP (KB/s):', 'Inferior a 50 KB/s', 'VOLUME DE DOWNLOAD DE ARQUIVOS:', 'Eventual: exportações e backups pelo administrador (poucos MB)'],
    ['sec', 'SEGURANÇA E PERMISSÃO DE ACESSO'],
    ['row2', 'UTILIZA PERMISSÃO EM PASTAS PARA:', `[ ${X} ] ESCRITA    [ ${X} ] EXECUÇÃO (.exe)`, 'CRIA, ALTERA E APAGA ARQUIVOS E PASTAS?', `[ ${X} ] SIM    [    ] NÃO  (pasta data/: banco, backups, registros)`],
    ['row2', 'UTILIZA AUTENTICAÇÃO INTEGRADA C/ USUÁRIOS DA REDE?', `[    ] SIM    [ ${X} ] NÃO`, 'UTILIZA CERTIFICADO DIGITAL DE SERVIDOR?', `[ ${X} ] SIM    [    ] NÃO  (emitido pelo CTIM)`],
    ['row1', 'NECESSITA DE INTERAÇÃO DO SISTEMA COM MÁQUINAS DE OUTRAS REDES INTRANET? IDENTIFIQUE-AS.', 'Não.'],
  ]),
  H2('3.2 Requisitos de Manutenibilidade'),
  table([
    ['Tipo de mudança', 'Tempo estimado'],
    ['Correção de defeito impeditivo', 'Até [[2]] dias úteis'],
    ['Correção de defeito não impeditivo', 'Próxima versão, em até [[15]] dias'],
    ['Ajuste de regra de férias ou de tela', 'Até [[15]] dias (um ciclo de desenvolvimento)'],
    ['Nova funcionalidade', 'Conforme planejamento do gestor do produto'],
    ['Atualização de segurança de componentes', 'Até [[30]] dias após a publicação da correção'],
  ], [CONTENT_W - 3600, 3600], { header: true }),
  P('Toda mudança é feita no código-fonte versionado, validada pelos testes automatizados e instalada mantendo a pasta de dados.', { before: 120 }),
  ...SP(1),
  ...approval(),
];

module.exports = () => build({
  out: process.argv[2] + '/Anexo_C_DAIS_SISFERIAS.docx',
  anexo: 'Anexo C',
  headerLines: ['Marinha do Brasil', OM, 'Nome do Sistema: SISFERIAS'],
  arquivo: 'Anexo_C_Documento_de_Arquitetura_DAIS – SISFERIAS',
  children,
});
