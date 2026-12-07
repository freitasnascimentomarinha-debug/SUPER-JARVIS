"""
Calcula as métricas de cobertura de itens e gera os dois gráficos de pizza
padrão do relatório: (1) cobertura de orçamentos por item, (2) itens orçados
por fornecedor.

Uso:
    python3 compute_metrics_and_charts.py --quotes quotes.json \
        --tabela-mestre tabela_mestre.json --out-dir ./graficos
"""
import json
import argparse
from collections import defaultdict

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def main(quotes_path, tabela_path, out_dir, processo):
    quotes = json.load(open(quotes_path, encoding='utf-8'))
    tabela = json.load(open(tabela_path, encoding='utf-8'))
    tabela = {int(k): v for k, v in tabela.items()}

    by_item = defaultdict(list)
    for q in quotes:
        by_item[int(q['item'])].append(q)

    total_items = len(tabela)
    zero = sum(1 for i in tabela if len(by_item.get(i, [])) == 0)
    um = sum(1 for i in tabela if len(by_item.get(i, [])) == 1)
    dois = sum(1 for i in tabela if len(by_item.get(i, [])) == 2)
    tres_mais = sum(1 for i in tabela if len(by_item.get(i, [])) >= 3)

    print(f"Total de itens no processo: {total_items}")
    print(f"0 orçamentos: {zero} ({100*zero/total_items:.1f}%)")
    print(f"1 orçamento: {um} ({100*um/total_items:.1f}%)")
    print(f"2 orçamentos: {dois} ({100*dois/total_items:.1f}%)")
    print(f"3+ orçamentos: {tres_mais} ({100*tres_mais/total_items:.1f}%)")

    outliers = 0
    for item, qs in by_item.items():
        vals = [q['valor_unitario'] for q in qs]
        if len(vals) > 1 and max(vals) >= 3 * min(vals):
            outliers += 1
    print(f"Itens com divergência de preço >=3x entre fornecedores: {outliers}")

    fornecedores = sorted(set(q['fornecedor'] for q in quotes))
    contagem_fornecedor = {f: sum(1 for q in quotes if q['fornecedor'] == f) for f in fornecedores}
    print("Itens por fornecedor:", contagem_fornecedor)

    import os
    os.makedirs(out_dir, exist_ok=True)

    # Gráfico 1: cobertura
    labels, sizes, colors = [], [], []
    palette = {'0': '#D9534F', '1': '#F0AD4E', '2': '#5CB85C', '3+': '#337AB7'}
    for lbl, val in [('Sem orçamento (0)', zero), ('1 orçamento', um), ('2 orçamentos', dois), ('3+ orçamentos', tres_mais)]:
        if val > 0:
            labels.append(lbl)
            sizes.append(val)
    colors = ['#D9534F', '#F0AD4E', '#5CB85C', '#337AB7'][:len(labels)]
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.pie(sizes, labels=labels, autopct=lambda p: f'{p:.1f}%\n({int(round(p*total_items/100))})',
           colors=colors, startangle=90, textprops={'fontsize': 10})
    ax.set_title(f'Cobertura de Orçamentos por Item — {processo}\n({total_items} itens no processo)',
                 fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig(f'{out_dir}/grafico_cobertura.png', dpi=150)
    plt.close(fig)

    # Gráfico 2: itens por fornecedor
    forn_sorted = sorted(contagem_fornecedor.items(), key=lambda x: -x[1])
    labels2 = [f"{f.split()[0].title()}\n({n} itens)" for f, n in forn_sorted]
    sizes2 = [n for _, n in forn_sorted]
    palette2 = ['#4A7DB5', '#5CB85C', '#F0AD4E', '#9B59B6', '#D9534F', '#1ABC9C', '#E67E22']
    fig2, ax2 = plt.subplots(figsize=(6, 5))
    ax2.pie(sizes2, labels=labels2, autopct='%1.0f%%', colors=palette2[:len(sizes2)],
            startangle=90, textprops={'fontsize': 9})
    ax2.set_title('Itens Orçados por Fornecedor', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig(f'{out_dir}/grafico_fornecedores.png', dpi=150)
    plt.close(fig2)

    print(f"Gráficos salvos em: {out_dir}/grafico_cobertura.png e {out_dir}/grafico_fornecedores.png")


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--quotes', required=True)
    ap.add_argument('--tabela-mestre', required=True)
    ap.add_argument('--out-dir', default='./graficos')
    ap.add_argument('--processo', default='')
    args = ap.parse_args()
    main(args.quotes, args.tabela_mestre, args.out_dir, args.processo)
