# Gerador do relatorio PDF da Cotacao Rapida no formato do sistema (AtaCotada).
# Layout replicado de relatorio_cotacao_rapida.py (leitura apenas; codigo proprio, sem importar o repo).
# Uso: python3 gerar_pdf_cotacao_rapida.py resultados.json saida.pdf [--orgao "Nome do orgao"]
# O JSON de entrada tem "resultados" (lista de itens, ver references/formato-pdf.md) e,
# opcionalmente, "titulo", "orgao" e "nota" (texto extra na pagina final).
# Requer: fpdf2 (pip install fpdf2).
import argparse, json, statistics
from datetime import datetime
from fpdf import FPDF

AZUL, DOURADO, AZUL_CARTAO = (0, 26, 77), (212, 175, 55), (10, 37, 64)
LARGURA = 281
MAX_PRECOS, MIN_PRECOS, TOLERANCIA, JANELA_DIAS = 5, 3, 0.30, 365
LIMIAR_CORRESPONDENCIA, LIMIAR_SERVICO, MAX_CATMAT = 75.0, 65.0, 3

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

METODOLOGIA = (
    "Metodologia da Cotação Rápida\n\n"
    f"1. Para cada descrição informada, foram localizados até {MAX_CATMAT} itens do catálogo CATMAT (materiais) ou CATSERV (serviços) "
    f"com correspondência igual ou superior a {LIMIAR_CORRESPONDENCIA:.0f}% (materiais) ou {LIMIAR_SERVICO:.0f}% (serviços) e que possuem preços praticados no período.\n\n"
    f"2. Os preços foram obtidos no módulo Pesquisa de Preço do Compras.gov (dados abertos), considerando compras dos "
    f"últimos {JANELA_DIAS} dias, e comparados apenas dentro da mesma unidade de fornecimento (materiais) ou de medida (serviços).\n\n"
    "3. Foram descartados preços inexequíveis ou extremos (abaixo de 30% ou acima de 300% da mediana) e os valores atípicos "
    "(outliers) pelo método do intervalo interquartil (IQR).\n\n"
    f"4. Foram selecionados até {MAX_PRECOS} preços, priorizando fornecedores distintos e as compras mais recentes, de modo que "
    f"cada preço listado não se afaste mais que {TOLERANCIA * 100:.0f}% (para mais ou para menos) da média dos preços listados. "
    f"Itens com menos de {MIN_PRECOS} preços são sinalizados e devem ser complementados por outras fontes (IN SEGES/ME nº 65/2021, art. 5º).\n\n"
    "5. A média unitária apresentada é a média aritmética dos preços listados. A correspondência entre a descrição e o item CATMAT "
    "é uma sugestão automática e deve ser conferida pelo requisitante antes do uso no processo. Em serviços, o preço depende do escopo (quantidade, área, jornada), que deve ser compatível com o objeto pretendido."
)


STATUS_TEXTO = {"ok": "Preços suficientes", "insuficiente": "Menos de 3 preços",
                "sem_precos": "Sem preços válidos", "sem_catmat": "Sem CATMAT/CATSERV com preços"}


def seguro(texto):
    if texto is None or str(texto) in ("nan", "None"):
        return ""
    return str(texto).replace("\n", " ").replace("\r", " ").encode("latin-1", "replace").decode("latin-1")


def moeda(valor):
    if valor is None or valor != valor:
        return ""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def quebrar(pdf, texto, largura, max_linhas):
    palavras, linhas, atual = seguro(texto).split(), [], ""
    for palavra in palavras:
        teste = f"{atual} {palavra}".strip()
        if pdf.get_string_width(teste) <= largura or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    if len(linhas) > max_linhas:
        linhas = linhas[:max_linhas]
        while linhas[-1] and pdf.get_string_width(linhas[-1] + "...") > largura:
            linhas[-1] = linhas[-1][:-1]
        linhas[-1] += "..."
    return linhas or [""]


def truncar(pdf, texto, largura):
    texto = seguro(texto)
    while texto and pdf.get_string_width(texto) > largura:
        texto = texto[:-1]
    return texto


def estatisticas(precos):
    media = sum(precos) / len(precos)
    desvio = statistics.stdev(precos) if len(precos) > 1 else 0.0
    return {"min": min(precos), "media": media, "mediana": statistics.median(precos),
            "max": max(precos), "desvio": desvio, "cv": desvio / media * 100 if media else 0.0}


