# Busca precos praticados no Compras.gov.br (API publica, sem chave) e calcula o preco
# de referencia no metodo do sistema (IN SEGES/ME 65/2021).
#
# Metodo (duas limpezas, com papeis diferentes — verificado no teste de 09/12/2026):
#   - Selecao do preco de referencia: limpeza por IQR sobre o universo (quantis
#     inclusivos), media dos limpos, banda de +-30% da media, 5 precos mais recentes.
#     Reproduz o resultado verificado: fita PDM 7592 -> ref R$ 10,01; caneta PDM 99
#     caixa 50 azul -> ref R$ 30,30.
#   - Numeros da pagina de detalhe (outliers, faixa de precos validos): limpeza do
#     site — descarta inexequiveis fora de 0,3x-3x da mediana e depois outliers por
#     IQR. Sao os numeros que aparecem no PDF de detalhe do item.
#
# Uso:
#   python3 buscar_precos.py itens.json saida.json
#   python3 buscar_precos.py --pdm 7592 --unidade UN --descricao "Fita isolante eletrica" --quantidade 5 saida.json
#
# O JSON de entrada (itens.json) tem:
#   {"data_inicio": "AAAA-MM-DD", "data_fim": "AAAA-MM-DD",
#    "titulo": "...", "orgao": "", "nota": "",
#    "itens": [{"descricao": "...", "pdm": 7592, "unidade": "UN", "quantidade": 5},
#              {"descricao": "...", "pdm": 99, "unidade": "CX", "capacidade": 50,
#               "palavra": "azul", "quantidade": 5},
#              {"descricao": "...", "catmat": 441051, "unidade": "UN", "quantidade": 10}]}
#
# "pdm" consulta a familia inteira (tipo=codigoPdm); "catmat" consulta um item do
# catalogo (tipo=codigoItemCatalogo). "unidade" e a unidade de fornecimento pedida e
# aceita a sigla ou o nome por extenso, com ou sem a capacidade embutida
# (ex.: "UN", "UNIDADE", "CX", "CAIXA", "CAIXA 50"); "capacidade" filtra a
# capacidade da unidade (ex.: 50 p/ caixa com 50) e, se nao for informada, e
# extraida da "unidade" quando ela traz o numero (ex.: "CAIXA 50" -> 50).
# "palavra" exige uma palavra na descricao do item (ex.: "azul").
# Sem "data_inicio"/"data_fim", usa os ultimos 12 meses ate hoje.
#
# Saida: JSON no formato de "resultados" aceito por gerar_pdf_cotacao_rapida.py
# (e por gerar_pdf_item.py, quando houver um unico item). Requer internet.
import argparse, json, re, statistics, sys, time, unicodedata, urllib.request, urllib.error
from datetime import date, timedelta

BASE = "https://dadosabertos.compras.gov.br/modulo-pesquisa-preco/1_consultarMaterial"
TAMANHO_PAGINA = 500
MAX_PRECOS = 5
MIN_PRECOS = 3
TOLERANCIA = 0.30


def get_json(params, tentativas=3):
    url = BASE + "?" + "&".join(f"{k}={v}" for k, v in params.items())
    ultimo_erro = None
    for tentativa in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json",
                                                       "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as e:
            ultimo_erro = e
            time.sleep(2 * (tentativa + 1))
    raise RuntimeError(f"API nao respondeu apos {tentativas} tentativas ({url}): {ultimo_erro}")


def baixar(tipo, codigo, inicio, fim):
    """Baixa todas as paginas de precos de um PDM ou CATMAT no periodo."""
    p1 = get_json({"pagina": 1, "tamanhoPagina": TAMANHO_PAGINA, "tipo": tipo, "codigo": codigo,
                   "dataCompraInicio": inicio, "dataCompraFim": fim})
    total_registros = p1.get("totalRegistros") or 0
    total_paginas = p1.get("totalPaginas") or 1
    registros = list(p1.get("resultado") or [])
    for pagina in range(2, total_paginas + 1):
        dados = get_json({"pagina": pagina, "tamanhoPagina": TAMANHO_PAGINA, "tipo": tipo,
                          "codigo": codigo, "dataCompraInicio": inicio, "dataCompraFim": fim})
        registros.extend(dados.get("resultado") or [])
    return registros, total_registros


def iqr_limpos(precos):
    """Limpeza por IQR (quantis inclusivos, interpolacao linear): devolve os precos
    dentro de Q1 - 1,5xIQR a Q3 + 1,5xIQR. E a limpeza usada para calcular a media
    e a banda de selecao (reproduz o resultado verificado do teste de 09/12/2026)."""
    if len(precos) < 4:
        return list(precos)
    q1, _, q3 = statistics.quantiles(precos, n=4, method="inclusive")
    iqr = q3 - q1
    return [p for p in precos if q1 - 1.5 * iqr <= p <= q3 + 1.5 * iqr]


