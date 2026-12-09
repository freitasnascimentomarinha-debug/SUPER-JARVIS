# Radar de licitacoes no PNCP (Portal Nacional de Contratações Públicas, API publica, sem chave).
#
# Uso:
#   python3 radar_pncp.py "material de limpeza" --status recebendo_proposta --uf SP
#   python3 radar_pncp.py --uasg 925463 --saida radar.json
#
# Busca sob demanda (o sistema nao monitora sozinho nem envia alertas automaticos).
# Filtros: objeto (palavras-chave) e/ou UASG (ao menos um e obrigatorio), situacao
# (recebendo_proposta | encerradas | todos), UF e periodo de publicacao.
# Ate 5 paginas de 100 (max. 500 resultados, os mais recentes).
# A API do PNCP e intermitente: este script tenta ate 4 vezes com espera crescente
# e avisa quando a fonte esta fora do ar (nesse caso, tente de novo depois).
#
# Saida: JSON com os editais encontrados + calendario de encerramentos (ainda abertas,
# ordenadas pelo encerramento) e, com --ics, um arquivo .ics com lembrete de 1 dia antes.
import argparse, json, sys, time, urllib.request, urllib.error, urllib.parse

BASE_SEARCH = "https://pncp.gov.br/api/search/"
BASE_CONSULTA = "https://pncp.gov.br/api/consulta/v1/orgaos"
MAX_PAGINAS = 5
TAM_PAGINA = 100


def get_json(url, tentativas=4):
    ultimo = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json",
                                                       "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=40) as resp:
                if resp.status == 204:
                    return {"items": [], "total": 0}
                return json.load(resp)
        except Exception as e:
            ultimo = e
            time.sleep(2 * (t + 1))
    raise RuntimeError(f"PNCP nao respondeu apos {tentativas} tentativas: {ultimo}")


def buscar(objeto=None, uasg=None, status="todos", uf=None, data_inicio=None, data_fim=None):
    if not objeto and not uasg:
        raise ValueError("informe o objeto (palavras-chave) e/ou a UASG")
    consulta = objeto or ""
    if uasg:
        consulta = (consulta + " " if consulta else "") + str(uasg)
    achados = []
    for pagina in range(1, MAX_PAGINAS + 1):
        params = {"q": consulta, "tipos_documento": "edital", "status": status,
                  "pagina": pagina, "tam_pagina": TAM_PAGINA, "ordenacao": "-data"}
        if uf:
            params["ufs"] = uf
        url = BASE_SEARCH + "?" + urllib.parse.urlencode(params)
        r = get_json(url)
        itens = r.get("items") or r.get("resultado") or []
        achados.extend(itens)
        total = r.get("total") or r.get("totalRegistros") or 0
        if not itens or len(achados) >= total:
            break
    return achados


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


def resumir(item):
    return {"publicacao": campo(item, "data_publicacao_pncp", "dataPublicacaoPncp", "data_publicacao", "data"),
            "abertura": campo(item, "data_abertura_proposta", "dataAberturaProposta"),
            "encerramento": campo(item, "data_encerramento_proposta", "dataEncerramentoProposta"),
            "uasg": campo(item, "unidade_orgao", "codigoUnidade", "uasg"),
            "orgao": campo(item, "orgao_entidade", "nomeOrgao", "orgao", "nome_orgao"),
            "uf": campo(item, "uf"),
            "modalidade": campo(item, "modalidade_nome", "modalidade"),
            "numero": campo(item, "numero_controle_pncp", "numeroControlePncp"),
            "objeto": campo(item, "objeto_compra", "objetoCompra", "objeto"),
            "link": campo(item, "item_url", "link")}


