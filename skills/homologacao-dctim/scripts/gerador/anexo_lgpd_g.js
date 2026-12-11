const { P, C, H1, B, BR, SP, table, signatures, build, CONTENT_W, AlignmentType } = require('./lib');

const S = '( **X** ) SIM\n(    ) NÃO';
const sim = ['( **X** ) SIM', '(    ) NÃO'];
const nao = ['(    ) SIM', '( **X** ) NÃO'];
const W = [2500, CONTENT_W - 2500 - 1500, 1500];

const seg = [
  ['Medida', 'Pergunta', 'Resposta'],
  ['**Continuidade de Negócio**', 'Há contingência prevista no projeto para manter a continuidade do sistema?', sim],
  ['**Controles Criptográficos**', 'Na concepção do projeto está prevista a adoção de criptografia para os dados pessoais e pessoais sensíveis previstos na LGPD?', sim],
  ['**Controles de Acesso Lógico**', 'O sistema tem controle de acesso lógico de maneira que haja uma trilha de auditoria identificando no mínimo o usuário, a operação, a data e a hora?', sim],
  ['**Controles de Segurança em Redes, Proteção Física e do Ambiente**', 'O ambiente físico que hospedará os dados pessoais e pessoais sensíveis possuem proteção física e controle de segurança?', ['( [[X]] ) SIM', '(    ) NÃO', '[[confirmar]]']],
  ['**Cópia de Segurança**', 'Há previsão de backup e procedimentos de recuperação dos dados com rotinas de testes definidos e a serem executados?', sim],
  ['**Desenvolvimento Seguro**', 'O projeto atende critérios de segurança da informação, desde a concepção do produto?', sim],
  ['**Gestão de Capacidade e Redundância**', 'Há previsão de redundância para manter a disponibilidade do serviço?', ['(    ) SIM', '( [[X]] ) NÃO', '[[confirmar]]']],
  ['**Registro de Eventos, Rastreabilidade e Salvaguarda de Logs**', 'A modelagem do projeto prevê o registro de eventos com atributos de rastreabilidade e prevê a proteção de alteração e acessos indevidos?', sim],
  ['**Resposta a Incidente**', 'O projeto prevê a coleta, a preservação de evidências, o tratamento e a resposta à incidentes de segurança?', sim],
  ['**Segurança Web**', 'Existem níveis de segurança (da camada de front-end) nos serviços de acessos eletrônicos.', sim],
];

const priv = [
  ['Medida', 'Pergunta', 'Resposta'],
  ['**Abertura, Transparência e Notificação**', 'O sistema prevê regras para atender a LGPD nos requisitos de transparência?', ['( **X** ) SIM', '(    ) NÃO', 'ver obs. 3']],
  ['**Compliance com a Privacidade**', 'O projeto prevê regras para permitir o monitoramento e auditoria?', sim],
  ['**Consentimento e Escolha**', 'O sistema permite a coleta do consentimento do titular para a coleta de dados, caso não se enquadre nas exceções previstas em Lei?', ['(    ) SIM', '( [[X]] ) NÃO', '[[ver obs. 4]]']],
  ['**Controles de Acesso e Privacidade**', 'Há regras para impedir acessos indevidos às operações de tratamento de dados pessoais? (LGPD, art. 6º, Incisos VII e VIII).', sim],
  ['**Legitimidade e Especificação de Propósito**', 'No levantamento de requisitos junto a área de negócios foi estabelecido claramente que o sistema deverá realizar tratamento para propósitos legítimos, específicos, explícitos e informados ao titular? (LGPD, art. 6º, I).', sim],
  ['**Limitação da Coleta**', 'A coleta de dados limita-se ao mínimo necessário para a realização de suas finalidades? (LGPD, art. 6º, III).', sim],
];

const sigLGPD = signatures([
  ['[[<NOME>]]', '[[<Posto>]]', '[[<Cargo>]]', '**RESPONSÁVEL PELO**', '**DESENVOLVIMENTO DO SD**', 'ASSINADO DIGITALMENTE'],
  ['[[<NOME>]]', '[[<Posto>]]', '[[<Cargo – Diretor do COpAb>]]', '**CONTROLADOR DA OM**', '', 'ASSINADO DIGITALMENTE'],
]);

