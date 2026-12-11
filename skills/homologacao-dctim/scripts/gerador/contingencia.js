// Trecho para o Plano de Contingência da OM (DCTIMARINST 30-17, item 4.2):
// resposta a incidentes e recuperação de desastres do SISFERIAS.
const { P, C, H1, H2, B, N, BR, SP, table, signatures, build, CONTENT_W } = require('./lib');

const children = [
  C('**MARINHA DO BRASIL**', { size: 24, after: 40 }),
  C('**CENTRO DE OPERAÇÕES DO ABASTECIMENTO (COpAb)**', { size: 22 }),
  ...SP(1),
  C('**ANEXO [[__]] AO PLANO DE CONTINGÊNCIA DO COpAb**', { size: 24, after: 40 }),
  C('**SISFERIAS – RESPOSTA A INCIDENTES E RECUPERAÇÃO DE DESASTRES**', { size: 24 }),
  C('(DCTIMARINST 30-17, item 4.2 – versão do sistema 3.1.7)', { size: 20 }),
  ...SP(1),

  H1('1. Finalidade'),
  P('Estabelecer os procedimentos internos que a equipe de TIC, a área de negócio (Departamento de Pessoal) e os agentes de tratamento de dados pessoais do COpAb (Controlador, Encarregado e operadores) devem executar em caso de **incidente de segurança** (vazamento de dados, acesso indevido ou ataque cibernético) ou de **desastre** (perda do servidor, dos dados ou da chave de criptografia) envolvendo o SISFERIAS, conforme o item 4.2 da DCTIMARINST 30-17.'),

  H1('2. Referências'),
  B('Lei nº 13.709/2018 (LGPD), arts. 46 a 49 (segurança e comunicação de incidentes).'),
  B('Resolução CD/ANPD nº 15/2024 (Regulamento de Comunicação de Incidente de Segurança) [[<confirmar a versão vigente>]].'),
  B('DCTIMARINST 30-17 (itens 4.2, 4.4 e 5) e normas de tratamento de incidentes de rede da MB nela citadas [[<citar as referências F e G da DCTIMARINST 30-17>]].'),
  B('SISFERIAS – Guia de Instalação (seções 8 e 10) e Documento de Conformidade.'),

  H1('3. Responsabilidades'),
  table([
    ['Agente', 'Quem', 'Responsabilidade no incidente'],
    ['Controlador', '[[<Diretor do COpAb>]]', 'Decidir as medidas de contenção relevantes; autorizar a comunicação à ANPD e aos titulares'],
    ['Encarregado pelo tratamento de dados', '[[<cargo/setor>]]', 'Avaliar o risco aos titulares; preparar e enviar as comunicações à ANPD e aos titulares; registrar o incidente'],
    ['Equipe de TIC', 'Divisão de Informática do COpAb – [[<ramal>]]', 'Conter, preservar evidências, erradicar a causa, restaurar o sistema e comunicar a ETIR/CTIR.mar'],
    ['Administrador do sistema', 'Departamento de Pessoal – [[<ramal>]]', 'Detectar e relatar anomalias; bloquear contas; apoiar a análise do Registro de Operações'],
    ['Usuários', 'Efetivo do COpAb', 'Relatar imediatamente acesso suspeito, bloqueio de conta não causado por eles ou dados estranhos'],
  ], [2400, 2700, CONTENT_W - 5100], { header: true, firstColBold: true }),

  H1('4. Como um incidente é percebido'),
  B('Muitas tentativas recusadas ou contas bloqueadas no **Registro de Operações** (Segurança › Registro de Operações › filtro "Só recusadas/erros").'),
  B('Alterações não reconhecidas na **Auditoria Detalhada** (lançamentos, prazos, contas).'),
  B('Alerta do antivírus ou do CTIM, mensagem do sistema "chave não confere", servidor fora do ar.'),
  B('Relato de usuário (dados alterados, conta bloqueada sem motivo, aviso de senha provisória não solicitada).'),

  H1('5. Procedimento de resposta a incidentes'),
  table([
    ['Etapa', 'O que fazer', 'Quem', 'Prazo'],
    ['1. Comunicar', 'Relatar o evento à Divisão de Informática (ramal ou e-mail funcional), com data e hora, o que foi observado e quem percebeu', 'Quem perceber', 'Imediatamente'],
    ['2. Avaliar', 'Confirmar se é incidente; classificar (vazamento, acesso indevido, alteração, indisponibilidade, código malicioso)', 'TIC + Administrador', 'Até [[2]] horas'],
    ['3. Conter', 'Conforme o caso: bloquear as contas envolvidas e redefinir senhas; encerrar a área de Segurança; desligar o serviço ou isolar o servidor da rede', 'TIC + Administrador', 'Imediato após a avaliação'],
    ['4. Preservar evidências', 'Antes de qualquer correção: exportar o Registro de Operações e a Auditoria (CSV); copiar a pasta data\\postgres\\log e o backup mais recente para mídia segura; anotar horários', 'TIC', 'Antes da etapa 5'],
    ['5. Notificar a ETIR', 'Comunicar a equipe de tratamento de incidentes da MB (CTIR.mar / CTIM), pelo canal previsto nas normas da MB', 'TIC', '[[<prazo da norma da MB>]]'],
    ['6. Comunicar ANPD e titulares', 'Se houver risco ou dano relevante aos titulares: comunicação à ANPD e aos titulares afetados (LGPD, art. 48), pelo Encarregado, com autorização do Controlador', 'Encarregado + Controlador', '3 dias úteis do conhecimento (Res. CD/ANPD nº 15/2024)'],
    ['7. Erradicar e recuperar', 'Corrigir a causa (atualização, troca de senhas, limpeza do servidor); se necessário, restaurar conforme o item 7', 'TIC', 'Conforme o caso'],
    ['8. Registrar e aprender', 'Registrar no Histórico de Incidentes (item 9); propor melhorias', 'Encarregado + TIC', 'Até [[5]] dias úteis após o encerramento'],
  ], [1900, 4300, 1700, CONTENT_W - 7900], { header: true, firstColBold: true }),

  H2('5.1 Conteúdo mínimo da comunicação do incidente'),
  B('Descrição do evento, data e hora da ocorrência e da descoberta.'),
  B('Dados pessoais e titulares possivelmente afetados (quantidade estimada).'),
  B('Medidas de segurança existentes: dados pessoais cifrados (AES-256-GCM) no banco e nos backups, acesso só pela rede interna por HTTPS, registro de todas as operações.'),
  B('Riscos aos titulares, medidas adotadas e a adotar, e o contato do Encarregado.'),

  H1('6. Situações de desastre e recuperação'),
  table([
    ['Situação', 'Procedimento de recuperação', 'Tempo estimado'],
    ['Serviço parado', 'Reiniciar o serviço (Windows, Prompt de Comando como administrador: C:\\SISFERIAS\\sisferias.cmd servico iniciar; Ubuntu e Oracle Linux: sudo systemctl restart sisferias). Verificar se o servidor está ligado e fora de suspensão e se a tela de login abre', 'Minutos'],
    ['Dados apagados ou alterados indevidamente', 'Segurança › Dados e Backup › Importar Dados › backup anterior ao problema › modo Substituir (ou, no servidor: npm run restaurar -- data\\backups\\<arquivo>.json). O sistema faz um backup do estado atual antes', 'Até 1 hora'],
    ['Perda do servidor ou do disco', 'Preparar outro servidor; instalar o pacote da mesma versão; copiar para a pasta data a cópia da chave (chave-dados.key) e o backup mais recente da pasta de rede; iniciar e restaurar o backup; reinstalar o certificado do CTIM', 'Até [[4]] horas'],
    ['Perda da chave de criptografia', 'Recolocar em data\\chave-dados.key a cópia guardada fora do servidor. **Sem a chave, os dados pessoais do banco e dos backups não podem ser lidos**', 'Minutos (se houver a cópia)'],
    ['Certificado digital vencido', 'Solicitar novo certificado ao CTIM e instalar (npm run https -- ativar ...)', 'Conforme o CTIM'],
    ['Código malicioso no servidor', 'Isolar o servidor; acionar a ETIR; reinstalar sistema operacional e SISFERIAS em servidor limpo; restaurar o último backup íntegro', 'Conforme o caso'],
  ], [2400, CONTENT_W - 4100, 1700], { header: true, firstColBold: true }),
  P('Perda máxima de dados admitida: até 24 horas (intervalo entre backups automáticos). Tempo máximo para restabelecer o serviço: [[4]] horas [[<confirmar com a Divisão de Informática>]].', { before: 120 }),

  H1('7. Medidas preventivas e verificações periódicas'),
  table([
    ['Medida', 'Periodicidade', 'Responsável'],
    ['Conferir se o backup diário e a cópia em pasta de rede estão sendo gerados (Dados e Backup)', 'Semanal', 'Administrador do sistema'],
    ['Analisar o Registro de Operações (filtro "Só recusadas/erros") em busca de anomalias (DCTIMARINST 30-17, item 4.4)', 'Mensal', 'TIC + Administrador'],
    ['Testar a restauração de um backup em ambiente de homologação', 'Semestral', 'TIC'],
    ['Conferir a cópia da chave de criptografia guardada fora do servidor', 'Semestral', 'TIC'],
    ['Aplicar atualizações do sistema operacional, do antivírus e novas versões do SISFERIAS', 'Mensal ou quando publicadas', 'TIC'],
    ['Registrar no HRL a configuração dos logs de acesso ao banco de dados (DCTIMARINST 30-17, item 4.4)', 'Na instalação e a cada mudança', 'TIC'],
    ['Conferir a validade do certificado digital do CTIM', 'Trimestral', 'TIC'],
  ], [CONTENT_W - 4200, 2000, 2200], { header: true }),

  H1('8. Contatos'),
  table([
    ['Função', 'Contato'],
    ['Divisão de Informática do COpAb', '[[<ramal / e-mail funcional>]]'],
    ['Administrador do sistema (Dep. Pessoal)', '[[<ramal / e-mail funcional>]]'],
    ['Encarregado pelo tratamento de dados', '[[<ramal / e-mail funcional>]]'],
    ['ETIR / CTIR.mar (CTIM)', '[[<canal oficial>]]'],
  ], [4200, CONTENT_W - 4200], { header: true, firstColBold: true }),

  H1('9. Histórico de incidentes (DCTIMARINST 30-17, item 5)'),
  P('Registrar cada incidente ou evento relevante:', { after: 60 }),
  table([
    ['Nº', 'Data/hora', 'Descrição do incidente', 'Dados/titulares afetados', 'Riscos', 'Medidas adotadas', 'Comunicações (ETIR, ANPD, titulares)'],
    ['1', '', '', '', '', '', ''],
    ['2', '', '', '', '', '', ''],
  ], [500, 1100, 2000, 1500, 1200, 1700, CONTENT_W - 8000], { header: true }),
  ...SP(1),
  C('[[Rio de Janeiro]], [[____]] de [[__________]] de [[2026]].'),
  ...SP(1),
  signatures([
    ['_____________________________', '[[<Nome>]]', '[[<Posto>]]', 'Chefe da Divisão de Informática'],
    ['_____________________________', '[[<Nome>]]', '[[<Posto>]]', 'Controlador da OM'],
  ]),
];

module.exports = () => build({
  out: process.argv[2] + '/Plano_de_Contingencia_SISFERIAS_Anexo.docx',
  norma: 'Plano de Contingência do COpAb', anexo: 'Anexo – SISFERIAS',
  arquivo: 'Anexo ao Plano de Contingência – SISFERIAS',
  children,
});
