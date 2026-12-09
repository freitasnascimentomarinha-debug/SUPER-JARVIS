# Busca precos reais de Notas Fiscais eletronicas (NF-e) em CSVs mensais.
#
# Fonte: os CSVs mensais de NF-e do Portal da Transparencia (dados abertos; baixe o mes
# em https://portaldatransparencia.gov.br/download-de-dados — a base e grande, por isso
# o script trabalha sobre CSVs JA baixados, nao baixa tudo sozinho).
# A busca e por expressao regular ignorando acentos e maiusculas/minusculas, no mesmo
# estilo do sistema (que usa um espelho dos CSVs em nuvem). Opcionalmente aplica a
# mesma limpeza (descartar inexequiveis fora de 0,3x-3x da mediana + IQR) e resume
# os precos encontrados (min/media/mediana/max, n).
#
# Uso:
#   python3 buscar_nf.py "fita isolante" /caminho/dos/csvs/ --mes 2026-11
#   python3 buscar_nf.py "caneta esferografica azul" ./csvs/ --limpar --saida nf.json
import argparse, glob, json, os, re, statistics, sys, unicodedata


def sem_acento(texto):
    return unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode().lower()


def regex_busca(termo):
    """Regex a partir do termo, ignorando acentos e maiusculas/minusculas."""
    palavras = [re.escape(p) for p in sem_acento(termo).split() if p]
    return re.compile(r".*".join(palavras), re.IGNORECASE)


def remover_outliers(precos):
    if len(precos) < 4:
        return list(precos)
    mediana = statistics.median(precos)
    limpos = [p for p in precos if 0.3 * mediana <= p <= 3 * mediana]
    if len(limpos) >= 4:
        q = statistics.quantiles(limpos, n=4, method="inclusive")
        iqr = q[2] - q[0]
        limpos = [p for p in limpos if q[0] - 1.5 * iqr <= p <= q[2] + 1.5 * iqr]
    return limpos


def buscar(diretorio, termo, mes=None):
    padrao = regex_busca(termo)
    arquivos = sorted(glob.glob(os.path.join(diretorio, "*.csv")))
    if mes:
        arquivos = [a for a in arquivos if mes.replace("-", "") in a or mes in a]
    if not arquivos:
        print(f"Nenhum CSV encontrado em {diretorio} (filtro de mes: {mes}).")
        print("Baixe os CSVs mensais de NF-e do Portal da Transparencia primeiro.")
        sys.exit(2)
    achados = []
    for caminho in arquivos:
        with open(caminho, encoding="utf-8", errors="ignore") as f:
            cabecalho = f.readline()
            colunas = [c.strip().lower() for c in cabecalho.replace('"', "").split(";")]
            idx_desc = next((i for i, c in enumerate(colunas) if "descricao" in c or "produto" in c), None)
            idx_valor = next((i for i, c in enumerate(colunas) if "valor" in c and "unit" in c), None)
            idx_data = next((i for i, c in enumerate(colunas) if "data" in c or "emissao" in c), None)
            idx_cnpj = next((i for i, c in enumerate(colunas) if "cnpj" in c), None)
            if idx_desc is None or idx_valor is None:
                print(f"Pulando {os.path.basename(caminho)}: colunas de descricao/valor nao identificadas.")
                continue
            for linha in f:
                partes = linha.rstrip("\n").split(";")
                if len(partes) <= max(idx_desc, idx_valor):
                    continue
                descricao = partes[idx_desc].strip('" ')
                if not padrao.search(sem_acento(descricao)):
                    continue
                try:
                    valor = float(partes[idx_valor].replace(".", "").replace(",", ".").strip('" '))
                except ValueError:
                    continue
                achados.append({"descricao": descricao, "valor_unitario": valor,
                                "data": partes[idx_data].strip('" ') if idx_data is not None and len(partes) > idx_data else "",
                                "cnpj": partes[idx_cnpj].strip('" ') if idx_cnpj is not None and len(partes) > idx_cnpj else "",
                                "arquivo": os.path.basename(caminho)})
    return achados


def main():
    ap = argparse.ArgumentParser(description="Busca precos de NF-e em CSVs mensais (regex, sem acento).")
    ap.add_argument("termo", help="descricao do item (ex.: 'fita isolante')")
    ap.add_argument("diretorio", help="diretorio com os CSVs mensais de NF-e baixados")
    ap.add_argument("--mes", help="mes do CSV (AAAA-MM) para filtrar os arquivos")
    ap.add_argument("--limpar", action="store_true", help="aplica a limpeza de outliers (0,3x-3x + IQR)")
    ap.add_argument("--saida", help="JSON de saida com os precos encontrados")
    args = ap.parse_args()
    achados = buscar(args.diretorio, args.termo, args.mes)
    print(f"Encontrados: {len(achados)} registro(s) de NF-e para '{args.termo}'.")
    if not achados:
        sys.exit(0)
    valores = [a["valor_unitario"] for a in achados if a["valor_unitario"] > 0]
    if args.limpar:
        antes = len(valores)
        valores = remover_outliers(valores)
        print(f"Limpeza de outliers: {antes} -> {len(valores)} precos.")
    if valores:
        media = sum(valores) / len(valores)
        print(f"Precos de NF-e: n={len(valores)} | min R$ {min(valores):.2f} | media R$ {media:.2f} | "
              f"mediana R$ {statistics.median(valores):.2f} | max R$ {max(valores):.2f}")
    for a in achados[:15]:
        print(f"  - R$ {a['valor_unitario']:.2f} | {a.get('data', '')} | {a['descricao'][:90]}")
    if args.saida:
        json.dump({"termo": args.termo, "n": len(valores),
                   "resumo": {"min": min(valores), "media": sum(valores) / len(valores),
                              "mediana": statistics.median(valores), "max": max(valores)} if valores else {},
                   "registros": achados},
                  open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
