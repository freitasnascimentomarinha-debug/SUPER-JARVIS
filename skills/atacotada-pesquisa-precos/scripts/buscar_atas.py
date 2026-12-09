# Adesoes (carona em Ata de Registro de Precos): encontra atas com saldo para um item.
#
# ESTADO DA API (verificado em 09/12/2026): o modulo de ARP do Compras.gov.br
# (modulo-arp: 1_consultarARP, 2_consultarARPItem, 3_consultarUnidadesItem,
# 5_consultarAdesoesItem) esta devolvendo HTTP 404 — a mesma falha de assinatura que
# atingiu o modulo de precos em jul/ago de 2026. Por isso este script:
#   1. tenta a API de ARP e relata o resultado (quando voltar, o fluxo completo roda);
#   2. faz o fallback pelo PNCP (atas sao publicadas la) e lista as atas encontradas;
#   3. calcula, quando ha dados, o limite por orgao (50% do registrado, Lei 14.133/2021
#      art. 86, paragrafo 4o) e a vantagem (preco da ata x preco de referencia).
#
# Uso:
#   python3 buscar_atas.py --pdm 7592 --referencia 10.01
#   python3 buscar_atas.py --catmat 416146 --referencia 8.50
#   python3 buscar_atas.py --cnpj 33000167000101 --referencia 10.01
import argparse, json, sys, time, urllib.request, urllib.error, urllib.parse

BASE_ARP = "https://dadosabertos.compras.gov.br/modulo-arp"
BASE_PNCP = "https://pncp.gov.br/api/search/"
UA = {"User-Agent": "Mozilla/5.0"}


def get_json(url, tentativas=3):
    ultimo = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            return {"_http": e.code, "_erro": str(e)}
        except Exception as e:
            ultimo = e
            time.sleep(1 + t)
    return {"_erro": str(ultimo)}


def tentar_arp(params, rota="2_consultarARPItem"):
    url = f"{BASE_ARP}/{rota}?{urllib.parse.urlencode(params)}"
    return get_json(url)


def campo(item, *nomes):
    """Primeiro valor nao vazio entre os nomes de campo candidatos (a API do PNCP
    devolve nomes diferentes conforme o tipo de documento)."""
    for nome in nomes:
        valor = item.get(nome)
        if isinstance(valor, dict):
            valor = valor.get("nome") or valor.get("razao_social") or ""
        if valor:
            return valor
    return ""


def buscar_atas_pncp(termo, paginas=3):
    achados = []
    for pagina in range(1, paginas + 1):
        url = (BASE_PNCP + "?" + urllib.parse.urlencode(
            {"q": termo, "tipos_documento": "ata", "pagina": pagina, "ordenacao": "-data"}))
        r = get_json(url)
        if "_erro" in r or "_http" in r:
            break
        itens = r.get("items") or r.get("resultado") or []
        achados.extend(itens)
        if not itens:
            break
    return achados


def main():
    ap = argparse.ArgumentParser(description="Adesoes em ARP: atas com saldo (API ARP + fallback PNCP).")
    ap.add_argument("--pdm", help="codigo PDM da familia do item")
    ap.add_argument("--catmat", help="codigo CATMAT do item")
    ap.add_argument("--cnpj", help="CNPJ do fornecedor da ata")
    ap.add_argument("--referencia", type=float, help="preco de referencia (R$) para a analise de vantagem")
    ap.add_argument("--saida", help="JSON de saida")
    args = ap.parse_args()
    if not (args.pdm or args.catmat or args.cnpj):
        ap.error("informe --pdm, --catmat ou --cnpj")
    resultado = {"arp_api": None, "atas_pncp": [], "analise": []}
    # 1) Tenta a API de ARP (rota do sistema). Se voltar, o fluxo completo usa estes dados.
    params = {"pagina": 1, "tamanhoPagina": 100}
    if args.pdm:
        params["codigoPdm"] = args.pdm
    if args.catmat:
        params["codigoItem"] = args.catmat
    if args.cnpj:
        params["niFornecedor"] = args.cnpj
    r = tentar_arp(params)
    if "_http" in r or "_erro" in r:
        print(f"AVISO: a API de ARP (modulo-arp) nao respondeu "
              f"(HTTP {r.get('_http', '?')}). Verificado em 09/12/2026: o modulo esta fora do ar.")
        print("Usando o fallback do PNCP (atas publicadas la). Re-teste a API de ARP depois.")
        resultado["arp_api"] = {"disponivel": False, "http": r.get("_http"), "erro": r.get("_erro")}
    else:
        resultado["arp_api"] = {"disponivel": True, "total": r.get("totalRegistros") or 0,
                                "itens": r.get("resultado") or []}
        print(f"API de ARP: {resultado['arp_api']['total']} item(ns) de ata encontrados.")
    # 2) Fallback PNCP: atas por termo (PDM/CATMAT/CNPJ).
    termo = args.cnpj or args.catmat or args.pdm
    atas = buscar_atas_pncp(termo)
    resultado["atas_pncp"] = atas
    print(f"PNCP: {len(atas)} ata(s) encontradas para '{termo}'.")
    for a in atas[:10]:
        print(f"  - {campo(a, 'data_publicacao_pncp', 'dataPublicacaoPncp', 'data_publicacao', 'data')} | "
              f"{campo(a, 'orgao_entidade', 'nomeOrgao', 'orgao', 'nome_orgao')} | "
              f"{campo(a, 'objeto_compra', 'objetoCompra', 'objeto')[:90]}")
    # 3) Analise de vantagem (quando ha preco da ata e referencia).
    itens_arp = (resultado["arp_api"] or {}).get("itens") or []
    for item in itens_arp:
        preco = item.get("valorUnitario") or item.get("precoUnitario")
        registrado = item.get("quantidadeRegistrada") or item.get("quantidade")
        saldo = item.get("quantidadeSaldo") or item.get("saldo")
        if preco is None:
            continue
        linha = {"ata": item.get("numeroAta"), "item": item.get("numeroItem"),
                 "preco_ata": float(preco), "quantidade_registrada": registrado,
                 "saldo": saldo,
                 "limite_por_orgao_50pct": (float(registrado) * 0.5) if registrado else None,
                 "fornecedor": item.get("niFornecedor") or item.get("cnpjFornecedor")}
        if args.referencia:
            linha["preco_referencia"] = args.referencia
            linha["vantagem_pct"] = round((args.referencia - float(preco)) / args.referencia * 100, 2)
            linha["vantagem"] = "ata mais barata que a referencia" if float(preco) < args.referencia else \
                "ata mais cara que a referencia — adesao nao vantajosa"
        resultado["analise"].append(linha)
    for linha in resultado["analise"]:
        print(f"Ata {linha['ata']} item {linha['item']}: R$ {linha['preco_ata']:.2f} | "
              f"limite por orgao (50%): {linha['limite_por_orgao_50pct']} | "
              f"{linha.get('vantagem', '')}")
    if not resultado["analise"] and not atas:
        print("Nenhuma ata encontrada. Verifique o PDM/CATMAT/CNPJ e tente de novo depois "
              "(a API de ARP esta fora do ar e o PNCP pode estar instavel).")
    if args.saida:
        json.dump(resultado, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
