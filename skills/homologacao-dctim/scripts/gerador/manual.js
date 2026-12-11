// Manual do Usuário do SISFERIAS 3.1.7 (capturas com dados fictícios).
const fs = require('fs');
const path = require('path');
const Dx = require('docx');
const { P, C, H1, H2, B, N, BR, SP, table, image, build, CONTENT_W } = require('./lib');

// Data da capa: o dia em que o manual é gerado (horário de Brasília).
const HOJE = new Date().toLocaleDateString('pt-BR', { timeZone: 'America/Sao_Paulo', day: '2-digit', month: '2-digit', year: 'numeric' });
const IMG = path.join(__dirname, '..', 'manual', 'fin');
let fig = 0;
function figura(file, legenda, maxW = 620, maxH = 560) {
  const buf = fs.readFileSync(path.join(IMG, file));
  const dim = jpegSize(buf);
  let width = maxW, height = Math.round(dim.h * maxW / dim.w);
  if (height > maxH) { height = maxH; width = Math.round(dim.w * maxH / dim.h); }
  fig += 1;
  return [
    new Dx.Paragraph({ alignment: Dx.AlignmentType.CENTER, spacing: { before: 120, after: 40 }, keepNext: true,
      children: [new Dx.ImageRun({ type: 'jpg', data: buf, transformation: { width, height } })] }),
    C(`Figura ${fig} – ${legenda}`, { size: 18, italics: true, after: 200 }),
  ];
}
function jpegSize(buf) {
  let i = 2;
  while (i < buf.length) {
    if (buf[i] !== 0xFF) { i += 1; continue; }
    const m = buf[i + 1];
    if (m >= 0xC0 && m <= 0xC3) return { h: buf.readUInt16BE(i + 5), w: buf.readUInt16BE(i + 7) };
    i += 2 + buf.readUInt16BE(i + 2);
  }
  throw new Error('JPEG sem dimensões');
}
const DICA = (t) => table([[`**Dica:** ${t}`]], [CONTENT_W], { firstColFill: true });
const ATENCAO = (t) => table([[`**Atenção:** ${t}`]], [CONTENT_W], { firstColFill: true });

