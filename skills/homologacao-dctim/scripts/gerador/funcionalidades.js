// Seção "Principais funcionalidades" do DVS (descrição baseada no código da versão 3.1.7).
const { P, H2, B, table, CONTENT_W } = require('./lib');
const Dx = require('docx');

const H3 = (t) => new Dx.Paragraph({
  children: [new Dx.TextRun({ text: t, bold: true, font: 'Arial', size: 22, color: '2F5496' })],
  spacing: { before: 180, after: 80 }, keepNext: true,
});

module.exports = [
  H2('1.1 Principais funcionalidades'),
  P('O SISFERIAS faz mais do que substituir a planilha. Ele transforma o planejamento de férias em uma **ferramenta de comando**: a Direção sabe, a qualquer momento, quanto do efetivo já gozou férias, quem ainda não planejou, quem está de férias hoje e em que meses a força de trabalho ficará reduzida. O militar resolve tudo em poucos minutos, do lançamento à papeleta pronta para assinatura. E toda a informação nasce uma única vez, na fonte, com registro de quem fez o quê.'),

  H3('a) Visão de comando para a Direção e os encarregados'),
  B('**Gráfico da saúde das férias ao longo do ano:** curva mensal, de dezembro a novembro, que compara o percentual de dias de férias efetivamente programados (“Real”) com a distribuição ideal, cerca de 8,3% do total a cada mês. Mostra de imediato se a OM está acumulando férias para o fim do período, o que costuma comprometer a força de trabalho. Pode ser visto para toda a OM ou filtrado **por divisão/setor**, por categoria (oficial, praça, servidor civil) e por período.'),
  B('**Indicadores automáticos:** pessoal no filtro, **dias cumpridos**, **dias restantes** e **taxa de conclusão**, recalculados todos os dias a partir das datas lançadas, sem nenhuma digitação ou conta manual.'),
  B('**Diagnóstico de lançamentos:** em um clique, três listas: quem **ainda não lançou** as férias do ano, quem **falta planejar** dias do seu direito e quem tem parcela **fora do período** de gozo (1º de dezembro a 30 de novembro).'),
  B('**Quadro do efetivo com foto:** cada militar aparece com foto, posto/graduação, nome de guerra, NIP, setor e categoria, com o selo “Em Férias” para quem está afastado hoje e o **contador automático** de dias cumpridos, restantes, planejados e a planejar. Cada parcela mostra a situação: Pendente, Em andamento ou Cumprido.'),
  B('**Calendário anual e mensal:** os 12 meses com os dias de férias destacados. Em cada mês, o sistema informa o **percentual do efetivo de férias** e as semanas com mais e com menos pessoas afastadas. A visão mensal mostra cada militar com uma cor, dia a dia, para apoiar escalas e serviços.'),
  B('**Níveis de visão e gerência:** o perfil administrativo pode ter **Visão Global** (o Departamento de Pessoal acompanha e administra toda a OM), **Direção (consulta)** (Diretor e Vice-Diretor acompanham toda a OM, sem alterar dados de outras pessoas nem acessar a área de Segurança) ou **Apenas Setor** (o encarregado de divisão vê e gerencia somente o efetivo da sua divisão). O encarregado **não entra na área de Segurança**: não altera contas, senhas, níveis de visão nem o próprio setor, não exporta a base e não vê a auditoria. Essas restrições são aplicadas no próprio servidor, e não apenas na tela.'),
  B('**Tela inicial para todos:** efetivo cadastrado, **percentual de ausência hoje**, efetivo por categoria (ativos e em férias) e quadro de avisos da administração.'),

  H3('b) Papeleta automatizada e controle do trâmite no SIGAD'),
  B('**Papeleta de férias com layout padrão:** gerada a partir do cadastro e da parcela escolhida, em A4 paisagem. O sistema calcula sozinho a data e a hora de licenciamento (véspera do início) e de apresentação (dia seguinte ao término), além do saldo de dias que ainda faltam. Traz o **NUP do processo**, o endereço e o contato durante as férias, as instruções para licenciamento e as linhas de assinatura do militar, do Encarregado, do Encarregado do Departamento de Pessoal, do Vice-Diretor e do Diretor, com os nomes já preenchidos a partir das configurações. Quando há observações, acrescenta um anexo administrativo com a foto do militar.'),
  B('**NUP obrigatório:** a papeleta só é impressa depois de informado o NUP do processo aberto no SIGAD. Cada impressão fica registrada na auditoria, com a parcela e o NUP.'),
  B('**Requerimento de férias pronto:** na tela Impressão, o botão Requerimento gera, em Word e no modelo da OM, o requerimento do adiantamento do adicional natalino (50%), do adicional de férias (1/3) e da remuneração de férias (70%), conforme a SGM-302, Vol. II. O militar só confere os dados, que o sistema já tem, e marca Sim ou Não. Cada geração fica registrada na auditoria.'),
  B('**Controle do trâmite:** a tela Trâmite acompanha cada parcela pelo NUP e classifica automaticamente: **Planejado** (início em mais de 15 dias), **Inserir no SIGAD** (início em até 15 dias e ainda sem NUP), **Regular**, **Concluído** e **Discrepante**.'),
  B('**Indicador de férias irregulares:** a situação “Discrepante / Sem Papeleta” destaca em vermelho o militar que **iniciou as férias sem papeleta registrada**, ou seja, sem o trâmite de assinatura no SIGAD. A administração vê o total de pendências e corrige o NUP na própria linha.'),
  B('**Alerta ao militar:** a partir de 15 dias antes do início de cada parcela, o próprio militar recebe na tela o aviso “Insira a papeleta no SIGAD para assinatura”.'),
  P('Observação: o SISFERIAS **não se conecta tecnicamente ao SIGAD**. O NUP gerado no SIGAD é informado no sistema, que passa a controlar o andamento de cada papeleta. Não há troca automática de dados entre os sistemas (ver item 5).', { size: 20, italics: true, indent: 567 }),

  H3('c) Lançamento simples pelo próprio militar'),
  B('**Lançamento em até quatro parcelas**, com cálculo automático dos dias de cada parcela e do **saldo restante**, que não pode ultrapassar o direito. Contagem regressiva por parcela: “inicia em X dias”, “Em andamento” ou “Concluído”.'),
  B('**Justificativa reservada:** campo para o militar justificar a solicitação (por exemplo, o parcelamento ou o período escolhido). A justificativa é **visível somente ao próprio militar e à autoridade competente**, na tela Justificativas, que tem filtros e contagem por setor e marca cada registro como “Privado”.'),
  B('**Foto do militar:** incluída pelo próprio militar ou pela administração, reduzida automaticamente e guardada cifrada. Facilita a identificação no quadro do efetivo, nas justificativas e no anexo da papeleta.'),
  B('**Prazo final de lançamento:** a administração define a data-limite. Quando ela vence, o sistema **bloqueia automaticamente** novas alterações, e a administração pode liberar casos individuais. Cada bloqueio e cada liberação ficam registrados.'),

  H3('d) Relatórios prontos para decisão'),
  B('**Relatório consolidado em PDF:** indicadores, filtros aplicados, gráfico Real x Ideal e tabela de parcelas por militar, com totais de direito, cumprido e restante.'),
  B('**Planilha Excel com cinco abas:** Informações, Resumo por setor (com percentual cumprido), Militares, Parcelas (com NUP e situação) e Por mês (com o **percentual do efetivo** de férias em cada mês). Há também a exportação em CSV.'),

  H3('e) Governança, rastreabilidade e segurança'),
  B('**Auditoria campo a campo:** cada criação, alteração, exclusão, bloqueio e impressão registra quem fez, quando, qual campo, o valor anterior e o novo.'),
  B('**Registro de operações dos usuários:** todas as operações, inclusive logins e tentativas recusadas, com data, hora, usuário, computador de origem e resultado. O registro não pode ser alterado nem apagado pelo sistema e pode ser exportado.'),
  B('**Área de Segurança:** gestão de contas (desbloqueio, redefinição de senha com troca obrigatória, perfis), níveis de visão, configurações das autoridades assinantes, quadro de avisos, sugestões dos usuários, backups e importação de dados. Restrita ao administrador com Visão Global (Departamento de Pessoal); o acesso exige reconfirmar a senha e se encerra sozinho após 15 minutos sem uso.'),
  B('**Privacidade transparente:** Aviso de Privacidade no login e no cadastro, com ciência obrigatória e registrada; o Encarregado de dados e o contato são configurados por cada OM, o que facilita a adoção do sistema por outras OM.'),
  B('**Comunicação com o efetivo:** quadro de avisos com fixação no topo, canal de sugestões e ajuda rápida na tela inicial. As telas se atualizam sozinhas a cada minuto.'),

  P('**Resumo por perfil de acesso:**', { before: 160, after: 60, keepNext: true }),
  table([
    ['Funcionalidade', 'Militar / servidor', 'Encarregado (visão do setor)', 'Direção (consulta)', 'Dep. Pessoal (visão global)'],
    ['Lançar férias, justificativa e foto', 'Próprias', 'Do seu setor', 'Próprias', 'Toda a OM'],
    ['Imprimir papeleta com NUP', 'Própria', 'Do seu setor', 'Própria', 'Toda a OM'],
    ['Painel, gráfico Real x Ideal e diagnóstico', '—', 'Seu setor', 'Toda a OM', 'Toda a OM, com filtro por setor'],
    ['Calendário anual e mensal', '—', 'Seu setor', 'Toda a OM', 'Toda a OM'],
    ['Trâmite e férias irregulares (sem NUP)', 'Alerta das próprias parcelas', 'Seu setor (corrige NUP)', 'Toda a OM (consulta)', 'Toda a OM (corrige NUP)'],
    ['Justificativas', 'Própria', 'Do seu setor', 'Toda a OM', 'Toda a OM'],
    ['Relatórios PDF, Excel e CSV', '—', 'Seu setor', 'Toda a OM', 'Toda a OM'],
    ['Auditoria, registro de operações e Segurança (contas, senhas, prazos, backups)', '—', 'Não', 'Não', 'Sim, com reconfirmação de senha'],
  ], [2600, 1500, 1800, 1700, CONTENT_W - 7600], { header: true, firstColBold: true }),
  P('O militar ou servidor comum recebe do servidor apenas os **próprios** dados pessoais. Os indicadores gerais da tela inicial usam somente datas e categorias, sem identificar as pessoas.', { size: 20, before: 80 }),
];
