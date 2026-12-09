# Consulta um CNPJ em APIs publicas (sem chave) e monta um dossiê do fornecedor.
#
# Uso:
#   python3 consultar_cnpj.py 33000167000101 [--completo] [--saida dossie.json]
#   python3 consultar_cnpj.py 33000167000101 --basico
#
# --basico: so o cadastro (OpenCNPJ, com fallback BrasilAPI).
# --completo (padrao): cadastro + SICAF + PNCP (contratos, atas, compras) + itens de
# ARP em que o CNPJ e fornecedor. Sanções (CEIS/CNEP/CEPIM) exigem baixar os CSVs
# diarios do Portal da Transparencia (ver references/apis.md); este script sinaliza
# como fazer e, se os CSVs estiverem no diretorio indicado por --csvs, procura neles.
#
# Saida: JSON com o dossiê (e resumo em texto na tela). Requer internet.
import argparse, csv, glob, json, os, re, sys, time, urllib.request, urllib.error

UA = {"User-Agent": "Mozilla/5.0"}


def get_json(url, tentativas=2):
    ultimo = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={**UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except Exception as e:
            ultimo = e
            time.sleep(1 + t)
    return {"_erro": str(ultimo)}


def so_digitos(cnpj):
    return re.sub(r"\D", "", cnpj or "")


def cnpj_valido(cnpj):
    d = so_digitos(cnpj)
    if len(d) != 14 or len(set(d)) == 1:
        return False
    for tamanho, pesos in ((12, (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)),
                           (13, (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2))):
        soma = sum(int(d[i]) * pesos[i] for i in range(tamanho))
        resto = soma % 11
        if int(d[tamanho]) != (0 if resto < 2 else 11 - resto):
            return False
    return True


def formatar(cnpj):
    d = so_digitos(cnpj)
    return f"{d[:2]}.{d[2:5]}.{d[5:8]}/{d[8:12]}-{d[12:]}" if len(d) == 14 else cnpj


def cadastro(cnpj):
    """OpenCNPJ primeiro; BrasilAPI como reserva (principalmente p/ e-mail/telefone)."""
    r = get_json(f"https://api.opencnpj.org/{cnpj}")
    if "_erro" not in r:
        return {"fonte": "OpenCNPJ", "dados": r}
    r2 = get_json(f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}")
    if "_erro" not in r2:
        return {"fonte": "BrasilAPI", "dados": r2}
    return {"fonte": None, "erro": "OpenCNPJ e BrasilAPI nao responderam"}


def sicaf(cnpj):
    url = ("https://dadosabertos.compras.gov.br/modulo-fornecedor/1_consultarFornecedor"
           f"?cnpj={cnpj}&ativo=true&pagina=1&tamanhoPagina=10")
    r = get_json(url)
    if "_erro" in r:
        return {"encontrado": False, "erro": r["_erro"]}
    res = r.get("resultado") or []
    if not res:
        return {"encontrado": False}
    x = res[0]
    return {"encontrado": True, "ativo": x.get("ativo"),
            "habilitado_licitar": x.get("statusHabilitacaoGeral"),
            "razao_social": x.get("nomeRazaoSocialFornecedor"),
            "nome_fantasia": x.get("nomeFantasia"),
            "cnae": x.get("codigoCnae"), "nome_cnae": x.get("nomeCnae"),
            "porte": x.get("porteEmpresaNome"),
            "natureza": x.get("naturezaJuridicaNome"),
            "municipio": x.get("nomeMunicipio"), "uf": x.get("ufSigla"),
            "email": x.get("email"), "telefone": x.get("telefone")}


def pncp_por_tipo(cnpj, tipo, paginas=5):
    """tipo: contrato | ata | compra. Retorna a lista de documentos encontrados."""
    achados = []
    for pagina in range(1, paginas + 1):
        url = (f"https://pncp.gov.br/api/search/?q={cnpj}&tipos_documento={tipo}"
               f"&pagina={pagina}&ordenacao=-data")
        r = get_json(url)
        if "_erro" in r or not isinstance(r, dict):
            break
        itens = r.get("items") or r.get("resultado") or []
        achados.extend(itens)
        if len(itens) < 1 or pagina >= (r.get("totalPaginas") or 1):
            break
    return achados


def arp_por_fornecedor(cnpj, anos=3):
    """Itens de ARP em que o CNPJ e fornecedor (janelas de 360 dias)."""
    from datetime import date, timedelta
    fim = date.today()
    inicio = fim - timedelta(days=365 * anos)
    url = ("https://dadosabertos.compras.gov.br/modulo-arp/2_consultarARPItem"
           f"?niFornecedor={cnpj}&dataVigenciaInicialMin={inicio.isoformat()}"
           f"&dataVigenciaInicialMax={fim.isoformat()}&pagina=1&tamanhoPagina=100")
    r = get_json(url)
    if "_erro" in r:
        return {"erro": r["_erro"]}
    return {"total": r.get("totalRegistros") or 0, "itens": r.get("resultado") or []}


def sancoes_csv(cnpj, diretorio):
    """Procura o CNPJ nos CSVs de CEIS/CNEP/CEPIM baixados do Portal da Transparencia.
    Baixe o CSV do dia em https://portaldatransparencia.gov.br/download-de-dados/{ceis|cnep|cepim}/{AAAA-MM-DD}."""
    achadas = []
    for caminho in sorted(glob.glob(os.path.join(diretorio, "*.csv"))):
        try:
            with open(caminho, encoding="utf-8", errors="ignore") as f:
                leitor = csv.DictReader(f, delimiter=";")
                for linha in leitor:
                    texto = ";".join(str(v or "") for v in linha.values())
                    if so_digitos(cnpj) in re.sub(r"\D", "", texto):
                        achadas.append({"arquivo": os.path.basename(caminho), "linha": linha})
        except Exception:
            continue
    return achadas


def main():
    ap = argparse.ArgumentParser(description="Dossiê de fornecedor por CNPJ (APIs publicas, sem chave).")
    ap.add_argument("cnpj", help="CNPJ com ou sem mascara")
    ap.add_argument("--basico", action="store_true", help="so o cadastro (sem SICAF/PNCP/ARP)")
    ap.add_argument("--completo", action="store_true", help="cadastro + SICAF + PNCP + ARP (padrao)")
    ap.add_argument("--csvs", help="diretorio com CSVs de sancoes (CEIS/CNEP/CEPIM) baixados")
    ap.add_argument("--saida", help="JSON de saida com o dossie")
    args = ap.parse_args()
    cnpj = so_digitos(args.cnpj)
    if not cnpj_valido(cnpj):
        print(f"CNPJ invalido: {args.cnpj}")
        sys.exit(2)
    dossie = {"cnpj": formatar(cnpj), "cnpj_digitos": cnpj}
    cad = cadastro(cnpj)
    dossie["cadastro"] = cad
    if cad.get("dados"):
        d = cad["dados"]
        print(f"Razao social: {d.get('razao_social') or d.get('razaoSocial') or d.get('nome')}")
        print(f"Situacao: {d.get('situacao_cadastral') or d.get('descricao_situacao_cadastral') or d.get('situacao')}")
        print(f"Municipio/UF: {d.get('municipio') or (d.get('endereco') or {}).get('municipio')} / "
              f"{d.get('uf') or (d.get('endereco') or {}).get('uf')}")
    if not args.basico:
        dossie["sicaf"] = sicaf(cnpj)
        print(f"SICAF: {dossie['sicaf']}")
        dossie["pncp"] = {t: pncp_por_tipo(cnpj, t) for t in ("contrato", "ata", "compra")}
        for t, lista in dossie["pncp"].items():
            print(f"PNCP {t}: {len(lista)} documento(s)")
        dossie["arp"] = arp_por_fornecedor(cnpj)
        print(f"ARP: {dossie['arp'].get('total', '?')} item(ns) como fornecedor")
    if args.csvs:
        dossie["sancoes"] = sancoes_csv(cnpj, args.csvs)
        print(f"Sancoes encontradas nos CSVs: {len(dossie['sancoes'])}")
        if dossie["sancoes"]:
            print("ALERTA: ha sancao registrada — verificar o impedimento antes de qualquer contratacao.")
    if args.saida:
        json.dump(dossie, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("dossie salvo em:", args.saida)


if __name__ == "__main__":
    main()