const children = [
  ...SP(5),
  C('**MARINHA DO BRASIL**', { size: 26 }),
  C('**CENTRO DE OPERAÇÕES DO ABASTECIMENTO (COpAb)**', { size: 24 }),
  ...SP(3),
  image(path.join(__dirname, 'logo-sisferias.png'), 260, 220),
  C('Sistema de Planejamento e Controle de Férias', { size: 26 }),
  ...SP(2),
  C('**MANUAL DO USUÁRIO**', { size: 32 }),
  C('Militares, servidores civis, encarregados e administradores', { size: 22 }),
  ...SP(4),
  C('Versão do sistema: 3.1.7 · Versão do manual: 1.0', { size: 20 }),
  C(HOJE, { size: 20 }),
  ...SP(3),
  C('As telas deste manual foram capturadas no ambiente de homologação, com **dados fictícios**. Nomes, NIP, NUP, endereços e fotos são exemplos, não pertencem a nenhuma pessoa real.', { size: 18, italics: true }),
  BR(),

  C('**Sumário**', { size: 24 }),
  ...[
    'Parte I – Uso pelo militar ou servidor',
    '    1. Apresentação', '    2. Acesso ao sistema e Aviso de Privacidade', '    3. Cadastro, senha e bloqueio de conta',
    '    4. Tela inicial', '    5. Lançar férias (Minhas Férias)', '    6. Papeleta de férias e trâmite no SIGAD', '    7. Sugestões e ajuda',
    'Parte II – Uso pela administração (encarregados de setor e Departamento de Pessoal)',
    '    8. Perfis e níveis de visão', '    9. Painel: indicadores, gráfico e relatórios', '    10. Diagnóstico de lançamentos',
    '    11. Calendário de férias', '    12. Justificativas', '    13. Trâmite das papeletas e férias irregulares',
    '    14. Segurança e Controle', '    15. Boas práticas de proteção de dados', '    16. Suporte',
    'Parte III – Instalação do sistema (Divisão de Informática)',
    '    17. Instalar no Windows', '    18. Instalar no Ubuntu ou no Oracle Linux', '    19. Atualizar e desinstalar', '    20. Funcionamento em rede',
  ].map(s => P(s, { after: 40, align: Dx.AlignmentType.LEFT })),
  BR(),

  // ---------------------------------------------------------------- PARTE I
  C('**PARTE I – USO PELO MILITAR OU SERVIDOR**', { size: 26, after: 200 }),
  H1('1. Apresentação'),
  P('O SISFERIAS é o sistema do COpAb para planejar, lançar, acompanhar e documentar as férias do efetivo, militares e servidores civis. Cada pessoa lança os próprios períodos de férias e imprime a sua papeleta. A administração acompanha, em tempo real, quem está de férias, quem ainda não planejou e se as papeletas foram inseridas no SIGAD.'),
  P('O sistema funciona pelo navegador (Microsoft Edge, Google Chrome ou Mozilla Firefox), somente nos computadores da rede interna da Marinha. Não é preciso instalar nada.'),
  table([
    ['Perfil', 'O que pode fazer'],
    ['Militar ou servidor (usuário)', 'Lançar e consultar as próprias férias, informar justificativa e foto, imprimir a própria papeleta, trocar a senha e enviar sugestões. Vê apenas os próprios dados.'],
    ['Administrador com visão do setor (encarregado de divisão)', 'Tudo o que o usuário faz, mais: acompanhar e gerenciar as férias do efetivo da sua divisão no Painel, Calendário, Justificativas e Trâmite. Não acessa a área de Segurança.'],
    ['Direção – consulta (Diretor e Vice-Diretor)', 'Tudo o que o usuário faz, mais: acompanhar toda a OM no Painel, Calendário, Justificativas e Trâmite, sem alterar dados de outras pessoas. Não acessa a área de Segurança.'],
    ['Administrador com visão global (Departamento de Pessoal)', 'O mesmo, para toda a OM, e as funções da área de Segurança: contas, desbloqueio e redefinição de senhas, prazos, configurações, auditoria, registro de operações e backups.'],
  ], [3200, CONTENT_W - 3200], { header: true, firstColBold: true }),

  H1('2. Acesso ao sistema e Aviso de Privacidade'),
  N('Abra o navegador e digite o endereço informado pela Divisão de Informática, no formato **https://<nome ou IP do servidor>:3000**.', 'nums'),
  N('Na tela **Entrar**, informe o seu **NIP** ou o seu **e-mail** e a **senha** e clique em **Entrar**.', 'nums'),
  N('Para ler como os seus dados pessoais são tratados, clique em **Aviso de Privacidade (LGPD)**, abaixo do botão de cadastro.', 'nums'),
  ...figura('01-login.jpg', 'Tela de acesso'),
  ...figura('02-aviso-privacidade.jpg', 'Aviso de Privacidade: finalidade, base legal, dados tratados, acesso, segurança, direitos e Encarregado'),
  ATENCAO('se o navegador mostrar aviso de "conexão não segura", não prossiga: avise a Divisão de Informática, pois o certificado digital do servidor ainda não foi instalado no seu computador.'),

  H1('3. Cadastro, senha e bloqueio de conta'),
  H2('3.1 Criar a conta'),
  N('Na tela de acesso, clique em **Cadastre-se**.', 'nums2'),
  N('Preencha nome completo, nome de guerra, NIP, categoria (Praça, Oficial ou Servidor Civil), posto ou graduação, quadro/especialidade (opcional), setor e e-mail funcional.', 'nums2'),
  N('Crie a senha e repita no campo **Confirmar senha**. A lista abaixo do campo mostra, em verde, cada regra já atendida.', 'nums2'),
  N('Leia o **Aviso de Privacidade** e marque **"Li e estou ciente do Aviso de Privacidade"**. Sem essa declaração o cadastro não é concluído.', 'nums2'),
  N('Clique em **Cadastrar** e depois entre com o NIP ou e-mail e a senha.', 'nums2'),
  ...figura('03-cadastro.jpg', 'Cadastro com a regra de senha e a ciência do Aviso de Privacidade', 300, 640),
  H2('3.2 Regras de senha'),
  B('No mínimo **10 caracteres**, com pelo menos uma **letra maiúscula**, uma **letra minúscula**, um **número** e um **caractere especial** (por exemplo: ! @ # $ %).'),
  B('A senha é pessoal e intransferível. Não a anote em local visível nem a compartilhe.'),
  B('Para trocar a senha a qualquer momento, clique no ícone de chave no canto superior direito (**Alterar minha senha**), informe a senha atual e a nova.'),
  ...figura('08-trocar-senha.jpg', 'Troca da própria senha'),
  H2('3.3 Bloqueio da conta e senha provisória'),
  B('Após **5 tentativas de senha erradas seguidas**, a conta é bloqueada. Somente o Departamento de Pessoal (administrador com Visão Global) pode desbloqueá-la (item 14.1).'),
  B('Se você esqueceu a senha, procure o Departamento de Pessoal. Ele definirá uma **senha provisória**; no primeiro acesso o sistema exigirá que você crie uma senha nova antes de continuar.'),
  B('Por segurança, a mensagem de erro do login é sempre a mesma, sem indicar se o erro foi no usuário ou na senha.'),

  H1('4. Tela inicial'),
  P('Depois de entrar, você vê a tela **Início**, com:'),
  B('**Efetivo cadastrado** e **% de ausência hoje**: quantas pessoas estão de férias neste dia.'),
  B('**Efetivo por categoria**: gráfico de praças, oficiais e servidores civis ativos e em férias.'),
  B('**Quadro de avisos**: comunicados da administração, com os fixados no topo.'),
  B('Botão de **Ajuda Rápida** (canto inferior direito), com o resumo dos três passos: lançar férias, emitir a papeleta e acompanhar o trâmite.'),
  ...figura('04-inicio.jpg', 'Tela inicial do usuário'),

  H1('5. Lançar férias (Minhas Férias)'),
  N('No menu, clique em **Minhas Férias**.', 'nums3'),
  N('Confira o **ano de referência** das férias (ano de direito) e a **quantidade de dias de direito** (normalmente 30).', 'nums3'),
  N('Confira seus dados (nome, nome de guerra, NIP, setor, categoria, posto/graduação e quadro). Se quiser, inclua a sua **foto**: passe o mouse sobre o quadro da foto e clique no ícone da câmera.', 'nums3'),
  N('Em **Dividir em quantas parcelas?**, escolha de **1 a 4** parcelas e informe a data de **início** e de **término** de cada uma. O sistema calcula os dias de cada parcela e o **saldo restante**, que não pode ultrapassar os dias de direito.', 'nums3'),
  N('Clique em **Próximo**. Na etapa **Justificativa**, explique, se for o caso, o motivo do parcelamento ou do período escolhido. A justificativa é vista **somente por você e pela administração**.', 'nums3'),
  N('Clique em **Salvar**.', 'nums3'),
  ...figura('05-minhas-ferias.jpg', 'Lançamento das férias com contagem regressiva e alerta para inserir a papeleta no SIGAD'),
  P('No topo da tela, os indicadores mostram os dias de direito, os programados, as parcelas e a contagem regressiva de cada parcela ("P2 inicia em 12d", "Em andamento", "Concluído") e, em destaque, **Restam cumprir**: o total de dias do direito que ainda faltam gozar.'),
  ATENCAO('quando faltarem 15 dias ou menos para o início de uma parcela sem papeleta registrada, aparece o aviso **"Insira papeleta no SIGAD para assinatura"**. Siga o item 6.'),
  DICA('os lançamentos podem ser alterados até o **prazo final** definido pela administração, informado no quadro de avisos. Depois do prazo, o sistema bloqueia as alterações automaticamente; se precisar alterar, procure a administração.'),

  H1('6. Papeleta de férias e trâmite no SIGAD'),
  P('A papeleta é gerada pelo sistema no layout padrão, já preenchida com os seus dados e os da parcela. O fluxo completo é:'),
  table([
    ['Passo', 'Onde', 'O que fazer'],
    ['1', 'SIGAD', 'Abrir o processo da papeleta e anotar o **NUP** gerado.'],
    ['2', 'SISFERIAS › Impressão', 'Escolher o ano e a parcela, informar o NUP, conferir os dados e clicar em **Salvar Dados**.'],
    ['3', 'SISFERIAS › Impressão', 'Clicar em **Imprimir Documento** e salvar em PDF ou imprimir.'],
    ['4', 'SIGAD', 'Anexar a papeleta ao processo e encaminhar para as assinaturas.'],
  ], [900, 2600, CONTENT_W - 3500], { header: true }),
  P('Na tela **Impressão**, preencha também:', { before: 120 }),
  B('**Local de permanência**: endereço, cidade, estado e telefone de contato durante as férias.'),
  B('**Detalhes da papeleta**: órgão, quadro/especialidade, se fica desmuniciado e os horários de licenciamento e apresentação.'),
  B('**Autoridades assinantes**: o nome do seu **Encarregado**; os do Encarregado do Departamento de Pessoal, do Vice-Diretor e do Diretor já vêm preenchidos.'),
  B('**Observações** (opcional): quando preenchidas, o sistema gera uma segunda página, o anexo administrativo.'),
  ...figura('06-impressao.jpg', 'Emissão da papeleta com o NUP do processo no SIGAD'),
  P('O sistema calcula sozinho o licenciamento (véspera do início), a apresentação (dia seguinte ao término) e quantos dias ainda faltam do seu direito. A impressão só é liberada depois de informado o NUP.'),
  ...figura('07-papeleta.jpg', 'Papeleta gerada no layout padrão (frente e instruções para licenciamento)'),
  H2('Requerimento de férias'),
  P('O requerimento é o documento em que você pede ao Encarregado de Pessoal o pagamento das parcelas financeiras ligadas às férias: o adiantamento do 13º (adicional natalino), o adicional de 1/3 e o adiantamento da remuneração. O SISFERIAS monta o requerimento já preenchido, no modelo da OM, e baixa o arquivo em **Word** para você inserir no SIGAD e assinar. Faça um requerimento para cada parcela de férias.'),
  N('Lance a parcela em **Minhas Férias** (seção 5). O requerimento usa as datas lançadas.', 'nums6'),
  N('No menu, clique em **Impressão** e escolha o **ano** das férias.', 'nums6'),
  N('Clique no botão **Requerimento**, no canto superior direito da faixa laranja.', 'nums6'),
  ...figura('07b-requerimento-botao.jpg', 'Botão Requerimento na tela Impressão'),
  N('Abre-se a janela **Requerimento de Férias**. Confira e preencha os campos, conforme a tabela abaixo.', 'nums6'),
  ...figura('07c-requerimento-janela.jpg', 'Janela do requerimento: confira os dados e marque Sim ou Não', 430, 640),
  table([
    ['Campo', 'O que é', 'Como preencher'],
    ['NUP do requerimento (SIGAD)', 'Número do processo do requerimento no SIGAD.', 'Abra o processo no SIGAD e copie o NUP. Se ainda não tiver, deixe em branco e preencha no Word depois.'],
    ['Ao', 'Destinatário do requerimento.', 'Já vem **Encarregado de Pessoal**. Altere só se a OM usar outro destinatário.'],
    ['Nome completo, Posto/Grad., Quadro/Esp. e NIP', 'Sua identificação.', 'Vêm do seu cadastro. Corrija aqui se algo estiver errado (a correção vale só para este documento; para corrigir o cadastro, use Minhas Férias).'],
    ['Período (parcela)', 'A parcela de férias do requerimento.', 'Escolha a parcela. Aparecem as datas de início e de fim e a quantidade de dias.'],
    ['Férias relativas ao ano', 'O ano de direito das férias.', 'Já vem o ano escolhido na tela Impressão.'],
    ['Adiantamento do Adicional Natalino (50%)', 'Adiantamento de metade do 13º salário (art. 24.3 da SGM-302, Vol. II).', 'Marque **Sim** para receber o adiantamento junto com as férias. O **ano** é o exercício de pagamento (1º de dezembro a 30 de novembro) em que a parcela começa: férias iniciadas em 20/12/2025 correspondem ao 13º de **2026**. O sistema já sugere o ano; altere só se necessário.'],
    ['Adicional de Férias (1/3)', 'Um terço a mais sobre a remuneração (art. 24.4).', 'Já vem **Sim**: não depende de pedido, é pago ao sair de férias. Mantenha.'],
    ['Remuneração de Férias (70%)', 'Adiantamento de 70% da remuneração do mês (art. 24.7).', 'Marque **Sim** se quiser o adiantamento.'],
    ['Local', 'Cidade que aparece antes da assinatura.', 'Já vem **Rio de Janeiro, RJ**. O sistema lembra o local usado da última vez.'],
    ['Prévia do texto', 'O parágrafo principal, como vai sair no documento.', 'Confira nome, posto, NIP, ano e período. A prévia muda enquanto você edita os campos.'],
  ], [2500, 2600, CONTENT_W - 5100], { header: true, firstColBold: true }),
  N('Clique em **OK, baixar requerimento**. O arquivo **Requerimento_Ferias_<nome>_<ano>.docx** vai para a pasta Downloads do computador. Para desistir, clique em **Cancelar**.', 'nums6'),
  N('Abra o arquivo no Word, confira o texto e insira o documento no processo do SIGAD para assinatura digital.', 'nums6'),
  ...figura('07d-requerimento-documento.jpg', 'Requerimento gerado em Word, no modelo da OM', 470, 520),
  P('O documento traz o brasão das Armas Nacionais, a OM, o NUP, o destinatário, o texto do pedido com os seus dados e o período da parcela, as três parcelas marcadas com **S** (Sim) ou **N** (Não) com o artigo da SGM-302 correspondente, o fecho "Nestes termos, pede deferimento", o local e o seu nome com o posto e o quadro para a assinatura.'),
  DICA('o requerimento não substitui a papeleta: são dois documentos diferentes. A papeleta autoriza o afastamento; o requerimento pede os pagamentos. Cada geração de requerimento fica registrada na auditoria do sistema.'),

  H1('7. Sugestões e ajuda'),
  P('Em **Ajuda Rápida › Sugestões**, envie críticas, dúvidas ou ideias de melhoria. Somente você e a administração veem a sua sugestão.'),
  BR(),

  // ---------------------------------------------------------------- PARTE II
  C('**PARTE II – USO PELA ADMINISTRAÇÃO**', { size: 26, after: 200 }),
  H1('8. Perfis e níveis de visão'),
  P('Todo administrador tem um de dois níveis de visão, definido na área de Segurança › **Visibilidade**:'),
  B('**Visão Global**: vê e gerencia as férias de toda a OM e é o **único** nível com acesso à área de Segurança (Departamento de Pessoal).'),
  B('**Apenas Setor**: vê e gerencia somente o efetivo da sua divisão (encarregados de divisão). Não vê o menu Segurança e não pode alterar contas, senhas, a própria visão ou o próprio setor, exportar a base nem consultar a auditoria. As restrições são aplicadas pelo servidor do sistema, e não apenas na tela.'),
  B('**Direção (consulta)**: vê toda a OM, como a Visão Global, mas **não altera** lançamentos ou NUP de outras pessoas e não acessa a área de Segurança (Diretor e Vice-Diretor). Para definir, em **Visibilidade** clique em **Liberar Todos os Setores** e depois em **Somente consulta (Direção)**.'),
  B('Para **editar as férias** ou **imprimir a papeleta** de um militar, use os botões de lápis e de impressora no cartão de cada militar no **Painel**, ou **Lançar / editar férias** nas listas do **Diagnóstico** (encarregado: só o seu setor).'),
  B('A conta promovida a administrador começa como **Apenas Setor**. O sistema não permite retirar a Visão Global do último administrador que a possui.'),
  ...figura('21-visibilidade.jpg', 'Definição do nível de visão de cada administrador'),

  H1('9. Painel: indicadores, gráfico e relatórios'),
  P('O **Painel** é a visão de comando das férias. No alto, escolha a **janela** (período de gozo de 1º de dezembro a 30 de novembro) e, em **Filtros Avançados**, filtre por nome ou NIP, setor/divisão, categoria, situação de hoje, saldo, planejamento e período.'),
  ...figura('10-painel.jpg', 'Painel com indicadores, gráfico de distribuição e lista de militares'),
  table([
    ['Indicador', 'O que mostra'],
    ['Pessoal (filtrados)', 'Quantidade de militares e servidores no filtro.'],
    ['Dias cumpridos', 'Dias de férias já gozados, incluindo os dias decorridos das férias em andamento.'],
    ['Dias restantes', 'Dias de direito que ainda faltam gozar.'],
    ['Taxa de conclusão', 'Percentual dos dias de férias já cumpridos.'],
  ], [3000, CONTENT_W - 3000], { header: true, firstColBold: true }),
  P('**Gráfico "Distribuição de Férias" (saúde das férias ao longo do ano):** a linha laranja ("Real") acumula, mês a mês, o percentual dos dias de férias programados; a linha tracejada ("Ideal") mostra a distribuição equilibrada, cerca de 8,3% do total por mês. Quando a linha real fica muito abaixo da ideal, as férias estão sendo deixadas para o fim do período, o que tende a reduzir a força de trabalho nos últimos meses. Use o filtro de setor para ver a situação de cada divisão.', { before: 120 }),
  P('**Lista de Militares:** cada pessoa com foto, posto, nome de guerra, NIP e setor, o selo "Em Férias" para quem está afastado hoje e os contadores de dias **cumpridos**, **restantes**, **planejados** e **a planejar**. Cada parcela mostra a situação: Pendente, Em andamento ou Cumprido.'),
  P('**Relatórios** (botões no alto, sempre com os filtros aplicados):', { after: 60 }),
  B('**Gerar Relatório (PDF):** indicadores, filtros, gráfico e tabela de parcelas por militar, com totais.'),
  B('**Exportar Excel:** planilha com as abas Informações, Resumo por setor, Militares, Parcelas (com NUP e situação) e Por mês (com o percentual do efetivo de férias).'),
  B('**Exportar CSV:** uma linha por parcela, para outras planilhas.'),

  H1('10. Diagnóstico de lançamentos'),
  P('O botão **Diagnóstico** abre, em um clique, três listas com as pendências da janela:'),
  B('**Sem lançamento:** quem ainda não lançou as férias do ano.'),
  B('**Falta planejar:** quem planejou menos dias do que tem de direito.'),
  B('**Fora do período:** quem tem parcela fora da janela de 1º de dezembro a 30 de novembro.'),
  ...figura('12-diagnostico.jpg', 'Diagnóstico de lançamentos'),

  H1('11. Calendário de férias'),
  P('Mostra os 12 meses com os dias de férias destacados. Filtre por militar ou setor. Ao passar o mouse sobre um mês, o sistema informa quantas pessoas estarão de férias (e o percentual do efetivo) e as semanas com mais e com menos pessoas afastadas. Clique no mês para ver cada militar, dia a dia, com uma cor própria; isso ajuda a montar escalas e serviços.'),
  ...figura('14-calendario-tooltip.jpg', 'Visão anual com o resumo do mês'),
  ...figura('15-calendario-mes.jpg', 'Visão mensal por militar'),

  H1('12. Justificativas'),
  P('Lista as justificativas informadas pelo efetivo, com foto, posto, NIP, setor e janela, marcadas como **"Privado"**. Tem filtros por nome, setor e janela e a contagem por setor. Somente administradores acessam esta tela; o militar vê apenas a própria justificativa.'),
  ...figura('16-justificativas.jpg', 'Justificativas, visíveis somente à autoridade competente'),

  H1('13. Trâmite das papeletas e férias irregulares'),
  P('Acompanha cada parcela pelo NUP da papeleta no SIGAD. Os cartões no alto mostram as parcelas visíveis, as que têm NUP e as **pendentes** (férias iniciadas sem NUP).'),
  table([
    ['Situação', 'Quando aparece', 'O que fazer'],
    ['Planejado', 'Início em mais de 15 dias, ainda sem NUP', 'Nada por enquanto.'],
    ['Inserir no SIGAD', 'Início em até 15 dias, sem NUP', 'Lembrar o militar de abrir o processo da papeleta no SIGAD.'],
    ['Discrepante / Sem papeleta', 'Férias já iniciadas sem NUP (**férias irregulares**, sem trâmite de assinatura)', 'Regularizar com o militar e o encarregado e registrar o NUP.'],
    ['Regular', 'Parcela com NUP registrado', '—'],
    ['Concluído', 'Parcela já terminada', '—'],
  ], [2300, 3600, CONTENT_W - 5900], { header: true, firstColBold: true }),
  P('Para incluir ou corrigir um NUP, clique no lápis ao final da linha.', { before: 120 }),
  ...figura('17-tramite.jpg', 'Controle do trâmite, com a linha discrepante destacada em vermelho'),

  H1('14. Segurança e Controle'),
  P('Área exclusiva do administrador com **Visão Global** (Departamento de Pessoal); o encarregado de setor não a vê no menu. Para entrar, o sistema pede a **sua senha de login** novamente. A área se fecha sozinha após 15 minutos sem uso, ou pelo botão **Bloquear área**. Todas as ações ficam registradas.'),
  H2('14.1 Gestão de Contas'),
  B('**Desbloquear** contas bloqueadas por tentativas erradas de senha.'),
  B('**Redefinir senha:** define uma senha provisória; a pessoa terá de trocá-la no primeiro acesso.'),
  B('**Tornar Admin / Remover Admin:** concede ou retira o acesso administrativo.'),
  B('**Excluir conta:** apaga o cadastro, os lançamentos e as preferências da pessoa (o sistema faz um backup antes).'),
  ...figura('20-gestao-contas.jpg', 'Gestão de Contas'),
  H2('14.2 Usuários e prazo final'),
  P('Defina o **Prazo Final de Lançamento**. Quando a data vence, o sistema bloqueia automaticamente as alterações de todos; libere casos individuais pelo cadeado da linha. Os atalhos da linha abrem as férias e a papeleta de cada pessoa.'),
  ...figura('22-usuarios-prazo.jpg', 'Usuários, prazo final e bloqueio individual'),
  H2('14.3 Sistema'),
  B('**Identidade institucional:** logotipo, nome da OM e lotação total (usada no percentual do efetivo do relatório Excel).'),
  B('**Autoridades assinantes:** Diretor, Vice-Diretor e Encarregado do Departamento de Pessoal, que saem preenchidos nas papeletas.'),
  B('**Quadro de avisos:** publicar, fixar no topo e excluir avisos.'),
  B('**Proteção de Dados (LGPD):** informe o **cargo** do Encarregado pelo tratamento de dados (não o nome de uma pessoa) e um **contato institucional**. Esses dados aparecem no Aviso de Privacidade; enquanto não forem preenchidos, o Painel mostra um alerta.'),
  ...figura('23-sistema.jpg', 'Configurações do sistema'),
  ...figura('23b-lgpd.jpg', 'Encarregado pelo tratamento de dados e contato', 420),
  H2('14.4 Auditoria Detalhada e Registro de Operações'),
  B('**Auditoria Detalhada:** cada alteração nos lançamentos, papeletas, prazos e contas, com data e hora, usuário, campo, valor anterior e valor novo.'),
  B('**Registro de Operações:** todas as operações feitas no sistema, inclusive logins e tentativas recusadas, com data e hora, usuário, computador de origem e resultado. Os registros não podem ser alterados nem apagados. Use o filtro **Só recusadas/erros** para investigar tentativas indevidas.'),
  ...figura('25-registro-operacoes.jpg', 'Registro de Operações'),
  H2('14.5 Dados e Backup'),
  B('O sistema faz **backup automático diário**, além de backups antes de importações e exclusões, com cópia para a pasta de rede configurada.'),
  B('**Criar backup agora**, baixar backups, exportar dados (cópia completa ou planilhas) e importar dados de outra instalação.'),
  ATENCAO('os arquivos exportados contêm dados pessoais. Guarde-os somente em local autorizado e nunca os envie por e-mail externo ou aplicativos de mensagem.'),
  ...figura('26-dados-backup.jpg', 'Dados e Backup'),

  H1('15. Boas práticas de proteção de dados'),
  B('Não compartilhe a sua senha e não deixe o computador desbloqueado com o sistema aberto. Ao terminar, clique em **Sair**.'),
  B('Use os dados do sistema somente para o planejamento e o controle das férias.'),
  B('Não fotografe telas nem envie listas, papeletas ou exportações por canais externos à MB.'),
  B('Comunique imediatamente à Divisão de Informática e ao Encarregado de dados qualquer acesso suspeito ou bloqueio de conta que você não tenha causado.'),

  H1('16. Suporte'),
  table([
    ['Assunto', 'Procurar'],
    ['Dúvidas de uso, desbloqueio de conta e senha provisória', 'Administrador do sistema na OM (Departamento de Pessoal)'],
    ['Acesso, certificado digital e servidor', 'Divisão de Informática da OM'],
    ['Proteção de dados pessoais (LGPD)', 'Encarregado pelo tratamento de dados (contato no Aviso de Privacidade)'],
  ], [4600, CONTENT_W - 4600], { header: true, firstColBold: true }),

  // ---------------------------------------------------------------- PARTE III
  BR(),
  C('**PARTE III – INSTALAÇÃO DO SISTEMA (DIVISÃO DE INFORMÁTICA)**', { size: 26, after: 200 }),
  P('Esta parte é para quem instala o SISFERIAS no servidor da OM. O usuário final não instala nada: acessa o sistema pelo navegador. O instalador já traz tudo de que o sistema precisa (Node.js e banco de dados PostgreSQL), funciona sem internet e mantém os dados nas atualizações. O guia técnico completo está no arquivo INSTALACAO.md, que acompanha o sistema.'),

  H1('17. Instalar no Windows'),
  N('Baixe o arquivo **sisferias-v3.1.7-instalador-windows.exe** e dê dois cliques nele. É preciso ser administrador do computador (o Windows pede a confirmação).', 'nums4'),
  N('Se aparecer **"O Windows protegeu o computador"**, clique em **Mais informações** e depois em **Executar assim mesmo**. O aviso aparece porque o instalador não tem assinatura digital de empresa.', 'nums4'),
  N('Na tela de boas-vindas, clique em **Avançar**.', 'nums4'),
  ...figura('inst-1-boas-vindas.jpg', 'Instalador: boas-vindas', 520),
  N('Mantenha a pasta padrão **C:\\SISFERIAS** e clique em **Avançar**.', 'nums4'),
  ...figura('inst-2-pasta.jpg', 'Instalador: pasta de instalação', 520),
  N('Deixe marcada a opção **Criar atalho do SISFERIAS na área de trabalho** e clique em **Avançar**.', 'nums4'),
  ...figura('inst-3-tarefas.jpg', 'Instalador: atalho na área de trabalho', 520),
  N('Confira o resumo e clique em **Instalar**.', 'nums4'),
  ...figura('inst-4-pronto.jpg', 'Instalador: pronto para instalar', 520),
  N('Aguarde. Na primeira instalação o banco de dados é criado, o que pode levar até 2 minutos. O instalador também instala o serviço (o sistema inicia sozinho com o Windows) e libera a porta 3000 no firewall.', 'nums4'),
  ...figura('inst-5-instalando.jpg', 'Instalador: instalando', 520),
  N('Na tela final, deixe marcadas as duas opções e clique em **Concluir**. Abre-se o arquivo com a **senha provisória do administrador** e o sistema no navegador.', 'nums4'),
  ...figura('inst-6-concluido.jpg', 'Instalador: concluído', 520),
  ATENCAO('guarde uma cópia do arquivo **C:\\SISFERIAS\\data\\chave-dados.key** fora do servidor, em local seguro. Sem ela, os dados cifrados e os backups não podem ser recuperados.'),
  N('O atalho **SISFERIAS** fica na área de trabalho e no menu Iniciar. Nos outros computadores da rede, acesse **https://<nome ou IP do servidor>:3000**.', 'nums4'),
  ...figura('inst-7-area-de-trabalho.jpg', 'Atalho do SISFERIAS na área de trabalho', 300, 260),
  P('O **Manual do Usuário** (este documento, em PDF) é instalado junto com o sistema: no Windows, menu Iniciar → **Manual do Usuário** (arquivo C:\\SISFERIAS\\Manual_do_Usuario_SISFERIAS.pdf); no Ubuntu e no Oracle Linux, menu de aplicativos → **Manual do SISFERIAS** (arquivo /opt/sisferias/Manual_do_Usuario_SISFERIAS.pdf).'),
  DICA('no primeiro acesso, entre com o usuário **admin** e a senha provisória. O sistema obriga a trocar a senha e, em seguida, a criar as contas dos encarregados e do Departamento de Pessoal.'),

  H1('18. Instalar no Ubuntu ou no Oracle Linux'),
  H2('Ubuntu'),
  N('Baixe o arquivo **sisferias_3.1.7_amd64.deb**.', 'nums5'),
  N('Instale com dois cliques (Central de Aplicativos) ou pelo terminal: **sudo apt install ./sisferias_3.1.7_amd64.deb**.', 'nums5'),
  N('O sistema fica em **/opt/sisferias**, inicia sozinho com o computador e libera a porta 3000 no firewall. O endereço de acesso e a senha provisória do administrador aparecem no final da instalação.', 'nums5'),
  H2('Oracle Linux (e Red Hat, Rocky, AlmaLinux) 8 ou 9'),
  N('Baixe o arquivo **sisferias-instalador-oracle-linux.rpm** (na página da versão também aparece como **sisferias-3.1.7-1.x86_64.rpm**).', 'nums6b'),
  N('Instale pelo terminal: **sudo dnf install ./sisferias-instalador-oracle-linux.rpm**.', 'nums6b'),
  N('O resultado é o mesmo do Ubuntu: o sistema fica em **/opt/sisferias**, inicia sozinho com o computador e libera a porta 3000 no firewall (firewalld). O endereço de acesso e a senha provisória do administrador aparecem no final.', 'nums6b'),
  ATENCAO('guarde uma cópia do arquivo **/opt/sisferias/data/chave-dados.key** fora do servidor.'),

  H1('19. Atualizar e desinstalar'),
  B('**Atualizar:** faça um backup (Segurança → Dados e Backup) e execute o instalador (.exe, .deb ou .rpm) da versão nova por cima da anterior. O serviço é parado, os arquivos são trocados e o sistema volta a funcionar **com os dados mantidos**.'),
  B('**Desinstalar no Windows:** Configurações → Aplicativos → SISFERIAS → Desinstalar. O serviço e os arquivos do sistema são removidos, mas a pasta **C:\\SISFERIAS\\data** (banco, backups e chave) é mantida.'),
  B('**Desinstalar no Ubuntu:** **sudo apt remove sisferias**. A pasta **/opt/sisferias/data** é mantida.'),
  B('**Desinstalar no Oracle Linux:** **sudo dnf remove sisferias**. A pasta **/opt/sisferias/data** é mantida.'),

  H1('20. Funcionamento em rede'),
  H2('O sistema funciona sozinho'),
  P('O instalador coloca o SISFERIAS como **serviço** do computador. Ele roda em segundo plano, sem janela, e **liga sozinho** junto com o computador, mesmo antes de alguém entrar no Windows. Por isso:'),
  B('**Não é preciso deixar nada aberto** nem abrir nada para o sistema funcionar em rede.'),
  B('O atalho **SISFERIAS** da área de trabalho só abre o navegador na tela de entrada. Fechar o navegador **não desliga** o sistema.'),
  B('O computador onde o sistema foi instalado (o servidor) precisa estar **ligado e conectado à rede**. Se ele desligar, hibernar ou entrar em suspensão, o sistema sai do ar até ele voltar.'),
  DICA('na OM, instale num computador que fica sempre ligado, de preferência um servidor da Divisão de Informática, com **IP fixo**. Se for um computador comum, em **Configurações → Sistema → Energia → Tela e suspensão**, ponha **"Nunca"** em "Colocar o dispositivo em suspensão".'),

  H2('Acessar de outro computador da rede'),
  N('No servidor, descubra o IP: tecla **Windows** → digite **cmd** → Enter → digite **ipconfig** → Enter. Anote o **Endereço IPv4** do adaptador em uso (Wi-Fi ou Ethernet), por exemplo **192.168.0.15**. No Ubuntu, use o comando **hostname -I**.', 'nums7'),
  N('No outro computador da rede, abra o navegador e digite o endereço completo, com **https://** e **:3000**. Exemplo: **https://192.168.0.15:3000**.', 'nums7'),
  N('Se aparecer "Sua conexão não é particular", toque em **Avançado → Continuar para o site**. O aviso aparece enquanto não for instalado o certificado do CTIM; a conexão já é criptografada.', 'nums7'),
  ATENCAO('o endereço **localhost** só funciona no próprio servidor. Em outro computador, **localhost** é o próprio computador, por isso não abre o sistema. Use sempre o nome ou o IP do servidor.'),

  H2('Se não abrir em outro computador'),
  table([
    ['O que acontece', 'Causa provável', 'O que fazer'],
    ['Fica carregando ou "tempo esgotado"', 'Rede do servidor marcada como **pública** no Windows', 'A rede deve estar como rede de domínio ou privada: Configurações → Rede e Internet → clique na rede → **Rede privada**.'],
    ['Fica carregando ou "tempo esgotado"', 'Antivírus ou firewall corporativo bloqueando a porta', 'A Divisão de Informática libera a porta **3000** do servidor na rede interna. O instalador libera a porta só no firewall do Windows.'],
    ['Não abre em nenhum computador, nem no servidor', 'Servidor desligado, em suspensão ou serviço parado', 'Ligue o servidor. Para conferir o serviço: Prompt de Comando como administrador → **C:\\SISFERIAS\\sisferias.cmd servico status**.'],
    ['Não abre logo depois de ligar o computador ("recusou a conexão")', 'O sistema ainda está iniciando', 'Aguarde até 1 minuto. Se o Windows usa a "Inicialização rápida", o sistema inicia quando alguém entra no Windows. Se ainda assim não abrir, reinicie o computador pela opção **Reiniciar**.'],
    ['"Não é possível acessar esse site"', 'Endereço digitado errado', 'Confira o IP e se o endereço tem **https://** e **:3000**.'],
  ], [2600, 2900, CONTENT_W - 5500], { header: true, firstColBold: true }),
];

module.exports = () => build({
  out: process.argv[2] + '/Manual_do_Usuario_SISFERIAS.docx',
  norma: 'SISFERIAS 3.1.7', anexo: 'Manual do Usuário',
  headerLines: ['Marinha do Brasil', 'Centro de Operações do Abastecimento (COpAb)'],
  arquivo: 'Manual do Usuário – SISFERIAS 3.1.7',
  children,
});
