# Adesoes (carona em Ata de Registro de Precos): encontra atas vigentes com saldo
# para um item, pelo MESMO caminho da pagina de Adesoes do sistema AtaCotada.
#
# Fluxo do sistema (auditado no codigo-fonte em 17/12/2026):
#   1. GET modulo-arp/2_consultarARPItem com codigoPdm (material) ou codigoItem
#      (servico), janela de vigencia INICIAL dos ultimos 360 dias
#      (dataVigenciaInicialMin/Max), tamanhoPagina=100, paginando ate
#      paginasRestantes acabar. Descarta item com maximoAdesao == 0.
#   2. Filtro opcional de esfera federal (esfera_uasg.json do sistema: UASG -> "F")
#      e de UF da unidade gerenciadora (uasgs.json: codigoUasg -> siglaUf).
#   3. Saldo por item: GET modulo-arp/3_consultarUnidadesItem?numeroAta=&
#      unidadeGerenciadora=&numeroItem= — o saldo de adesoes vem na linha
#      tipoUnidade=GERENCIADORA (saldoAdesoes, qtdLimiteAdesao, aceitaAdesao).
#   4. Adesoes ja aprovadas: modulo-arp/5_consultarAdesoesItem (404 = nenhuma).
#   5. Todos os itens de uma ata: modulo-arp/2.1_consultarARPItem_Id?
#      numeroControlePncpAta=<id>. Documentos da ata no PNCP:
#      pncp-api/v1/orgaos/<cnpj>/compras/<ano>/<seq>/atas/<seqAta>/arquivos
#      (o campo url de cada arquivo e o download direto).
#
# ESTADO DA API: em 09/12/2026 o modulo-arp devolvia HTTP 404; em 17/12/2026
# voltou a responder HTTP 200 (lento: timeouts de leitura sao comuns — use
# timeout longo e retries). Sem os parametros de vigencia a consulta pode
# falhar/demorar muito mais. Se a API cair de novo, o fallback e a busca do
# PNCP (atas publicadas la), como antes.
#
# ATENCAO a janela de 360 dias: ela filtra pela vigencia INICIAL, entao ata
# antiga PRORROGADA (vigencia inicial ha mais de 360 dias) NAO aparece na
# busca padrao do sistema. Use --janela-dias maior (ex.: 900) para incluir
# prorrogadas e confira dataVigenciaFinal >= hoje.
#
# Uso:
#   python3 buscar_atas.py --pdm 6661 --uf RJ --referencia 3000
#   python3 buscar_atas.py --pdm 8435 --uf RJ --janela-dias 900
#   python3 buscar_atas.py --catmat 416146 --referencia 8.50
#   python3 buscar_atas.py --cnpj 33000167000101
import argparse, datetime as dt, json, os, sys, time, urllib.request, urllib.error, urllib.parse
from concurrent.futures import ThreadPoolExecutor

BASE_ARP = "https://dadosabertos.compras.gov.br/modulo-arp"
BASE_PNCP = "https://pncp.gov.br/api/search/"
UA = {"User-Agent": "Mozilla/5.0"}


def get_json(url, tentativas=4, timeout=90):
    ultimo = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"_http": 404}
            ultimo = e
        except Exception as e:
            ultimo = e
        time.sleep(3 + 3 * t)
    return {"_erro": str(ultimo)}


def url_ata_pncp(identificador):
    """Pagina da ata no PNCP a partir do numeroControlePncpAta."""
    return f"https://pncp.gov.br/app/atas/{identificador}" if identificador else ""


def url_arquivos_pncp(identificador):
    """Lista de documentos (com url de download) da ata na API do PNCP."""
    try:
        orgao = identificador.split("-")[0]
        ano = identificador.split("/")[1].split("-")[0]
        seq_compra = identificador.split("-")[2].split("/")[0].lstrip("0") or "0"
        seq_ata = identificador.split("-")[-1].split("/")[0].lstrip("0") or "0"
        return (f"https://pncp.gov.br/pncp-api/v1/orgaos/{orgao}"
                f"/compras/{ano}/{seq_compra}/atas/{seq_ata}/arquivos")
    except Exception:
        return ""


