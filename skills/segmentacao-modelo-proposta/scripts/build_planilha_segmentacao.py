"""
Gera a Planilha de Segmentacao (.xlsx) a partir do JSON classificado.

Abas produzidas (layout completo em references/layout_planilha.md):
  RESUMO        painel do pregao; itens e quantidade por categoria, via formula
  ITENS         um item por linha, linha inteira colorida pela categoria
  CARTEIRA      um par item x empresa por linha, com CODEMP, e-mail e PN
  COBERTURA     categoria -> empresas que a atendem, % de cobertura e itens orfaos
  FORNECEDORES  uma empresa por linha: quantos e quais itens atende
  MATRIZ        categoria x fornecedor (25 maiores), intensidade por volume
  REVISAR       itens de confianca MEDIA ou BAIXA

As contagens do RESUMO sao FORMULAS (COUNTIF/SUMIF), nunca valores calculados em
Python: a planilha precisa se refazer sozinha quando o usuario reclassificar um
item na mao. Rodar sempre o recalc.py depois.

Uso:
    python3 build_planilha_segmentacao.py --itens itens_classificados.json \
        --out Segmentacao_<PROCESSO>.xlsx
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from classificar_itens import Classificador, eh_fonte_interna  # noqa: E402
from build_carteira import montar as montar_carteira  # noqa: E402

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="1F3864")
REVISAR_FILL = PatternFill("solid", fgColor="8D6E63")
NAO_EMPRESA_FILL = PatternFill("solid", fgColor="EFEBE9")
BORDA = Border(*[Side(style="thin", color="D0D0D0")] * 4)

COLS_ITENS = [
    ("ITEM", 7), ("N. ESTOQUE", 13), ("NCB", 6), ("NOMENCLATURA", 34),
    ("ITEM NAME (INC)", 30), ("U.F.", 6), ("QT.", 7), ("CATEGORIA", 30),
    ("CRITICIDADE", 20), ("N. EMPRESAS", 9), ("EMPRESAS APTAS", 42),
    ("COD. FORNECEDOR", 12), ("E-MAIL", 34), ("REFERENCIA / PN POR EMPRESA", 22),
    ("UNIDADES INTERNAS", 26), ("ORIGEM CLASSIF.", 15), ("OBSERVACAO", 40),
]

COLS_CARTEIRA = [
    ("COD. FORNECEDOR", 12), ("RAZAO SOCIAL", 46), ("TIPO", 16), ("E-MAIL", 34),
    ("ITEM", 7), ("N. ESTOQUE", 13), ("NOMENCLATURA", 34),
    ("ITEM NAME (INC)", 28), ("CATEGORIA", 30), ("U.F.", 6), ("QT.", 7),
    ("REFERENCIA / PN", 22), ("CRITICIDADE", 20), ("N. EMPRESAS DO ITEM", 9),
]


def tint(cor_hex, fator=0.86):
    """Clareia a cor da categoria para uso como preenchimento de linha."""
    r, g, b = (int(cor_hex[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (int(v + (255 - v) * fator) for v in (r, g, b))
    return f"{r:02X}{g:02X}{b:02X}"


def cabecalho(ws, titulos, larguras, linha=1, fill=HEADER_FILL):
    for c, (titulo, largura) in enumerate(zip(titulos, larguras), start=1):
        cel = ws.cell(row=linha, column=c, value=titulo)
        cel.font = Font(name=FONT, size=9, bold=True, color="FFFFFF")
        cel.fill = fill
        cel.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cel.border = BORDA
        ws.column_dimensions[get_column_letter(c)].width = largura
    ws.row_dimensions[linha].height = 28
    ws.freeze_panes = ws.cell(row=linha + 1, column=1)


def aba_itens(wb, itens, clf):
    ws = wb.active
    ws.title = "ITENS"
    cabecalho(ws, [c[0] for c in COLS_ITENS], [c[1] for c in COLS_ITENS])
    for r, it in enumerate(itens, start=2):
        # As colunas K a N sao lidas em conjunto, linha a linha: a n-esima linha
        # de EMPRESAS APTAS corresponde a n-esima de COD. FORNECEDOR, E-MAIL e PN.
        empresas = it["empresas"]
        sem_emp = "SEM FONTE COMERCIAL"
        valores = [
            it["item"], it["numero_estoque"], it["ncb"], it["nomenclatura"], it["inc"],
            it["unidade"], it["quantidade"], it["categoria"], it["criticidade"],
            len(empresas),
            "\n".join(f["razao_social"] for f in empresas) or sem_emp,
            "\n".join(f["codemp"] for f in empresas),
            "\n".join(f["email"] or "—" for f in empresas),
            "\n".join(f["referencia"] or "—" for f in empresas),
            "\n".join(it["unidades_internas"]),
            it["origem_classificacao"], it["observacao"],
        ]
        cor = clf.cor(it["categoria_id"])
        fill = PatternFill("solid", fgColor=tint(cor))
        for c, valor in enumerate(valores, start=1):
            cel = ws.cell(row=r, column=c, value=valor)
            cel.font = Font(name=FONT, size=9, bold=(c == 8),
                            color=cor if c == 8 else "000000")
            cel.fill = fill
            cel.border = BORDA
            cel.alignment = Alignment(
                vertical="top", wrap_text=(c in (4, 5, 11, 12, 13, 14, 15, 17)),
                horizontal="center" if c in (1, 3, 6, 7, 10) else "left")
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLS_ITENS))}{len(itens) + 1}"


def aba_carteira(wb, itens, carteira, clf):
    """Carteira dentro da planilha: uma linha por par item x empresa.

    E o formato longo, filtravel, que sustenta o disparo dos pedidos de cotacao:
    filtrando por CODEMP sai exatamente a lista de itens daquela empresa, com PN,
    quantidade e e-mail ao lado. As abas COBERTURA e FORNECEDORES continuam sendo
    as visoes agregadas do mesmo cruzamento.
    """
    ws = wb.create_sheet("CARTEIRA")
    cabecalho(ws, [c[0] for c in COLS_CARTEIRA], [c[1] for c in COLS_CARTEIRA])
    por_item = {it["item"]: it for it in itens}
    linha = 2
    for chave, reg in carteira["por_empresa"].items():
        for n_item in reg["itens"]:
            it = por_item.get(n_item)
            if it is None:
                continue
            fonte = next((f for f in it["fontes"]
                          if (f["codemp"] or f["razao_social"]) == chave), {})
            valores = [
                chave, reg["razao_social"], reg["tipo"], reg["email"],
                it["item"], it["numero_estoque"], it["nomenclatura"], it["inc"],
                it["categoria"], it["unidade"], it["quantidade"],
                fonte.get("referencia") or "—", it["criticidade"], len(it["empresas"]),
            ]
            cor = clf.cor(it["categoria_id"])
            fill = PatternFill("solid", fgColor=tint(cor))
            for c, valor in enumerate(valores, start=1):
                cel = ws.cell(row=linha, column=c, value=valor)
                cel.font = Font(name=FONT, size=9, bold=(c == 9),
                                color=cor if c == 9 else "000000")
                cel.fill = fill if reg["tipo"] == "EMPRESA" else NAO_EMPRESA_FILL
                cel.border = BORDA
                cel.alignment = Alignment(
                    vertical="top", wrap_text=(c in (2, 4, 7, 8, 9)),
                    horizontal="center" if c in (1, 3, 5, 6, 10, 11, 14) else "left")
            linha += 1

    # Itens sem nenhuma empresa entram no fim, para que a aba cubra todos os itens
    # do processo e nao so os que ja tem fornecedor. Unidade interna aparece marcada no TIPO e
    # sombreada - continua nao sendo fornecedor, so registro de cadastro.
    for it in sorted((i for i in itens if not i["empresas"]), key=lambda i: i["item"]):
        origens = [("—", unidade, "UNIDADE INTERNA", "") for unidade in it["unidades_internas"]] or \
                  [("—", "SEM FONTE COMERCIAL", "SEM FONTE", "")]
        for codemp, razao, tipo, email in origens:
            fonte = next((f for f in it["fontes"] if f["razao_social"] == razao), {})
            valores = [
                codemp, razao, tipo, fonte.get("email") or email or "—",
                it["item"], it["numero_estoque"], it["nomenclatura"], it["inc"],
                it["categoria"], it["unidade"], it["quantidade"],
                fonte.get("referencia") or "—", it["criticidade"], 0,
            ]
            for c, valor in enumerate(valores, start=1):
                cel = ws.cell(row=linha, column=c, value=valor)
                cel.font = Font(name=FONT, size=9, bold=(c == 9))
                cel.fill = NAO_EMPRESA_FILL
                cel.border = BORDA
                cel.alignment = Alignment(
                    vertical="top", wrap_text=(c in (2, 4, 7, 8, 9)),
                    horizontal="center" if c in (1, 3, 5, 6, 10, 11, 14) else "left")
            linha += 1

    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLS_CARTEIRA))}{linha - 1}"
    return linha - 2


def aba_cobertura(wb, carteira, cats, clf):
    """Visao categoria -> empresas: quem cobre cada familia e o que ficou orfao."""
    ws = wb.create_sheet("COBERTURA")
    cabecalho(ws, ["CATEGORIA", "ITENS", "QT. TOTAL", "EMPRESAS", "COBERTURA",
                   "ITENS SEM EMPRESA", "EMPRESAS QUE ATENDEM (nro de itens)"],
              [34, 8, 10, 10, 11, 30, 78])
    por_nome = {clf.nome(cid): cid for cid in cats}
    linha = 2
    for cid in cats:
        nome = clf.nome(cid)
        c = carteira["por_categoria"].get(nome)
        if not c:
            continue
        empresas = "; ".join(
            f"{e['razao_social']} ({len(e['itens'])})" for e in c["empresas"]) or "—"
        orfaos = ", ".join(str(i) for i in c["itens_sem_empresa"]) or "—"
        valores = [nome, len(c["itens"]), c["quantidade"], len(c["empresas"]),
                   c["cobertura"], orfaos, empresas]
        cor = clf.cor(por_nome[nome])
        fill = PatternFill("solid", fgColor=tint(cor))
        for col, valor in enumerate(valores, start=1):
            cel = ws.cell(row=linha, column=col, value=valor)
            cel.font = Font(name=FONT, size=9, bold=(col == 1),
                            color=cor if col == 1 else "000000")
            cel.fill = fill
            cel.border = BORDA
            cel.alignment = Alignment(vertical="top", wrap_text=(col in (1, 6, 7)),
                                      horizontal="center" if col in (2, 3, 4, 5) else "left")
            if col == 5:
                cel.number_format = "0%"
                if valor < 1:
                    cel.font = Font(name=FONT, size=9, bold=True, color="C00000")
        linha += 1
    ws.auto_filter.ref = f"A1:G{linha - 1}"


def indexar_fornecedores(itens):
    forn = defaultdict(lambda: {"razao": "", "email": set(), "itens": [],
                                "cats": Counter(), "qtd": 0})
    for it in itens:
        for f in it["fontes"]:
            chave = f["codemp"] or f["razao_social"]
            d = forn[chave]
            d["razao"] = f["razao_social"]
            if f["email"]:
                d["email"].add(f["email"])
            if it["item"] not in d["itens"]:
                d["itens"].append(it["item"])
                d["cats"][it["categoria"]] += 1
                if isinstance(it["quantidade"], (int, float)):
                    d["qtd"] += it["quantidade"]
    return forn


def aba_fornecedores(wb, forn):
    ws = wb.create_sheet("FORNECEDORES")
    cabecalho(ws, ["COD. FORNECEDOR", "RAZAO SOCIAL", "TIPO", "E-MAIL", "N. ITENS",
                   "QT. TOTAL", "CATEGORIAS ATENDIDAS", "ITENS DO PREGAO"],
              [12, 46, 16, 34, 9, 10, 46, 60])
    ordenado = sorted(forn.items(), key=lambda x: -len(x[1]["itens"]))
    for r, (chave, d) in enumerate(ordenado, start=2):
        if eh_fonte_interna(d["razao"]):
            tipo = "UNIDADE INTERNA"
        elif chave.startswith("#"):
            tipo = "EXTERIOR/S.CAD."
        else:
            tipo = "EMPRESA"
        valores = [chave, d["razao"], tipo, "; ".join(sorted(d["email"])),
                   len(d["itens"]), d["qtd"],
                   "; ".join(f"{k} ({v})" for k, v in d["cats"].most_common()),
                   ", ".join(str(i) for i in sorted(d["itens"]))]
        for c, valor in enumerate(valores, start=1):
            cel = ws.cell(row=r, column=c, value=valor)
            cel.font = Font(name=FONT, size=9, bold=(c == 2))
            cel.border = BORDA
            cel.alignment = Alignment(vertical="top", wrap_text=(c in (4, 7, 8)),
                                      horizontal="center" if c in (1, 3, 5, 6) else "left")
            if tipo != "EMPRESA":
                cel.fill = NAO_EMPRESA_FILL
    ws.auto_filter.ref = f"A1:H{len(forn) + 1}"


def aba_matriz(wb, itens, forn, cats, clf):
    top = sorted(forn.items(), key=lambda x: -len(x[1]["itens"]))[:25]
    ws = wb.create_sheet("MATRIZ")
    cabecalho(ws, ["CATEGORIA"] + [d["razao"][:22] for _, d in top],
              [34] + [14] * len(top))
    for r, cid in enumerate(cats, start=2):
        cel = ws.cell(row=r, column=1, value=clf.nome(cid))
        cel.font = Font(name=FONT, size=9, bold=True, color=clf.cor(cid))
        cel.fill = PatternFill("solid", fgColor=tint(clf.cor(cid)))
        for c, (chave, _) in enumerate(top, start=2):
            n = sum(1 for it in itens if it["categoria_id"] == cid
                    and any((f["codemp"] or f["razao_social"]) == chave for f in it["fontes"]))
            cel = ws.cell(row=r, column=c, value=n or None)
            cel.font = Font(name=FONT, size=9)
            cel.alignment = Alignment(horizontal="center")
            if n:
                cel.fill = PatternFill("solid", fgColor=tint(clf.cor(cid), 0.55 if n > 9 else 0.8))
    ws.freeze_panes = "B2"


def aba_revisar(wb, itens):
    duvidosos = [i for i in itens if i["confianca"] != "ALTA"]
    ws = wb.create_sheet("REVISAR")
    cabecalho(ws, ["ITEM", "N. ESTOQUE", "NOMENCLATURA", "ITEM NAME (INC)",
                   "CATEGORIA SUGERIDA", "ORIGEM", "CONFIANCA", "OBSERVACAO"],
              [7, 13, 34, 30, 30, 16, 11, 50], fill=REVISAR_FILL)
    for r, it in enumerate(sorted(duvidosos, key=lambda i: i["confianca"]), start=2):
        valores = [it["item"], it["numero_estoque"], it["nomenclatura"], it["inc"],
                   it["categoria"], it["origem_classificacao"], it["confianca"],
                   it["observacao"]]
        for c, valor in enumerate(valores, start=1):
            cel = ws.cell(row=r, column=c, value=valor)
            cel.font = Font(name=FONT, size=9)
            cel.border = BORDA
            cel.alignment = Alignment(vertical="top", wrap_text=(c in (3, 4, 8)))
            if it["confianca"] == "BAIXA":
                cel.fill = PatternFill("solid", fgColor="FFF3E0")
    return len(duvidosos)


def aba_resumo(wb, dados, itens, forn, cats, clf):
    ws = wb.create_sheet("RESUMO", 0)
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 46
    for col in "CDE":
        ws.column_dimensions[col].width = 15

    ws["B2"] = dados["cabecalho"].get("orgao") or "ORGAO COMPRADOR"
    ws["B2"].font = Font(name=FONT, size=13, bold=True, color="1F3864")
    ws["B3"] = f"SEGMENTACAO DO MODELO DE PROPOSTA - {dados['cabecalho'].get('pregao', '')}"
    ws["B3"].font = Font(name=FONT, size=10, bold=True)
    empresas = sum(1 for d in forn.values() if not eh_fonte_interna(d["razao"]))
    ws["B4"] = f"{len(itens)} itens | {len(forn)} fontes cadastradas | {empresas} empresas"
    ws["B4"].font = Font(name=FONT, size=9, italic=True)

    for col, titulo in zip("BCDE", ["CATEGORIA", "ITENS", "QT. TOTAL", "% DOS ITENS"]):
        ws[f"{col}6"] = titulo
        ws[f"{col}6"].font = Font(name=FONT, size=9, bold=True, color="FFFFFF")
        ws[f"{col}6"].fill = HEADER_FILL

    linha, primeira = 7, 7
    total = primeira + len(cats)
    for cid in cats:
        cel = ws.cell(row=linha, column=2, value=clf.nome(cid))
        cel.font = Font(name=FONT, size=9, bold=True, color=clf.cor(cid))
        cel.fill = PatternFill("solid", fgColor=tint(clf.cor(cid)))
        ws.cell(row=linha, column=3,
                value=f"=COUNTIF(ITENS!$H:$H,B{linha})").font = Font(name=FONT, size=9)
        ws.cell(row=linha, column=4,
                value=f"=SUMIF(ITENS!$H:$H,B{linha},ITENS!$G:$G)").font = Font(name=FONT, size=9)
        pct = ws.cell(row=linha, column=5, value=f"=IFERROR(C{linha}/$C${total},0)")
        pct.number_format = "0.0%"
        pct.font = Font(name=FONT, size=9)
        linha += 1
    for col, formula in (("B", "TOTAL"), ("C", f"=SUM(C{primeira}:C{linha - 1})"),
                         ("D", f"=SUM(D{primeira}:D{linha - 1})")):
        cel = ws.cell(row=linha, column="BCD".index(col) + 2, value=formula)
        cel.font = Font(name=FONT, size=9, bold=True)

    linha += 2
    for col, titulo in zip("BC", ["CRITICIDADE DE MERCADO", "ITENS"]):
        cel = ws.cell(row=linha, column="BC".index(col) + 2, value=titulo)
        cel.font = Font(name=FONT, size=9, bold=True, color="FFFFFF")
        cel.fill = REVISAR_FILL
    for crit in sorted({i["criticidade"] for i in itens}):
        linha += 1
        ws.cell(row=linha, column=2, value=crit).font = Font(name=FONT, size=9)
        ws.cell(row=linha, column=3,
                value=f"=COUNTIF(ITENS!$I:$I,B{linha})").font = Font(name=FONT, size=9)

    linha += 2
    nota = ("COMO LER: a cor de cada linha da aba ITENS e a cor da sua categoria. Nas colunas "
            "EMPRESAS APTAS, CODEMP, E-MAIL e REFERENCIA / PN as linhas sao lidas em conjunto: "
            "a 1a empresa corresponde ao 1o CODEMP, ao 1o e-mail e ao 1o PN. A aba CARTEIRA abre "
            "esse mesmo dado em uma linha por par item x empresa - filtre por CODEMP e sai a lista "
            "de cotacao daquela empresa, pronta para o e-mail. FORNECEDORES e COBERTURA sao as "
            "visoes agregadas por empresa e por categoria. A aba REVISAR traz tudo que o "
            "classificador nao resolveu de forma deterministica.")
    cel = ws.cell(row=linha, column=2, value=nota)
    cel.font = Font(name=FONT, size=8, italic=True)
    ws.merge_cells(start_row=linha, start_column=2, end_row=linha + 2, end_column=5)
    cel.alignment = Alignment(wrap_text=True, vertical="top")
    ws.sheet_view.showGridLines = False


def gerar(dados, destino):
    clf = Classificador()
    itens = dados["itens"]
    ordem = [c["id"] for c in clf.categorias] + [clf.residual["id"]]
    itens = sorted(itens, key=lambda i: (ordem.index(i["categoria_id"]), i["item"]))
    cats = [c for c in ordem if any(i["categoria_id"] == c for i in itens)]
    forn = indexar_fornecedores(itens)

    carteira = montar_carteira(dados)

    wb = Workbook()
    aba_itens(wb, itens, clf)
    n_pares = aba_carteira(wb, itens, carteira, clf)
    aba_cobertura(wb, carteira, cats, clf)
    aba_fornecedores(wb, forn)
    aba_matriz(wb, itens, forn, cats, clf)
    n_revisar = aba_revisar(wb, itens)
    aba_resumo(wb, dados, itens, forn, cats, clf)
    wb.save(destino)
    return destino, n_revisar, n_pares


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--itens", required=True, help="JSON do classificar_itens.py")
    ap.add_argument("--out", default="Segmentacao_Modelo_Proposta.xlsx")
    args = ap.parse_args()

    dados = json.loads(Path(args.itens).read_text(encoding="utf-8"))
    destino, n_revisar, n_pares = gerar(dados, args.out)
    print(f"gerado: {destino}  ({len(dados['itens'])} itens, {n_pares} pares "
          f"item x empresa na aba CARTEIRA, {n_revisar} em REVISAR)")
    print("Recalcule as formulas do arquivo (ex.: script recalc.py da skill de planilhas):", destino)


if __name__ == "__main__":
    main()
