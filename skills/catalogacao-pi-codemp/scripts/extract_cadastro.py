"""
Extrai o cadastro de empresas por item (RAZÃO SOCIAL / EMAIL / CÓDIGO DO FORNECEDOR / REFERÊNCIA)
da aba do modelo de proposta do processo de cotação do órgão. A aba é localizada
pelo cabeçalho estrutural (ITEM | NÚMERO DE ESTOQUE | ... | NOMENCLATURA), com
"Aba2 MODELO DE PROPOSTA" como fallback para versões do modelo que preservam o nome.

Uso:
    python3 extract_cadastro.py <modelo_em_branco.xlsx> <saida_cadastro.json>
"""
import openpyxl, json, sys
TPL=sys.argv[1]
wb=openpyxl.load_workbook(TPL, data_only=True, read_only=True)

def _norm_header(value):
    if value is None:
        return ''
    return ' '.join(str(value).strip().upper().split())

def _find_model_sheet(workbook):
    # Exportações que contêm somente a aba do modelo podem renomeá-la para Plan1/Plan2/Plan3.
    # Por isso, primeiro procuramos a planilha pelo cabeçalho estrutural da aba do modelo.
    required = {'ITEM', 'NÚMERO DE ESTOQUE', 'NOMENCLATURA'}
    for sheet in workbook.worksheets:
        for row in sheet.iter_rows(min_row=1, max_row=60, values_only=True):
            headers = {_norm_header(v) for v in row if v is not None}
            if required.issubset(headers):
                return sheet, row

    # Compatibilidade com o modelo original, caso o cabeçalho não seja detectado.
    if 'MODELO DE PROPOSTA' in workbook.sheetnames:
        ws = workbook['MODELO DE PROPOSTA']
        return ws, None

    raise KeyError(
        'Não foi encontrada a aba do MODELO DE PROPOSTA: ' \
        'procurei pelo cabeçalho ITEM | NÚMERO DE ESTOQUE | ... | NOMENCLATURA '
        'e também pelo nome fixo "MODELO DE PROPOSTA".'
    )

ws, header = _find_model_sheet(wb)
if header is not None:
    # Reencontra a linha do cabeçalho para iniciar a leitura imediatamente abaixo dela.
    header_row = next(
        i for i, row in enumerate(ws.iter_rows(min_row=1, max_row=60, values_only=True), start=1)
        if tuple(row) == tuple(header)
    )
else:
    header_row = 23
rows=list(ws.iter_rows(min_row=header_row + 1, values_only=True))
cad={}; cur=None; in_block=False
for row in rows:
    a=row[0]; b=row[1]; c=row[2]; e=row[5]; cod=row[8]; ref=row[9]
    if a not in (None,'') and str(a).strip().isdigit():
        cur=int(str(a).strip()); cad.setdefault(cur,{'item':cur,'n_estoque':str(b).strip() if b else '',
            'descricao':str(row[3]).strip() if row[3] else '','empresas':[]}); in_block=False; continue
    if c and str(c).strip().upper()=='RAZÃO SOCIAL' and cod and str(cod).strip().upper() in ('CÓDIGO DO FORNECEDOR', 'CÓDIGO'):
        in_block=True; continue
    if in_block:
        if b and str(b).strip().upper()=='MARCA': in_block=False; continue
        if c and str(c).strip():
            cad[cur]['empresas'].append(dict(
                razao_social=str(c).strip(),
                email=str(e).strip() if e else '',
                codigo_fornecedor=str(cod).strip() if cod else '',
                referencia=str(ref).strip() if ref else ''))
        else:
            in_block=False
json.dump([cad[k] for k in sorted(cad)], open(sys.argv[2],'w'), ensure_ascii=False, indent=1)
tot=sum(len(v['empresas']) for v in cad.values())
sem=[k for k,v in cad.items() if not v['empresas']]
print('itens:',len(cad),'| registros empresa-item:',tot,'| itens sem empresa cadastrada:',len(sem))
emp={}
for v in cad.values():
    for e in v['empresas']:
        emp.setdefault((e['codigo_fornecedor'],e['razao_social']),0)
        emp[(e['codigo_fornecedor'],e['razao_social'])]+=1
print('empresas distintas (codigo+razao):',len(emp))
for k,n in sorted(emp.items(), key=lambda x:-x[1])[:25]: print(f'  {n:4d}  {k[0]:8s} {k[1][:55]}')
