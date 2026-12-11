/**
 * build_pendencias_blocks.js — converte `pendencias.json` nos blocos da seção
 * "Mensagens Pendentes de Resposta" do Relatório Gerencial, no schema aceito
 * por report_builder.js.
 *
 * Uso programático:
 *   const { pendenciasBlocks } = require('./build_pendencias_blocks.js');
 *   const blocks = [...outrosBlocos, ...pendenciasBlocks(pendencias, { secao: 10, processo: 'PE-90043/2026' })];
 *
 * Uso em linha de comando (imprime os blocos em JSON):
 *   node scripts/build_pendencias_blocks.js pendencias.json 10 PE-90043/2026 > pend_blocks.json
 *
 * Schema de cada pendência (ver também references/minutas_resposta.md):
 * {
 *   "id": "P-01",
 *   "tipo": "P1",                       // P1..P10 da taxonomia
 *   "tipo_rotulo": "Dúvida técnica / especificação",
 *   "fornecedor": "NOME LTDA",
 *   "email": "contato@empresa.com.br",
 *   "responsavel": "Fulano de Tal",     // opcional, apenas o nome (sem "Sr.")
 *   "data_mensagem": "12/08/2026",
 *   "hora_mensagem": "14:32",           // opcional
 *   "assunto_original": "RE: Pedido de Cotação 90043",
 *   "sintese": "Questiona se o item 44 admite material equivalente.",
 *   "itens_relacionados": [44, 45],     // opcional
 *   "criticidade": "Alta",              // Alta | Média | Baixa
 *   "prazo_sugerido": "Até 2 dias úteis",
 *   "providencia": "Consultar a OM requisitante e replicar aos demais consultados.",
 *   "fundamento": "IN SEGES/ME nº 65/2021, art. 5º, § 2º, III.",
 *   "minuta": {
 *     "assunto": "Pregão Eletrônico nº ... — Resposta a questionamento",
 *     "destinatario": "Ao NOME LTDA",
 *     "paragrafos": ["1. ...", "2. ...", "3. ...", "4. ...", "5. ...", "6. ..."],
 *     "fecho": "Atenciosamente,",
 *     "assinatura": ["<POSTO NOME>", "<Função>", "<OM>", "<telefone> — <e-mail>"]
 *   }
 * }
 *
 * O script NÃO redige a minuta — ele apenas formata. A redação segue
 * references/minutas_resposta.md.
 */
const fs = require("fs");

const CRITICIDADES = ["Alta", "Média", "Baixa"];

function ordenar(pendencias) {
  return [...pendencias].sort((a, b) => {
    const ca = CRITICIDADES.indexOf(a.criticidade);
    const cb = CRITICIDADES.indexOf(b.criticidade);
    if (ca !== cb) return (ca < 0 ? 99 : ca) - (cb < 0 ? 99 : cb);
    return String(a.id).localeCompare(String(b.id));
  });
}

function validar(p) {
  const faltando = [];
  for (const campo of ["id", "tipo_rotulo", "fornecedor", "data_mensagem", "sintese", "criticidade"]) {
    if (!p[campo]) faltando.push(campo);
  }
  if (!p.minuta || !Array.isArray(p.minuta.paragrafos) || p.minuta.paragrafos.length === 0) {
    faltando.push("minuta.paragrafos");
  }
  if (faltando.length) {
    throw new Error(`Pendência ${p.id || "(sem id)"} incompleta — faltam: ${faltando.join(", ")}`);
  }
}

/**
 * @param {Array} pendencias
 * @param {Object} opts { secao: number, processo: string, totalEmails: number }
 * @returns {Array} blocos no schema de report_builder.js
 */
