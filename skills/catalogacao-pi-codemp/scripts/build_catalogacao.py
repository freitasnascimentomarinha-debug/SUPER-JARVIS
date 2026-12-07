"""
Gera o Relatório de Catalogação (.xlsx) com 8 abas a partir do cadastro,
das cotações e do cruzamento já calculado.

Uso:
    python3 build_catalogacao.py <cadastro.json> <quotes.json> <map.json> <cruzamento.json> <saida.xlsx> <processo>
"""
import json, sys
from collections import defaultdict, Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

F='Arial'
HF=PatternFill('solid',fgColor='1F4E78'); HFONT=Font(name=F,bold=True,color='FFFFFF',size=10)
TITLE=Font(name=F,bold=True,size=14,color='1F4E78'); SUB=Font(name=F,size=9,italic=True,color='555555')
N=Font(name=F,size=10); B=Font(name=F,size=10,bold=True)
THIN=Side(style='thin',color='BFBFBF'); BD=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)
OK=PatternFill('solid',fgColor='C6EFCE'); WARN=PatternFill('solid',fgColor='FFEB9C'); BAD=PatternFill('solid',fgColor='FFC7CE')
GREY=PatternFill('solid',fgColor='EDEDED')

cad={c['item']:c for c in json.load(open(sys.argv[1]))}
quotes=json.load(open(sys.argv[2]))
MAP=json.load(open(sys.argv[3]))
cruz=json.load(open(sys.argv[4]))
OUT=sys.argv[5]
PROC=sys.argv[6] if len(sys.argv)>6 else ''
TOTAL=len(cruz)

def hdr(ws,row,headers,widths):
    for j,h in enumerate(headers,1):
        c=ws.cell(row=row,column=j,value=h); c.font=HFONT; c.fill=HF; c.border=BD
        c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    ws.row_dimensions[row].height=32
    for j,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(j)].width=w

wb=openpyxl.Workbook(); wb.remove(wb.active)

# ---------- RESUMO ----------
ws=wb.create_sheet('Resumo')
ws['A1']='RELATÓRIO DE CATALOGAÇÃO — ITENS x EMPRESAS CADASTRADAS'
ws['A1'].font=TITLE; ws.merge_cells('A1:D1')
ws['A2']=f'Processo {PROC} — cruzamento entre o cadastro de empresas por item (aba do modelo de proposta) e as propostas efetivamente apresentadas.'
ws['A2'].font=SUB
sit=Counter(l['situacao'] for l in cruz)
r=4
ws.cell(row=r,column=1,value='NÚMEROS GERAIS').font=B; r+=1
emp_all=defaultdict(set)
for it,c in cad.items():
    for e in c['empresas']: emp_all[e['codigo_fornecedor']].add(it)
cot_por_cod=defaultdict(set)
for q in quotes: cot_por_cod[MAP.get(q['fornecedor'])].add(q['item'])
cods_cotaram={k for k in cot_por_cod if k}
sem_codigo={q['fornecedor'] for q in quotes if not MAP.get(q['fornecedor'])}
gerais=[('Itens analisados no Modelo de Proposta',TOTAL),
 ('Registros de cadastro empresa x item (código do fornecedor)',sum(len(c['empresas']) for c in cad.values())),
 ('Empresas distintas cadastradas (código do fornecedor)',len(emp_all)),
 ('Itens sem qualquer empresa cadastrada',sum(1 for l in cruz if l['n_cad']==0)),
 ('Empresas cadastradas que apresentaram proposta',len(cods_cotaram)),
 ('Empresas cadastradas ausentes da pesquisa',len(emp_all)-len(cods_cotaram)),
 ('Empresas que apresentaram proposta SEM CÓDIGO',len(sem_codigo)),
 ('Itens atendidos apenas por fornecedor não cadastrado',
    sum(1 for l in cruz if 'somente por fornecedor' in l['situacao'])),
 ('Itens sem qualquer proposta',sum(1 for l in cruz if l['forneceram']=='—'))]
for k,v in gerais:
    ws.cell(row=r,column=1,value=k).font=N; c=ws.cell(row=r,column=2,value=v); c.font=B; r+=1
