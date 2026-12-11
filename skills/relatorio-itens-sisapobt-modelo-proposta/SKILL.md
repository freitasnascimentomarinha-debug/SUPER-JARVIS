---
name: "relatorio-itens-sisapobt-modelo-proposta"
description: "Gera o Relatório de Itens (.xlsx e .docx) cruzando o SisApObt (Consulta em Lote) com o Modelo de Proposta/Segmentação — um 'novo Modelo de Proposta' enriquecido para acompanhar a Pesquisa de Preços e compor o TR."
---

# Relatório de Itens — SisApObt x Modelo de Proposta

## Quando usar

Use esta skill sempre que o usuário enviar (1) um relatório **SisApObt — Consulta em Lote** (`.txt`, formato "RESULTADO LOTE CONSULTA PI (SINGRA)") e (2) um **Modelo de Proposta** (`.xlsx` do COMRJ/COPAB/CMM) do mesmo pregão, e pedir para cruzar/mesclar as duas fontes num relatório de itens em Excel e Word — inclusive quando o pedido for descrito como "um novo Modelo de Proposta", "relatório amigável dos itens", "relatório para a Pesquisa de Preços" ou "insumo para o TR".

O relatório resultante é, na prática, um Modelo de Proposta enriquecido: mantém a identidade e a ordem dos itens do Modelo de Proposta original, mas cada item passa a trazer também as características técnicas (FIIG) e as observações históricas do SisApObt, lado a lado com os dados de obtenção (quantidade, UF, empresas aptas).

## Pipeline (4 passos)

### Passo 0 — Categorização (pré-requisito)

Esta skill **depende** da saída da skill `segmentacao-modelo-proposta`. Rode-a primeiro sobre o Modelo de Proposta do mesmo pregão para obter `itens_classificados.json` (ou o `.xlsx` de Segmentação, que contém os mesmos dados). Se o usuário já tiver enviado esse `.xlsx`/json antes, reaproveite — não reprocessar do zero à toa.

A cada item, o `itens_classificados.json` traz: `item`, `numero_estoque` (=PI), `nomenclatura`, `unidade`, `quantidade`, `categoria`, `criticidade`, `empresas` (lista de `razao_social`/`email`/`codemp`/`referencia`).

### Passo 1 — Parsear o SisApObt

O `.txt` do SisApObt traz, por PI, um bloco com `INFORMACOES BASICAS` (PI, NSN, nomes), `CARACTERISTICAS` (cada uma com Nome + Definição + Valor) e `OBSERVACOES` (texto livre, pode ser longo). O relatório final:
- **elimina a Definição**, mantém só `característica: valor`;
- **mantém a Observação por completo** (a menos que o usuário peça para tirar — já aconteceu de pedir para eliminar e depois pedir de volta; pergunte se não estiver claro);
- ignora PIs com `Status: erro` (não localizados na base) — mas o relatório final precisa continuar mostrando esses itens, só que sinalizados, nunca omitidos.

Use `scripts/parse_sisapobt.py`:

```bash
python3 scripts/parse_sisapobt.py SisApObt_ConsultaLote.txt sisapobt.json
```

O script imprime quantos PIs foram encontrados e lista os erros (PIs não localizados) — confira essa lista com o usuário antes de seguir, pois normalmente ele já sabe quais PIs têm problema (verificação pendente junto ao órgão que mantém a base, ex.: DAbM) e espera vê-los destacados no relatório.

### Passo 2 — Cruzar as duas fontes

Use `scripts/build_merge.py`, que casa cada item do Modelo de Proposta com seu registro do SisApObt **pelo PI** (`numero_estoque` no itens_classificados = `PI informado` no SisApObt — não confundir com o NSN de 13 dígitos, que é outro campo):

```bash
python3 scripts/build_merge.py itens_classificados.json sisapobt.json merged.json
```

Este passo já elimina a redundância entre as fontes (nomenclatura/unidade/quantidade vêm só do Modelo de Proposta; características/observação vêm só do SisApObt) e ordena os itens pela sequência original do Modelo de Proposta (`item` 1, 2, 3…) — **não** agrupar por categoria a menos que o usuário peça explicitamente; da última vez que essa skill rodou, o usuário pediu inicialmente agrupamento por categoria e depois voltou atrás, preferindo a ordem original do Modelo de Proposta com a categoria apenas como campo informativo em cada item.

