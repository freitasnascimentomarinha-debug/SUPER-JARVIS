"""
Gera a Carteira de Fornecedores (carteira.json) a partir do JSON classificado:
o cruzamento categoria <-> empresa nos dois sentidos.

E o artefato legivel por maquina que responde "quais empresas fornecem os itens
de cada categoria". A planilha mostra o mesmo cruzamento na aba COBERTURA; este
JSON existe para alimentar a montagem dos pedidos de cotacao (uma mensagem por
empresa, com a lista de itens dela).

Saida (carteira.json):
{
  "processo": str,
  "total_itens": int,
  "por_categoria": {
    "<CATEGORIA>": {
      "categoria_id": str,
      "itens": [int],                # todos os itens da categoria
      "quantidade": int,             # soma das unidades licitadas
      "cobertura": float,            # itens com >= 1 empresa / itens da categoria
      "itens_sem_empresa": [int],    # exigem pesquisa web complementar
      "empresas": [
        {"codemp": str, "razao_social": str, "email": str,
         "itens": [int], "cobertura_categoria": float}   # ordenado por nro de itens
      ]
    }
  },
  "por_empresa": {
    "<CODEMP>": {
      "razao_social": str, "email": str, "tipo": str,
      "itens": [int], "quantidade": int, "categorias": {"<CATEGORIA>": [int]}
    }
  }
}

Uso:
    python3 build_carteira.py --itens itens_classificados.json --out carteira.json
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from classificar_itens import eh_fonte_interna  # noqa: E402


def tipo_fonte(codemp, razao_social):
    if eh_fonte_interna(razao_social):
        return "UNIDADE INTERNA"
    if codemp.startswith("#"):
        return "EXTERIOR/S.CAD."
    return "EMPRESA"


def montar(dados):
    itens = dados["itens"]
    por_cat, por_emp = defaultdict(lambda: {
        "categoria_id": "", "itens": [], "quantidade": 0,
        "itens_sem_empresa": [], "_emp": defaultdict(list)}), {}

    for it in itens:
        cat = por_cat[it["categoria"]]
        cat["categoria_id"] = it["categoria_id"]
        cat["itens"].append(it["item"])
        if isinstance(it["quantidade"], (int, float)):
            cat["quantidade"] += it["quantidade"]
        if not it["empresas"]:
            cat["itens_sem_empresa"].append(it["item"])

        for f in it["empresas"]:
            chave = f["codemp"] or f["razao_social"]
            cat["_emp"][chave].append(it["item"])
            reg = por_emp.setdefault(chave, {
                "razao_social": f["razao_social"], "email": f["email"],
                "tipo": tipo_fonte(chave, f["razao_social"]),
                "itens": [], "quantidade": 0, "categorias": defaultdict(list)})
            reg["itens"].append(it["item"])
            reg["categorias"][it["categoria"]].append(it["item"])
            if isinstance(it["quantidade"], (int, float)):
                reg["quantidade"] += it["quantidade"]

    saida_cat = {}
    for nome, cat in por_cat.items():
        total = len(cat["itens"])
        cobertos = total - len(cat["itens_sem_empresa"])
        empresas = []
        for chave, lista in sorted(cat["_emp"].items(), key=lambda x: -len(x[1])):
            reg = por_emp[chave]
            empresas.append({
                "codemp": chave, "razao_social": reg["razao_social"],
                "email": reg["email"], "itens": sorted(lista),
                "cobertura_categoria": round(len(lista) / total, 4) if total else 0.0,
            })
        saida_cat[nome] = {
            "categoria_id": cat["categoria_id"],
            "itens": sorted(cat["itens"]),
            "quantidade": cat["quantidade"],
            "cobertura": round(cobertos / total, 4) if total else 0.0,
            "itens_sem_empresa": sorted(cat["itens_sem_empresa"]),
            "empresas": empresas,
        }

    for reg in por_emp.values():
        reg["itens"] = sorted(reg["itens"])
        reg["categorias"] = {k: sorted(v) for k, v in reg["categorias"].items()}

    return {
        "processo": dados["cabecalho"].get("pregao", ""),
        "total_itens": len(itens),
        "por_categoria": saida_cat,
        "por_empresa": dict(sorted(por_emp.items(), key=lambda x: -len(x[1]["itens"]))),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--itens", required=True, help="JSON do classificar_itens.py")
    ap.add_argument("--out", default="carteira.json")
    args = ap.parse_args()

    dados = json.loads(Path(args.itens).read_text(encoding="utf-8"))
    carteira = montar(dados)
    Path(args.out).write_text(json.dumps(carteira, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"carteira -> {args.out}\n")
    print(f"{'CATEGORIA':<52} {'ITENS':>6} {'EMPR.':>6} {'COBERT.':>8}  SEM EMPRESA")
    for nome, c in sorted(carteira["por_categoria"].items(),
                          key=lambda x: -len(x[1]["itens"])):
        orfaos = len(c["itens_sem_empresa"])
        print(f"{nome[:52]:<52} {len(c['itens']):>6} {len(c['empresas']):>6} "
              f"{c['cobertura']:>7.0%}  {orfaos if orfaos else '-'}")
    empresas = [e for e in carteira["por_empresa"].values() if e["tipo"] == "EMPRESA"]
    print(f"\n{len(empresas)} empresas na carteira. Maiores por nro de itens:")
    for reg in empresas[:5]:
        cats = ", ".join(list(reg["categorias"])[:3])
        print(f"  {len(reg['itens']):>4} itens | {reg['razao_social'][:38]:<38} | {cats}")


if __name__ == "__main__":
    main()
