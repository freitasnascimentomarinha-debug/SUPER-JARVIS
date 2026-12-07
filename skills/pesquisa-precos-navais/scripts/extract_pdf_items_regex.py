"""
Extrai itens preços de PDFs longos exportados no padrão "MODELO DE PROPOSTA"
(um bloco de várias linhas por item, com uma linha-resumo contendo
ITEM / Nº ESTOQUE / NOMENCLATURA / UF / QT / PRAZO / PREÇO UNIT / PREÇO TOTAL).

Pré-requisito: gerar o texto em modo layout primeiro:
    pdftotext -layout arquivo.pdf arquivo.txt

Uso:
    python3 extract_pdf_items_regex.py arquivo.txt saida.json
"""
import re
import json
import argparse

# Ajuste as unidades aceitas (UN, PR, CX, KG, MT, M, L, ...) conforme o padrão
# de planilha usado pelo órgão.
PATTERN = re.compile(
    r'^\s*(\d+)\s+(\S+)\s+(.+?)\s{2,}(UN|PR|CX|KG|MT|M|L)\s+(\d+)\s+(\d+|\*)\s+'
    r'R\$\s*([\d\.,]+)\s+R\$\s*([\d\.,]+)\s*$'
)


def br_to_float(x: str) -> float:
    return float(x.replace('.', '').replace(',', '.'))


def extract(txt_path: str):
    with open(txt_path, encoding='utf-8') as f:
        lines = f.readlines()

    found = []
    for ln in lines:
        m = PATTERN.match(ln)
        if not m:
            continue
        item, estoque, nome, uf, qt, prazo, unit, total = m.groups()
        found.append({
            'item': int(item),
            'estoque': estoque,
            'nomenclatura': nome.strip(),
            'uf': uf,
            'qtde': int(qt),
            'prazo': None if prazo == '*' else prazo,
            'valor_unitario': br_to_float(unit),
            'valor_total': br_to_float(total),
        })
    return found


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('txt_path', help='Saída de `pdftotext -layout`')
    ap.add_argument('out_json')
    args = ap.parse_args()
    items = extract(args.txt_path)
    with open(args.out_json, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
    print(f'{len(items)} itens extraídos -> {args.out_json}')
    print('Confira: itens onde valor_unitario * qtde diverge muito de valor_total podem indicar erro do fornecedor.')