Sempre confira a integridade do cruzamento antes de seguir: `total de itens do Modelo de Proposta` = `itens com match` + `itens sem SisApObt`, e a lista de "sem SisApObt" deve bater exatamente com os PIs que deram erro no passo 1.

### Passo 3 — Gerar o Excel

Use `scripts/build_relatorio_xlsx.py` (openpyxl). Duas abas: RESUMO (contagem por categoria via `COUNTIF`, total de itens sem SisApObt) e ITENS (uma linha por item, colunas: ITEM, Nº ESTOQUE/PI, NSN, NOMENCLATURA, CATEGORIA, CRITICIDADE, CARACTERÍSTICAS, OBSERVAÇÃO, QUANTIDADE, UF, RAZÃO SOCIAL, CODEMP, REFERÊNCIA/PN — características/observação/empresas em múltiplas linhas dentro da célula, alinhadas quando há mais de uma empresa).

```bash
python3 scripts/build_relatorio_xlsx.py merged.json Relatorio_Itens_<PROCESSO>.xlsx
python3 /mnt/skills/public/xlsx/scripts/recalc.py Relatorio_Itens_<PROCESSO>.xlsx
```

Confirme `status: success` e `total_errors: 0`.

### Passo 4 — Gerar o Word ("amigável")

Use `scripts/build_relatorio_docx.js` (docx-js). Capa com identificação do pregão e total de itens, depois um "cartão" por item (título com item+nomenclatura, PI/NSN/categoria/criticidade, e nesta ordem: **1) Dados de obtenção do Modelo de Proposta** — quantidade/UF e tabela Razão Social/CODEMP/Referência — **2) Características do SisApObt** em tabela **3) Observação do SisApObt** em bloco de texto), ~2 itens por página (varia com o tamanho do conteúdo).

**A ordem dos blocos dentro do item importa**: dados de obtenção do Modelo de Proposta vêm ANTES das informações do SisApObt — foi um ajuste pedido explicitamente pelo usuário (o CODEMP/PN, que é o que a empresa usa para se identificar, precisa aparecer primeiro).

```bash
node scripts/build_relatorio_docx.js merged.json Relatorio_Itens_<PROCESSO>.docx
```

## Verificação obrigatória antes de entregar

1. **Sanitize sempre caracteres de controle** (`\x00-\x08`, `\x0b`, `\x0c`, `\x0e-\x1f`) — o texto de Observação do SisApObt é colado de sistemas legados e costuma trazer bytes de controle soltos que quebram tanto o XML do `.docx` quanto o `.xlsx`. Os três scripts já fazem essa limpeza (na leitura do `.txt`, na escrita das células e nos dados antes de montar o `.docx`), não remova essa etapa.
2. Depois de gerar o `.docx`, valide o XML antes de tentar converter para PDF: `unzip -p arquivo.docx word/document.xml | python3 -c "import sys,xml.dom.minidom as m; m.parseString(sys.stdin.buffer.read()); print('XML OK')"`. Um `.docx` com XML inválido falha na conversão com "source file could not be loaded", sem dizer o motivo real.
3. Rode o `recalc.py` no `.xlsx` e confirme `total_errors: 0`.
4. Renderize 2-3 páginas do `.docx` em imagem (`soffice --headless --convert-to pdf` + `pdftoppm -jpeg -r 100`) e confira visualmente: ordem dos blocos, item sem SisApObt aparecendo com o aviso em vermelho, tabelas não estourando a largura da página.
5. Confira que os PIs sem SisApObt aparecem nos dois arquivos com o aviso "Item não localizado na base SisApObt (em verificação junto à [órgão])" — nunca omitir esses itens.

## Entrega

Nomeie `Relatorio_Itens_<PROCESSO>.xlsx` e `Relatorio_Itens_<PROCESSO>.docx` (ex.: `Relatorio_Itens_90158.xlsx`). Entregue os dois arquivos juntos — o Excel é a base editável/reaproveitável para montar o TR depois, o Word é a versão amigável para acompanhar a Pesquisa de Preços. Relate ao usuário: total de itens, quantos ficaram sem correspondência no SisApObt (com a lista de PIs) e um lembrete de que a categoria de cada item vem da Planilha de Segmentação já entregue.

## Scripts

### scripts/parse_sisapobt.py