r+=1
ws.cell(row=r,column=1,value='SITUAÇÃO FINAL DOS ITENS').font=B; r+=1
hdr(ws,r,['Situação','Itens','% do total'],[62,10,12]); r+=1
for k,v in sit.most_common():
    ws.cell(row=r,column=1,value=k).border=BD
    ws.cell(row=r,column=2,value=v).border=BD
    c=ws.cell(row=r,column=3,value=v/TOTAL); c.number_format='0,0%'; c.border=BD
    f = OK if k.startswith('COBERTURA TOTAL') else (WARN if k.startswith('COBERTURA PARCIAL') or 'somente por fornecedor' in k else BAD)
    for j in range(1,4): ws.cell(row=r,column=j).fill=f
    r+=1
r+=2
ws.cell(row=r,column=1,value='LEITURA').font=B; r+=1
for t in json.load(open('leitura.json')) if __import__('os').path.exists('leitura.json') else []:
    c=ws.cell(row=r,column=1,value='• '+t); c.font=N; c.alignment=Alignment(wrap_text=True,vertical='top'); r+=1
ws.column_dimensions['A'].width=62; ws.column_dimensions['B'].width=12; ws.column_dimensions['C'].width=12

# ---------- CATALOGAÇÃO POR ITEM ----------
ws=wb.create_sheet('Catalogação por Item')
ws['A1']='CATALOGAÇÃO POR ITEM — ITEM x CÓDIGO DO FORNECEDOR x PROPOSTA'; ws['A1'].font=TITLE
hdr(ws,3,['Item','Nº de estoque','Descrição do Item','Nº Emp. Cad.','Empresas Cadastradas (código)','Empresas que Forneceram',
          'Cadastradas que NÃO Forneceram','Forneceram SEM CÓDIGO','Situação Final'],
    [7,13,34,8,52,40,46,30,50])
