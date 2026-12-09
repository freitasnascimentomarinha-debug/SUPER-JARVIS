# Gerador do relatório de Pesquisa de Preços na Internet (mapa + prints).
# Código próprio, layout inspirado no relatorio_web.py do AtaCotada (lido como texto).
# Cabeçalho NEUTRO (sem marca de órgão) para uso público.
# Uso: python3 gerar_pdf_web.py --teste   (gera um PDF de exemplo com imagens de teste)
#      ou importe gerar_pdf_web(resultados, info, prints) -> bytes.
import io
import json
import statistics
from datetime import datetime

from fpdf import FPDF

AZUL = (0, 26, 77)
AZUL_CARTAO = (10, 37, 64)
DOURADO = (212, 175, 55)
CINZA_TEXTO = (51, 51, 51)
LARGURA = 277  # A4 paisagem, margens 10 mm

TITULO = "Pesquisa de Preços na Internet - Mapa Comparativo de Preços"
TOLERANCIA = 0.30
MIN_PRECOS = 3
MAX_PRECOS = 3

STATUS_TEXTO = {
    "ok": "Preços suficientes",
    "insuficiente": "Menos de 3 preços",
    "sem_paginas": "Sem páginas com preço",
    "sem_precos": "Sem preço válido",
}

JUSTIFICATIVA = (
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
    "Metodologia da Pesquisa de Preços na Internet\n\n"
    "1. Para cada descrição informada foram feitas buscas na internet e acessadas as páginas de lojas "
    "encontradas. De cada página foi extraído o preço do produto anunciado, nesta ordem de confiança: "
    "oferta do produto nos dados estruturados da página (schema.org), metadados e, por último, leitura "
    "do texto. Parcelas e preços riscados não são considerados; ofertas sem estoque são ignoradas.\n\n"
    "2. Foram descartados preços inexequíveis ou extremos (abaixo de 30% ou acima de 300% da mediana) "
    "e os valores atípicos (outliers) pelo método do intervalo interquartil (IQR).\n\n"
    "3. Foram selecionados até 3 preços por item, priorizando lojas distintas, de modo que cada preço "
    "listado não se afaste mais que 30% (para mais ou para menos) da média dos preços listados. Itens "
    "com menos de 3 preços são sinalizados e devem ser complementados por outras fontes "
    "(IN SEGES/ME nº 65/2021, art. 5º).\n\n"
    "4. O preço de página de loja é o preço de venda ao público na data e hora do acesso, para a unidade "
    "ou embalagem anunciada, e pode variar a qualquer momento. O nome do produto anunciado foi conferido "
    "com a descrição pesquisada e, quando informada, a medida/embalagem; em páginas de busca da loja foi "
    "usado apenas o produto correspondente ao item. A conferência não dispensa a verificação do "
    "requisitante: abrir o endereço indicado, conferir especificação, quantidade por embalagem, frete e "
    "condições, e anexar a captura da página ao processo."
)


def moeda(v):
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def seguro(t):
    if t is None or str(t) in ("nan", "None"):
        return ""
    try:
        return str(t).encode("latin-1", "replace").decode("latin-1")
    except Exception:
        return str(t)


def truncar(pdf, texto, largura):
    t = seguro(texto).replace("\n", " ").replace("\r", "")
    while len(t) > 0 and pdf.get_string_width(t) > largura:
        t = t[:-1]
    return t


def quebrar(pdf, texto, largura, max_linhas):
    palavras = seguro(texto).split()
    linhas, atual = [], ""
    for p in palavras:
        teste = (atual + " " + p).strip()
        if pdf.get_string_width(teste) <= largura:
            atual = teste
        else:
            if atual:
                linhas.append(atual)
            atual = p
        if len(linhas) >= max_linhas:
            break
    if atual and len(linhas) < max_linhas:
        linhas.append(atual)
    return linhas or [""]


