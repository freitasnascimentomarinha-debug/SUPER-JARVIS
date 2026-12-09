# Busca fornecedores por CNAE no Compras.gov.br e completa os contatos.
#
# Uso:
#   python3 buscar_fornecedores.py 4744099 --limite 20
#   python3 buscar_fornecedores.py 4744099 --contatos --saida fornecedores.json
#
# Fluxo do sistema: busca por CNAE no Compras.gov.br (modulo-fornecedor) e, para os
# contatos, consulta OpenCNPJ -> BrasilAPI -> ReceitaWS (nesta ordem), com uma pausa
# de 0,35 s entre as consultas de contato. Todas as APIs sao publicas e sem chave.
# A ReceitaWS tem limite de 3 consultas por minuto no plano gratuito: com --contatos
# e muitos fornecedores, a consulta fica lenta; use --limite pequeno primeiro.
import argparse, json, re, sys, time, urllib.request, urllib.error

BASE_FORN = "https://dadosabertos.compras.gov.br/modulo-fornecedor"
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
    return {"_erro": str(ultimo)}


def so_digitos(texto):
    return re.sub(r"\D", "", str(texto or ""))


def buscar_por_cnae(cnae, limite=20):
    """Busca por CNAE. O parametro e 'codigoCnae' e a consulta exige 'ativo=true'
    (sem ele, a API devolve HTTP 404)."""
    fornecedores = []
    pagina = 1
    while len(fornecedores) < limite:
        r = get_json(f"{BASE_FORN}/1_consultarFornecedor?codigoCnae={cnae}&ativo=true"
                     f"&pagina={pagina}&tamanhoPagina=100")
        if "_erro" in r:
            print(f"AVISO: {r['_erro']}")
            break
        resultado = r.get("resultado") or []
        fornecedores.extend(resultado)
        if pagina >= (r.get("totalPaginas") or 1) or not resultado:
            break
        pagina += 1
    return fornecedores[:limite]


def contatos(cnpj):
    """OpenCNPJ -> BrasilAPI -> ReceitaWS. Devolve o primeiro que responder com contato."""
    cnpj = so_digitos(cnpj)
    r = get_json(f"https://api.opencnpj.org/{cnpj}")
    if "_erro" not in r:
        return {"fonte": "OpenCNPJ", "email": r.get("email"), "telefone": r.get("telefone"),
                "razao_social": r.get("razao_social"), "municipio": r.get("municipio"), "uf": r.get("uf")}
    r = get_json(f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}")
    if "_erro" not in r:
        return {"fonte": "BrasilAPI", "email": r.get("email"), "telefone": r.get("ddd_telefone_1"),
                "razao_social": r.get("razao_social"), "municipio": r.get("municipio"), "uf": r.get("uf")}
    r = get_json(f"https://receitaws.com.br/v1/cnpj/{cnpj}")
    if "_erro" not in r and r.get("status") == "OK":
        return {"fonte": "ReceitaWS", "email": r.get("email"), "telefone": r.get("telefone"),
                "razao_social": r.get("nome"), "municipio": r.get("municipio"), "uf": r.get("uf")}
    return {"fonte": None, "email": None, "telefone": None}


def main():
    ap = argparse.ArgumentParser(description="Fornecedores por CNAE + contatos (APIs publicas, sem chave).")
    ap.add_argument("cnae", help="codigo CNAE (ex.: 4744099)")
    ap.add_argument("--limite", type=int, default=20, help="max. de fornecedores (padrao: 20)")
    ap.add_argument("--contatos", action="store_true", help="completa e-mail/telefone de cada fornecedor")
    ap.add_argument("--saida", help="JSON de saida")
    args = ap.parse_args()
    fornecedores = buscar_por_cnae(so_digitos(args.cnae), args.limite)
    print(f"Fornecedores com CNAE {args.cnae}: {len(fornecedores)}")
    saida = []
    for f in fornecedores:
        cnpj = so_digitos(f.get("cnpj") or f.get("niFornecedor") or "")
        linha = {"cnpj": cnpj,
                 "razao_social": f.get("nomeRazaoSocialFornecedor") or f.get("nomeFornecedor") or f.get("razaoSocial"),
                 "nome_fantasia": f.get("nomeFantasia"),
                 "ativo": f.get("ativo"),
                 "habilitado_licitar": f.get("statusHabilitacaoGeral") or f.get("habilitadoLicitar"),
                 "porte": f.get("porteEmpresaNome") or f.get("porte"),
                 "municipio": f.get("nomeMunicipio") or f.get("municipio"),
                 "uf": f.get("ufSigla") or f.get("uf"),
                 "email_cadastro": f.get("email")}
        if args.contatos and cnpj:
            linha["contato"] = contatos(cnpj)
            time.sleep(0.35)
        saida.append(linha)
        contato = linha.get("contato") or {}
        email = contato.get("email") or linha.get("email_cadastro") or "-"
        telefone = contato.get("telefone") or "-"
        print(f"  - {linha['razao_social']} | {cnpj} | {linha.get('municipio')}/{linha.get('uf')} | "
              f"email: {email} | tel: {telefone}")
    if args.saida:
        json.dump(saida, open(args.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saida:", args.saida)


if __name__ == "__main__":
    main()