```python
#!/usr/bin/env python3
"""Parseia o relatório SisApObt (Consulta em Lote) em JSON estruturado por PI.

Mantém: PI, NSN, Nome Português, Nome Coloquial, Nome Original,
características (nome + valor, SEM Definição), status, e o texto integral
de OBSERVACOES.
"""
import json
import re
import sys

ILLEGAL_XML_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = ILLEGAL_XML_CHARS_RE.sub("", text)

    # Divide em blocos por PI, usando "PI informado:" como âncora
    blocks = re.split(r"\n(?=------------------------------------------------------------\nPI informado:)", text)
    registros = {}
    erros = []
    for block in blocks:
        m = re.search(r"PI informado:\s*(\S+)", block)
        if not m:
            continue
        pi = m.group(1).strip()
        status_m = re.search(r"Status:\s*(.+)", block)
        status = status_m.group(1).strip() if status_m else ""
        msg_m = re.search(r"Mensagem:\s*(.+)", block)
        msg = msg_m.group(1).strip() if msg_m else ""

        if status.lower() != "encontrado":
            erros.append({"pi": pi, "status": status, "mensagem": msg})
            continue

        def campo(nome):
            mm = re.search(rf"- {nome}:\s*(.+)", block)
            return mm.group(1).strip() if mm else ""

        nsn = campo("NSN")
        nome_pt = campo("Nome Portugues")
        nome_col = campo("Nome Coloquial")
        nome_orig = campo("Nome Original")

        # Características: bloco entre "CARACTERISTICAS:" e "OBSERVACOES:" (ou fim)
        carac_m = re.search(
            r"CARACTERISTICAS:(.*?)(?=\nOBSERVACOES:|\n======================================================================\s*$|\Z)",
            block, re.S,
        )
        caracteristicas = []
        if carac_m:
            carac_text = carac_m.group(1)
            if "Nenhuma caracteristica cadastrada" not in carac_text:
                for item_m in re.finditer(
                    r"^\s*\d+\.\s*(.+?)\s*\n\s*Definicao:.*?\n\s*Valor:\s*(.*?)\s*$",
                    carac_text, re.M,
                ):
                    nome_c = item_m.group(1).strip()
                    valor_c = item_m.group(2).strip()
                    valor_c = re.sub(r"\s*\|\s*$", "", valor_c).strip()
                    if valor_c:
                        caracteristicas.append({"caracteristica": nome_c, "valor": valor_c})

        # Observações: tudo depois de "OBSERVACOES:" até o fim do bloco
        obs_m = re.search(r"OBSERVACOES:\s*\n(.*)\Z", block, re.S)
        observacao = ""
        if obs_m:
            obs_text = obs_m.group(1)
            lines = obs_text.split("\n")
            while lines and (not lines[-1].strip() or re.fullmatch(r"\s*=+\s*", lines[-1])):
                lines.pop()
            observacao = "\n".join(lines).strip()

        registros[pi] = {
            "pi": pi,
            "nsn": nsn,
            "nome_portugues": nome_pt,
            "nome_coloquial": nome_col,
            "nome_original": nome_orig,
            "caracteristicas": caracteristicas,
            "observacao": observacao,
        }

    return registros, erros


if __name__ == "__main__":
    in_path = sys.argv[1]
    out_path = sys.argv[2]
    registros, erros = parse(in_path)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"registros": registros, "erros": erros}, f, ensure_ascii=False, indent=2)
    print(f"{len(registros)} PIs encontrados | {len(erros)} erros")
    for e in erros:
        print("  ERRO:", e)
```

### scripts/build_merge.py