def remover_outliers(registros):
    """Limpeza do site para os numeros da pagina de detalhe: descarta inexequiveis
    (fora de 0,3x-3x a mediana) e depois outliers pelo IQR (quantis inclusivos).
    Devolve (limpos, (min, max) validos). Usada so para 'outliers' e 'faixa_validos'."""
    if not registros:
        return [], None
    mediana = statistics.median(r["preco"] for r in registros)
    sobra = [r for r in registros if 0.3 * mediana <= r["preco"] <= 3 * mediana]
    if len(sobra) >= 4:
        q1, _, q3 = statistics.quantiles((r["preco"] for r in sobra), n=4, method="inclusive")
        inf, sup = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
        sobra = [r for r in sobra if inf <= r["preco"] <= sup]
    precos = [r["preco"] for r in sobra]
    return sobra, ((min(precos), max(precos)) if precos else None)


def estatisticas(precos):
    media = sum(precos) / len(precos)
    desvio = statistics.stdev(precos) if len(precos) > 1 else 0.0
    return {"min": round(min(precos), 2), "media": round(media, 2),
            "mediana": round(statistics.median(precos), 2), "max": round(max(precos), 2),
            "desvio": round(desvio, 2), "cv": round(desvio / media * 100, 2) if media else 0.0}


def reduzir(r):
    return {"preco": float(r["precoUnitario"]), "id_compra": str(r.get("idCompra", "")),
            "data": str(r.get("dataCompra", ""))[:10], "uasg": str(r.get("codigoUasg", "")),
            "sigla": str(r.get("siglaUnidadeFornecimento") or ""),
            "quantidade": float(r.get("quantidade") or 0),
            "cnpj": str(r.get("niFornecedor", "")), "fornecedor": str(r.get("nomeFornecedor", "")),
            "uf": str(r.get("estado") or ""), "catmat": str(r.get("codigoItemCatalogo", "")),
            "nome_uasg": str(r.get("nomeUasg", "")), "descricao": str(r.get("descricaoItem", ""))}


def normalizar_texto(texto):
    """Maiusculas, sem acento, sem espacos extras — para comparar unidades e descricoes."""
    texto = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", texto.upper()).strip()


def parse_unidade(unidade):
    """Separa o nome/sigla da unidade da capacidade embutida.
    'CAIXA 50' -> ('CAIXA', 50.0); 'UNIDADE' -> ('UNIDADE', None); 'CX' -> ('CX', None)."""
    if unidade is None:
        return None, None
    if isinstance(unidade, (int, float)):
        return None, float(unidade)
    texto = normalizar_texto(unidade)
    m = re.match(r"^(.*?)\s+(\d+(?:[.,]\d+)?)\s*$", texto)
    if m and m.group(1):
        return m.group(1), float(m.group(2).replace(",", "."))
    return texto or None, None


def cotar_item(item, inicio, fim):
    if "pdm" in item:
        tipo, codigo = "codigoPdm", item["pdm"]
    elif "catmat" in item:
        tipo, codigo = "codigoItemCatalogo", item["catmat"]
    else:
        raise ValueError(f"item sem 'pdm' nem 'catmat': {item.get('descricao', '?')}")
    brutos, total_registros = baixar(tipo, codigo, inicio, fim)
    unidade_txt, capacidade_txt = parse_unidade(item.get("unidade"))
    capacidade = item.get("capacidade")
    if capacidade is None:
        capacidade = capacidade_txt
    else:
        try:
            capacidade = float(str(capacidade).replace(",", "."))
        except ValueError:
            _, capacidade = parse_unidade(capacidade)
    palavra = normalizar_texto(item.get("palavra") or "")

    def aceito(r):
        if r.get("precoUnitario") is None or float(r["precoUnitario"]) <= 0:
            return False
        if unidade_txt:
            # Aceita a sigla OU o nome por extenso da unidade de fornecimento.
            siglas = {normalizar_texto(r.get("siglaUnidadeFornecimento")),
                      normalizar_texto(r.get("nomeUnidadeFornecimento"))}
            if unidade_txt not in siglas:
                return False
        if capacidade is not None and float(r.get("capacidadeUnidadeFornecimento") or 0) != float(capacidade):
            return False
        if palavra and palavra not in normalizar_texto(r.get("descricaoItem", "")):
            return False
        return True

    universo = [reduzir(r) for r in brutos if aceito(r)]
    # Numeros da pagina de detalhe (metodo do site: 0,3x-3x da mediana + IQR).
    limpos_site, faixa = remover_outliers(universo)
    n_outliers = len(universo) - len(limpos_site)
    # Selecao do preco de referencia: limpeza por IQR sobre o universo, media dos
    # limpos, banda de +-30% da media, 5 mais recentes (metodo do teste verificado).
    precos_iqr = iqr_limpos([r["preco"] for r in universo])
    limpos = [r for r in universo if r["preco"] in set(precos_iqr)] if precos_iqr else []
    unidade_exibicao = item.get("unidade_descricao") or ""
    if not unidade_exibicao and unidade_txt:
        unidade_exibicao = unidade_txt
        if capacidade is not None:
            unidade_exibicao += f" c/ {int(capacidade)}"
    unidade_curta = unidade_exibicao
    if not limpos:
        return {"descricao": item["descricao"], "tipo": "Material",
                "status": "sem_precos" if not universo else "sem_precos",
                "catmats": [{"codigo": str(codigo), "correspondencia": 100,
                             "registros": total_registros,
                             "descricao": (universo[0]["descricao"][:80] if universo else item["descricao"])}],
                "precos": [], "stats": None, "unidade": unidade_exibicao,
                "unidade_curta": unidade_curta, "unidade_pedida": unidade_curta,
                "quantidade_pedida": item.get("quantidade"),
                "brutos": total_registros, "universo": len(universo),
                "outliers": len(universo), "faixa_validos": None}
    media_limpa = statistics.mean(r["preco"] for r in limpos)
    banda = [r for r in limpos if abs(r["preco"] - media_limpa) <= TOLERANCIA * media_limpa]
    banda.sort(key=lambda r: r["data"], reverse=True)
    escolhidos = sorted(banda[:MAX_PRECOS], key=lambda r: r["preco"])
    stats = estatisticas([p["preco"] for p in escolhidos])
    status = "ok" if len(escolhidos) >= MIN_PRECOS else "insuficiente"
    nome_pdm = ""
    for r in brutos:
        if r.get("nomePdm"):
            nome_pdm = str(r["nomePdm"])
            break
    return {"descricao": item["descricao"], "tipo": "Material", "status": status,
            "catmats": [{"codigo": str(codigo), "correspondencia": 100,
                         "registros": total_registros,
                         "descricao": nome_pdm or item["descricao"]}],
            "precos": escolhidos, "stats": stats, "unidade": unidade_exibicao,
            "unidade_curta": unidade_curta,
            "unidade_pedida": unidade_curta,
            "quantidade_pedida": item.get("quantidade"),
            "brutos": total_registros, "universo": len(universo),
            "outliers": n_outliers,
            "faixa_validos": [round(faixa[0], 2), round(faixa[1], 2)] if faixa else None}


