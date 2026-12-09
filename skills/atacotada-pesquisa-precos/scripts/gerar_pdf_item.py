# Gerador do relatorio PDF da Cotacao por item no formato do sistema (AtaCotada).
# Uma pagina por item (caixas de estatisticas + tabela de precos) e uma pagina final
# com o resumo (quando houver quantidades) e a justificativa da IN 65/2021.
# Uso: python3 gerar_pdf_item.py resultados.json saida.pdf [--orgao "Nome do orgao"]
# O JSON de entrada e o mesmo formato de "resultados" de buscar_precos.py
# (ver references/formato-pdf.md). Requer: fpdf2 (pip install fpdf2).
import argparse, json, statistics
from datetime import datetime
from fpdf import FPDF

AZUL, DOURADO = (0, 26, 77), (212, 175, 55)

JUSTIFICATIVA_COTACAO = (
    "Justificativa quanto aos critérios de Pesquisa de Preços (IN 65/2021)\n\n"
    "A presente pesquisa de preços foi realizada em estrita observância aos critérios e parâmetros "
    "estabelecidos pela Instrução Normativa SEGES/ME nº 65, de 7 de julho de 2021. Foram priorizados "
    "dados provenientes de aquisições e contratações similares no âmbito da Administração Pública, "
    "assegurando a contemporaneidade dos registros e a compatibilidade técnica com o objeto pretendido.\n\n"
    "Os valores obtidos refletem os preços efetivamente praticados no mercado, garantindo a "
    "economicidade e a ampla fundamentação na formação do preço estimado para a contratação. "
    "Ressalta-se que a utilização de painéis de preços e bancos de dados oficiais confere "
    "transparência, rastreabilidade e segurança documental ao procedimento de aferição do valor de mercado.\n\n"
    "Dessa forma, entende-se que a metodologia adotada atende aos princípios da razoabilidade, "
    "economicidade e motivação do ato administrativo, conferindo robustez à formação do preço estimado."
)


def moeda(valor):
    if valor is None or valor != valor:
        return ""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def seguro(texto):
    if texto is None or str(texto) in ("nan", "None"):
        return ""
    return str(texto).encode("latin-1", "replace").decode("latin-1")


def estatisticas(precos):
    media = sum(precos) / len(precos)
    desvio = statistics.stdev(precos) if len(precos) > 1 else 0.0
    return {"min": min(precos), "media": media, "mediana": statistics.median(precos),
            "max": max(precos), "desvio": desvio, "cv": desvio / media * 100 if media else 0.0}


class PDFItem(FPDF):
    def __init__(self, *args, item_str="", orgao="", **kwargs):
        super().__init__(*args, **kwargs)
        self.item_str = item_str
        self.orgao = orgao

    def header(self):
        self.set_fill_color(*AZUL)
        self.rect(0, 0, self.w, 30, "F")
        self.set_fill_color(*DOURADO)
        self.rect(0, 30, self.w, 1.2, "F")
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(*DOURADO)
        self.set_xy(10, 4)
        self.cell(60, 10, "AtaCotada")
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 16)
        self.cell(0, 8, seguro(self.item_str))
        if self.orgao:
            self.set_font("Helvetica", "", 7)
            self.set_text_color(180, 180, 180)
            self.set_xy(self.w - 70, 6)
            self.cell(60, 5, seguro(self.orgao), align="R")
        self.set_y(35)

    def footer(self):
        self.set_y(-10)
        self.set_fill_color(*AZUL)
        self.rect(0, self.h - 10, self.w, 10, "F")
        self.set_font("Helvetica", "I", 6.5)
        self.set_text_color(160, 160, 160)
        self.cell(0, 8, f"AtaCotada - Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", align="L")
        self.set_x(-30)
        self.cell(20, 8, f"{self.page_no()}/{{nb}}", align="R")


def caixas_stats(pdf, precos):
    s = estatisticas(precos)
    dados = [("Mínimo", f"R$ {moeda(s['min'])}"), ("Médio", f"R$ {moeda(s['media'])}"),
             ("Mediana", f"R$ {moeda(s['mediana'])}"), ("Máximo", f"R$ {moeda(s['max'])}"),
             ("Desvio Padrão", f"R$ {moeda(s['desvio'])}"),
             ("CV", f"{s['cv']:.2f}%".replace(".", ","))]
    pdf.set_y(38)
    largura = 280 / 6
    for rotulo, valor in dados:
        x, y = pdf.get_x(), pdf.get_y()
        pdf.set_fill_color(10, 37, 64)
        pdf.rect(x, y, largura - 1, 12, "F")
        pdf.set_fill_color(*DOURADO)
        pdf.rect(x, y, 1.2, 12, "F")
        pdf.set_xy(x + 2, y + 1.5)
        pdf.set_font("Helvetica", "", 6)
        pdf.set_text_color(*DOURADO)
        pdf.cell(largura - 4, 3, seguro(rotulo))
        pdf.set_xy(x + 2, y + 5)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(largura - 4, 5, seguro(valor))
        pdf.set_xy(x + largura, y)
    pdf.ln(15)