```python
#!/usr/bin/env python3
"""Cruza itens_classificados.json (Modelo de Proposta + categorização) com
sisapobt.json (características do SisApObt), elimina redundâncias e monta
a estrutura final usada para gerar o .xlsx e o .docx do Relatório de Itens.

Uso: python3 build_merge.py itens_classificados.json sisapobt.json merged.json
"""
import json
import sys


def main():
    itens_path, sis_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    itens = json.load(open(itens_path, encoding="utf-8"))
    sis_data = json.load(open(sis_path, encoding="utf-8"))
    sis = sis_data["registros"]
    nao_encontrados = sorted({e["pi"] for e in sis_data.get("erros", [])})

    merged_itens = []
    for it in itens["itens"]:
        pi = it["numero_estoque"]
        sis_reg = sis.get(pi)

        if sis_reg is not None:
            caracteristicas = sis_reg["caracteristicas"]
            nsn = sis_reg.get("nsn") or ""
            observacao = sis_reg.get("observacao") or ""
            nao_encontrado = False
        else:
            caracteristicas = []
            nsn = ""
            observacao = ""
            nao_encontrado = True

        empresas = it.get("empresas", [])
        oms = it.get("oms", [])

        merged_itens.append({
            "item": it["item"],
            "pi": pi,
            "nsn": nsn,
            "nomenclatura": it["nomenclatura"],
            "categoria": it["categoria"],
            "criticidade": it.get("criticidade", ""),
            "unidade": it.get("unidade", ""),
            "quantidade": it.get("quantidade", ""),
            "caracteristicas": caracteristicas,
            "observacao": observacao,
            "empresas": empresas,
            "oms": oms,
            "nao_encontrado_sisapobt": nao_encontrado,
        })

    # ordem simples: sequência original do Modelo de Proposta (item 1, 2, 3...)
    # -- só agrupar/reordenar por categoria se o usuário pedir explicitamente
    merged_itens.sort(key=lambda x: x["item"])

    out = {
        "cabecalho": itens["cabecalho"],
        "total_itens": len(merged_itens),
        "nao_encontrados_sisapobt": nao_encontrados,
        "itens": merged_itens,
    }
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{len(merged_itens)} itens (ordem original do Modelo de Proposta) -> {out_path}")
    n_sem = sum(1 for it in merged_itens if it["nao_encontrado_sisapobt"])
    print(f"sem dados SisApObt: {n_sem}")
    if sorted(x["pi"] for x in merged_itens if x["nao_encontrado_sisapobt"]) != nao_encontrados:
        print("AVISO: a lista de itens sem SisApObt não bate 1:1 com os erros do parser — confira PIs fora do Modelo de Proposta.")


if __name__ == "__main__":
    main()
```

### scripts/build_relatorio_xlsx.py

