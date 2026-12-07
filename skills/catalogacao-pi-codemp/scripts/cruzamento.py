"""
Cruza o cadastro de empresas por item (código do fornecedor) com as propostas efetivamente
apresentadas, e classifica a situação final de cada item.

Uso:
    python3 cruzamento.py <cadastro.json> <quotes.json> <map_fornecedor_codigo.json> <saida_cruzamento.json>

map_fornecedor_codigo.json: {"NOME DO FORNECEDOR EM quotes.json": "CÓDIGO DO FORNECEDOR" | null}
  null = empresa apresentou proposta sem código cadastrado no processo.
  Este mapa é montado A MÃO e conferido pelo usuário — nunca por similaridade
  automática de razão social. Ver references/mapeamento_fornecedores.md.
"""
import json, sys
from collections import defaultdict

cad={c['item']:c for c in json.load(open(sys.argv[1]))}
quotes=json.load(open(sys.argv[2]))
MAP=json.load(open(sys.argv[3]))

forn_item=defaultdict(list)
for q in quotes:
    forn_item[q['item']].append(q)

linhas=[]
for it in sorted(cad):
    c=cad[it]
    cadastradas=[(e['codigo_fornecedor'],e['razao_social']) for e in c['empresas']]
    cad_uniq=[]
    for k in cadastradas:
        if k not in cad_uniq: cad_uniq.append(k)
    cad_cods={k[0] for k in cad_uniq}
    qs=forn_item.get(it,[])
    forneceu=[]
    for q in qs:
        cod=MAP.get(q['fornecedor'])
        if (cod,q['fornecedor']) not in forneceu: forneceu.append((cod,q['fornecedor']))
    forn_cods={f[0] for f in forneceu if f[0]}
    forn_cad=forn_cods & cad_cods
    cad_nao_forn=[k for k in cad_uniq if k[0] not in forn_cods]
    forn_sem_cad=[f for f in forneceu if (f[0] is None) or (f[0] not in cad_cods)]

    if not cad_uniq:
        sit='SEM EMPRESA CADASTRADA' + (' — atendido por fornecedor não cadastrado' if forneceu else ' — e sem proposta')
    elif not forneceu:
        sit='NENHUMA CADASTRADA FORNECEU — item sem proposta'
    elif not forn_cad:
        sit='NENHUMA CADASTRADA FORNECEU — atendido somente por fornecedor não cadastrado'
    elif cad_nao_forn:
        sit='COBERTURA PARCIAL — parte das cadastradas forneceu'
        if forn_sem_cad: sit+=' + fornecedor não cadastrado'
    elif forn_sem_cad:
        sit='COBERTURA TOTAL das cadastradas + fornecedor não cadastrado'
    else:
        sit='COBERTURA TOTAL — todas as cadastradas forneceram'

    linhas.append(dict(item=it, n_estoque=c['n_estoque'], descricao=c['descricao'],
        n_cad=len(cad_uniq),
        cadastradas='; '.join(f'{n} ({k})' for k,n in cad_uniq) or '—',
        forneceram='; '.join(f'{n} ({k or "SEM CÓDIGO"})' for k,n in forneceu) or '—',
        cad_nao_forneceram='; '.join(f'{n} ({k})' for k,n in cad_nao_forn) or '—',
        forn_sem_cadastro='; '.join(f'{n}' for k,n in forn_sem_cad) or '—',
        situacao=sit))

json.dump(linhas, open(sys.argv[4],'w'), ensure_ascii=False, indent=1)
from collections import Counter
print('itens analisados:',len(linhas))
for k,v in Counter(l['situacao'] for l in linhas).most_common(): print(f'  {v:5d}  {k}')