def detalhar(numero_controle_pncp):
    """Detalhe de uma licitacao: cnpj/ano/sequencial estao no numero de controle PNCP
    (formato: CNPJ-...-ANO-SEQUENCIAL). Devolve compra, itens, valor estimado/homologado e deságio."""
    partes = str(numero_controle_pncp).split("-")
    if len(partes) < 3:
        raise ValueError("numero de controle PNCP invalido")
    cnpj, ano, sequencial = partes[0], partes[-2], partes[-1]
    base = f"{BASE_CONSULTA}/{cnpj}/compras/{ano}/{sequencial}"
    compra = get_json(base)
    itens = get_json(base + "/itens")
    resultados = get_json(base + "/resultados")
    estimado = compra.get("valorTotalEstimado") or compra.get("valor_estimado")
    homologado = compra.get("valorTotalHomologado") or compra.get("valor_homologado")
    desagio = None
    if estimado and homologado:
        desagio = (float(estimado) - float(homologado)) / float(estimado)
    return {"compra": compra, "itens": itens, "resultados": resultados,
            "valor_estimado": estimado, "valor_homologado": homologado, "desagio": desagio}


def gerar_ics(encerramentos, caminho):
    linhas = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//AtaCotada//Radar de Licitacoes//PT-BR"]
    for e in encerramentos:
        data = (e.get("encerramento") or "")[:10].replace("-", "")
        if not data:
            continue
        linhas += ["BEGIN:VEVENT", f"UID:{e.get('numero', data)}@radar-pncp",
                    f"DTSTART:{data}T090000", f"SUMMARY:Encerramento - {e.get('objeto', '')[:80]}",
                    f"DESCRIPTION:{e.get('orgao', '')} - {e.get('numero', '')}",
                    "BEGIN:VALARM", "TRIGGER:-P1D", "ACTION:DISPLAY", "END:VALARM", "END:VEVENT"]
    linhas.append("END:VCALENDAR")
    open(caminho, "w", encoding="utf-8").write("\n".join(linhas))
    print("ics salvo em:", caminho)


def main():
    ap = argparse.ArgumentParser(description="Radar de licitacoes no PNCP (busca sob demanda, sem chave).")
    ap.add_argument("objeto", nargs="?", help="palavras-chave do objeto")
    ap.add_argument("--uasg", help="codigo da UASG")
    ap.add_argument("--status", default="todos",
                    choices=["recebendo_proposta", "encerradas", "todos"])
    ap.add_argument("--uf", help="UF (ex.: SP)")
    ap.add_argument("--saida", help="JSON de saida com os editais")
    ap.add_argument("--ics", help="arquivo .ics com os encerramentos (lembrete de 1 dia)")
    ap.add_argument("--detalhar", help="numero de controle PNCP para detalhar uma licitacao")
    args = ap.parse_args()
    if args.detalhar:
        d = detalhar(args.detalhar)
        print(f"Valor estimado: {d['valor_estimado']} | Homologado: {d['valor_homologado']} | "
              f"Deságio: {d['desagio'] * 100:.2f}%".replace(".", ",") if d["desagio"] is not None else "sem valores")
        if args.saida:
            json.dump(d, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print("saida:", args.saida)
        return
    try:
        achados = buscar(args.objeto, args.uasg, args.status, args.uf)
    except RuntimeError as e:
        print(f"AVISO: {e}")
        print("A API do PNCP esta fora do ar no momento. Tente de novo depois.")
        sys.exit(3)
    resumo = [resumir(a) for a in achados]
    abertas = [r for r in resumo if r.get("encerramento")]
    print(f"Encontradas: {len(resumo)} | Ainda recebendo propostas: "
          f"{sum(1 for r in resumo if r.get('encerramento'))}")
    for r in resumo[:20]:
        print(f"- {r.get('publicacao', '')} | {r.get('uasg', '')} | {r.get('orgao', '')} | "
              f"{(r.get('objeto') or '')[:90]}")
    if len(resumo) > 20:
        print(f"... e mais {len(resumo) - 20} (ver JSON de saida).")
    encerramentos = sorted([r for r in resumo if r.get("encerramento")],
                           key=lambda r: r["encerramento"])
    if args.ics and encerramentos:
        gerar_ics(encerramentos, args.ics)
    if args.saida:
        json.dump({"total": len(resumo), "editais": resumo, "encerramentos": encerramentos},
                  open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
