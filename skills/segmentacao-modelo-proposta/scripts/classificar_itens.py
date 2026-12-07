"""
Classifica cada item do Modelo de Proposta em uma categoria de material e calcula
a criticidade de mercado.

Cascata (a primeira regra que resolver, vence). A ORIGEM da decisao e sempre
gravada, para que a revisao humana saiba onde olhar:

  0. CORRECAO  - decisao ja validada pelo usuario em references/correcoes_categorizacao.json.
                 Prioridade absoluta sobre todo o resto.
  1. FSC       - 4 primeiros digitos do NSN de 13 digitos. Deterministico e oficial.
  2. INC       - ITEM NAME do FIIG (MRC = NAME), vocabulario controlado.
  3. NOMENCLATURA_PT - regex sobre o nome em portugues (inclui termos em frances
                 e ingles de itens codificados no exterior).
  4. NENHUMA   - nada casou; vai para a categoria REVISAR.

Acrescenta a cada item: categoria_id, categoria, origem_classificacao, confianca,
criticidade, n_fontes, empresas (fontes comerciais deduplicadas por codigo do fornecedor).

Uso:
    python3 classificar_itens.py --itens itens.json --out itens_classificados.json
    python3 classificar_itens.py --itens itens.json --out c.json \
        --taxonomia ../references/taxonomia.json
"""
import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "references"
TAXONOMIA = BASE / "taxonomia.json"
CORRECOES = BASE / "correcoes_categorizacao.json"

PREFIXOS_INTERNO = ("DIRETORIA", "CENTRO", "BASE", "ARSENAL", "COMANDO", "DEPOSITO")


def sem_acento(txt):
    return "".join(ch for ch in unicodedata.normalize("NFD", txt or "")
                   if unicodedata.category(ch) != "Mn").upper()


def eh_fonte_interna(razao_social):
    """Unidade interna do orgao nao e fornecedor: e referencia tecnica. Ver metodologia, 4.2."""
    return sem_acento(razao_social).startswith(PREFIXOS_INTERNO)


class Classificador:
    def __init__(self, taxonomia=TAXONOMIA, correcoes=CORRECOES):
        tx = json.loads(Path(taxonomia).read_text(encoding="utf-8"))
        self.categorias = tx["categorias"]
        self.residual = tx["categoria_residual"]
        self.por_fsc = {}
        for cat in self.categorias:
            for fsc in cat.get("fsc", []):
                self.por_fsc.setdefault(fsc, cat["id"])
        self.correcoes = {}
        caminho = Path(correcoes)
        if caminho.exists():
            dados = json.loads(caminho.read_text(encoding="utf-8"))
            for c in dados.get("correcoes", []):
                self.correcoes[str(c["chave"]).upper()] = c["categoria_id"]

    def nome(self, cid):
        if cid == self.residual["id"]:
            return self.residual["nome"]
        return next(c["nome"] for c in self.categorias if c["id"] == cid)

    def cor(self, cid):
        if cid == self.residual["id"]:
            return self.residual["cor"]
        return next(c["cor"] for c in self.categorias if c["id"] == cid)

    def classificar(self, item):
        ne = item.get("numero_estoque", "")
        for chave in (ne, sem_acento(item.get("inc", "")), sem_acento(item.get("nomenclatura", ""))):
            if chave and chave in self.correcoes:
                cid = self.correcoes[chave]
                return cid, self.nome(cid), "CORRECAO", "ALTA"

        if len(ne) == 13 and ne[:4] in self.por_fsc:
            cid = self.por_fsc[ne[:4]]
            return cid, self.nome(cid), "FSC", "ALTA"

        inc = sem_acento(item.get("inc", ""))
        if inc:
            for cat in self.categorias:
                if cat.get("inc") and re.search(cat["inc"], inc):
                    return cat["id"], cat["nome"], "INC", "ALTA"

        nome = sem_acento(item.get("nomenclatura", ""))
        if nome:
            for cat in self.categorias:
                if cat.get("pt") and re.search(sem_acento(cat["pt"]), nome):
                    return cat["id"], cat["nome"], "NOMENCLATURA_PT", "MEDIA"

        return self.residual["id"], self.residual["nome"], "NENHUMA", "BAIXA"


def consolidar_fontes(item):
    """Deduplica por codigo do fornecedor e separa empresas de unidades internas. A mesma empresa se repete
    no mesmo item quando ha mais de um part number."""
    empresas, vistos, unidades_internas = [], set(), []
    for f in item["fontes"]:
        if eh_fonte_interna(f["razao_social"]):
            if f["razao_social"] not in unidades_internas:
                unidades_internas.append(f["razao_social"])
            continue
        chave = f["codemp"] or f["razao_social"]
        if chave not in vistos:
            vistos.add(chave)
            empresas.append(f)
    return empresas, unidades_internas


def criticidade(n_empresas, tem_unidade_interna):
    if n_empresas == 0:
        return "SEM FONTE COMERCIAL (SO INTERNA)" if tem_unidade_interna else "SEM FONTE COMERCIAL"
    if n_empresas == 1:
        return "MONOFONTE"
    if n_empresas <= 3:
        return "RESTRITO (2-3)"
    return "MERCADO (4+)"


def enriquecer(dados, clf=None):
    clf = clf or Classificador()
    for it in dados["itens"]:
        cid, nome, origem, conf = clf.classificar(it)
        empresas, unidades_internas = consolidar_fontes(it)
        it.update({
            "categoria_id": cid, "categoria": nome,
            "origem_classificacao": origem, "confianca": conf,
            "empresas": empresas, "unidades_internas": unidades_internas,
            "n_fontes": len(empresas),
            "criticidade": criticidade(len(empresas), bool(unidades_internas)),
        })
    return dados


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--itens", required=True, help="JSON do parse_modelo_proposta.py")
    ap.add_argument("--out", default="itens_classificados.json")
    ap.add_argument("--taxonomia", default=str(TAXONOMIA))
    ap.add_argument("--correcoes", default=str(CORRECOES))
    args = ap.parse_args()

    dados = json.loads(Path(args.itens).read_text(encoding="utf-8"))
    clf = Classificador(args.taxonomia, args.correcoes)
    dados = enriquecer(dados, clf)
    Path(args.out).write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")

    itens = dados["itens"]
    print(f"{len(itens)} itens -> {args.out}\n")
    for nome, qtd in Counter(i["categoria"] for i in itens).most_common():
        total = sum(i["quantidade"] for i in itens
                    if i["categoria"] == nome and isinstance(i["quantidade"], (int, float)))
        print(f"  {qtd:4d} itens | {total:7} un. | {nome}")
    print("\norigem :", dict(Counter(i["origem_classificacao"] for i in itens)))
    print("mercado:", dict(Counter(i["criticidade"] for i in itens)))


if __name__ == "__main__":
    main()