function pendenciasBlocks(pendencias, opts = {}) {
  const secao = opts.secao || 10;
  const processo = opts.processo || "";
  const lista = ordenar(pendencias || []);
  const blocks = [];

  blocks.push({ type: "h1", text: `${secao}. Mensagens Pendentes de Resposta` });

  if (lista.length === 0) {
    blocks.push({
      type: "p",
      text: "Da análise do lote processado não se identificaram manifestações de fornecedores pendentes de resposta por parte desta Administração. Todas as mensagens recebidas foram respondidas no curso da própria correspondência eletrônica ou dispensavam resposta, por consistirem em apresentação regular de proposta ou em mera confirmação de recebimento.",
    });
    return blocks;
  }

  lista.forEach(validar);

  const porCrit = CRITICIDADES.map(c => [c, lista.filter(p => p.criticidade === c).length])
    .filter(([, n]) => n > 0)
    .map(([c, n]) => `${n} de criticidade ${c.toLowerCase()}`)
    .join(", ");

  blocks.push({
    type: "p",
    text: `Identificaram-se ${lista.length} manifestação(ões) recebida(s) no lote analisado que exigem ato de resposta por parte desta Administração e para as quais não se localizou, no próprio conjunto de mensagens, resposta posterior do órgão (${porCrit}). O quadro a seguir consolida as pendências por ordem de criticidade; na subseção ${secao}.2 apresentam-se, para cada uma, a ficha da mensagem, o prazo de resposta sugerido e a minuta proposta, sujeita a revisão e assinatura da autoridade competente.`,
  });

  blocks.push({ type: "h2", text: `${secao}.1. Quadro-resumo das pendências` });
  blocks.push({
    type: "table",
    headers: ["ID", "Fornecedor", "Data", "Objeto da manifestação", "Tipo", "Criticidade"],
    // Larguras calibradas em produção (renderizadas e conferidas): abaixo
    // destes valores o cabeçalho "Criticidade", as datas e os rótulos de tipo
    // quebram no meio da palavra. O prazo sugerido NÃO entra no quadro — vai
    // na ficha de cada pendência — justamente para caber sem quebra feia.
    widths: [760, 1550, 1450, 2800, 1650, 1500],
    rows: lista.map(p => [
      p.id,
      p.fornecedor,
      p.data_mensagem,
      p.sintese,
      p.tipo_rotulo,
      p.criticidade,
    ]),
  });

  blocks.push({ type: "h2", text: `${secao}.2. Minutas de resposta` });
  blocks.push({
    type: "p",
    text: "Os textos a seguir constituem minutas, elaboradas a partir do teor das mensagens recebidas e da legislação aplicável à pesquisa de preços. Devem ser conferidas quanto aos dados variáveis assinalados entre sinais de menor e maior, submetidas à autoridade competente e expedidas pelo endereço eletrônico institucional responsável pelo processo. As respostas de conteúdo técnico que alterem ou detalhem a caracterização do objeto devem ser replicadas a todos os fornecedores consultados, em observância ao princípio da isonomia.",
    italics: true,
    size: 19,
    color: "555555",
  });

  lista.forEach(p => {
    blocks.push({ type: "h2", text: `${p.id} — ${p.fornecedor} (${p.tipo_rotulo})` });

    const ficha = [
      ["Remetente", `${p.fornecedor}${p.email ? ` (${p.email})` : ""}`],
      ["Data da mensagem", `${p.data_mensagem}${p.hora_mensagem ? `, às ${p.hora_mensagem}` : ""}`],
      ["Assunto original", p.assunto_original || "—"],
      ["Objeto da manifestação", p.sintese],
    ];
    if (p.itens_relacionados && p.itens_relacionados.length) {
      ficha.push(["Itens relacionados", p.itens_relacionados.join(", ")]);
    }
    ficha.push(["Criticidade / prazo sugerido", `${p.criticidade} — ${p.prazo_sugerido || "—"}`]);
    if (p.fundamento) ficha.push(["Fundamento aplicável", p.fundamento]);
    if (p.providencia) ficha.push(["Providência interna", p.providencia]);

    blocks.push({
      type: "table",
      headers: ["Campo", "Informação"],
      widths: [2800, 6900],
      rows: ficha,
    });

    blocks.push({ type: "p", text: "Minuta de resposta proposta:", bold: true });
    if (p.minuta.assunto) {
      blocks.push({ type: "p", text: `Assunto: ${p.minuta.assunto}` });
    }
    if (p.minuta.destinatario) {
      blocks.push({ type: "p", text: p.minuta.destinatario });
    }
    if (p.responsavel) {
      // Evita "A/C do(a) Sr(a). Sr. Fulano" quando o JSON já traz o pronome.
      const nome = String(p.responsavel).replace(/^\s*(sr\.?a?\.?|sra\.?|senhor(a)?)\s+/i, "");
      blocks.push({ type: "p", text: `A/C do(a) Sr(a). ${nome}` });
    }
    p.minuta.paragrafos.forEach(par => blocks.push({ type: "p", text: par }));
    blocks.push({ type: "p", text: p.minuta.fecho || "Atenciosamente," });
    (p.minuta.assinatura || ["<POSTO/GRADUAÇÃO E NOME>", "<Função>", "<Organização Militar>", "<telefone> — <e-mail institucional>"])
      .forEach(l => blocks.push({ type: "p", text: l, size: 19 }));
  });

  blocks.push({
    type: "p",
    text: "Recomenda-se que as respostas expedidas, bem como as manifestações de recusa e a relação dos fornecedores consultados que não apresentaram proposta, sejam juntadas aos autos do processo, na forma do art. 5º, § 2º, inciso IV, da Instrução Normativa SEGES/ME nº 65, de 7 de julho de 2021.",
  });

  return blocks;
}

module.exports = { pendenciasBlocks };

if (require.main === module) {
  const [arquivo, secao, processo] = process.argv.slice(2);
  if (!arquivo) {
    console.error("Uso: node build_pendencias_blocks.js <pendencias.json> [secao] [processo]");
    process.exit(1);
  }
  const dados = JSON.parse(fs.readFileSync(arquivo, "utf8"));
  const blocks = pendenciasBlocks(dados, { secao: Number(secao) || 10, processo: processo || "" });
  console.log(JSON.stringify(blocks, null, 2));
}