def buscar_itens_arp(args):
    """Pagina 1..N do 2_consultarARPItem, como a pagina de Adesoes do sistema."""
    fim = dt.date.today()
    ini = fim - dt.timedelta(days=args.janela_dias - 1)
    base = {"tamanhoPagina": 100,
            "dataVigenciaInicialMin": ini.isoformat(),
            "dataVigenciaInicialMax": fim.isoformat()}
    if args.pdm:
        base["codigoPdm"] = args.pdm
    if args.catmat:
        base["codigoItem"] = args.catmat
    if args.cnpj:
        base["niFornecedor"] = args.cnpj

    def pagina(p):
        return get_json(f"{BASE_ARP}/2_consultarARPItem?" +
                        urllib.parse.urlencode({**base, "pagina": p}))

    primeira = pagina(1)
    if "_http" in primeira or "_erro" in primeira:
        return None, primeira
    itens = list(primeira.get("resultado") or [])
    restantes = int(primeira.get("paginasRestantes") or 0)
    if restantes:
        with ThreadPoolExecutor(max_workers=4) as ex:
            for r in ex.map(pagina, range(2, restantes + 2)):
                itens.extend(r.get("resultado") or [])
    return itens, {"total": primeira.get("totalRegistros")}


def saldo_item(item):
    """Saldo de adesoes do item (linha GERENCIADORA do 3_consultarUnidadesItem)."""
    for numero_ata in {item.get("numeroAtaRegistroPreco", ""),
                       str(item.get("numeroAtaRegistroPreco", "")).lstrip("0")}:
        params = {"numeroAta": numero_ata,
                  "unidadeGerenciadora": item.get("codigoUnidadeGerenciadora", ""),
                  "numeroItem": item.get("numeroItem", ""),
                  "tamanhoPagina": 10, "pagina": 1}
        r = get_json(f"{BASE_ARP}/3_consultarUnidadesItem?" + urllib.parse.urlencode(params),
                     tentativas=3)
        res = r.get("resultado") or []
        if res:
            ger = [x for x in res if str(x.get("tipoUnidade", "")).upper() == "GERENCIADORA"]
            return (ger or res)[0]
    return None


def carregar_indices(pasta_dados):
    """uasgs.json (UF por UASG) e esfera_uasg.json (esfera por UASG) do sistema."""
    uasg_uf, esfera = {}, {}
    if not pasta_dados:
        return uasg_uf, esfera
    for nome, destino in (("uasgs.json", "uf"), ("esfera_uasg.json", "esfera")):
        caminho = os.path.join(pasta_dados, nome)
        if not os.path.exists(caminho):
            continue
        for enc in ("utf-8", "latin-1"):
            try:
                dados = json.load(open(caminho, encoding=enc))
                break
            except Exception:
                dados = None
        if destino == "uf" and isinstance(dados, list):
            uasg_uf = {str(u.get("codigoUasg")): u.get("siglaUf") for u in dados}
        if destino == "esfera" and isinstance(dados, dict):
            esfera = dados
    return uasg_uf, esfera


def buscar_atas_pncp(termo, paginas=3):
    achados = []
    for pagina in range(1, paginas + 1):
        url = (BASE_PNCP + "?" + urllib.parse.urlencode(
            {"q": termo, "tipos_documento": "ata", "pagina": pagina, "ordenacao": "-data"}))
        r = get_json(url, tentativas=3, timeout=40)
        if "_erro" in r or "_http" in r:
            break
        itens = r.get("items") or r.get("resultado") or []
        achados.extend(itens)
        if not itens:
            break
    return achados