class PDFWeb(FPDF):
    titulo_pagina = TITULO

    def header(self):
        self.set_fill_color(*AZUL)
        self.rect(0, 0, self.w, 30, "F")
        self.set_fill_color(*DOURADO)
        self.rect(0, 30, self.w, 1.2, "F")
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(*DOURADO)
        self.set_xy(10, 4)
        self.cell(120, 10, "Pesquisa de Preços")
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 16)
        self.cell(0, 8, seguro(self.titulo_pagina))
        self.set_font("Helvetica", "", 7)
        self.set_text_color(180, 180, 180)
        self.set_xy(self.w - 70, 6)
        self.cell(60, 5, "Preços na Internet", align="R")
        self.set_y(35)

    def footer(self):
        self.set_y(-10)
        self.set_fill_color(*AZUL)
        self.rect(0, self.h - 10, self.w, 10, "F")
        self.set_font("Helvetica", "I", 6.5)
        self.set_text_color(160, 160, 160)
        dh = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.cell(0, 8, seguro(f"Pesquisa de Preços na Internet - Gerado em {dh}"), align="L")
        self.set_x(-30)
        self.cell(20, 8, f"{self.page_no()}/{{nb}}", align="R")


def _cabecalho_tabela(pdf, colunas):
    pdf.set_fill_color(*AZUL)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 7)
    for rotulo, largura in colunas:
        pdf.cell(largura, 7, seguro(rotulo), 1, 0, "C", True)
    pdf.ln()


def _cartoes(pdf, dados, y):
    pdf.set_y(y)
    largura = LARGURA / len(dados)
    for rotulo, valor in dados:
        x, yy = pdf.get_x(), pdf.get_y()
        pdf.set_fill_color(*AZUL_CARTAO)
        pdf.rect(x, yy, largura - 1, 12, "F")
        pdf.set_fill_color(*DOURADO)
        pdf.rect(x, yy, 1.2, 12, "F")
        pdf.set_xy(x + 2, yy + 1.5)
        pdf.set_font("Helvetica", "", 6)
        pdf.set_text_color(*DOURADO)
        pdf.cell(largura - 4, 3, seguro(rotulo))
        pdf.set_xy(x + 2, yy + 5)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(largura - 4, 5, seguro(valor))
        pdf.set_xy(x + largura, yy)
    pdf.ln(15)


def estatisticas(precos):
    media = statistics.mean(precos)
    desvio = statistics.stdev(precos) if len(precos) > 1 else 0.0
    return {
        "min": min(precos), "media": media, "mediana": statistics.median(precos),
        "max": max(precos), "desvio": desvio,
        "cv": (desvio / media * 100) if media else 0.0,
    }