class PDFCotacaoRapida(FPDF):
    def __init__(self, *args, titulo="Cotacao Rapida - Mapa Comparativo de Precos", orgao="", **kwargs):
        super().__init__(*args, **kwargs)
        self.titulo = titulo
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
        self.cell(0, 8, seguro(self.titulo))
        if getattr(self, "orgao", ""):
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


def cartoes(pdf, itens, y, altura=12):
    largura = LARGURA / len(itens)
    pdf.set_y(y)
    for rotulo, valor in itens:
        x, y0 = pdf.get_x(), pdf.get_y()
        pdf.set_fill_color(*AZUL_CARTAO)
        pdf.rect(x, y0, largura - 1, altura, "F")
        pdf.set_fill_color(*DOURADO)
        pdf.rect(x, y0, 1.2, altura, "F")
        pdf.set_xy(x + 2, y0 + 1.5)
        pdf.set_font("Helvetica", "", 6)
        pdf.set_text_color(*DOURADO)
        pdf.cell(largura - 4, 3, seguro(rotulo))
        pdf.set_xy(x + 2, y0 + 5)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(largura - 4, 5, seguro(valor))
        pdf.set_xy(x + largura, y0)
    pdf.ln(altura + 3)


def cabecalho_tabela(pdf, colunas, altura=7):
    pdf.set_fill_color(*AZUL)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 7)
    for rotulo, largura in colunas:
        pdf.cell(largura, altura, seguro(rotulo), 1, 0, "C", True)
    pdf.ln()


COLUNAS_MAPA = [("#", 8), ("Item pesquisado", 66), ("Codigo (correspondencia)", 36), ("Unid.", 24)] + [
    (f"Preco {n}", 19) for n in range(1, MAX_PRECOS + 1)
] + [("Media unitaria", 26), ("N. precos", 11), ("CV", 13)]


def linhas_codigos(r):
    return [f"PDM {k['codigo']} ({k['correspondencia']:.0f}%)" for k in r["catmats"]] or ["-"]


def colunas_mapa(max_precos):
    colunas = [(rotulo, largura) for rotulo, largura in COLUNAS_MAPA if not rotulo.startswith("Preco ")]
    colunas[1] = (colunas[1][0], colunas[1][1] + (MAX_PRECOS - max_precos) * 19)
    return colunas[:4] + [(f"Preco {n}", 19) for n in range(1, max_precos + 1)] + colunas[4:]