r=4
for l in cruz:
    vals=[l['item'],l['n_estoque'],l['descricao'],l['n_cad'],l['cadastradas'],l['forneceram'],
          l['cad_nao_forneceram'],l['forn_sem_cadastro'],l['situacao']]
    for j,v in enumerate(vals,1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N
        c.alignment=Alignment(wrap_text=True,vertical='top')
    s=l['situacao']
    f = OK if s.startswith('COBERTURA TOTAL') else (WARN if (s.startswith('COBERTURA PARCIAL') or 'somente por fornecedor' in s) else (GREY if 'sem proposta' in s else BAD))
    ws.cell(row=r,column=9).fill=f
    r+=1
ws.freeze_panes='C4'
ws.auto_filter.ref=f'A3:I{r-1}'

# ---------- EMPRESAS CADASTRADAS ----------
emp=defaultdict(lambda: {'itens':set(),'razao':'','email':''})
for it,c in cad.items():
    for e in c['empresas']:
        emp[e['codigo_fornecedor']]['itens'].add(it); emp[e['codigo_fornecedor']]['razao']=e['razao_social']; emp[e['codigo_fornecedor']]['email']=e['email']
cot=defaultdict(set)
for q in quotes:
    cot[MAP.get(q['fornecedor'])].add(q['item'])
import os
MANIF=json.load(open('manifestacoes.json')) if os.path.exists('manifestacoes.json') else {}
for cod in cot: 
    if cod: MANIF.setdefault(cod,'Sim — apresentou proposta')
ws=wb.create_sheet('Empresas Cadastradas')
ws['A1']='EMPRESAS CADASTRADAS (CÓDIGO DO FORNECEDOR) x PARTICIPAÇÃO NA PESQUISA'; ws['A1'].font=TITLE
hdr(ws,3,['Código do fornecedor','Razão Social','E-mail do Cadastro','Itens Cadastrados','Itens Cotados','% Cotado','Manifestação no Lote','Situação'],
    [10,58,40,12,12,10,42,40])
r=4
for cod,d in sorted(emp.items(), key=lambda x:-len(x[1]['itens'])):
    n=len(d['itens']); nc=len(cot.get(cod,set()) & d['itens'])
    man=MANIF.get(cod,'Não se manifestou')
    if nc==n and n>0: sit='Cadastrada e cotou todos os seus itens'; f=OK
    elif nc>0: sit='Cadastrada e cotou parte dos seus itens'; f=WARN
    elif cod in MANIF: sit='Cadastrada, respondeu, mas não apresentou preço'; f=WARN
    else: sit='Cadastrada e ausente da pesquisa'; f=BAD
    for j,v in enumerate([cod,d['razao'],d['email'],n,nc,(nc/n if n else 0),man,sit],1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N; c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.cell(row=r,column=6).number_format='0,0%'
    ws.cell(row=r,column=8).fill=f
    r+=1
ws.freeze_panes='A4'; ws.auto_filter.ref=f'A3:H{r-1}'

# ---------- RESUMO: ITENS NÃO COTADOS POR EMPRESA ----------
# Uma linha por empresa cadastrada, com a lista compacta dos itens em que ela
# está cadastrada e NÃO apresentou proposta. Formato pedido: "EMPRESA: 1,3,40,102"
def lista_compacta(itens):
    return ','.join(str(i) for i in sorted(itens))

ws=wb.create_sheet('Itens Não Cotados por Empresa')
ws['A1']='RESUMO — EMPRESAS CADASTRADAS QUE NÃO COTARAM SEUS ITENS'; ws['A1'].font=TITLE
ws['A2']=('Para cada empresa com código, os itens em que ela consta do cadastro do item e não apresentou proposta. '
          'A coluna final traz a linha pronta para copiar e colar em ofício/despacho.')
ws['A2'].font=SUB
hdr(ws,4,['Código do fornecedor','Razão Social','Itens Cadastrados','Itens Cotados','Itens NÃO Cotados','% Não Cotado',
          'Itens não cotados (nº do item)','Linha resumida (copiar/colar)'],
    [10,50,12,12,12,11,70,80])
r=5
n_nao=0
for cod,d in sorted(emp.items(), key=lambda x:-len(x[1]['itens'] - cot.get(x[0],set()))):
    cotados_no_cad = cot.get(cod,set()) & d['itens']
    faltantes = d['itens'] - cotados_no_cad
    if not faltantes: continue
    n=len(d['itens'])
    rotulo = d['razao'] or '(sem razão social no cadastro)'
    codlabel = cod if cod else '(sem código)'
    linha = f"{rotulo} ({codlabel}): {lista_compacta(faltantes)}"
    vals=[codlabel,rotulo,n,len(cotados_no_cad),len(faltantes),len(faltantes)/n if n else 0,
          lista_compacta(faltantes),linha]
    for j,v in enumerate(vals,1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N
        c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.cell(row=r,column=6).number_format='0,0%'
    ws.cell(row=r,column=5).fill = BAD if len(cotados_no_cad)==0 else WARN
    r+=1; n_nao+=1
ws.freeze_panes='C5'; ws.auto_filter.ref=f'A4:H{r-1}'
print('empresas com itens cadastrados não cotados:',n_nao)

# ---------- RESUMO: COTADOS SEM CATALOGAÇÃO ----------
# Uma linha por fornecedor, com a lista compacta dos itens que ele cotou sem
# constar do cadastro daquele item (inclui quem não tem código em item nenhum).
cad_cods_por_item={it:{e['codigo_fornecedor'] for e in c['empresas']} for it,c in cad.items()}
por_forn=defaultdict(lambda: {'nomes':set(),'cotados':set(),'sem_cat':set(),'orfaos':set()})
for q in quotes:
    cod=MAP.get(q['fornecedor'])
    chave=cod if cod else f"__SEM_CODIGO__{q['fornecedor']}"
    d=por_forn[chave]
    d['nomes'].add(q['fornecedor']); d['cotados'].add(q['item'])
    cods_item=cad_cods_por_item.get(q['item'],set())
    if (not cod) or (cod not in cods_item):
        d['sem_cat'].add(q['item'])
        if not cods_item: d['orfaos'].add(q['item'])

ws=wb.create_sheet('Cotados sem Catalogação')
ws['A1']='RESUMO — ITENS COTADOS SEM CATALOGAÇÃO DA EMPRESA NO ITEM'; ws['A1'].font=TITLE
ws['A2']=('Para cada fornecedor, os itens que ele efetivamente cotou sem constar do cadastro daquele item. '
          'É a lista de candidatos a inclusão cadastral no sistema de cadastro de material: o mercado fornece, o cadastro não registra.')
ws['A2'].font=SUB
hdr(ws,4,['Código do fornecedor','Fornecedor (nome na proposta)','Itens Cotados','Itens sem catalogação','% sem catalogação',
          'Destes, em itens sem qualquer cadastro','Itens cotados sem catalogação (nº do item)','Linha resumida (copiar/colar)'],
    [10,46,12,14,12,16,70,80])
r=5
n_sc=0
for chave,d in sorted(por_forn.items(), key=lambda x:-len(x[1]['sem_cat'])):
    if not d['sem_cat']: continue
    cod = '' if chave.startswith('__SEM_CODIGO__') else chave
    nome=' / '.join(sorted(d['nomes']))
    codlabel = cod if cod else 'SEM CÓDIGO'
    linha = f"{nome} ({codlabel}): {lista_compacta(d['sem_cat'])}"
    vals=[codlabel,nome,len(d['cotados']),len(d['sem_cat']),
          len(d['sem_cat'])/len(d['cotados']) if d['cotados'] else 0,
          len(d['orfaos']),lista_compacta(d['sem_cat']),linha]
    for j,v in enumerate(vals,1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N
        c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.cell(row=r,column=5).number_format='0,0%'
    ws.cell(row=r,column=4).fill = BAD if not cod else WARN
    r+=1; n_sc+=1
ws.freeze_panes='C5'; ws.auto_filter.ref=f'A4:H{r-1}'
print('fornecedores com itens cotados sem catalogação:',n_sc)

# ---------- FORNECEDORES SEM CÓDIGO ----------
ws=wb.create_sheet('Fornecedores sem Código')
ws['A1']='EMPRESAS QUE FORNECERAM SEM CÓDIGO CADASTRADO NO ITEM'; ws['A1'].font=TITLE
ws['A2']=('Relação dos itens em que a empresa apresentou proposta sem constar do cadastro do item. '
          'Base para atualização cadastral do material no sistema de cadastro de material.')
ws['A2'].font=SUB
hdr(ws,4,['Item','Nº de estoque','Descrição','Fornecedor sem cadastro no item','Valor Unitário (R$)','Empresas cadastradas no item (código)'],
    [7,13,34,42,16,58])
r=5
for l in cruz:
    if l['forn_sem_cadastro']=='—': continue
    for q in quotes:
        if q['item']!=l['item']: continue
        cod=MAP.get(q['fornecedor'])
        cods=[e['codigo_fornecedor'] for e in cad[l['item']]['empresas']]
        if cod and cod in cods: continue
        for j,v in enumerate([l['item'],l['n_estoque'],l['descricao'],q['fornecedor'],q['valor_unitario'],l['cadastradas']],1):
            c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N; c.alignment=Alignment(wrap_text=True,vertical='top')
        ws.cell(row=r,column=5).number_format='R$ #,##0.00'
        r+=1
ws.freeze_panes='A5'; ws.auto_filter.ref=f'A4:F{r-1}'
print('linhas fornecedores sem código:',r-5)

# ---------- ITENS SEM PROPOSTA ----------
ws=wb.create_sheet('Itens Cadastrados sem Proposta')
ws['A1']='ITENS COM EMPRESA CADASTRADA E NENHUMA PROPOSTA RECEBIDA'; ws['A1'].font=TITLE
ws['A2']='Empresas com código no item que não responderam — base para consulta dirigida na próxima rodada.'
ws['A2'].font=SUB
hdr(ws,4,['Item','Nº de estoque','Descrição','Nº Emp. Cadastradas','Empresas cadastradas que não forneceram (código)'],[7,13,36,12,86])
r=5
n=0
for l in cruz:
    if l['situacao']!='NENHUMA CADASTRADA FORNECEU — item sem proposta': continue
    for j,v in enumerate([l['item'],l['n_estoque'],l['descricao'],l['n_cad'],l['cad_nao_forneceram']],1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N; c.alignment=Alignment(wrap_text=True,vertical='top')
    r+=1; n+=1
ws.freeze_panes='A5'; ws.auto_filter.ref=f'A4:E{r-1}'
print('itens cadastrados sem proposta:',n)

# ---------- ITENS SEM CADASTRO ----------
ws=wb.create_sheet('Itens sem Empresa Cadastrada')
ws['A1']='ITENS SEM QUALQUER EMPRESA CADASTRADA (SEM CÓDIGO)'; ws['A1'].font=TITLE
hdr(ws,3,['Item','Nº de estoque','Descrição','Houve proposta?'],[7,14,50,24])
r=4
for l in cruz:
    if l['n_cad']>0: continue
    for j,v in enumerate([l['item'],l['n_estoque'],l['descricao'],'Sim' if l['forneceram']!='—' else 'Não'],1):
        c=ws.cell(row=r,column=j,value=v); c.border=BD; c.font=N
    r+=1

wb.save(OUT)
print('salvo')