def _pagina_mapa(pdf, resultados):
    pdf.titulo_pagina = TITULO
    pdf.add_page()
    total = len(resultados)
    com_precos = sum(1 for r in resultados if len(r["precos"]) >= MIN_PRECOS)
    poucos = sum(1 for r in resultados if 0 < len(r["precos"]) < MIN_PRECOS)
    sem_preco = sum(1 for r in resultados if not r["precos"])
    _cartoes(pdf, [("ITENS PESQUISADOS", str(total)), ("COM 3+ PREÇOS", str(com_precos)),
                   ("MENOS DE 3 PREÇOS", str(poucos)), ("SEM PREÇO VÁLIDO", str(sem_preco))], 38)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*AZUL)
    pdf.cell(0, 6, seguro("MAPA COMPARATIVO DE PREÇOS - preços unitários de venda (R$), com a média unitária de cada item"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(0, 5, seguro("Verde: preço igual ou abaixo da média do item | Âmbar: acima da média | Cada preço fica a até 30% da média do item."), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    colunas = [("#", 10), ("Item pesquisado", 62), ("Páginas / lojas", 26), ("Unid.", 22)]
    for n in range(MAX_PRECOS):
        colunas.append((f"Preço {n + 1}", 20))
    colunas += [("Média unitária", 26), ("N. preços", 16), ("CV", 15)]
    _cabecalho_tabela(pdf, colunas)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(*CINZA_TEXTO)
    for idx, r in enumerate(resultados):
        precos = [p["preco"] for p in r["precos"]]
        media = r["stats"]["media"] if r["stats"] else None
        valores = [str(idx + 1), r["descricao"],
                   f"{r['paginas']} páginas\n{r['lojas']} lojas" if r["paginas"] else "-",
                   r.get("unidade_curta") or "-"]
        for n in range(MAX_PRECOS):
            valores.append(f"R$ {moeda(precos[n])}" if n < len(precos) else "-")
        valores += [f"R$ {moeda(media)}" if media is not None else "-",
                    str(len(precos)),
                    f"{r['stats']['cv']:.2f}%".replace(".", ",") if r["stats"] else "-"]
        pdf.set_fill_color(245, 248, 255)
        alt = 12
        x0, y0 = pdf.get_x(), pdf.get_y()
        for i, (rotulo, largura) in enumerate(colunas):
            txt = seguro(valores[i])
            linhas = txt.split("\n")
            pdf.set_xy(x0 + sum(c[1] for c in colunas[:i]), y0)
            for j, lin in enumerate(linhas):
                pdf.set_xy(x0 + sum(c[1] for c in colunas[:i]), y0 + j * 6)
                pdf.cell(largura, 6, truncar(pdf, lin, largura - 2), 0, 0, "C", idx % 2 == 1)
            pdf.set_xy(x0 + sum(c[1] for c in colunas[:i]), y0)
            pdf.rect(x0 + sum(c[1] for c in colunas[:i]), y0, largura, alt)
        pdf.set_xy(x0, y0 + alt)
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(70, 70, 70)
    pdf.multi_cell(0, 5, seguro("Fonte: páginas de lojas na internet (preço de venda no momento do acesso), outliers e preços inexequíveis removidos. Detalhamento de cada item e endereços das páginas nas páginas seguintes."), new_x="LMARGIN", new_y="NEXT")


def _pagina_item(pdf, numero, r):
    pdf.titulo_pagina = TITULO
    pdf.add_page()
    pdf.set_y(35)
    pdf.set_fill_color(*AZUL_CARTAO)
    pdf.set_text_color(*DOURADO)
    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(LARGURA, 6, f"  ITEM {numero} (INTERNET) - {STATUS_TEXTO.get(r['status'], '').upper()}", 0, 1, "L", True)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9)
    for linha in quebrar(pdf, r["descricao"], LARGURA - 4, 3):
        pdf.cell(LARGURA, 5, "  " + linha, 0, 1, "L", True)
    pdf.set_font("Helvetica", "", 6.5)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(0, 5, seguro(f"{r['paginas']} páginas com preço, {r['lojas']} lojas."), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    if not r["precos"]:
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(150, 30, 30)
        texto = ("Nenhuma página com preço foi encontrada na internet para este item." if r["status"] == "sem_paginas"
                 else "Os preços encontrados não formaram um conjunto coerente (a até 30% da média) após a remoção de outliers.")
        pdf.multi_cell(LARGURA, 5, seguro(texto), new_x="LMARGIN", new_y="NEXT")
        return
    s = r["stats"]
    _cartoes(pdf, [("MÍNIMO", f"R$ {moeda(s['min'])}"), ("MÉDIA UNITÁRIA", f"R$ {moeda(s['media'])}"),
                   ("MEDIANA", f"R$ {moeda(s['mediana'])}"), ("MÁXIMO", f"R$ {moeda(s['max'])}"),
                   ("DESVIO PADRÃO", f"R$ {moeda(s['desvio'])}"), ("CV", f"{s['cv']:.2f}%".replace(".", ","))], pdf.get_y())
    colunas = [("Loja / site", 42), ("Acesso em", 26), ("Preço", 22), ("Origem do preço", 50), ("Título da página", 137)]
    _cabecalho_tabela(pdf, colunas)
    pdf.set_font("Helvetica", "", 6)
    pdf.set_text_color(*CINZA_TEXTO)
    for indice, p in enumerate(r["precos"]):
        valores = [p["dominio"], p["data_coleta"], f"R$ {moeda(p['preco'])}", p["origem_preco"], p["titulo"]]
        pdf.set_fill_color(245, 248, 255)
        for (_, largura), valor in zip(colunas, valores):
            pdf.cell(largura, 6, truncar(pdf, valor, largura - 2), 1, 0, "C", indice % 2 == 1)
        pdf.ln()
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 7)
    pdf.set_text_color(70, 70, 70)
    validos = r.get("faixa_validos")
    notas = [
        f"Páginas com preço analisadas: {r['universo']}; outliers/preços inexequíveis removidos: {r['outliers']}"
        + (f" (faixa válida: R$ {moeda(validos[0])} a R$ {moeda(validos[1])})." if validos else "."),
        f"Os {len(r['precos'])} preços listados ficam a até {TOLERANCIA * 100:.0f}% da média (faixa de R$ {moeda(s['media'] * (1 - TOLERANCIA))} a R$ {moeda(s['media'] * (1 + TOLERANCIA))}).",
        "Preços de página de loja: confira o anúncio (marca, embalagem, frete) pelo endereço indicado na relação de páginas consultadas.",
    ]
    if r["status"] == "insuficiente":
        notas.append(f"ATENÇÃO: menos de {MIN_PRECOS} preços - complementar com outras fontes (IN 65/2021).")
    for nota in notas:
        pdf.multi_cell(LARGURA, 4, seguro(nota), new_x="LMARGIN", new_y="NEXT")


def _anexo_fontes(pdf, resultados):
    colunas = [("Item", 9), ("Descrição pesquisada", 40), ("Loja / site", 42), ("Acesso em", 26),
               ("Preço", 22), ("Origem do preço", 44), ("Endereço da página", 94)]

    def cabecalho():
        pdf.set_y(35)
        pdf.set_fill_color(*AZUL_CARTAO)
        pdf.set_text_color(*DOURADO)
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(LARGURA, 6, "  PÁGINAS CONSULTADAS - endereço e data/hora do acesso de cada preço do mapa", 0, 1, "L", True)
        pdf.ln(1)
        _cabecalho_tabela(pdf, colunas)

    pdf.add_page()
    cabecalho()
    numero = 0
    for indice, r in enumerate(resultados, start=1):
        for p in r["precos"]:
            numero += 1
            if pdf.get_y() + 6 > pdf.h - 14:
                pdf.add_page()
                cabecalho()
            pdf.set_font("Helvetica", "", 6.3)
            pdf.set_text_color(*CINZA_TEXTO)
            valores = [str(indice), r["descricao"], p["dominio"], p["data_coleta"], f"R$ {moeda(p['preco'])}", p["origem_preco"]]
            pdf.set_fill_color(245, 248, 255)
            for (_, largura), valor in zip(colunas[:-1], valores):
                pdf.cell(largura, 6, truncar(pdf, valor, largura - 2), 1, 0, "C", numero % 2 == 1)
            pdf.set_text_color(20, 70, 190)
            pdf.cell(colunas[-1][1], 6, truncar(pdf, p["url"], colunas[-1][1] - 2), 1, 1, "L", numero % 2 == 1, link=p["url"])
    if numero == 0:
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(150, 30, 30)
        pdf.cell(0, 6, "Nenhuma página listada: nenhum item atingiu preços válidos.", new_x="LMARGIN", new_y="NEXT")


def _anexo_prints(pdf, resultados, prints):
    """Uma página por print: item, loja, preço, endereço e data/hora; a imagem leva o rodapé com a data/hora da captura."""
    from PIL import Image
    numero = 0
    for indice, r in enumerate(resultados, start=1):
        for p in r["precos"]:
            captura = prints.get(p["url"])
            if not captura:
                continue
            imagem = captura.get("imagem")
            if imagem is None:
                continue
            numero += 1
            pdf.add_page()
            pdf.set_y(35)
            pdf.set_fill_color(*AZUL_CARTAO)
            pdf.set_text_color(*DOURADO)
            pdf.set_font("Helvetica", "B", 8)
            pdf.cell(LARGURA, 6, f"  PRINT {numero} - ITEM {indice} - {truncar(pdf, p['dominio'], 80)} - R$ {moeda(p['preco'])}", 0, 1, "L", True)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font("Helvetica", "B", 9)
            for linha in quebrar(pdf, r["descricao"], LARGURA - 4, 2):
                pdf.cell(LARGURA, 5, "  " + linha, 0, 1, "L", True)
            pdf.set_font("Helvetica", "", 6.5)
            pdf.set_text_color(20, 70, 190)
            pdf.cell(LARGURA, 5, seguro(p["url"])[:170], 0, 1, "L", link=p["url"])
            pdf.set_text_color(70, 70, 70)
            pdf.cell(0, 4, seguro(f"Captura da página em {captura.get('capturado_em', '')} (data e hora do acesso)."), new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1)
            altura_max = pdf.h - pdf.get_y() - 14
            dados = imagem if isinstance(imagem, (bytes, bytearray)) else open(imagem, "rb").read()
            largura_img, altura_img = Image.open(io.BytesIO(dados)).size
            altura = min(altura_max, LARGURA * altura_img / largura_img)
            largura = altura * largura_img / altura_img
            pdf.image(io.BytesIO(dados), x=(pdf.w - largura) / 2, y=pdf.get_y(), w=largura, h=altura)


def _pagina_textos(pdf, titulo, texto):
    pdf.titulo_pagina = TITULO
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*AZUL)
    pdf.multi_cell(0, 8, seguro(titulo), align="C")
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*CINZA_TEXTO)
    for paragrafo in texto.split("\n\n"):
        pdf.multi_cell(0, 6, seguro(paragrafo), align="J", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)