```python
#!/usr/bin/env python3
"""Gera o Relatório de Itens (.xlsx) cruzando SisApObt x Modelo de Proposta,
na ordem original de itens do Modelo de Proposta (1, 2, 3...), sem
redundâncias, sem 'Definição', com a Observação do SisApObt. Abas: RESUMO e
ITENS.
"""
import json
import re
import sys

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

ILLEGAL_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def clean(text):
    if not isinstance(text, str):
        return text
    return ILLEGAL_CHARS_RE.sub("", text)


FONT_NAME = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(name=FONT_NAME, size=10, bold=True, color="FFFFFF")
TITLE_FONT = Font(name=FONT_NAME, size=14, bold=True, color="1F3864")
SUB_FONT = Font(name=FONT_NAME, size=10, italic=True, color="595959")
NORMAL_FONT = Font(name=FONT_NAME, size=10)
BOLD_FONT = Font(name=FONT_NAME, size=10, bold=True)
WARN_FONT = Font(name=FONT_NAME, size=10, italic=True, color="C00000")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP_TOP = Alignment(wrap_text=True, vertical="top", horizontal="left")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

NAO_ENCONTRADO_MSG = "Item não localizado na base SisApObt (em verificação junto ao órgão responsável)."


def fmt_empresas(empresas):
    rs = "\n".join(e.get("razao_social", "") for e in empresas) or "-"
    codemp = "\n".join(e.get("codemp", "") for e in empresas) or "-"
    ref = "\n".join(e.get("referencia", "") for e in empresas) or "-"
    return rs, codemp, ref


def fmt_caracteristicas(caracteristicas, nao_encontrado):
    if nao_encontrado:
        return NAO_ENCONTRADO_MSG
    if not caracteristicas:
        return "Nenhuma característica cadastrada no SisApObt."
    return "\n".join(f"{c['caracteristica']}: {c['valor']}" for c in caracteristicas)


def fmt_observacao(observacao, nao_encontrado):
    if nao_encontrado:
        return "-"
    return observacao.strip() if observacao and observacao.strip() else "Nenhuma observação registrada no SisApObt."


def build(merged_path, out_path):
    data = json.load(open(merged_path, encoding="utf-8"))
    itens = data["itens"]
    wb = Workbook()

    ws: Worksheet = wb.active
    ws.title = "RESUMO"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 2
    ws.column_dimensions["B"].width = 46
    ws.column_dimensions["C"].width = 12
    ws.column_dimensions["D"].width = 14

    ws["B2"] = data["cabecalho"].get("om", "")
    ws["B2"].font = TITLE_FONT
    ws["B3"] = f"RELATÓRIO DE ITENS — {data['cabecalho'].get('pregao', '')}"
    ws["B3"].font = Font(name=FONT_NAME, size=12, bold=True)
    ws["B4"] = "Cruzamento SisApObt (características e observações) x Modelo de Proposta (obtenção), na ordem original de itens"
    ws["B4"].font = SUB_FONT

    categorias = []
    for it in itens:
        if it["categoria"] not in categorias:
            categorias.append(it["categoria"])

    row = 6
    ws.cell(row=row, column=2, value="CATEGORIA").font = HEADER_FONT
    ws.cell(row=row, column=3, value="ITENS").font = HEADER_FONT
    ws.cell(row=row, column=4, value="SEM SisApObt").font = HEADER_FONT
    for c in (2, 3, 4):
        ws.cell(row=row, column=c).fill = HEADER_FILL
        ws.cell(row=row, column=c).alignment = CENTER
        ws.cell(row=row, column=c).border = BORDER
    first_data_row = row + 1
    r = first_data_row
    for cat in categorias:
        ws.cell(row=r, column=2, value=cat).font = NORMAL_FONT
        ws.cell(row=r, column=3, value=f'=COUNTIF(ITENS!$E:$E,B{r})').font = NORMAL_FONT
        ws.cell(row=r, column=4, value=f'=COUNTIFS(ITENS!$E:$E,B{r},ITENS!$G:$G,"{NAO_ENCONTRADO_MSG}")').font = NORMAL_FONT
        for c in (2, 3, 4):
            ws.cell(row=r, column=c).border = BORDER
            ws.cell(row=r, column=c).alignment = Alignment(vertical="center", wrap_text=True)
        r += 1
    last_data_row = r - 1
    ws.cell(row=r, column=2, value="TOTAL").font = BOLD_FONT
    ws.cell(row=r, column=3, value=f"=SUM(C{first_data_row}:C{last_data_row})").font = BOLD_FONT
    ws.cell(row=r, column=4, value=f"=SUM(D{first_data_row}:D{last_data_row})").font = BOLD_FONT
    for c in (2, 3, 4):
        ws.cell(row=r, column=c).border = BORDER

    r += 2
    ws.cell(row=r, column=2, value="PIs não localizados no SisApObt:").font = BOLD_FONT
    r += 1
    ws.cell(row=r, column=2, value=", ".join(data["nao_encontrados_sisapobt"]) or "-").font = WARN_FONT

    r += 2
    ws.cell(row=r, column=2, value="Itens na ordem original do Modelo de Proposta (item 1, 2, 3...). "
                                    "Características do SisApObt no formato \"característica: valor\" "
                                    "(sem definição), Observação do SisApObt, e dados de obtenção do Modelo "
                                    "de Proposta (quantidade, UF, razão social / CODEMP / referência). A "
                                    "categoria de cada item segue a Planilha de Segmentação.").font = SUB_FONT
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
    ws.row_dimensions[r].height = 44
    ws.cell(row=r, column=2).alignment = WRAP_TOP

    ws2: Worksheet = wb.create_sheet("ITENS")
    ws2.sheet_view.showGridLines = False
    headers = [
        "ITEM", "Nº ESTOQUE (PI)", "NSN", "NOMENCLATURA", "CATEGORIA",
        "CRITICIDADE", "CARACTERÍSTICAS (SisApObt)", "OBSERVAÇÃO (SisApObt)",
        "QUANTIDADE", "UF", "RAZÃO SOCIAL", "CODEMP", "REFERÊNCIA / PN",
    ]
    widths = [7, 15, 15, 28, 26, 16, 50, 45, 11, 7, 30, 12, 22]
    for i, (h, w) in enumerate(zip(headers, widths), start=1):
        cell = ws2.cell(row=1, column=i, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER
        cell.border = BORDER
        ws2.column_dimensions[get_column_letter(i)].width = w
    ws2.freeze_panes = "A2"

    r = 2
    for it in itens:
        rs, codemp, ref = fmt_empresas(it["empresas"])
        carac_txt = fmt_caracteristicas(it["caracteristicas"], it["nao_encontrado_sisapobt"])
        obs_txt = fmt_observacao(it.get("observacao", ""), it["nao_encontrado_sisapobt"])
        values = [
            it["item"], it["pi"], it["nsn"] or "-", it["nomenclatura"],
            it["categoria"], it["criticidade"], carac_txt, obs_txt,
            it["quantidade"], it["unidade"], rs, codemp, ref,
        ]
        for c, v in enumerate(values, start=1):
            cell = ws2.cell(row=r, column=c, value=clean(v))
            cell.border = BORDER
            cell.font = WARN_FONT if (c == 7 and it["nao_encontrado_sisapobt"]) else NORMAL_FONT
            cell.alignment = CENTER if c in (1, 9, 10) else WRAP_TOP
        n_lines = max(carac_txt.count("\n") + 1, obs_txt.count("\n") + 1, rs.count("\n") + 1, 1)
        ws2.row_dimensions[r].height = min(15 * n_lines, 300)
        r += 1

    wb.save(out_path)
    print(f"gerado: {out_path} ({r - 2} itens)")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
```

