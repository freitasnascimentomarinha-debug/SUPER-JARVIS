// Helpers comuns aos anexos. Marcação no texto: [[...]] = vermelho (a preencher); **...** = negrito.
const fs = require('fs');
const D = require('docx');
const { Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle,
  ShadingType, Header, Footer, PageNumber, HeadingLevel, LevelFormat, ImageRun, PageBreak, VerticalAlign } = D;

const RED = 'C00000';
const FONT = 'Arial';
const PAGE_W = 11906, MARGIN = 1134; // A4, 2 cm
const CONTENT_W = PAGE_W - 2 * MARGIN; // 9638

function runs(text, base = {}) {
  const out = [];
  const re = /(\[\[[\s\S]*?\]\]|\*\*[\s\S]*?\*\*)/g;
  let last = 0, m;
  const push = (t, o) => { if (t) out.push(new TextRun({ text: t, font: FONT, ...base, ...o })); };
  while ((m = re.exec(text))) {
    push(text.slice(last, m.index), {});
    const tok = m[0];
    if (tok.startsWith('[[')) push(tok.slice(2, -2), { color: RED, bold: base.bold });
    else push(tok.slice(2, -2), { bold: true });
    last = m.index + tok.length;
  }
  push(text.slice(last), {});
  return out;
}

const P = (text, o = {}) => new Paragraph({
  children: runs(text, { size: o.size || 22, bold: o.bold, italics: o.italics }),
  alignment: o.align || AlignmentType.JUSTIFIED,
  spacing: { after: o.after ?? 120, before: o.before ?? 0, line: 300 },
  indent: o.indent ? { left: o.indent } : undefined,
  keepNext: o.keepNext,
});
const C = (text, o = {}) => P(text, { ...o, align: AlignmentType.CENTER });
const H1 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(text), spacing: { before: 280, after: 140 }, keepNext: true });
const H2 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(text), spacing: { before: 200, after: 100 }, keepNext: true });
const B = (text, level = 0) => new Paragraph({
  numbering: { reference: 'bullets', level }, children: runs(text, { size: 22 }),
  spacing: { after: 60, line: 288 }, alignment: AlignmentType.JUSTIFIED,
});
const N = (text, ref = 'nums') => new Paragraph({
  numbering: { reference: ref, level: 0 }, children: runs(text, { size: 22 }),
  spacing: { after: 60, line: 288 }, alignment: AlignmentType.JUSTIFIED,
});
const BR = () => new Paragraph({ children: [new PageBreak()] });
const SP = (n = 1) => Array.from({ length: n }, () => new Paragraph({ children: [] }));

const border = { style: BorderStyle.SINGLE, size: 4, color: '808080' };
const borders = { top: border, bottom: border, left: border, right: border };
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const noBorders = { top: none, bottom: none, left: none, right: none };

function cell(content, width, o = {}) {
  const paras = (Array.isArray(content) ? content : [content]).map(c =>
    typeof c === 'string' ? new Paragraph({
      children: runs(c, { size: o.size || 20, bold: o.bold }),
      alignment: o.align || AlignmentType.LEFT, spacing: { after: 40 }, keepNext: o.keepNext,
    }) : c);
  return new TableCell({
    children: paras, width: { size: width, type: WidthType.DXA },
    borders: o.noBorder ? noBorders : borders,
    shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: 'auto' } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    verticalAlign: o.vAlign || VerticalAlign.TOP,
    columnSpan: o.span,
  });
}

/** rows: array de arrays de strings; header: primeira linha em destaque. */
function table(rows, widths, o = {}) {
  const total = widths.reduce((a, b) => a + b, 0);
  return new Table({
    width: { size: total, type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({
      tableHeader: o.header && i === 0,
      cantSplit: true,
      children: r.map((c, j) => cell(c, widths[j], {
        fill: (o.header && i === 0) ? 'D9E2F3' : (o.firstColFill && j === 0 ? 'F2F2F2' : undefined),
        bold: (o.header && i === 0) || (o.firstColBold && j === 0),
        align: o.align?.[j], keepNext: o.keepNext,
      })),
    })),
  });
}

/** Campo "Rótulo: valor" em tabela de 1 coluna (formulários). */
function field(label, value) {
  return table([[[`**${label}**`, value]]], [CONTENT_W]);
}

