# Corrige valores pelo IPCA com a serie 433 do Banco Central (SGS, API publica, sem chave).
#
# Uso:
#   python3 corrigir_ipca.py 1000 --origem 2025-11
#   python3 corrigir_ipca.py itens.json [--saida corrigidos.json]
#
# itens.json: {"origem": "AAAA-MM", "itens": [{"descricao": "...", "valor": 1000.0}, ...]}
# A origem e um unico mes/ano para todos os itens (como no sistema). O destino da
# correcao e o ultimo mes de IPCA publicado na serie (ha ~1 mes de defasagem: o IPCA
# de um mes so e publicado no mes seguinte).
#
# Formula: fator = produto de (1 + IPCA_mensal/100) do mes de origem ate o ultimo mes
# disponivel; valor_corrigido = valor_original x fator.
import argparse, json, sys, urllib.request, urllib.error
from datetime import date

URL_SERIE = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json"


def baixar_serie(data_inicial=None, data_final=None):
    url = URL_SERIE
    if data_inicial or data_final:
        url += f"&dataInicial={data_inicial}&dataFinal={data_final}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def para_mes(valor):
    """Converte 'AAAA-MM' ou 'MM/AAAA' para (ano, mes)."""
    v = str(valor).strip()
    if "-" in v:
        ano, mes = v.split("-")[:2]
    elif "/" in v:
        mes, ano = v.split("/")[:2]
    else:
        raise ValueError(f"data invalida (use AAAA-MM): {valor}")
    return int(ano), int(mes)


def corrigir(valor, origem, serie=None):
    """Devolve (valor_corrigido, ipca_acumulado_%, fator, ultimo_mes_disponivel)."""
    ano_o, mes_o = para_mes(origem)
    if serie is None:
        serie = baixar_serie(data_inicial=f"01/{mes_o:02d}/{ano_o}",
                             data_final=date.today().strftime("%d/%m/%Y"))
    fator = 1.0
    ultimo = None
    for ponto in serie:
        data = ponto.get("data", "")
        try:
            dia, mes, ano = (int(x) for x in data.split("/"))
        except ValueError:
            continue
        if (ano, mes) < (ano_o, mes_o):
            continue
        fator *= 1 + float(ponto["valor"]) / 100.0
        ultimo = f"{ano:04d}-{mes:02d}"
    if ultimo is None:
        raise ValueError("nao ha IPCA publicado a partir da data de origem informada")
    percentual = (fator - 1) * 100
    return valor * fator, percentual, fator, ultimo


def main():
    ap = argparse.ArgumentParser(description="Corrige valores pelo IPCA (BCB, serie 433, sem chave).")
    ap.add_argument("entrada", nargs="?", help="valor (numero) ou JSON com 'origem' e 'itens'")
    ap.add_argument("--origem", help="mes/ano de origem (AAAA-MM) para um unico valor")
    ap.add_argument("--saida", help="JSON de saida com os valores corrigidos")
    args = ap.parse_args()
    if args.entrada and args.entrada.replace(".", "", 1).replace(",", "", 1).isdigit():
        if not args.origem:
            ap.error("informe --origem AAAA-MM junto com o valor")
        valor = float(args.entrada.replace(",", "."))
        corrigido, percentual, fator, ultimo = corrigir(valor, args.origem)
        print(f"Valor original: R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
        print(f"IPCA acumulado: {percentual:.4f}% (fator {fator:.6f}) ate {ultimo}")
        print(f"Valor corrigido: R$ {corrigido:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
        print(f"Fonte: Banco Central do Brasil - SGS Serie 433 (IPCA mensal); ultimo mes disponivel: {ultimo}.")
        return
    dados = json.load(open(args.entrada, encoding="utf-8"))
    origem = dados.get("origem") or args.origem
    if not origem:
        ap.error("informe a origem (AAAA-MM) no JSON ou com --origem")
    serie = baixar_serie(data_inicial=f"01/{para_mes(origem)[1]:02d}/{para_mes(origem)[0]}",
                         data_final=date.today().strftime("%d/%m/%Y"))
    linhas = []
    total_orig = total_corr = 0.0
    for item in dados["itens"]:
        corrigido, percentual, fator, ultimo = corrigir(float(item["valor"]), origem, serie=serie)
        linhas.append({"descricao": item.get("descricao", ""), "valor_original": float(item["valor"]),
                       "origem": origem, "ipca_acumulado_pct": round(percentual, 4),
                       "fator": round(fator, 6), "valor_corrigido": round(corrigido, 2)})
        total_orig += float(item["valor"])
        total_corr += corrigido
    print(f"{'Descricao':<40}{'Original':>14}{'IPCA %':>10}{'Corrigido':>16}")
    for l in linhas:
        print(f"{l['descricao'][:40]:<40}{l['valor_original']:>14.2f}{l['ipca_acumulado_pct']:>10.4f}{l['valor_corrigido']:>16.2f}")
    print(f"Total original: R$ {total_orig:.2f} | Total corrigido: R$ {total_corr:.2f} "
          f"| Diferenca: R$ {total_corr - total_orig:.2f} | Ultimo IPCA: {ultimo}")
    if args.saida:
        json.dump({"origem": origem, "ultimo_ipca": ultimo, "itens": linhas,
                   "total_original": round(total_orig, 2), "total_corrigido": round(total_corr, 2)},
                  open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