def gerar_pdf_web(resultados, info=None, prints=None):
    """Gera o PDF do relatório. `resultados`: lista de dicts por item; `prints`: {url: {'imagem': bytes|caminho, 'capturado_em': 'dd/mm/aaaa hh:mm:ss'}}."""
    info = info or {}
    prints = prints or {}
    for r in resultados:
        precos = [p["preco"] for p in r["precos"]]
        r["stats"] = estatisticas(precos) if precos else None
    pdf = PDFWeb(orientation="L", unit="mm", format="A4")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    _pagina_mapa(pdf, resultados)
    for numero, r in enumerate(resultados, start=1):
        _pagina_item(pdf, numero, r)
    _anexo_fontes(pdf, resultados)
    if prints:
        _anexo_prints(pdf, resultados, prints)
    _pagina_textos(pdf, "Justificativa quanto aos critérios de Pesquisa de Preços (IN 65/2021)", JUSTIFICATIVA.split("\n\n", 1)[1])
    _pagina_textos(pdf, "Metodologia da Pesquisa de Preços na Internet", METODOLOGIA.split("\n\n", 1)[1])
    return bytes(pdf.output())


def _imagem_exemplo(caminho, titulo, preco, loja):
    """Gera uma imagem de exemplo que imita uma captura de página de loja (só para teste do PDF)."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (1280, 800), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1280, 70], fill=(0, 26, 77))
    d.text((30, 20), loja, fill=(255, 255, 255))
    d.rectangle([40, 110, 1240, 300], outline=(200, 200, 200), width=2)
    d.text((60, 130), titulo, fill=(20, 20, 20))
    d.text((60, 200), f"R$ {preco}", fill=(0, 120, 0))
    d.text((60, 250), "Em estoque - entrega em 3 dias úteis", fill=(100, 100, 100))
    d.rectangle([40, 320, 1240, 760], outline=(220, 220, 220), width=1)
    d.text((60, 340), "Descrição do produto, especificações e avaliações...", fill=(150, 150, 150))
    img.save(caminho)


def _dados_teste():
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return [
        {"descricao": "Fita isolante elétrica 19mm x 20m", "quantidade_pedida": 5, "unidade_pedida": "UN",
         "unidade_curta": "UN", "status": "ok", "paginas": 3, "lojas": 3, "universo": 4, "outliers": 1,
         "faixa_validos": (8.50, 22.00),
         "precos": [
             {"dominio": "loja-exemplo-a.com.br", "url": "https://loja-exemplo-a.com.br/fita-isolante-19mm", "data_coleta": agora, "preco": 12.90, "origem_preco": "JSON-LD (oferta do produto)", "titulo": "Fita Isolante Elétrica 19mm x 20m - Loja A"},
             {"dominio": "loja-exemplo-b.com.br", "url": "https://loja-exemplo-b.com.br/fita-isolante", "data_coleta": agora, "preco": 14.50, "origem_preco": "metadado da página", "titulo": "Fita Isolante 19mm - Loja B"},
             {"dominio": "loja-exemplo-c.com.br", "url": "https://loja-exemplo-c.com.br/produto/123", "data_coleta": agora, "preco": 11.80, "origem_preco": "texto da página (mediana dos valores)", "titulo": "Fita isolante elétrica - Loja C"},
         ]},
        {"descricao": "Caneta esferográfica azul caixa com 50 unidades", "quantidade_pedida": 5, "unidade_pedida": "CX",
         "unidade_curta": "CX c/ 50", "status": "ok", "paginas": 3, "lojas": 3, "universo": 3, "outliers": 0,
         "faixa_validos": (20.00, 45.00),
         "precos": [
             {"dominio": "loja-exemplo-a.com.br", "url": "https://loja-exemplo-a.com.br/caneta-azul-cx50", "data_coleta": agora, "preco": 28.90, "origem_preco": "JSON-LD (oferta do produto)", "titulo": "Caneta Esferográfica Azul Cx c/ 50 - Loja A"},
             {"dominio": "loja-exemplo-b.com.br", "url": "https://loja-exemplo-b.com.br/caneta-azul-50", "data_coleta": agora, "preco": 31.20, "origem_preco": "metadado da página", "titulo": "Caneta azul caixa 50 unidades - Loja B"},
             {"dominio": "loja-exemplo-d.com.br", "url": "https://loja-exemplo-d.com.br/caneta-esferografica-azul", "data_coleta": agora, "preco": 26.50, "origem_preco": "JSON-LD (oferta do produto)", "titulo": "Caneta Esferográfica Azul - Loja D"},
         ]},
    ]


if __name__ == "__main__":
    import sys
    import tempfile
    import os
    tmp = tempfile.mkdtemp(prefix="teste_pdf_web_")
    resultados = _dados_teste()
    prints = {}
    for r in resultados:
        for p in r["precos"]:
            caminho = os.path.join(tmp, f"print_{p['dominio']}_{r['descricao'][:10]}.png".replace(" ", "_"))
            _imagem_exemplo(caminho, p["titulo"], moeda(p["preco"]), p["dominio"])
            prints[p["url"]] = {"imagem": caminho, "capturado_em": p["data_coleta"]}
    saida = sys.argv[1] if len(sys.argv) > 1 else "/tmp/teste_pesquisa_web.pdf"
    with open(saida, "wb") as f:
        f.write(gerar_pdf_web(resultados, {}, prints))
    print("PDF gerado:", saida, os.path.getsize(saida), "bytes")