/** Bloco de assinatura lado a lado (sem bordas). */
function signatures(cols) {
  const w = Math.floor(CONTENT_W / cols.length);
  return new Table({
    width: { size: w * cols.length, type: WidthType.DXA }, columnWidths: cols.map(() => w),
    rows: [new TableRow({
      children: cols.map(lines => cell(lines.map(l => new Paragraph({
        children: runs(l, { size: 20 }), alignment: AlignmentType.CENTER, spacing: { after: 20 }, keepNext: true,
      })), w, { noBorder: true })),
    })],
  });
}

function image(file, widthPx, heightPx) {
  return new Paragraph({
    alignment: AlignmentType.CENTER, spacing: { after: 120 },
    children: [new ImageRun({ type: 'png', data: fs.readFileSync(file), transformation: { width: widthPx, height: heightPx } })],
  });
}

// Tabelas encostadas viram uma só no Word; um parágrafo mínimo entre elas as mantém separadas.
function separateTables(list) {
  const out = [];
  list.forEach((c, i) => {
    out.push(c);
    if (c instanceof Table && list[i + 1] instanceof Table) out.push(new Paragraph({
      spacing: { after: 0, before: 0, line: 20, lineRule: D.LineRuleType.EXACT }, keepNext: true,
      children: [new TextRun({ text: '', size: 2 })],
    }));
  });
  return out;
}

function build({ out, anexo, norma = 'DCTIMARINST 33-06B', headerLines = [], arquivo, children }) {
  const header = new Header({
    children: [
      new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [new TextRun({ text: norma, font: FONT, size: 18 })] }),
      new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 80 }, children: [new TextRun({ text: anexo, font: FONT, size: 18 })] }),
      ...headerLines.map((l, i) => new Paragraph({
        alignment: i < 2 ? AlignmentType.LEFT : AlignmentType.CENTER, spacing: { after: 0 },
        children: runs(l, { size: i < 2 ? 20 : 18, bold: i === 0 }),
      })),
      ...(headerLines.length ? [new Paragraph({
        border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: '1F3864', space: 4 } }, spacing: { after: 120 }, children: [],
      })] : []),
    ],
  });
  const footer = new Footer({
    children: [new Paragraph({
      border: { top: { style: BorderStyle.SINGLE, size: 4, color: '808080', space: 4 } },
      tabStops: [{ type: D.TabStopType.RIGHT, position: CONTENT_W }],
      children: [
        new TextRun({ text: `Arquivo: ${arquivo}`, font: FONT, size: 16 }),
        new TextRun({ children: ['\t', PageNumber.CURRENT, '/', PageNumber.TOTAL_PAGES], font: FONT, size: 16 }),
      ],
    })],
  });
  const doc = new D.Document({
    creator: 'COpAb', title: arquivo,
    styles: {
      default: { document: { run: { font: FONT, size: 22 } } },
      paragraphStyles: [
        { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
          run: { size: 26, bold: true, font: FONT, color: '1F3864' }, paragraph: { spacing: { before: 280, after: 140 }, outlineLevel: 0 } },
        { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
          run: { size: 23, bold: true, font: FONT, color: '1F3864' }, paragraph: { spacing: { before: 200, after: 100 }, outlineLevel: 1 } },
      ],
    },
    numbering: {
      config: [
        { reference: 'bullets', levels: [
          { level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 283 } } } },
          { level: 1, format: LevelFormat.BULLET, text: '–', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1134, hanging: 283 } } } },
        ] },
        ...['nums', 'nums2', 'nums3', 'nums4', 'nums5', 'nums6', 'nums6b', 'nums7'].map(reference => ({ reference, levels: [
          { level: 0, format: LevelFormat.DECIMAL, text: '%1)', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 340 } } } },
        ] })),
      ],
    },
    sections: [{
      properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: 1134, bottom: 1134, left: MARGIN, right: MARGIN, header: 567, footer: 567 } } },
      headers: { default: header }, footers: { default: footer }, children: separateTables(children),
    }],
  });
  return D.Packer.toBuffer(doc).then(buf => fs.writeFileSync(out, buf));
}

module.exports = { P, C, H1, H2, B, N, BR, SP, table, field, signatures, image, build, CONTENT_W, RED, runs, AlignmentType };
