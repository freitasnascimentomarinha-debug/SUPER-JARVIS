# Sugere codigos CATMAT (materiais) a partir de uma descricao, por similaridade de texto.
#
# Metodo (o que funciona na API publica do Compras.gov.br, sem chave):
#   1. Localiza os itens da familia PDM (modulo-material/4_consultarItemMaterial,
#      filtro codigoPdm) — a busca por descricao (descricaoItem) NAO devolve resultados,
#      por isso a lista vem pelo PDM e o ranqueamento e feito localmente.
#   2. Ranqueia cada item pela similaridade da descricao com a descricao pedida
#      (sobreposicao de palavras + SequenceMatcher).
#   3. Aplica os limiares do sistema: >= 70% = alta confianca; 45-70% = revisar;
#      abaixo de 45% = descartar.
#
# Uso:
#   python3 sugerir_catmat.py --pdm 7592 --descricao "fita isolante eletrica 19mm x 20m"
#   python3 sugerir_catmat.py --codigo 416146        # detalhe de um CATMAT
#
# Como descobrir o PDM a partir de uma descricao (sem o app): ver references/catmat-catser.md
# (catalogo local do repo ou site do Compras.gov.br). Quando o PDM ja e conhecido — o caso
# comum, pois a Cotacao Rapida ja o usa — este script resolve a sugestao sozinho.
import argparse, difflib, json, re, sys, time, urllib.request, urllib.error

BASE = "https://dadosabertos.compras.gov.br/modulo-material"
UA = {"User-Agent": "Mozilla/5.0"}


def get_json(url, tentativas=3):
    ultimo = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except Exception as e:
            ultimo = e
            time.sleep(1 + t)
    raise RuntimeError(f"falha ao consultar {url}: {ultimo}")


def normalizar(texto):
    import unicodedata
    texto = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    # Separa numeros de letras ("19mm" -> "19" "mm"; "20m" -> "20" "m") para as
    # dimensoes casarem com as descricoes do catalogo ("19 MM", "20 M").
    texto = re.sub(r"(\d)([a-zA-Z])", r"\1 \2", texto)
    texto = re.sub(r"([a-zA-Z])(\d)", r"\1 \2", texto)
    return re.sub(r"[^a-z0-9 ]+", " ", texto.lower()).split()


def similaridade(descricao_pedida, descricao_item):
    """0-100. Combina sobreposicao de palavras (peso 60) com SequenceMatcher (peso 40)."""
    pedida = normalizar(descricao_pedida)
    item = normalizar(descricao_item)
    if not pedida or not item:
        return 0.0
    conjunto_pedida, conjunto_item = set(pedida), set(item)
    cobertura = len(conjunto_pedida & conjunto_item) / len(conjunto_pedida) * 100
    sequencia = difflib.SequenceMatcher(None, " ".join(pedida), " ".join(item)).ratio() * 100
    return round(0.6 * cobertura + 0.4 * sequencia, 1)


def listar_itens_pdm(pdm):
    itens = []
    pagina = 1
    while True:
        r = get_json(f"{BASE}/4_consultarItemMaterial?codigoPdm={pdm}&pagina={pagina}&tamanhoPagina=500")
        resultado = r.get("resultado") or []
        itens.extend(resultado)
        if pagina >= (r.get("totalPaginas") or 1) or not resultado:
            break
        pagina += 1
    return itens


def detalhe_pdm(pdm):
    r = get_json(f"{BASE}/3_consultarPdmMaterial?codigoPdm={pdm}&pagina=1&tamanhoPagina=10")
    resultado = r.get("resultado") or []
    return resultado[0] if resultado else None


def detalhe_item(codigo):
    r = get_json(f"{BASE}/4_consultarItemMaterial?codigoItem={codigo}&pagina=1&tamanhoPagina=10")
    resultado = r.get("resultado") or []
    return resultado[0] if resultado else None


def classificar(similaridade_pct):
    if similaridade_pct >= 70:
        return "alta confianca"
    if similaridade_pct >= 45:
        return "revisar"
    return "descartar"


def main():
    ap = argparse.ArgumentParser(description="Sugere CATMAT por similaridade de texto (API publica, sem chave).")
    ap.add_argument("--pdm", help="codigo PDM da familia (ex.: 7592)")
    ap.add_argument("--descricao", help="descricao do item a casar")
    ap.add_argument("--codigo", help="codigo CATMAT para detalhar (sem sugestao)")
    ap.add_argument("--limite", type=int, default=10, help="max. de sugestoes (padrao: 10)")
    ap.add_argument("--saida", help="JSON de saida com as sugestoes")
    args = ap.parse_args()
    if args.codigo:
        item = detalhe_item(args.codigo)
        if not item:
            print(f"CATMAT {args.codigo} nao encontrado.")
            sys.exit(2)
        print(json.dumps(item, ensure_ascii=False, indent=1))
        return
    if not args.pdm or not args.descricao:
        ap.error("informe --pdm e --descricao (ou --codigo para detalhar)")
    pdm = detalhe_pdm(args.pdm)
    if pdm:
        print(f"PDM {args.pdm}: {pdm.get('nomePdm') or pdm.get('descricaoPdm') or pdm.get('descricao')}"
              f" (grupo {pdm.get('codigoGrupo')}, classe {pdm.get('codigoClasse')})")
    itens = listar_itens_pdm(args.pdm)
    print(f"Itens na familia: {len(itens)}")
    ranqueados = []
    for item in itens:
        descricao_item = item.get("descricaoItem") or ""
        sim = similaridade(args.descricao, descricao_item)
        ranqueados.append({"codigo": item.get("codigoItem"), "descricao": descricao_item,
                           "similaridade": sim, "classificacao": classificar(sim),
                           "pdm": item.get("codigoPdm"),
                           "unidade": item.get("unidadeFornecimento") or item.get("siglaUnidadeFornecimento")})
    ranqueados.sort(key=lambda x: -x["similaridade"])
    uteis = [r for r in ranqueados if r["similaridade"] >= 45][:args.limite]
    if not uteis:
        print("Nenhum item com similaridade >= 45%. Revise a descricao ou o PDM.")
        print("Sugestao: confira a familia no catalogo (ver references/catmat-catser.md).")
        sys.exit(1)
    print(f"{'CATMAT':<10}{'Sim.':>6}  {'Classificacao':<16}{'Descricao'}")
    for r in uteis:
        print(f"{r['codigo']:<10}{r['similaridade']:>5.1f}%  {r['classificacao']:<16}{r['descricao'][:100]}")
    alta = [r for r in uteis if r["classificacao"] == "alta confianca"]
    if alta:
        print(f"\nRecomendado (alta confianca): CATMAT {alta[0]['codigo']} — {alta[0]['descricao'][:80]}")
    else:
        print("\nNenhum item com alta confianca: revise a lista antes de usar o codigo.")
    if args.saida:
        json.dump({"pdm": args.pdm, "descricao": args.descricao, "sugestoes": uteis},
                  open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