def tabela_precos(pdf, precos):
    rotulos = ["ID Compra", "Data", "UASG", "Unid.", "Qtd", "V. Unitário", "CNPJ", "Fornecedor", "UF", "Órgão"]
    larguras = [26, 16, 15, 12, 12, 20, 28, 62, 8, 81]

    def cabecalho():
        pdf.set_fill_color(*AZUL)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 7)
        for i, rotulo in enumerate(rotulos):
            pdf.cell(larguras[i], 7, seguro(rotulo), 1, 0, "C", True)
        pdf.ln()

    cabecalho()
    pdf.set_font("Helvetica", "", 6)
    pdf.set_text_color(51, 51, 51)
    for indice, p in enumerate(precos):
        if pdf.get_y() > 175:
            pdf.add_page()
            cabecalho()
            pdf.set_font("Helvetica", "", 6)
            pdf.set_text_color(51, 51, 51)
        valores = [str(p.get("id_compra", "")), str(p.get("data", ""))[:10], str(p.get("uasg", "")),
                   str(p.get("sigla") or ""), f"{p.get('quantidade', 0):g}",
                   f"R$ {moeda(float(p['preco']))}", str(p.get("cnpj", "")),
                   str(p.get("fornecedor", "")), str(p.get("uf") or ""), str(p.get("nome_uasg", ""))]
        pdf.set_fill_color(245, 248, 255)
        for i, texto in enumerate(valores):
            largura = larguras[i]
            texto = seguro(texto).replace("\n", " ").replace("\r", " ")
            while texto and pdf.get_string_width(texto) > largura - 2:
                texto = texto[:-1]
            pdf.cell(largura, 6, texto, 1, 0, "C", indice % 2 == 1)
        pdf.ln()


def gerar_pdf(resultados, orgao=""):
    pdf = PDFItem(orientation="L", unit="mm", format="A4", orgao=orgao)
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    for r in resultados:
        codigo = r["catmats"][0]["codigo"] if r.get("catmats") else ""
        pdf.item_str = f"{codigo} - {r['descricao'].upper()}" if codigo else r["descricao"].upper()
        pdf.add_page()
        if r["precos"]:
            caixas_stats(pdf, [p["preco"] for p in r["precos"]])
            tabela_precos(pdf, r["precos"])
        else:
            pdf.set_font("Helvetica", "", 10)
            pdf.set_text_color(150, 30, 30)
            pdf.multi_cell(0, 6, seguro("Nenhum preço válido encontrado para este item no período."),
                           new_x="LMARGIN", new_y="NEXT")
    # Pagina final: resumo (se houver quantidades) + justificativa
    pdf.item_str = "Resumo da cotação"
    pdf.add_page()
    com_qtd = [r for r in resultados if r.get("quantidade_pedida") and r.get("stats")]
    if com_qtd:
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(*AZUL)
        pdf.cell(0, 8, seguro("Resumo da cotação"), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        rotulos = ["Item", "Descrição", "Unid.", "Qtd.", "Preço de referência", "Total"]
        larguras = [12, 132, 30, 15, 45, 46]
        pdf.set_fill_color(*AZUL)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 7)
        for i, rotulo in enumerate(rotulos):
            pdf.cell(larguras[i], 7, seguro(rotulo), 1, 0, "C", True)
        pdf.ln()
        pdf.set_font("Helvetica", "", 7)
        pdf.set_text_color(51, 51, 51)
        total_geral = 0.0
        for indice, r in enumerate(com_qtd, start=1):
            ref = round(r["stats"]["media"], 2)
            total = round(ref * r["quantidade_pedida"], 2)
            total_geral += total
            pdf.set_fill_color(245, 248, 255)
            valores = [str(indice), r["descricao"], r.get("unidade_curta") or "",
                       f"{int(r['quantidade_pedida'])}", f"R$ {moeda(ref)}", f"R$ {moeda(total)}"]
            for i, texto in enumerate(valores):
                texto = seguro(texto)
                while texto and pdf.get_string_width(texto) > larguras[i] - 2:
                    texto = texto[:-1]
                pdf.cell(larguras[i], 7, texto, 1, 0, "C" if i != 1 else "L", indice % 2 == 1)
            pdf.ln()
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*AZUL)
        pdf.cell(sum(larguras[:5]), 8, seguro("TOTAL GERAL"), 1, 0, "R", True)
        pdf.set_fill_color(*DOURADO)
        pdf.set_text_color(*AZUL)
        pdf.cell(larguras[5], 8, seguro(f"R$ {moeda(round(total_geral, 2))}"), 1, 0, "C", True)
        pdf.ln(14)
    titulo, *paragrafos = JUSTIFICATIVA_COTACAO.split("\n\n")
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*AZUL)
    pdf.multi_cell(0, 8, seguro(titulo), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(51, 51, 51)
    for paragrafo in paragrafos:
        pdf.multi_cell(0, 6, seguro(paragrafo), align="J", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
    return bytes(pdf.output())


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Gera o PDF da Cotacao por item no formato do sistema.")
    ap.add_argument("entrada", help="JSON com 'resultados' (ver references/formato-pdf.md)")
    ap.add_argument("saida", help="caminho do PDF de saida")
    ap.add_argument("--orgao", default="", help="nome do orgao para o cabecalho (opcional)")
    args = ap.parse_args()
    dados = json.load(open(args.entrada, encoding="utf-8"))
    with open(args.saida, "wb") as f:
        f.write(gerar_pdf(dados["resultados"], orgao=args.orgao or dados.get("orgao", "")))
    print("pdf ok:", args.saida)
