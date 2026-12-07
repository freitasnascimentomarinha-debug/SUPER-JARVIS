"""
Gera o Mapa Comparativo de Preços (.xlsx) a partir de um quotes.json e de uma
tabela mestre (item -> nomenclatura).

quotes.json: lista de objetos, cada um com pelo menos:
  item (int), fornecedor (str), qtde (num), valor_unitario (num),
  valor_total (num, opcional), prazo (str, opcional), pi (str, opcional),
  fonte_extracao (str, opcional), origem_arquivo (str, opcional)

tabela_mestre.json: objeto {"1": "ROLAMENTO ESFERA ANULAR", "2": "JUNTA", ...}
  (pode ser gerado a partir do .xlsx do usuário com openpyxl)

Uso:
    python3 build_mapa_comparativo.py --quotes quotes.json \
        --tabela-mestre tabela_mestre.json --out Mapa_Comparativo.xlsx
"""
import json
import argparse
from collections import defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

FONT = 'Arial'
HEADER_FILL = PatternFill('solid', fgColor='1F4E78')
HEADER_FONT = Font(name=FONT, bold=True, color='FFFFFF', size=10)
TITLE_FONT = Font(name=FONT, bold=True, size=14, color='1F4E78')
SUB_FONT = Font(name=FONT, size=10, italic=True, color='555555')
LOWEST_FILL = PatternFill('solid', fgColor='C6EFCE')
LOWEST_FONT = Font(name=FONT, color='006100', bold=True)
OUTLIER_FILL = PatternFill('solid', fgColor='FFC7CE')
OUTLIER_FONT = Font(name=FONT, color='9C0006')
THIN = Side(style='thin', color='BFBFBF')
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
NORMAL = Font(name=FONT, size=10)
OUTLIER_RATIO = 3  # preço >= 3x o menor preço do item é sinalizado como outlier