const lgpd = [
  C('**FORMULÁRIO DE DESENVOLVIMENTO EM CONFORMIDADE COM A LGPD**', { size: 24 }),
  C('Sistema: **SISFERIAS** — Centro de Operações do Abastecimento (COpAb)', { size: 20 }),
  ...SP(1),
  C('**MEDIDAS DE SEGURANÇA**', { size: 22 }),
  table(seg, W, { header: true, firstColFill: true, align: [AlignmentType.CENTER, AlignmentType.LEFT, AlignmentType.LEFT] }),
  BR(),
  C('**MEDIDAS DE PRIVACIDADE**', { size: 22 }),
  table(priv, W, { header: true, firstColFill: true, align: [AlignmentType.CENTER, AlignmentType.LEFT, AlignmentType.LEFT] }),
  ...SP(1),
  P('**Observações (complemento às respostas):**', { after: 60 }),
  P('1) **Segurança:** criptografia AES-256-GCM dos dados pessoais no banco e nos backups; trilha de auditoria e registro de todas as operações (usuário, operação, data, hora e computador de origem), sem possibilidade de alteração pela aplicação; backups diários com cópia em rede e restauração testada; acesso somente pela rede interna, por HTTPS; senha forte e bloqueio após 5 tentativas. Dados pessoais tratados: nome, nome de guerra, NIP, e-mail funcional, posto, setor, foto, períodos de férias, endereço e telefone durante as férias e justificativa. A foto serve apenas para identificação visual, sem reconhecimento biométrico. O sistema não trata dados pessoais sensíveis (LGPD, art. 5º, II). O usuário comum recebe somente os próprios dados; justificativas e fotos dos demais são visíveis apenas aos administradores.', { size: 18, after: 60 }),
  P('2) **Redundância:** o sistema funciona em servidor único; a disponibilidade é garantida por backups diários e procedimento de restauração documentado, adequado à criticidade do sistema [[<ajustar se a Divisão de Informática dispuser de servidor redundante ou virtualizado com alta disponibilidade>]]. **Proteção física:** [[<descrever a sala/CPD onde fica o servidor e o controle de acesso físico>]].', { size: 18, after: 60 }),
  P('3) **Transparência:** o sistema exibe o **Aviso de Privacidade** no login e no cadastro, com finalidade, base legal, dados tratados, quem tem acesso, medidas de segurança, direitos do titular e o Encarregado pelo tratamento de dados; o cadastro só é concluído com a declaração de ciência do aviso, registrada no Registro de Operações. O Encarregado (cargo, não pessoa) e o contato institucional são configurados por cada OM no próprio sistema, o que permite o uso em outras OM sem alterar o código.', { size: 18, after: 60 }),
  P('4) **Consentimento:** dispensado, pois o tratamento se enquadra na execução de atribuições legais da administração pública na gestão de pessoal (LGPD, art. 7º, III, e art. 23) [[<confirmar com o Encarregado pelo tratamento de dados pessoais da OM>]].', { size: 18, after: 60 }),
  sigLGPD,
];

const g = [
  ...SP(2),
  C('**Termo de Aceitação de Sistema Digital**', { size: 28 }),
  C('Sistema **SISFERIAS — Sistema de Planejamento e Controle de Férias**', { size: 24 }),
  ...SP(2),
  P('Conforme o **Documento de Visão do Software (DVS)** de [[____/____/2026]], as partes concordam que o projeto de desenvolvimento do sistema **SISFERIAS** foi concluído, com a execução de todas as fases e tarefas definidas no início do projeto. Por estarem assim ajustadas, as partes assinam o presente termo dando por encerradas todas as responsabilidades e atividades do(a) [[<setor desenvolvedor>]] **do Centro de Operações do Abastecimento (COpAb)**, referentes a este projeto.', { size: 24, after: 240 }),
  ...SP(1),
  P('[[Rio de Janeiro]], [[____]] de [[__________]] de [[2026]].', { size: 24, indent: 567 }),
  ...SP(3),
  C('_____________________________________', { after: 20 }),
  C('[[<Posto/Grad. e Nome>]]', { after: 20 }),
  C('Responsável pelo Sistema', { after: 20 }),
  ...SP(3),
  C('______________________________________', { after: 20 }),
  C('[[<Posto/Grad. e Nome>]]', { after: 20 }),
  C('Responsável pelo Desenvolvimento do Sistema', { after: 20 }),
];

module.exports = () => Promise.all([
  build({ out: process.argv[2] + '/Anexo_DCTIMARINST_30-17_Formulario_LGPD_SISFERIAS.docx', norma: 'DCTIMARINST N°30-17', anexo: 'Anexo',
    arquivo: 'Formulário de Desenvolvimento em Conformidade com a LGPD – SISFERIAS', children: lgpd }),
  build({ out: process.argv[2] + '/Anexo_G_Termo_de_Aceitacao_SISFERIAS.docx', anexo: 'ANEXO G',
    arquivo: 'Anexo_G_Termo_de_Aceitacao – SISFERIAS', children: g }),
]);
