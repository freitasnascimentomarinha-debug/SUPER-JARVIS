"""
Extrai os itens de um Modelo de Proposta (.xlsx) de pregao eletronico para JSON.

O arquivo e uma sequencia de blocos, um por item, sempre na mesma ordem. O parser
navega por MARCADORES, nunca por posicao fixa de linha — blocos com 40 linhas de
caracteristicas e blocos sem nenhuma convivem no mesmo arquivo. Ver
references/metodologia.md, secao 2, para a tabela de marcadores.

Saida (itens.json):
{
  "cabecalho": {"orgao": str, "pregao": str, "gerencia": str},
  "itens": [
    {
      "item": int, "numero_estoque": str, "ncb": str,
      "nomenclatura": str, "unidade": str, "quantidade": int|str,
      "prazo_entrega": str, "local_entrega": str, "observacao": str,
      "inc": str,                       # ITEM NAME do FIIG (MRC = NAME)
      "caracteristicas": [{"mrc": str, "descricao": str, "resposta": str}],
      "fontes": [{"razao_social": str, "email": str, "codemp": str, "referencia": str}]
    }
  ]
}

Uso:
    python3 parse_modelo_proposta.py --modelo Modelo_de_Proposta.xlsx --out itens.json
"""
import argparse
import json
import re

import openpyxl

COL_ITEM, COL_NE, COL_MRC, COL_NOME = 0, 1, 2, 3
COL_DESC, COL_UF, COL_RESP, COL_PRAZO = 5, 7, 8, 9

RE_ITEM = re.compile(r"^\d{1,4}$")
RE_NE = re.compile(r"^\d{6,13}$")
LIXO = {"_x000D_", "(*)", ""}


def _s(valor):
    """Normaliza celula para string limpa. O modelo grava TUDO como texto."""
    if valor is None:
        return ""
    return str(valor).replace("_x000D_", "").strip()


def _num(texto):
    """Converte quantidade para int quando possivel, preservando o texto se nao."""
    limpo = texto.replace(".", "").replace(",", ".")
    try:
        valor = float(limpo)
        return int(valor) if valor.is_integer() else valor
    except ValueError:
        return texto


def parse(caminho, aba=None):
    wb = openpyxl.load_workbook(caminho, data_only=True, read_only=True)
    ws = wb[aba] if aba else wb[wb.sheetnames[0]]

    cabecalho = {"orgao": "", "pregao": "", "gerencia": ""}
    itens, cur, modo = [], None, None

    for linha in ws.iter_rows(values_only=True):
        linha = list(linha) + [None] * (12 - len(linha))
        a, b, c, d = (_s(linha[COL_ITEM]), _s(linha[COL_NE]),
                      _s(linha[COL_MRC]), _s(linha[COL_NOME]))
        desc, resp = _s(linha[COL_DESC]), _s(linha[COL_RESP])

        if cur is None:
            if a.upper().startswith(("PREGAO", "PREGÃO")):
                cabecalho["pregao"] = a
            elif "CENTRO DE" in a.upper() and not cabecalho["orgao"]:
                cabecalho["orgao"] = a
            elif _s(linha[6]).upper().startswith(("GERENCIA", "GERÊNCIA")) \
                    and _s(linha[6]).upper() != "GERÊNCIA":
                cabecalho["gerencia"] = _s(linha[6])

        # --- inicio de um novo item -------------------------------------
        if RE_ITEM.match(a) and RE_NE.match(b):
            cur = {
                "item": int(a), "numero_estoque": b, "ncb": b[:2],
                "nomenclatura": d, "unidade": _s(linha[COL_UF]),
                "quantidade": _num(resp), "prazo_entrega": _s(linha[COL_PRAZO]),
                "local_entrega": "", "observacao": [], "inc": "",
                "caracteristicas": [], "fontes": [],
            }
            itens.append(cur)
            modo = None
            continue

        if cur is None:
            continue

        # --- marcadores de secao ----------------------------------------
        if b.upper() == "LOCAL DE ENTREGA":
            cur["local_entrega"], modo = d, None
            continue
        if desc.upper() == "DESCRIÇÃO CARACTERÍSTICA":
            modo = "carac"
            continue
        if c.upper() == "RAZÃO SOCIAL":
            modo = "fontes"
            continue
        if b.upper() == "MARCA":
            modo = "marca"
            continue
        if c.startswith("---") or desc.startswith("---"):
            continue

        # --- conteudo ----------------------------------------------------
        if modo == "carac" and c:
            valor = re.sub(r"\s*\|\s*$", "", resp)
            cur["caracteristicas"].append({"mrc": c, "descricao": desc, "resposta": valor})
            if c == "NAME" and not cur["inc"]:
                cur["inc"] = valor
        elif modo == "fontes" and c:
            cur["fontes"].append({
                "razao_social": c, "email": desc,
                "codemp": resp, "referencia": _s(linha[COL_PRAZO]),
            })
        elif modo is None and b and b not in LIXO and not a:
            cur["observacao"].append(b)

    for it in itens:
        it["observacao"] = "\n".join(
            o for o in it["observacao"] if "Preencha aqui" not in o).strip()

    wb.close()
    return {"cabecalho": cabecalho, "itens": itens}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--modelo", required=True, help="Modelo de Proposta .xlsx")
    ap.add_argument("--out", default="itens.json", help="JSON de saida")
    ap.add_argument("--aba", default=None, help="Nome da aba (padrao: a primeira)")
    args = ap.parse_args()

    dados = parse(args.modelo, args.aba)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(dados, fh, ensure_ascii=False, indent=1)

    sem_inc = sum(1 for i in dados["itens"] if not i["inc"])
    sem_fonte = sum(1 for i in dados["itens"] if not i["fontes"])
    print(f"{len(dados['itens'])} itens -> {args.out}")
    print(f"  {sem_inc} sem ITEM NAME (INC) | {sem_fonte} sem nenhuma fonte cadastrada")


if __name__ == "__main__":
    main()
