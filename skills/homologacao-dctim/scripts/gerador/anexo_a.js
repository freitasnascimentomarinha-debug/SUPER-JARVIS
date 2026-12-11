// DCTIMBOTEC 31/002/2020 – Anexo A: Resumo de Definições de SI para Desenvolvimento de SD.
const { P, C, H2, B, SP, table, build, CONTENT_W } = require('./lib');
const X = '( **X** )', O = '(    )';
const W = [CONTENT_W - 2400, 2400];

const children = [
  C('**MARINHA DO BRASIL**', { size: 24, after: 40 }),
  C('Centro de Operações do Abastecimento (COpAb)', { size: 22 }),
  ...SP(1),
  C('**RESUMO DE DEFINIÇÕES DE SEGURANÇA DA INFORMAÇÃO (SI)**', { size: 24, after: 20 }),
  C('**PARA DESENVOLVIMENTO DE SISTEMA DIGITAL (SD)**', { size: 24 }),
  ...SP(1),

  H2('1.0 – Dados do Sistema Digital (SD)'),
  table([
    ['**Nome do SD:**', 'SISFERIAS — Sistema de Planejamento e Controle de Férias (versão 3.1.7)'],
    ['**Posto e nome do responsável pelas definições de SI do SD:**', '[[<Posto e nome>]]'],
    ['**Classificação mais elevada dos dados manipulados pelo SD:**', `${O} Ultra-Secreto   ${O} Secreto   ${O} Reservado   ${X} Ostensivo  [[<confirmar>]]`],
  ], [4200, CONTENT_W - 4200], { firstColFill: true }),

  H2('2.0 – Regra para formação dos nomes dos usuários'),
  table([
    ['Utiliza o NIP como nome de usuário', `${X} Sim   ${O} Não`],
    ['Utiliza a função como nome de usuário', `${O} Sim   ${X} Não`],
    ['Utiliza qualquer nome de usuário', `${O} Sim   ${X} Não`],
    ['Caso utilize qualquer nome, exige um tamanho mínimo de ___ e máximo de ___ caracteres', 'Não se aplica'],
  ], W),
  P('Observação: o usuário entra com o **NIP** ou com o **e-mail funcional** cadastrado; os dois são únicos no sistema.', { size: 20, before: 60 }),

  H2('3.0 – Regra para constituição das senhas dos usuários'),
  table([
    ['Exige utilização de letras maiúsculas, letras minúsculas, números e caracteres especiais (@#$%) (simultaneamente)', `${X} Sim   ${O} Não`],
    ['O SD diferencia maiúsculas de minúsculas na senha', `${X} Sim   ${O} Não`],
    ['Exige um tamanho mínimo de ___ e máximo de ___ caracteres na senha', 'Mínimo: **10** · Máximo: sem limite'],
  ], W),
  P('A regra é verificada no servidor em todas as situações: cadastro, troca pelo próprio usuário, redefinição pelo administrador e pela linha de comando. Senha definida por outra pessoa é provisória e deve ser trocada no primeiro acesso.', { size: 20, before: 60 }),

  H2('4.0 – Armazenamento das senhas dos usuários'),
  table([
    ['As senhas dos usuários são armazenadas', `${X} no banco de dados   ${O} em arquivo separado`],
    ['As senhas são criptografadas com o algoritmo', '**bcrypt** (custo 12), aplicado sobre o **SHA-256** do identificador do usuário concatenado à senha. Somente o hash é guardado; a senha não pode ser recuperada.'],
  ], [4200, CONTENT_W - 4200]),

  H2('5.0 – Bloqueio automático de contas de usuários'),
  table([
    ['O SD bloqueia usuários quando há tentativas inválidas de acesso (erro de senha, por exemplo)', `${X} Sim   ${O} Não`],
    ['O bloqueio automático é feito após quantas tentativas inválidas de acesso', '**5** tentativas seguidas'],
  ], W),
  P('O desbloqueio é feito somente pelo administrador com Visão Global (Departamento de Pessoal), na área de Segurança, e fica registrado na auditoria. Há também limite de tentativas por computador de origem.', { size: 20, before: 60 }),

  H2('6.0 – Protocolos de rede utilizados para acesso ao SD'),
  table([
    ['Protocolos utilizados', `${O} HTTP   ${X} HTTPS   ${X} TCP   ${O} UDP   ${O} outros`],
    ['A.C. emitente de Certificados para o SD', 'Centro de Tecnologia da Informação da Marinha (CTIM) [[<confirmar a AC emitente>]]'],
  ], [4200, CONTENT_W - 4200]),
  P('HTTPS com TLS 1.2 ou superior e cabeçalho HSTS; acesso somente pela rede interna da MB. O banco de dados (PostgreSQL) aceita apenas conexões do próprio servidor.', { size: 20, before: 60 }),

  H2('7.0 – Processo de autenticação de usuários'),
  B('Login próprio do sistema: NIP ou e-mail funcional e senha pessoal, enviados somente por POST e por HTTPS.'),
  B('A senha é conferida com o hash armazenado (item 4.0). Em caso de erro, a mensagem é sempre a mesma, sem indicar se o usuário existe.'),
  B('Após a autenticação, é criada uma sessão com identificador aleatório, guardado apenas como hash no banco; o navegador recebe um cookie HttpOnly e Secure, sem acesso por scripts.'),
  B('Perfis de acesso: usuário (somente os próprios dados), encarregado de setor (somente o efetivo do próprio setor, sem funções administrativas), Direção – consulta (vê toda a OM, sem alterar dados) e administrador com Visão Global (Departamento de Pessoal). As funções administrativas sensíveis são exclusivas deste último e exigem nova confirmação da senha, válida por 15 minutos.'),
  B('Todas as operações, inclusive logins e tentativas recusadas, ficam no Registro de Operações, que não pode ser alterado nem apagado pela aplicação.'),

  H2('8.0 – Processo de recuperação de senhas de usuários'),
  B('Não há recuperação automática de senha (por e-mail ou pergunta secreta).'),
  B('O usuário procura o Departamento de Pessoal (administrador com Visão Global), que define uma **senha provisória** na área de Segurança (após confirmar a própria senha). As sessões abertas do usuário são encerradas.'),
  B('No primeiro acesso com a senha provisória, o sistema exige a troca por uma senha nova dentro da regra do item 3.0 antes de liberar qualquer outra função.'),
  B('Se nenhum administrador conseguir entrar, a Divisão de Informática redefine a senha pelo comando de administração no próprio servidor, também com senha provisória.'),
  B('Toda redefinição fica registrada na auditoria e no Registro de Operações.'),
  ...SP(1),
  C('[[Rio de Janeiro]], [[____]] de [[__________]] de [[2026]].'),
  ...SP(2),
  C('[[<Nome do responsável pelas definições de SI do SD>]]', { after: 20 }),
  C('[[<Posto do responsável pelas definições de SI do SD>]]', { after: 20 }),
  C('[[<Função do responsável pelas definições de SI do SD>]]', { after: 60 }),
  C('ASSINADO DIGITALMENTE', { size: 20 }),
];

module.exports = () => build({
  out: process.argv[2] + '/Anexo_A_DCTIMBOTEC_31-002-2020_Resumo_SI_SISFERIAS.docx',
  norma: 'DCTIMBOTEC 31/002/2020', anexo: 'Anexo A',
  arquivo: 'Resumo de Definições de SI para Desenvolvimento de SD – SISFERIAS',
  children,
});