Após rodar, sempre recalcular: `python3 /mnt/skills/public/xlsx/scripts/recalc.py <arquivo>.xlsx` e conferir `total_errors: 0`.

### scripts/build_relatorio_docx.js

```javascript
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  HeadingLevel, AlignmentType, BorderStyle, WidthType, ShadingType,
  PageBreak, Header, Footer, PageNumber, VerticalAlign,
} = require("docx");

const rawData = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));

// remove caracteres de controle inválidos em XML (ex.: \x1f residual de OCR/copy-paste)
const ILLEGAL_CHARS_RE = /[\x00-\x08\x0b\x0c\x0e-\x1f]/g;
function deepClean(value) {
  if (typeof value === "string") return value.replace(ILLEGAL_CHARS_RE, "");
  if (Array.isArray(value)) return value.map(deepClean);
  if (value && typeof value === "object") {
    const out = {};
    for (const k of Object.keys(value)) out[k] = deepClean(value[k]);
    return out;
  }
  return value;
}
const data = deepClean(rawData);

const NAVY = "1F3864";
const GREY = "F2F2F2";
const WARN = "C00000";

const PAGE_W = 12240; // US Letter DXA
const MARGIN = 1080; // 0.75"
const CONTENT_W = PAGE_W - 2 * MARGIN;

function thinBorder(color = "BFBFBF") {
  return { style: BorderStyle.SINGLE, size: 4, color };
}
function cellBorders(color) {
  const b = thinBorder(color);
  return { top: b, bottom: b, left: b, right: b };
}

function headerCell(text, width) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, fill: NAVY, color: "auto" },
    borders: cellBorders(NAVY),
    verticalAlign: VerticalAlign.CENTER,
    children: [new Paragraph({
      alignment: AlignmentType.LEFT,
      children: [new TextRun({ text, bold: true, color: "FFFFFF", size: 17, font: "Arial" })],
    })],
  });
}

function buildCaracteristicasTable(caracteristicas, naoEncontrado) {
  const w1 = Math.round(CONTENT_W * 0.42);
  const w2 = CONTENT_W - w1;
  if (naoEncontrado) {
    return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new TextRun({
      text: "Item não localizado na base SisApObt — em verificação.", italics: true, color: WARN, size: 18, font: "Arial",
    })] });
  }
  if (!caracteristicas.length) {
    return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new TextRun({
      text: "Nenhuma característica cadastrada no SisApObt.", italics: true, size: 18, font: "Arial",
    })] });
  }
  const rows = [
    new TableRow({ tableHeader: true, children: [headerCell("Característica", w1), headerCell("Valor", w2)] }),
    ...caracteristicas.map((c, i) => new TableRow({ children: [
      new TableCell({ width: { size: w1, type: WidthType.DXA }, borders: cellBorders(),
        shading: { type: ShadingType.CLEAR, fill: i % 2 ? "FFFFFF" : GREY, color: "auto" },
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: c.caracteristica, bold: true, size: 17, font: "Arial" })] })] }),
      new TableCell({ width: { size: w2, type: WidthType.DXA }, borders: cellBorders(),
        shading: { type: ShadingType.CLEAR, fill: i % 2 ? "FFFFFF" : GREY, color: "auto" },
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: c.valor, size: 17, font: "Arial" })] })] }),
    ] })),
  ];
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, rows });
}

function buildObtencaoTable(empresas) {
  const w1 = Math.round(CONTENT_W * 0.5);
  const w2 = Math.round(CONTENT_W * 0.18);
  const w3 = CONTENT_W - w1 - w2;
  if (!empresas.length) {
    return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new TextRun({
      text: "Nenhuma fonte comercial cadastrada no Modelo de Proposta.", italics: true, size: 18, font: "Arial" })] });
  }
  const rows = [
    new TableRow({ tableHeader: true, children: [headerCell("Razão Social", w1), headerCell("CODEMP", w2), headerCell("Referência / PN", w3)] }),
    ...empresas.map((e, i) => new TableRow({ children: [
      new TableCell({ width: { size: w1, type: WidthType.DXA }, borders: cellBorders(),
        shading: { type: ShadingType.CLEAR, fill: i % 2 ? "FFFFFF" : GREY, color: "auto" },
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: e.razao_social || "-", size: 17, font: "Arial" })] })] }),
      new TableCell({ width: { size: w2, type: WidthType.DXA }, borders: cellBorders(),
        shading: { type: ShadingType.CLEAR, fill: i % 2 ? "FFFFFF" : GREY, color: "auto" },
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: e.codemp || "-", size: 17, font: "Arial" })] })] }),
      new TableCell({ width: { size: w3, type: WidthType.DXA }, borders: cellBorders(),
        shading: { type: ShadingType.CLEAR, fill: i % 2 ? "FFFFFF" : GREY, color: "auto" },
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: [new TextRun({ text: e.referencia || "-", size: 17, font: "Arial" })] })] }),
    ] })),
  ];
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, rows });
}

function buildObservacaoBlock(observacao, naoEncontrado) {
  if (naoEncontrado) {
    return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new TextRun({ text: "-", italics: true, size: 18, font: "Arial" })] });
  }
  const texto = (observacao || "").trim();
  if (!texto) {
    return new Paragraph({ spacing: { before: 60, after: 60 }, children: [new TextRun({
      text: "Nenhuma observação registrada no SisApObt.", italics: true, size: 18, font: "Arial" })] });
  }
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, rows: [new TableRow({ children: [new TableCell({
    width: { size: CONTENT_W, type: WidthType.DXA }, borders: cellBorders(),
    shading: { type: ShadingType.CLEAR, fill: GREY, color: "auto" },
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: texto.split("\n").map((line) => new Paragraph({ spacing: { after: 20 },
      children: [new TextRun({ text: line || " ", size: 16, font: "Arial" })] })),
  })] })] });
}

// ORDEM DOS BLOCOS NO ITEM: 1) Dados de obtenção (Modelo de Proposta) 2) Características
// (SisApObt) 3) Observação (SisApObt) — pedido explícito do usuário: o CODEMP/PN, que é o
// que a empresa usa pra se identificar, vem antes das informações do SisApObt.
function buildItemCard(it) {
  const children = [];

  children.push(new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, rows: [new TableRow({ children: [new TableCell({
    width: { size: CONTENT_W, type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, fill: NAVY, color: "auto" },
    borders: cellBorders(NAVY),
    margins: { top: 80, bottom: 80, left: 120, right: 120 },
    children: [new Paragraph({ children: [new TextRun({ text: `ITEM ${it.item} — ${it.nomenclatura}`, bold: true, color: "FFFFFF", size: 22, font: "Arial" })] })],
  })] })] }));

  children.push(new Paragraph({ spacing: { before: 100 }, children: [
    new TextRun({ text: "Nº de Estoque (PI): ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: it.pi, size: 18, font: "Arial" }),
    new TextRun({ text: "      NSN: ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: it.nsn || "-", size: 18, font: "Arial" }),
  ] }));
  children.push(new Paragraph({ spacing: { after: 120 }, children: [
    new TextRun({ text: "Categoria: ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: it.categoria, size: 18, font: "Arial" }),
    new TextRun({ text: "      Criticidade de mercado: ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: it.criticidade || "-", size: 18, font: "Arial" }),
  ] }));

  children.push(new Paragraph({ spacing: { before: 60, after: 60 },
    children: [new TextRun({ text: "Dados de obtenção (Modelo de Proposta)", bold: true, size: 19, font: "Arial", color: NAVY })] }));
  children.push(new Paragraph({ spacing: { after: 60 }, children: [
    new TextRun({ text: "Quantidade: ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: String(it.quantidade), size: 18, font: "Arial" }),
    new TextRun({ text: "      UF: ", bold: true, size: 18, font: "Arial" }),
    new TextRun({ text: it.unidade || "-", size: 18, font: "Arial" }),
  ] }));
  children.push(buildObtencaoTable(it.empresas));

  children.push(new Paragraph({ spacing: { before: 160, after: 60 },
    children: [new TextRun({ text: "Características do item (SisApObt)", bold: true, size: 19, font: "Arial", color: NAVY })] }));
  children.push(buildCaracteristicasTable(it.caracteristicas, it.nao_encontrado_sisapobt));

  children.push(new Paragraph({ spacing: { before: 160, after: 60 },
    children: [new TextRun({ text: "Observação (SisApObt)", bold: true, size: 19, font: "Arial", color: NAVY })] }));
  children.push(buildObservacaoBlock(it.observacao, it.nao_encontrado_sisapobt));

  return children;
}

const sections_children = [];

sections_children.push(new Paragraph({ heading: HeadingLevel.TITLE, alignment: AlignmentType.CENTER, spacing: { after: 100 },
  children: [new TextRun({ text: data.cabecalho.om || "MARINHA DO BRASIL", bold: true, size: 30, font: "Arial", color: NAVY })] }));
sections_children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 100 },
  children: [new TextRun({ text: `RELATÓRIO DE ITENS — ${data.cabecalho.pregao || ""}`, bold: true, size: 26, font: "Arial" })] }));
sections_children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 },
  children: [new TextRun({ text: "Consolidação de características e observações (SisApObt) e dados de obtenção (Modelo de Proposta), na ordem original de itens do Modelo de Proposta.", italics: true, size: 18, font: "Arial" })] }));
sections_children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 },
  children: [new TextRun({ text: "Destinação: acompanhar a Pesquisa de Preços e compor, posteriormente, o Termo de Referência (TR).", italics: true, size: 18, font: "Arial" })] }));
sections_children.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 300 },
  children: [new TextRun({ text: `Total de itens: ${data.total_itens}     |     PIs não localizados no SisApObt: ${(data.nao_encontrados_sisapobt || []).join(", ") || "nenhum"}`, size: 16, font: "Arial", color: WARN })] }));
sections_children.push(new Paragraph({ children: [new PageBreak()] }));

let itemsOnPage = 0;
data.itens.forEach((it) => {
  if (itemsOnPage === 2) {
    sections_children.push(new Paragraph({ children: [new PageBreak()] }));
    itemsOnPage = 0;
  }
  sections_children.push(...buildItemCard(it));
  sections_children.push(new Paragraph({ spacing: { after: 300 }, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF", space: 4 } }, children: [] }));
  itemsOnPage += 1;
});

const doc = new Document({
  styles: { default: { document: { run: { font: "Arial", size: 20 } } } },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 15840 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT,
      children: [new TextRun({ text: `${data.cabecalho.pregao || ""} — Relatório de Itens`, size: 14, font: "Arial", color: "808080" })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      new TextRun({ text: "Página ", size: 14, font: "Arial", color: "808080" }),
      new TextRun({ children: [PageNumber.CURRENT], size: 14, font: "Arial", color: "808080" }),
      new TextRun({ text: " de ", size: 14, font: "Arial", color: "808080" }),
      new TextRun({ children: [PageNumber.TOTAL_PAGES], size: 14, font: "Arial", color: "808080" }),
    ] })] }) },
    children: sections_children,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(process.argv[3], buf);
  console.log("gerado:", process.argv[3]);
});
```

## Regras fixas (não alterar sem o usuário pedir)

- Nunca omitir um item por falta de dados no SisApObt — sempre incluir, sinalizado.
- Nunca reintroduzir o campo "Definição" do SisApObt.
- A Observação do SisApObt vai por padrão (o usuário já pediu para tirar e depois pediu de volta — se não estiver claro, pergunte antes de decidir).
- Ordem dos itens = ordem original do item no Modelo de Proposta, a menos que o usuário peça agrupamento por categoria.
- No Word, dados de obtenção do Modelo de Proposta (quantidade/UF/empresas) vêm antes das informações do SisApObt em cada item.
- Sempre sanitizar caracteres de controle antes de escrever XML (.xlsx/.docx) — texto de sistemas legados frequentemente traz bytes inválidos.
- Sempre validar XML do .docx e rodar recalc.py no .xlsx antes de entregar.