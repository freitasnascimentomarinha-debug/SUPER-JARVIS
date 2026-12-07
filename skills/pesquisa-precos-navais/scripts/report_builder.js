/**
 * report_builder.js — gerador genérico de relatórios .docx a partir de uma
 * lista de "blocos" de dados (título, headings, parágrafos, bullets, tabelas,
 * imagens). Feito para não repetir os erros de formatação descobertos em
 * produção — ver references/docx_table_gotchas.md para o porquê de cada
 * escolha abaixo.
 *
 * Uso:
 *   const { buildReport } = require('./report_builder.js');
 *   buildReport({ outPath: 'Relatorio.docx', headerText: '...', blocks: [...] });
 *
 * Schema de "blocks" (array, na ordem em que devem aparecer no documento):
 *   { type: 'title', text, subtitle, org }
 *   { type: 'h1', text }
 *   { type: 'h2', text }
 *   { type: 'p', text, italics?, bold?, size?, color? }
 *   { type: 'bullets', items: [string, ...] }
 *   { type: 'table', headers: [string,...], rows: [[cell,...],...], widths?: [int,...] }
 *       - widths é opcional e em DXA; se omitido, distribui igualmente pela
 *         largura útil da página (ver CONTENT_WIDTH_DXA). Se fornecido, DEVE
 *         somar exatamente CONTENT_WIDTH_DXA — use scaleWidths() para ajustar.
 *   { type: 'image', path, width, height }  // width/height em pontos (px a 96dpi)
 */
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell,
  WidthType, ShadingType, AlignmentType, ImageRun, Header, Footer, PageNumber,
  VerticalAlign, TableLayoutType,
} = require("docx");

const AZUL_TITULO = "1F4E78";

// Página A4 (11906 DXA de largura) com margens de 1100 DXA (~0,76") de cada lado.
// CRÍTICO: a largura total da tabela DEVE bater exatamente com este valor, ou
// sobra/falta espaço em relação à margem da página em alguns visualizadores.
const PAGE_WIDTH_DXA = 11906;
const MARGIN_DXA = 1100;
const CONTENT_WIDTH_DXA = PAGE_WIDTH_DXA - 2 * MARGIN_DXA; // 9706

/**
 * Reescala um array de larguras (DXA) para somar exatamente `target`,
 * corrigindo o arredondamento na última coluna. Use isto sempre que definir
 * widths manualmente para uma tabela — nunca escreva números "no olho" que
 * por acaso somem perto do valor certo (foi exatamente esse desvio de ~2%
 * que causou a tabela não bater com a margem da página em produção).
 */
function scaleWidths(widths, target = CONTENT_WIDTH_DXA) {
  const sum = widths.reduce((a, b) => a + b, 0);
  const factor = target / sum;
  const scaled = widths.map(w => Math.round(w * factor));
  const diff = target - scaled.reduce((a, b) => a + b, 0);
  scaled[scaled.length - 1] += diff;
  return scaled;
}

function evenWidths(n, target = CONTENT_WIDTH_DXA) {
  return scaleWidths(new Array(n).fill(1), target);
}

function cellFn(text, opts = {}) {
  return new TableCell({
    width: { size: opts.width, type: WidthType.DXA },
    shading: opts.header ? { type: ShadingType.CLEAR, fill: AZUL_TITULO } : undefined,
    verticalAlign: VerticalAlign.CENTER,
    // Margens internas generosas — margens pequenas (< ~100 DXA) deixam as
    // células com aparência "espremida" em telas menores / apps mobile.
    margins: { top: 160, bottom: 160, left: 180, right: 180 },
    children: [new Paragraph({
      alignment: opts.align || AlignmentType.LEFT,
      spacing: { line: 280, lineRule: "atLeast" },
      children: [new TextRun({
        text: String(text), bold: !!opts.header || !!opts.bold,
        color: opts.header ? "FFFFFF" : (opts.color || "000000"),
        size: opts.size || 20,
      })],
    })],
  });
}