def main():
    ap = argparse.ArgumentParser(description="Busca precos praticados e calcula o preco de referencia.")
    ap.add_argument("entrada", nargs="?", help="JSON com 'itens' (ver cabecalho)")
    ap.add_argument("saida", nargs="?", help="JSON de saida (formato 'resultados')")
    ap.add_argument("--pdm", type=int, help="codigo PDM (familia) para um unico item")
    ap.add_argument("--catmat", type=int, help="codigo CATMAT para um unico item")
    ap.add_argument("--unidade", help="unidade de fornecimento: sigla ou nome, com ou sem capacidade (ex.: UN, UNIDADE, CX, CAIXA 50)")
    ap.add_argument("--capacidade", type=float, help="capacidade da unidade (ex.: 50 p/ caixa com 50)")
    ap.add_argument("--palavra", help="palavra exigida na descricao do item (ex.: azul)")
    ap.add_argument("--descricao", help="descricao do item")
    ap.add_argument("--quantidade", type=float, help="quantidade pedida")
    ap.add_argument("--inicio", help="data inicial AAAA-MM-DD (padrao: 12 meses atras)")
    ap.add_argument("--fim", help="data final AAAA-MM-DD (padrao: hoje)")
    args = ap.parse_args()
    hoje = date.today()
    fim = args.fim or hoje.isoformat()
    inicio = args.inicio or (hoje - timedelta(days=365)).isoformat()
    if args.entrada:
        dados = json.load(open(args.entrada, encoding="utf-8"))
        inicio = dados.get("data_inicio") or inicio
        fim = dados.get("data_fim") or fim
        itens = dados["itens"]
        extras = {k: dados.get(k) for k in ("titulo", "orgao", "nota")}
    else:
        if args.pdm is None and args.catmat is None:
            ap.error("informe um JSON de itens ou --pdm/--catmat")
        if not args.saida:
            ap.error("informe o JSON de saida")
        item = {"descricao": args.descricao or f"Item {args.pdm or args.catmat}",
                "quantidade": args.quantidade}
        if args.pdm is not None:
            item["pdm"] = args.pdm
        if args.catmat is not None:
            item["catmat"] = args.catmat
        if args.unidade:
            item["unidade"] = args.unidade
        if args.capacidade is not None:
            item["capacidade"] = args.capacidade
        if args.palavra:
            item["palavra"] = args.palavra
        itens = [item]
        extras = {}
    resultados = []
    for item in itens:
        r = cotar_item(item, inicio, fim)
        resultados.append(r)
        if r["stats"]:
            print(f"{r['descricao']}: ref R$ {r['stats']['media']:.2f} "
                  f"({len(r['precos'])} precos, universo {r['universo']}, "
                  f"outliers {r['outliers']})")
        else:
            print(f"{r['descricao']}: sem precos validos (universo {r['universo']})")
    saida = {"resultados": resultados}
    for k, v in extras.items():
        if v:
            saida[k] = v
    json.dump(saida, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saida:", args.saida)


if __name__ == "__main__":
    main()