def build(quotes_path, tabela_path, out_path, processo_titulo):
    quotes = json.load(open(quotes_path, encoding='utf-8'))
    tabela = json.load(open(tabela_path, encoding='utf-8'))
    tabela = {int(k): v for k, v in tabela.items()}

    by_item = defaultdict(list)
    for q in quotes:
        by_item[int(q['item'])].append(q)

    fornecedores = sorted(set(q['fornecedor'] for q in quotes))

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # ============ ABA CONSOLIDADO ============
    ws = wb.create_sheet('Consolidado')
    ws['A1'] = f'MAPA COMPARATIVO DE PREÇOS — {processo_titulo}'
    ws['A1'].font = TITLE_FONT
    ws.merge_cells('A1:F1')

    headers = ['Item', 'Código (PI/NSN)', 'Nomenclatura', 'Qtde'] + fornecedores + \
        ['Menor Preço (R$)', 'Fornecedor Vencedor', 'Nº Orçamentos', 'Observação']
    start_row = 4
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=start_row, column=j, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[start_row].height = 34

    row = start_row + 1
    items_com_orcamento = sorted([i for i in set(list(tabela.keys()) + list(by_item.keys())) if by_item.get(i)])

    for item in items_com_orcamento:
        qs = by_item.get(item, [])
        ws.cell(row=row, column=1, value=item).border = BORDER
        pi_val = next((q.get('pi') for q in qs if q.get('pi')), '')
        ws.cell(row=row, column=2, value=pi_val).border = BORDER
        ws.cell(row=row, column=3, value=tabela.get(item, qs[0].get('nomenclatura', ''))).border = BORDER
        ws.cell(row=row, column=4, value=qs[0]['qtde'] if qs else '').border = BORDER

        fornecedor_cols = {}
        for j, forn in enumerate(fornecedores, start=5):
            match = next((q for q in qs if q['fornecedor'] == forn), None)
            cell = ws.cell(row=row, column=j)
            if match:
                cell.value = match['valor_unitario']
                cell.number_format = 'R$ #,##0.00'
                fornecedor_cols[forn] = j
            cell.border = BORDER
            cell.font = NORMAL

        ncols = 4 + len(fornecedores)
        col_letters = [get_column_letter(5 + k) for k in range(len(fornecedores))]
        rng = f"{col_letters[0]}{row}:{col_letters[-1]}{row}"
        menor_col, venc_col, n_orc_col, obs_col = ncols + 1, ncols + 2, ncols + 3, ncols + 4

        menor_cell = ws.cell(row=row, column=menor_col, value=f"=IFERROR(MIN({rng}),\"\")")
        menor_cell.number_format = 'R$ #,##0.00'
        menor_cell.border = BORDER
        menor_cell.font = Font(name=FONT, bold=True)

        header_rng = f"{col_letters[0]}${start_row}:{col_letters[-1]}${start_row}"
        venc_formula = f"=IFERROR(INDEX({header_rng},MATCH({get_column_letter(menor_col)}{row},{rng},0)),\"\")"
        ws.cell(row=row, column=venc_col, value=venc_formula).border = BORDER

        n_orc_cell = ws.cell(row=row, column=n_orc_col, value=f"=COUNT({rng})")
        n_orc_cell.border = BORDER
        n_orc_cell.alignment = Alignment(horizontal='center')

        obs = 'Preço único — sem concorrência' if len(qs) == 1 else ''
        ws.cell(row=row, column=obs_col, value=obs).border = BORDER

        vals = [(fornecedor_cols[forn], next(q for q in qs if q['fornecedor'] == forn)['valor_unitario'])
                for forn in fornecedor_cols]
        if vals:
            minv = min(v for _, v in vals)
            for colidx, v in vals:
                cell = ws.cell(row=row, column=colidx)
                if v == minv and len(vals) > 1:
                    cell.fill = LOWEST_FILL
                    cell.font = LOWEST_FONT
                if len(vals) > 1 and minv > 0 and v >= OUTLIER_RATIO * minv:
                    cell.fill = OUTLIER_FILL
                    cell.font = OUTLIER_FONT
        row += 1

    ws.column_dimensions['A'].width = 7
    ws.column_dimensions['B'].width = 16
    ws.column_dimensions['C'].width = 36
    ws.column_dimensions['D'].width = 8
    for k in range(len(fornecedores)):
        ws.column_dimensions[get_column_letter(5 + k)].width = 16
    ws.column_dimensions[get_column_letter(5 + len(fornecedores))].width = 14
    ws.column_dimensions[get_column_letter(6 + len(fornecedores))].width = 22
    ws.column_dimensions[get_column_letter(7 + len(fornecedores))].width = 12
    ws.column_dimensions[get_column_letter(8 + len(fornecedores))].width = 26
    ws.freeze_panes = 'E5'

    legend_row = row + 2
    ws.cell(row=legend_row, column=1, value='Legenda:').font = Font(name=FONT, bold=True, size=9)
    c = ws.cell(row=legend_row + 1, column=1, value='Menor preço do item')
    c.fill = LOWEST_FILL
    c.font = LOWEST_FONT
    c2 = ws.cell(row=legend_row + 2, column=1, value=f'Outlier (preço ≥ {OUTLIER_RATIO}x o menor preço do item)')
    c2.fill = OUTLIER_FILL
    c2.font = OUTLIER_FONT

    # ============ ABAS POR FORNECEDOR ============
    used_names = set()
    for forn in fornecedores:
        safe_name = forn[:28].replace('/', '-').strip()
        while safe_name in used_names:
            safe_name = (safe_name + '2')[:31]
        used_names.add(safe_name)
        wsf = wb.create_sheet(safe_name)
        wsf['A1'] = f'Orçamento — {forn}'
        wsf['A1'].font = TITLE_FONT
        wsf.merge_cells('A1:F1')
        fh = ['Item', 'Código (PI/NSN)', 'Nomenclatura', 'Qtde', 'Valor Unitário (R$)',
              'Valor Total (R$)', 'Prazo de Entrega', 'Fonte de Extração']
        for j, h in enumerate(fh, start=1):
            c = wsf.cell(row=3, column=j, value=h)
            c.font = HEADER_FONT
            c.fill = HEADER_FILL
            c.border = BORDER
            c.alignment = Alignment(horizontal='center', wrap_text=True)
        wsf.row_dimensions[3].height = 28
        r = 4
        forn_quotes = sorted([q for q in quotes if q['fornecedor'] == forn], key=lambda x: int(x['item']))
        for q in forn_quotes:
            wsf.cell(row=r, column=1, value=int(q['item'])).border = BORDER
            wsf.cell(row=r, column=2, value=q.get('pi', '')).border = BORDER
            wsf.cell(row=r, column=3, value=tabela.get(int(q['item']), '')).border = BORDER
            wsf.cell(row=r, column=4, value=q['qtde']).border = BORDER
            cu = wsf.cell(row=r, column=5, value=q['valor_unitario'])
            cu.number_format = 'R$ #,##0.00'
            cu.border = BORDER
            total = q.get('valor_total') or (q['valor_unitario'] * q['qtde'])
            ct = wsf.cell(row=r, column=6, value=total)
            ct.number_format = 'R$ #,##0.00'
            ct.border = BORDER
            wsf.cell(row=r, column=7, value=q.get('prazo') or '-').border = BORDER
            wsf.cell(row=r, column=8, value=q.get('fonte_extracao', '')).border = BORDER
            r += 1
        total_row = r + 1
        wsf.cell(row=total_row, column=3, value='TOTAL GERAL').font = Font(name=FONT, bold=True)
        tot_cell = wsf.cell(row=total_row, column=6, value=f"=SUM(F4:F{r - 1})")
        tot_cell.number_format = 'R$ #,##0.00'
        tot_cell.font = Font(name=FONT, bold=True)
        wsf.column_dimensions['A'].width = 7
        wsf.column_dimensions['B'].width = 16
        wsf.column_dimensions['C'].width = 36
        wsf.column_dimensions['D'].width = 8
        wsf.column_dimensions['E'].width = 16
        wsf.column_dimensions['F'].width = 16
        wsf.column_dimensions['G'].width = 14
        wsf.column_dimensions['H'].width = 16
        wsf.freeze_panes = 'A4'

    # ============ ABA REVISAR CASAMENTOS ============
    wsr = wb.create_sheet('Revisar Casamentos')
    wsr['A1'] = 'Itens para Revisão Manual — Casamento Item x Descrição'
    wsr['A1'].font = TITLE_FONT
    wsr.merge_cells('A1:F1')
    wsr['A2'] = ('Casos em que a extração exige conferência: nomenclatura divergente '
                 'da tabela mestre, código ausente, ou preço muito distante da mediana.')
    wsr['A2'].font = SUB_FONT
    rh = ['Item', 'Nomenclatura (Tabela Mestre)', 'Fornecedor', 'Nomenclatura Extraída (Origem)', 'Motivo da Revisão']
    for j, h in enumerate(rh, start=1):
        c = wsr.cell(row=4, column=j, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.border = BORDER
        c.alignment = Alignment(horizontal='center', wrap_text=True)
    r = 5
    for item in items_com_orcamento:
        qs = by_item.get(item, [])
        vals = [q['valor_unitario'] for q in qs]
        if len(vals) > 1 and max(vals) >= OUTLIER_RATIO * min(vals):
            for q in qs:
                wsr.cell(row=r, column=1, value=item).border = BORDER
                wsr.cell(row=r, column=2, value=tabela.get(item, '')).border = BORDER
                wsr.cell(row=r, column=3, value=q['fornecedor']).border = BORDER
                wsr.cell(row=r, column=4, value=q.get('nomenclatura', tabela.get(item, ''))).border = BORDER
                wsr.cell(row=r, column=5,
                         value=f'Divergência de preço ≥{OUTLIER_RATIO}x entre fornecedores — conferir especificação/item').border = BORDER
                r += 1
    wsr.column_dimensions['A'].width = 7
    wsr.column_dimensions['B'].width = 32
    wsr.column_dimensions['C'].width = 32
    wsr.column_dimensions['D'].width = 32
    wsr.column_dimensions['E'].width = 50

    wb.save(out_path)
    print(f'Mapa comparativo salvo em: {out_path}')
    print('Lembrete: rode o recalc.py da skill de planilhas antes de entregar:')
    print(f'  python3 <script de recálculo da skill de planilhas> {out_path}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--quotes', required=True)
    ap.add_argument('--tabela-mestre', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--processo', default='', help='Título do processo para o cabeçalho (ex: PE-00000/AAAA)')
    args = ap.parse_args()
    build(args.quotes, args.tabela_mestre, args.out, args.processo)