function tableBlock(b) {
  const widths = b.widths ? scaleWidths(b.widths) : evenWidths(b.headers.length);
  return new Table({
    width: { size: CONTENT_WIDTH_DXA, type: WidthType.DXA },
    columnWidths: widths, // OBRIGATÓRIO — sem isto, alguns visualizadores
    // (ex.: app mobile do Google Docs) ignoram a largura definida em cada
    // célula e recalculam as colunas de forma quebrada (texto vira uma
    // letra por linha). Ver references/docx_table_gotchas.md.
    layout: TableLayoutType.FIXED, // trava o layout; sem isto o autofit
    // pode re-derivar larguras a partir do conteúdo, ignorando columnWidths.
    rows: [
      new TableRow({
        height: { value: 500, rule: "atLeast" },
        tableHeader: true,
        children: b.headers.map((h, i) => cellFn(h, { header: true, width: widths[i], align: AlignmentType.CENTER })),
      }),
      ...b.rows.map(r => new TableRow({
        height: { value: 420, rule: "atLeast" },
        children: r.map((v, i) => cellFn(v, { width: widths[i] })),
      })),
    ],
  });
}

function renderBlock(b) {
  switch (b.type) {
    case "title":
      return [
        new Paragraph({ children: [new TextRun({ text: b.text, bold: true, size: 34, color: AZUL_TITULO })], spacing: { after: 100 } }),
        ...(b.subtitle ? [new Paragraph({ children: [new TextRun({ text: b.subtitle, size: 24, color: "555555" })], spacing: { after: 40 } })] : []),
        ...(b.org ? [new Paragraph({ children: [new TextRun({ text: b.org, size: 20, italics: true, color: "777777" })], spacing: { after: 300 } })] : []),
      ];
    case "h1":
      return [new Paragraph({ text: b.text, heading: HeadingLevel.HEADING_1, spacing: { before: 300, after: 150 } })];
    case "h2":
      return [new Paragraph({ text: b.text, heading: HeadingLevel.HEADING_2, spacing: { before: 240, after: 120 } })];
    case "p":
      return [new Paragraph({
        children: [new TextRun({ text: b.text, italics: !!b.italics, bold: !!b.bold, size: b.size || 21, color: b.color || "000000" })],
        spacing: { after: 120 },
      })];
    case "bullets":
      return b.items.map(t => new Paragraph({ text: t, bullet: { level: 0 }, spacing: { after: 60 } }));
    case "table":
      return [tableBlock(b), new Paragraph({ text: "", spacing: { after: 160 } })];
    case "image":
      return [new Paragraph({
        children: [new ImageRun({ type: "png", data: fs.readFileSync(b.path), transformation: { width: b.width || 380, height: b.height || 317 } })],
        alignment: AlignmentType.CENTER, spacing: { before: 200, after: 200 },
      })];
    default:
      throw new Error(`Tipo de bloco desconhecido: ${b.type}`);
  }
}

function buildReport({ outPath, headerText, blocks }) {
  const children = blocks.flatMap(renderBlock);
  const doc = new Document({
    styles: { default: { document: { run: { font: "Calibri", size: 21 } } } },
    sections: [{
      properties: { page: { size: { width: PAGE_WIDTH_DXA, height: 16838 }, margin: { top: 1000, bottom: 1000, left: MARGIN_DXA, right: MARGIN_DXA } } },
      headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: headerText || "", size: 16, color: "808080" })] })] }) },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Página ", size: 16, color: "808080" }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "808080" })] })] }) },
      children,
    }],
  });

  return Packer.toBuffer(doc).then(buf => {
    fs.writeFileSync(outPath, buf);
    console.log(`Relatório salvo em: ${outPath}`);
  });
}

module.exports = { buildReport, scaleWidths, evenWidths, CONTENT_WIDTH_DXA };