def main():
    ap = argparse.ArgumentParser(description="Adesoes em ARP: atas vigentes com saldo (fluxo da pagina de Adesoes do AtaCotada).")
    ap.add_argument("--pdm", help="codigo PDM da familia do item (material)")
    ap.add_argument("--catmat", help="codigo do item (servico: codigoItem)")
    ap.add_argument("--cnpj", help="CNPJ do fornecedor da ata (niFornecedor)")
    ap.add_argument("--uf", help="filtra pela UF da unidade gerenciadora (ex.: RJ)")
    ap.add_argument("--federal", action="store_true", help="somente atas da esfera federal")
    ap.add_argument("--janela-dias", type=int, default=360,
                    help="janela de vigencia inicial em dias (sistema: 360; use mais p/ prorrogadas)")
    ap.add_argument("--dados-sistema", help="pasta com uasgs.json/esfera_uasg.json do sistema (filtros UF/esfera)")
    ap.add_argument("--sem-saldo", action="store_true", help="nao consultar saldo item a item")
    ap.add_argument("--referencia", type=float, help="preco de referencia (R$) para a analise de vantagem")
    ap.add_argument("--saida", help="JSON de saida")
    args = ap.parse_args()
    if not (args.pdm or args.catmat or args.cnpj):
        ap.error("informe --pdm, --catmat ou --cnpj")

    itens, info = buscar_itens_arp(args)
    resultado = {"arp_api": None, "atas": [], "atas_pncp": []}
    if itens is None:
        print(f"AVISO: a API de ARP (modulo-arp) nao respondeu ({info}). "
              "Usando o fallback do PNCP; re-teste a API depois.")
        resultado["arp_api"] = {"disponivel": False, **info}
        termo = args.cnpj or args.catmat or args.pdm
        resultado["atas_pncp"] = buscar_atas_pncp(termo)
        print(f"PNCP: {len(resultado['atas_pncp'])} ata(s) encontradas para '{termo}'.")
    else:
        hoje = dt.date.today()
        uasg_uf, esfera = carregar_indices(args.dados_sistema)
        vigentes = []
        for i in itens:
            if (i.get("maximoAdesao") or 0) == 0 or i.get("itemExcluido"):
                continue
            try:
                if dt.date.fromisoformat(str(i.get("dataVigenciaFinal"))[:10]) < hoje:
                    continue
            except Exception:
                continue
            uasg = str(i.get("codigoUnidadeGerenciadora") or "")
            if args.federal and esfera and esfera.get(uasg) != "F":
                continue
            if args.uf and uasg_uf and uasg_uf.get(uasg) != args.uf.upper():
                continue
            vigentes.append(i)
        vigentes.sort(key=lambda x: x.get("valorUnitario") or 9e18)
        print(f"API de ARP: {info.get('total')} item(ns) na janela de {args.janela_dias} dias; "
              f"{len(vigentes)} vigente(s) com maximoAdesao > 0 apos os filtros.")
        saldos = {}
        if vigentes and not args.sem_saldo:
            with ThreadPoolExecutor(max_workers=8) as ex:
                for i, s in zip(vigentes, ex.map(saldo_item, vigentes)):
                    saldos[(i.get("numeroControlePncpAta"), i.get("numeroItem"))] = s
        for i in vigentes:
            s = saldos.get((i.get("numeroControlePncpAta"), i.get("numeroItem"))) or {}
            preco = i.get("valorUnitario")
            linha = {
                "ata": i.get("numeroAtaRegistroPreco"), "item": i.get("numeroItem"),
                "gerenciadora": i.get("nomeUnidadeGerenciadora"),
                "uasg": i.get("codigoUnidadeGerenciadora"),
                "uf_gerenciadora": uasg_uf.get(str(i.get("codigoUnidadeGerenciadora"))),
                "fornecedor": i.get("nomeRazaoSocialFornecedor"),
                "descricao": i.get("descricaoItem"), "preco": preco,
                "quantidade_homologada": i.get("quantidadeHomologadaItem"),
                "maximo_adesao": i.get("maximoAdesao"),
                "saldo_adesoes": s.get("saldoAdesoes"),
                "limite_adesao": s.get("qtdLimiteAdesao"),
                "aceita_adesao": s.get("aceitaAdesao"),
                "vigencia_inicial": str(i.get("dataVigenciaInicial"))[:10],
                "vigencia_final": str(i.get("dataVigenciaFinal"))[:10],
                "numero_controle_pncp_ata": i.get("numeroControlePncpAta"),
                "link_pncp": url_ata_pncp(i.get("numeroControlePncpAta")),
                "link_arquivos_pncp": url_arquivos_pncp(i.get("numeroControlePncpAta")),
            }
            if args.referencia and preco:
                linha["preco_referencia"] = args.referencia
                linha["vantagem_pct"] = round((args.referencia - float(preco)) / args.referencia * 100, 2)
                linha["vantagem"] = ("ata mais barata que a referencia" if float(preco) < args.referencia
                                     else "ata mais cara que a referencia - adesao nao vantajosa")
            resultado["atas"].append(linha)
            print(f"Ata {linha['ata']} item {linha['item']} | {linha['gerenciadora']} ({linha['uf_gerenciadora']}) | "
                  f"R$ {preco} | maxAdesao {linha['maximo_adesao']} | saldo {linha['saldo_adesoes']} | "
                  f"vigencia ate {linha['vigencia_final']} | {linha['link_pncp']}")
        resultado["arp_api"] = {"disponivel": True, "total_janela": info.get("total"),
                                "vigentes_filtradas": len(vigentes)}
    if args.saida:
        json.dump(resultado, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