def pagina_mapa(pdf, resultados, max_precos=MAX_PRECOS):
    colunas = colunas_mapa(max_precos)
    total = len(resultados)
    ok = sum(1 for r in resultados if r["status"] == "ok")
    insuficientes = sum(1 for r in resultados if r["status"] == "insuficiente")
    sem = total - ok - insuficientes
    cartoes(pdf, [("ITENS PESQUISADOS", str(total)), (f"COM {MIN_PRECOS}+ PRECOS", str(ok)),
                  (f"MENOS DE {MIN_PRECOS} PRECOS", str(insuficientes)), ("SEM PRECO VALIDO", str(sem))], 38)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*AZUL)
    pdf.cell(0, 6, "MAPA COMPARATIVO DE PRECOS - precos unitarios praticados (R$), com a media unitaria de cada item", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 6.5)
    pdf.set_text_color(90, 90, 90)
    pdf.cell(0, 4, "Verde: preco igual ou abaixo da media do item  |  Ambar: acima da media  |  Cada preco fica a ate 30% da media do item.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    cabecalho_tabela(pdf, colunas)
    for numero, r in enumerate(resultados, start=1):
        pdf.set_font("Helvetica", "", 6.5)
        desc = quebrar(pdf, r["descricao"], colunas[1][1] - 2, 3)
        catmats = linhas_codigos(r)
        linhas = max(len(desc), len(catmats), 1)
        altura = max(8.0, 3.6 * linhas + 2)
        if pdf.get_y() + altura > pdf.h - 16:
            pdf.add_page()
            pdf.set_y(35)
            cabecalho_tabela(pdf, colunas)
        x0, y0 = pdf.l_margin, pdf.get_y()
        precos = [p["preco"] for p in r["precos"]]
        media = r["stats"]["media"] if r["stats"] else None
        fundo = (245, 248, 255) if numero % 2 == 0 else (255, 255, 255)
        x = x0
        for indice, (_, largura) in enumerate(colunas):
            if not precos and 4 < indice < 4 + max_precos:
                continue
            if not precos and indice == 4:
                largura = sum(w for _, w in colunas[4:4 + max_precos])
            cor = fundo
            texto = ""
            alinhamento = "C"
            fonte_negrito = False
            if indice == 0:
                texto = str(numero)
            elif indice == 1:
                texto, alinhamento = desc, "L"
            elif indice == 2:
                texto, alinhamento = catmats, "L"
            elif indice == 3:
                texto = truncar(pdf, r.get("unidade_curta") or r["unidade"], largura - 2) if r["unidade"] else "-"
            elif 4 <= indice < 4 + max_precos:
                posicao = indice - 4
                if posicao < len(precos):
                    texto = moeda(precos[posicao])
                    cor = (232, 245, 233) if precos[posicao] <= media + 1e-9 else (255, 243, 224)
                elif posicao == 0 and not precos:
                    texto, alinhamento = STATUS_TEXTO.get(r["status"], ""), "C"
                else:
                    texto = "-"
            elif indice == 4 + max_precos:
                texto, fonte_negrito = (moeda(media) if media is not None else "-"), True
                cor = (255, 244, 204)
            elif indice == 5 + max_precos:
                texto = str(len(precos))
            else:
                texto = f"{r['stats']['cv']:.1f}%".replace(".", ",") if r["stats"] else "-"
            pdf.set_fill_color(*cor)
            pdf.set_draw_color(190, 190, 190)
            pdf.rect(x, y0, largura, altura, "DF")
            pdf.set_text_color(*((150, 30, 30) if (not precos and indice == 4) else (51, 51, 51)))
            pdf.set_font("Helvetica", "B" if fonte_negrito else "", 7.5 if fonte_negrito else 6.5)
            linhas_texto = texto if isinstance(texto, list) else [texto]
            deslocamento = (altura - 3.6 * len(linhas_texto)) / 2
            for n, linha in enumerate(linhas_texto):
                pdf.set_xy(x + 1, y0 + deslocamento + 3.6 * n)
                pdf.cell(largura - 2, 3.6, seguro(linha), 0, 0, alinhamento)
            x += largura
        pdf.set_y(y0 + altura)
    pdf.ln(2)
    pdf.set_font("Helvetica", "I", 6.5)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(LARGURA, 3.5, text=seguro(
        f"Fonte: Compras.gov (Pesquisa de Preco - precos praticados), compras dos ultimos {JANELA_DIAS} dias, mesma unidade de fornecimento. "
        "Outliers e precos inexequiveis removidos. Detalhamento de cada item nas paginas seguintes."), new_x="LMARGIN", new_y="NEXT")


def pagina_totais(pdf, resultados):
    pdf.add_page()
    pdf.set_y(35)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*AZUL)
    pdf.cell(0, 6, "VALOR ESTIMADO DO ORCAMENTO - media unitaria x quantidade pedida", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 6.5)
    pdf.set_text_color(90, 90, 90)
    pdf.cell(0, 4, "Itens sem quantidade informada ou sem precos validos nao entram no total.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    colunas = [("#", 10), ("Item", 135), ("Qtd.", 22), ("Un.", 22), ("Media unitaria (R$)", 46), ("Valor total (R$)", 46)]
    cabecalho_tabela(pdf, colunas)
    for numero, r in enumerate(resultados, start=1):
        media = r["stats"]["media"] if r["stats"] else None
        # Total a partir da media unitaria ARREDONDADA (a exibida), para a tabela fechar com os valores mostrados.
        total = round(round(media, 2) * r["quantidade_pedida"], 2) if (media is not None and r.get("quantidade_pedida")) else None
        desc = quebrar(pdf, r["descricao"], colunas[1][1] - 2, 2)
        altura = max(6.5, 3.6 * len(desc) + 2)
        if pdf.get_y() + altura > pdf.h - 24:
            pdf.add_page()
            pdf.set_y(35)
            cabecalho_tabela(pdf, colunas)
        x, y0 = pdf.l_margin, pdf.get_y()
        qtd = f"{int(r['quantidade_pedida'])}" if r.get("quantidade_pedida") else "-"
        valores = [str(numero), desc, qtd, r.get("unidade_pedida") or "-",
                   moeda(media) if media is not None else "-", moeda(total) if total is not None else "-"]
        for indice, ((_, largura), valor) in enumerate(zip(colunas, valores)):
            pdf.set_fill_color(*((245, 248, 255) if numero % 2 == 0 else (255, 255, 255)))
            pdf.set_draw_color(190, 190, 190)
            pdf.rect(x, y0, largura, altura, "DF")
            pdf.set_text_color(51, 51, 51)
            pdf.set_font("Helvetica", "B" if indice == 5 else "", 7)
            linhas_texto = valor if isinstance(valor, list) else [valor]
            deslocamento = (altura - 3.6 * len(linhas_texto)) / 2
            for n, linha in enumerate(linhas_texto):
                pdf.set_xy(x + 1, y0 + deslocamento + 3.6 * n)
                pdf.cell(largura - 2, 3.6, seguro(linha), 0, 0, "L" if indice == 1 else "C")
            x += largura
        pdf.set_y(y0 + altura)
    soma = sum(w for _, w in colunas[:5])
    total_geral = round(sum((round(round(r["stats"]["media"], 2) * r["quantidade_pedida"], 2) if (r["stats"] and r.get("quantidade_pedida")) else 0.0) for r in resultados), 2)
    pdf.set_fill_color(255, 244, 204)
    pdf.set_draw_color(190, 190, 190)
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(*AZUL)
    pdf.cell(soma, 8, "VALOR TOTAL ESTIMADO DO ORCAMENTO (R$)  ", 1, 0, "R", True)
    pdf.cell(colunas[5][1], 8, moeda(total_geral), 1, 1, "C", True)


COLUNAS_PRECOS = [("ID Compra", 26), ("Data", 16), ("UASG", 15), ("Unid.", 22), ("Qtd", 12),
                  ("V. Unitario", 20), ("CNPJ", 28), ("Fornecedor", 62), ("UF", 8), ("Codigo", 16), ("Orgao", 56)]


def pagina_item(pdf, numero, r):
    pdf.add_page()
    pdf.set_y(35)
    pdf.set_fill_color(*AZUL_CARTAO)
    pdf.set_text_color(*DOURADO)
    pdf.set_font("Helvetica", "B", 8)
    tipo_item = "SERVICO" if r.get("tipo") == "Serviço" else "MATERIAL"
    pdf.cell(LARGURA, 6, f"  ITEM {numero} ({tipo_item}) - {STATUS_TEXTO.get(r['status'], '').upper()}", 0, 1, "L", True)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(*AZUL_CARTAO)
    for linha in quebrar(pdf, r["descricao"], LARGURA - 4, 3):
        pdf.cell(LARGURA, 5, "  " + linha, 0, 1, "L", True)
    pdf.ln(3)
    if r["catmats"]:
        pdf.set_font("Helvetica", "B", 7)
        pdf.set_text_color(*AZUL)
        pdf.cell(0, 5, "PDM correspondentes (familia PDM)", new_x="LMARGIN", new_y="NEXT")
        cabecalho_tabela(pdf, [("PDM", 20), ("Corresp.", 18), ("Registros", 18), ("Descricao no catalogo", LARGURA - 56)], 6)
        pdf.set_font("Helvetica", "", 6.5)
        pdf.set_text_color(51, 51, 51)
        for k in r["catmats"]:
            pdf.cell(20, 5.5, str(k["codigo"]), 1, 0, "C")
            pdf.cell(18, 5.5, f"{k['correspondencia']:.0f}%", 1, 0, "C")
            pdf.cell(18, 5.5, str(k["registros"]), 1, 0, "C")
            pdf.cell(LARGURA - 56, 5.5, truncar(pdf, k["descricao"], LARGURA - 58), 1, 1, "L")
        pdf.ln(3)
    if not r["precos"]:
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(150, 30, 30)
        texto = "Os precos encontrados nao formaram um conjunto coerente (a ate 30% da media) apos a remocao de outliers."
        pdf.multi_cell(LARGURA, 5, seguro(texto), new_x="LMARGIN", new_y="NEXT")
        return
    s = r["stats"]
    cartoes(pdf, [("MINIMO", f"R$ {moeda(s['min'])}"), ("MEDIA UNITARIA", f"R$ {moeda(s['media'])}"),
                  ("MEDIANA", f"R$ {moeda(s['mediana'])}"), ("MAXIMO", f"R$ {moeda(s['max'])}"),
                  ("DESVIO PADRAO", f"R$ {moeda(s['desvio'])}"), ("CV", f"{s['cv']:.2f}%".replace(".", ","))], pdf.get_y())
    cabecalho_tabela(pdf, COLUNAS_PRECOS)
    pdf.set_font("Helvetica", "", 6)
    pdf.set_text_color(51, 51, 51)
    for indice, p in enumerate(r["precos"]):
        pdf.set_fill_color(245, 248, 255)
        valores = [p["id_compra"], str(p["data"] or "")[:10], p["uasg"], p["sigla"],
                   f"{p['quantidade']:g}" if p["quantidade"] is not None else "",
                   f"R$ {moeda(p['preco'])}", p["cnpj"], p["fornecedor"], p["uf"], p["catmat"], p["nome_uasg"]]
        for (_, largura), valor in zip(COLUNAS_PRECOS, valores):
            pdf.cell(largura, 6, truncar(pdf, valor, largura - 2), 1, 0, "C", indice % 2 == 1)
        pdf.ln()
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(70, 70, 70)
    faixa = f"R$ {moeda(s['media'] * (1 - TOLERANCIA))} a R$ {moeda(s['media'] * (1 + TOLERANCIA))}"
    validos = r["faixa_validos"]
    notas = [
        f"Unidade de fornecimento considerada: {r['unidade']}.",
        f"Universo analisado: {r.get('universo', r['brutos'])} registros; outliers/precos inexequiveis removidos: {r['outliers']}"
        + (f" (faixa valida: R$ {moeda(validos[0])} a R$ {moeda(validos[1])})." if validos else "."),
        f"Os {len(r['precos'])} precos listados ficam a ate {TOLERANCIA * 100:.0f}% da media (faixa de {faixa}).",
    ]
    for nota in notas:
        pdf.multi_cell(LARGURA, 4, seguro(nota), new_x="LMARGIN", new_y="NEXT")
    if r.get("nota_extra"):
        pdf.multi_cell(LARGURA, 4, seguro(r["nota_extra"]), new_x="LMARGIN", new_y="NEXT")


def gerar_pdf(resultados, titulo="Cotacao Rapida - Mapa Comparativo de Precos", orgao="", nota=""):
    pdf = PDFCotacaoRapida(orientation="L", unit="mm", format="A4", titulo=titulo, orgao=orgao)
    pdf.set_margins(8, 35, 8)
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pagina_mapa(pdf, resultados)
    if any(r.get("quantidade_pedida") for r in resultados):
        pagina_totais(pdf, resultados)
    for numero, resultado in enumerate(resultados, start=1):
        pagina_item(pdf, numero, resultado)
    pdf.add_page()
    pdf.ln(5)
    # Pagina final: justificativa + metodologia (como o site); se houver "nota", ela entra como terceiro texto.
    textos_finais = [JUSTIFICATIVA_COTACAO, METODOLOGIA]
    if nota:
        textos_finais.append(nota)
    for texto in textos_finais:
        titulo_texto, *paragrafos = texto.split("\n\n")
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(*AZUL)
        pdf.multi_cell(0, 7, seguro(titulo_texto), align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1.5)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(51, 51, 51)
        for paragrafo in paragrafos:
            pdf.multi_cell(0, 5.0, seguro(paragrafo), align="J", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1.5)
        pdf.ln(2)
    return bytes(pdf.output())


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Gera o PDF da Cotacao Rapida no formato do sistema.")
    ap.add_argument("entrada", help="JSON com 'resultados' (ver references/formato-pdf.md)")
    ap.add_argument("saida", help="caminho do PDF de saida")
    ap.add_argument("--orgao", default="", help="nome do orgao para o cabecalho (opcional)")
    args = ap.parse_args()
    dados = json.load(open(args.entrada, encoding="utf-8"))
    with open(args.saida, "wb") as f:
        f.write(gerar_pdf(dados["resultados"],
                           titulo=dados.get("titulo", "Cotacao Rapida - Mapa Comparativo de Precos"),
                           orgao=args.orgao or dados.get("orgao", ""),
                           nota=dados.get("nota", "")))
    print("pdf ok:", args.saida)
