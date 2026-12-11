#!/usr/bin/env python3
"""Lista (ou limpa) os trechos em vermelho de documentos .docx gerados pela skill.

Convenção dos modelos: texto em vermelho (C00000) = campo a preencher/confirmar pela OM.

Uso:
  python3 campos_vermelhos.py arquivo1.docx [arquivo2.docx ...]          # lista o que falta
  python3 campos_vermelhos.py --limpar entrada.docx saida.docx           # pinta tudo de preto (versão final)

Antes de enviar à DCTIM, rode a listagem: nada em vermelho deve sobrar sem decisão.
"""
import html, re, sys, zipfile

RED = re.compile(r'<w:color w:val="(?:C00000|FF0000|c00000|ff0000)"\s*/>')

def red_runs(xml):
    out = []
    for run in re.findall(r'<w:r\b[^>]*>.*?</w:r>', xml, flags=re.S):
        if RED.search(run):
            t = ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', run, flags=re.S))
            if t.strip():
                out.append(html.unescape(t))
    return out

def listar(path):
    with zipfile.ZipFile(path) as z:
        partes = [n for n in z.namelist() if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n)]
        achados = []
        for n in partes:
            achados += red_runs(z.read(n).decode('utf8'))
    print(f'\n{path}: {len(achados)} trecho(s) em vermelho')
    for t in achados:
        print('  -', t)
    return len(achados)

def limpar(src, dst):
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if item.filename.startswith('word/') and item.filename.endswith('.xml'):
                data = RED.sub('', data.decode('utf8')).encode('utf8')
            zo.writestr(item, data)
    print(f'{dst}: vermelho removido (confira se todos os campos foram preenchidos)')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(1)
    if a[0] == '--limpar':
        limpar(a[1], a[2])
    else:
        total = sum(listar(p) for p in a)
        sys.exit(1 if total else 0)
