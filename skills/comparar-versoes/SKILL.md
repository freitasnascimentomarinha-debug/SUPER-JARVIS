---
name: "comparar-versoes"
description: "Compara a versão antiga e a nova de um documento (DOCX/PDF) e entrega dois PDFs: o documento com controle de alterações (azul incluído, vermelho tachado retirado) e o resumo do que mudou e onde."
---

# Comparar versões – controle de alterações em PDF

Skill complementar à de revisão de documentos. A revisão **revê** o documento e propõe mudanças; esta skill **não revisa nada**: só pega **dois arquivos** – a versão **antiga** (sem alteração) e a versão **nova** (com as alterações já feitas) – e mostra, em PDF, exatamente o que mudou.

Use sempre que o usuário mandar duas versões do mesmo documento e pedir "controle de alterações", "comparar versões", "o que mudou", "marcar as alterações", "mostrar o que foi incluído e retirado", ou quando quiser registrar para o aprovador/assinante as mudanças feitas entre a minuta e a versão final (anexos, ofícios, portarias, relatórios, termos de referência, editais etc.).

**Entrega: dois PDFs separados** (padrão, pedido do usuário):
1. `<nome>_comparado.pdf` – o documento **novo inteiro, com a formatação do documento novo** (fonte, negrito, centralização, recuos, tabelas, brasão, blocos de assinatura, anexos em página própria), com o que foi **incluído em azul** (`0070C0`) e o que foi **retirado em vermelho tachado** (`C00000`), na posição em que estava; **sem** a página de resumo;
2. `<nome>_resumo_alteracoes.pdf` – o **RESUMO DAS ALTERAÇÕES**: tabela bem curta "Alteração | Onde" (ex.: "Alterada a concordância do texto – subitem 2.1; alínea <u>b</u> do subitem 3.2; Anexo A, item 1"), com legenda e total.

Só juntar os dois num PDF único (resumo como última página) se o usuário pedir: opção `--junto`. O `.docx` marcado também é gerado (`<nome>_comparado.docx`); só enviar se o usuário pedir.

## Regras da casa (valem para o resumo)
- Divisões do texto: **item** = número inteiro (item 5); **subitem** = 5.1, 5.2; **alínea** = letra; **subalínea** = romano. Nunca "item 5.1".
- Alínea citada: **letra sublinhada e sem parêntese** ("alínea <u>b</u> do subitem 3.2"). No JSON do resumo, usar `<u>b</u>`, que o gerador sublinha.
- Usar "servidor público", nunca "servidor civil", no texto do resumo.
- Datas do resumo no formato DD/MM/AAAA – o script já faz.

## Fluxo

### 1. Identificar qual é a versão antiga e qual é a nova
Pelo que o usuário disse, pelo nome (v1/v2, "minuta"/"final", "revisado", data no nome) ou pela data de modificação. Se continuar ambíguo, **perguntar antes** (a marcação sai invertida se errar). Formatos: `.docx` (melhor – usa o próprio arquivo, com numeração automática e cabeçalhos), `.doc/.odt/.rtf` (convertidos pelo LibreOffice) e `.pdf` com texto. **Se tiver o .docx das duas versões, preferir o .docx.** PDF escaneado (sem texto no `pdftotext`) precisa de OCR antes (ver skill `pdf`). Se vier ZIP, descompactar e parear os arquivos (antigo × novo) pelo nome. Se uma versão vier **em vários PDFs** (um por anexo), juntar na ordem certa (`pdfunite principal.pdf anexoA.pdf anexoB.pdf ... versao_nova.pdf`) – conferir pela marcação "Anexo X" de cada arquivo, não pelo nome. Dar aos arquivos de trabalho nomes claros (ex.: `DOC_03-10_versao_anterior.pdf`, `DOC_20-10_versao_nova.pdf`), porque os nomes aparecem no resumo.

**PDF → layout preservado.** O script **não** refaz o PDF só com o texto: ele lê a geometria do PDF com o PyMuPDF e remonta um .docx igual ao original – fonte e tamanho, negrito, **linhas centralizadas continuam centralizadas** (títulos, brasão, bloco de assinatura com nome/cargo), alinhamento à direita (data, marcação "<SIGLA> XX-XX / Anexo X"), recuos de item/alínea, **tabelas com grade, mesclagens e altura das linhas** (formulários do anexo), campos de formulário na mesma linha com tabulação ("HORA DE INÍCIO: ___   LOCAL: ___"), linhas de assinatura "_____" e **cada anexo começando em página nova**. Também corrige ligaduras quebradas na extração ("Inves@gador", "u'lizar", fi/fl), tira rodapé de paginação e a marcação repetida das páginas seguintes. A comparação é **por segmento** (documento principal, Anexo A, Anexo B...), usando a marcação "Anexo X" do topo das páginas. Não usar pdf2docx nem o modo só-texto: o primeiro perde espaços ("COMPOSIÇÃODOGRUPO"), junta assinatura e distribuição num parágrafo só e mistura os anexos; o segundo perde tabelas e centralização (só como último recurso: `COMPARAR_PDF_TEXTO=1`).

### 2. Rodar o comparador
Salvar o script do final desta skill como `comparar.py` e rodar:
```bash
mkdir -p cmp && cd cmp
python3 comparar.py "ANTIGO.docx" "NOVO.docx" -o saida --nome NOME_DO_DOC
```
Opções: `--resumo resumo.json` (usa o resumo revisado no passo 3); `--reformulado B` (anexo cujo layout mudou – ex.: tabela virou itens; a tabela antiga sai inteira, com grade, em vermelho tachado, e o conteúdo novo em azul, em vez de casar fragmentos; repetível); `--ignorar-anexo D` (anexo fora da comparação, ex.: "vou juntar depois, é igual"; repetível); `--junto` (só se o usuário pedir: resumo como última página do PDF do documento, em vez de arquivo separado); `--manter-cores` (por padrão o script **tira cor, realce e tachado que já existam no original**, porque o usuário costuma marcar em azul/amarelo/rosa o que alterou e isso confundiria a marcação), `--sem-resumo`.

Saídas em `saida/`: `NOME_comparado.pdf` (documento marcado), `NOME_resumo_alteracoes.pdf` (resumo), `NOME_comparado.docx`, `alteracoes.json` (cada alteração: tipo, antigo, novo, local) e `resumo_auto.json` (resumo automático).

O que o script faz: aceita o controle de alterações nativo do Word que já esteja no arquivo; alinha os parágrafos das duas versões (parágrafo igual, alterado, incluído ou retirado); compara palavra a palavra dentro de cada parágrafo alterado; junta mudanças vizinhas para a leitura ficar natural (~~das normas vigentes~~ da norma vigente); insere os parágrafos retirados, tachados, no lugar onde estavam (nunca dentro da célula de uma tabela nova; a quebra de página do anexo passa para o texto retirado, para ele não cair na página anterior); tabela antiga retirada inteira sai como tabela tachada; classifica cada alteração e localiza (cabeçalho, título, campo Assunto/Referências/Anexos, item/subitem/alínea/subalínea, art., tabela, bloco de assinatura, distribuição, Anexo X); converte para PDF pelo LibreOffice e gera o resumo em PDF separado.

Categorias automáticas (texto no resumo): Alterada a concordância do texto · Corrigidos erros gramaticais / ortográficos · Ajustada a regência (preposição) · Incluída / corrigida a acentuação · Incluída / corrigida a crase · Incluídos artigos · Retirados artigos · Ajustada a pontuação · Ajustadas maiúsculas / minúsculas · Ajustada a numeração de itens / subitens · Alterados números, datas ou valores · Substituídos termos / palavras · Escrita do texto alterada para melhor entendimento · Incluída sugestão de texto · Retirado texto.

### 3. Revisar o resumo (obrigatório)
A classificação automática é heurística. Ler o `alteracoes.json` e conferir:
- trocas de termo que na verdade são padronização (Chefe → Encarregado; servidor civil → servidor público): agrupar como "Padronizada a terminologia (…)" citando o termo;
- "90 (noventa) dias" → "noventa dias", "e/ou" → "ou", datas 02/01/2026 → 2 de janeiro de 2026: são ajustes ao padrão documental da instituição – pode agrupar como "Adequado ao padrão documental (números por extenso, datas…)";
- flexões marcadas como concordância que eram outra coisa, e vice-versa;
- itens com local "texto" ou "cabeçalho" que dá para precisar melhor.

Depois escrever `resumo.json` **curto** (idealmente até 8–10 linhas, com as palavras do usuário: "alterada a concordância do texto", "corrigidos erros gramaticais", "incluídos artigos", "incluída acentuação", "incluída sugestão de texto", "escrita do texto alterada para melhor entendimento"), e rodar de novo com `--resumo`:
```json
[
 {"alteracao": "Alterada a concordância do texto (3)", "onde": "item 1 (PROPÓSITO); subitens 2.1 e 2.2"},
 {"alteracao": "Padronizada a terminologia: Chefe → Encarregado; servidor civil → servidor público (4)", "onde": "subitens 2.1 e 2.2; Anexo A, item 1"},
 {"alteracao": "Incluída sugestão de texto (2)", "onde": "subitem 2.4 (casos omissos); tabela do cronograma"}
]
```
Se o resultado automático já estiver bom, pode ficar com ele. Quando o documento foi muito reescrito (centenas de alterações), agrupar por tema: cabeçalho, referências/anexos, numeração, terminologia, gramática, reescrita, texto incluído, texto retirado, números/dados, anexos reformulados. Se um anexo novo **não tem** algo que o antigo tinha (ex.: bloco de assinatura), dizer isso no resumo ("Anexo B: retirado o bloco de assinatura").

### 4. Conferir os PDFs (texto E formatação)
```bash
pdfinfo saida/NOME_comparado.pdf | grep Pages; pdfinfo saida/NOME_resumo_alteracoes.pdf | grep Pages
pdftoppm -png -r 60 saida/NOME_comparado.pdf saida/pg    # e LER (Read) TODAS as páginas
pdftoppm -png -r 60 saida/NOME_resumo_alteracoes.pdf saida/res
```
Comparar com as páginas do PDF novo original (`pdftoppm -png -r 50 NOVO.pdf orig`). Checklist de formatação – o usuário cobra isso:
- **bloco de assinatura** (nome, posto, cargo) centralizado, uma linha por parágrafo, no documento principal e nos anexos;
- **tabelas dos anexos** com grade, cabeçalho mesclado e linhas vazias do formulário; nenhum texto retirado dentro de célula da tabela nova;
- **títulos** centralizados e inteiros (título quebrado em duas linhas continua um parágrafo só);
- **formulários** (Anexo C, relatórios): campos lado a lado alinhados, linhas "____" e local/data no fim;
- **cada anexo começa em página nova**, com a marcação "<SIGLA> XX-XX / Anexo X" à direita;
- o PDF do documento **não** tem a página de resumo (ela está no PDF separado, salvo `--junto`);
- azul/vermelho nos lugares certos, espaços entre o trecho retirado e o incluído.
Se algo de formatação sair errado, corrigir em `pdf_para_docx`/`_paragrafos`/`_emitir_par` (geometria), rodar de novo e **propor a correção nesta skill**. Se um anexo em tabela sair picotado, rodar de novo com `--reformulado <letra>`.

### 5. Entregar
Enviar **os dois PDFs** na mesma mensagem ao usuário (`NOME_comparado.pdf` e `NOME_resumo_alteracoes.pdf`). Na resposta, 2–3 linhas: quantas alterações, as principais categorias e qualquer limitação. Não repetir o resumo inteiro, que já está no PDF do resumo.

## Limitações conhecidas
- Compara **texto**; mudança só de formatação (negrito, fonte, recuo) não é marcada. Se o usuário quiser, apontar essas diferenças na resposta olhando as páginas.
- Com PDF, paginação ("- 1 -"), a marcação das páginas seguintes e sublinhados desenhados (letra de anexo/alínea) não são reproduzidos; o texto retirado empurra o conteúdo, então a quebra de página pode mudar.
- Com DOCX, cabeçalho/rodapé das páginas e notas de rodapé não são comparados.
- Numeração automática do Word não é marcada (o número não é texto), mas é usada para localizar as alterações.

## Script `comparar.py`
Dependências: `python-docx`, `pypdf`, `pymupdf`, LibreOffice (`soffice`), `pdftotext`. Se faltar: `pip install python-docx pypdf pymupdf --break-system-packages`.

**Atenção ao salvar o script:** caracteres especiais ficam como `chr(0xFFFC)` / `chr(0xFB01)` (não como caractere literal nem `\u....`), porque o salvamento da skill descarta esses caracteres e o `OBJ` vazio quebra toda a comparação de .docx.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
comparar.py - compara a versão ANTIGA com a versão NOVA de um documento e gera um PDF
com o controle de alterações (azul = incluído; vermelho tachado = retirado) e, no fim,
um RESUMO DAS ALTERAÇÕES (tipo de alteração x onde ocorreu).

Uso:
  python3 comparar.py ANTIGO NOVO [-o PASTA] [--nome NOME] [--resumo resumo.json]
                      [--manter-cores] [--sem-resumo] [--junto] [--reformulado B] [--ignorar-anexo D]

Formatos aceitos: .docx (melhor fidelidade), .doc/.odt/.rtf (convertidos via LibreOffice) e .pdf com texto
(convertido em .docx pela geometria do PDF com o PyMuPDF: mantém fonte, negrito, centralização, recuos,
tabelas, brasão, assinatura e anexos em página nova).
Saídas em PASTA: <NOME>_comparado.pdf (documento marcado), <NOME>_resumo_alteracoes.pdf (resumo, separado),
<NOME>_comparado.docx e alteracoes.json. Com --junto, o resumo vai como última página do documento.
"""
import argparse, copy, datetime, difflib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AZUL, VERM = '0070C0', 'C00000'
OBJ = chr(0xFFFC)  # marcador de objeto (imagem, campo, etc.) dentro do texto do parágrafo

# ----------------------------------------------------------------------------- utilidades
def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

def local(tag):
    return tag.split('}')[-1] if isinstance(tag, str) else ''

def tem_ancestral(el, nome, ate):
    p = el.getparent()
    while p is not None and p is not ate:
        if local(p.tag) == nome:
            return True
        p = p.getparent()
    return False

def soffice(arq, fmt, outdir):
    subprocess.run(['soffice', '--headless', '--convert-to', fmt, '--outdir', outdir, arq],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300, check=False)
    base = os.path.splitext(os.path.basename(arq))[0]
    ext = fmt.split(':')[0]
    out = os.path.join(outdir, base + '.' + ext)
    if not os.path.exists(out):
        sys.exit(f'Falha ao converter {arq} para {ext} com o LibreOffice.')
    return out

# ----------------------------------------------------------------------------- modelo de parágrafo
class Par:
    def __init__(self, el=None):
        self.el = el            # w:p (lxml) ou None (texto vindo de PDF)
        self.atoms = []         # [(char, rPr|None, run_objeto|None)]
        self.runs = []          # runs de onde vieram os átomos (para remover na reconstrução)
        self.numtxt = ''        # numeração automática do Word ("1.", "4.2.", "a)")
        self.anexo = None       # letra do anexo ('' = anexo único) ou None
        self.tabela = False
        self.centro = False
        self.loc = ''

    @property
    def text(self):
        return ''.join(a[0] for a in self.atoms)

    @property
    def key(self):
        return re.sub(r'\s+', ' ', self.text.replace('\xa0', ' ')).strip()


RUN_OBJ = {'drawing', 'pict', 'object', 'fldChar', 'instrText', 'footnoteReference',
           'endnoteReference', 'sym', 'fldSimple'}

def extrair_atomos(p, body):
    par = Par(p)
    for r in p.iter(qn('w:r')):
        if tem_ancestral(r, 'r', p):          # runs dentro de caixas de texto/desenhos
            continue
        rpr = r.find(qn('w:rPr'))
        filhos = [c for c in r if local(c.tag) != 'rPr']
        if any(local(c.tag) in RUN_OBJ for c in filhos) or any(
                local(c.tag) == 'br' and c.get(qn('w:type')) == 'page' for c in filhos):
            par.atoms.append((OBJ, rpr, r)); par.runs.append(r); continue
        for c in filhos:
            n = local(c.tag)
            if n == 't':
                for ch in (c.text or ''):
                    par.atoms.append((ch, rpr, None))
            elif n == 'tab':
                par.atoms.append(('\t', rpr, None))
            elif n in ('br', 'cr'):
                par.atoms.append(('\n', rpr, None))
            elif n == 'noBreakHyphen':
                par.atoms.append(('-', rpr, None))
        par.runs.append(r)
    par.tabela = tem_ancestral(p, 'tc', body)
    ppr = p.find(qn('w:pPr'))
    jc = ppr.find(qn('w:jc')) if ppr is not None else None
    par.centro = jc is not None and jc.get(qn('w:val')) == 'center'
    return par

# ----------------------------------------------------------------------------- limpeza do .docx
def aceitar_revisoes(body):
    """Aceita controle de alterações nativo do Word que já esteja no arquivo."""
    for tag in ('w:del', 'w:moveFrom'):
        for el in list(body.iter(qn(tag))):
            if el.getparent() is not None:
                el.getparent().remove(el)
    for tag in ('w:ins', 'w:moveTo'):
        for el in list(body.iter(qn(tag))):
            pai = el.getparent()
            if pai is None:
                continue
            i = pai.index(el)
            for c in list(el):
                pai.insert(i, c); i += 1
            pai.remove(el)
    for tag in ('w:rPrChange', 'w:pPrChange', 'w:sectPrChange', 'w:tblPrChange', 'w:trPrChange',
                'w:tcPrChange', 'w:moveFromRangeStart', 'w:moveFromRangeEnd', 'w:moveToRangeStart',
                'w:moveToRangeEnd'):
        for el in list(body.iter(qn(tag))):
            el.getparent().remove(el)

def neutralizar_cores(body):
    """Tira cor, realce e tachado que o usuário já tenha posto, para não confundir com a marcação."""
    for rpr in body.iter(qn('w:rPr')):
        for t in ('w:color', 'w:highlight', 'w:shd', 'w:strike', 'w:dstrike'):
            for el in rpr.findall(qn(t)):
                rpr.remove(el)

# ----------------------------------------------------------------------------- numeração automática
def fmt_num(n, fmt):
    if fmt in ('lowerLetter', 'upperLetter'):
        s = ''
        while n > 0:
            n, r = divmod(n - 1, 26); s = chr(97 + r) + s
        return s if fmt == 'lowerLetter' else s.upper()
    if fmt in ('lowerRoman', 'upperRoman'):
        vals = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'),
                (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
        s = ''
        for v, l in vals:
            while n >= v:
                s += l; n -= v
        return s if fmt == 'upperRoman' else s.lower()
    if fmt in ('bullet', 'none'):
        return ''
    return str(n)

class Numeracao:
    def __init__(self, doc):
        self.abs, self.nums, self.estilos, self.cont = {}, {}, {}, {}
        try:
            numel = doc.part.numbering_part.element
        except Exception:
            numel = None
        if numel is not None:
            for a in numel.findall(qn('w:abstractNum')):
                niveis = {}
                for l in a.findall(qn('w:lvl')):
                    g = lambda t, d: (l.find(qn(t)).get(qn('w:val')) if l.find(qn(t)) is not None else d)
                    niveis[int(l.get(qn('w:ilvl')))] = (g('w:numFmt', 'decimal'), g('w:lvlText', ''),
                                                        int(g('w:start', '1')))
                self.abs[a.get(qn('w:abstractNumId'))] = niveis
            for n in numel.findall(qn('w:num')):
                an = n.find(qn('w:abstractNumId'))
                if an is not None:
                    self.nums[n.get(qn('w:numId'))] = an.get(qn('w:val'))
        for st in doc.styles.element.findall(qn('w:style')):
            np_ = st.find(qn('w:pPr') + '/' + qn('w:numPr'))
            if np_ is not None:
                self.estilos[st.get(qn('w:styleId'))] = np_

    def rotulo(self, p):
        ppr = p.find(qn('w:pPr'))
        if ppr is None:
            return ''
        np_ = ppr.find(qn('w:numPr'))
        if np_ is None:
            ps = ppr.find(qn('w:pStyle'))
            if ps is not None:
                np_ = self.estilos.get(ps.get(qn('w:val')))
        if np_ is None:
            return ''
        nid = np_.find(qn('w:numId')); il = np_.find(qn('w:ilvl'))
        nid = nid.get(qn('w:val')) if nid is not None else None
        il = int(il.get(qn('w:val'))) if il is not None else 0
        if not nid or nid == '0' or nid not in self.nums:
            return ''
        aid = self.nums[nid]; niveis = self.abs.get(aid, {})
        if il not in niveis:
            return ''
        c = self.cont.setdefault(aid, [None] * 10)
        c[il] = (c[il] if c[il] is not None else niveis[il][2] - 1) + 1
        for k in range(il + 1, 10):
            c[k] = None
        fmt, txt, _ = niveis[il]
        if fmt == 'bullet':
            return ''
        def sub(m):
            k = int(m.group(1)) - 1
            v = c[k] if c[k] is not None else (niveis.get(k, ('decimal', '', 1))[2])
            return fmt_num(v, niveis.get(k, ('decimal',))[0])
        return re.sub(r'%(\d)', sub, txt)

def anexo_por_secao(doc):
    res = []
    for s in doc.sections:
        txt = ''
        for h in (s.header, s.first_page_header):
            try:
                txt += ' ' + ' '.join(p.text for p in h.paragraphs)
            except Exception:
                pass
        m = re.search(r'\bAnexo\s+([A-Z])\b', txt)
        res.append(m.group(1) if m else ('' if re.search(r'\bAnexo\b', txt) else None))
    return res

def carregar_docx(path, neutralizar=True):
    doc = Document(path)
    body = doc.element.body
    aceitar_revisoes(body)
    if neutralizar:
        neutralizar_cores(body)
    num = Numeracao(doc)
    anexos = anexo_por_secao(doc)
    pars, sec = [], 0
    for p in list(body.iter(qn('w:p'))):
        if tem_ancestral(p, 'r', body):
            continue
        par = extrair_atomos(p, body)
        par.numtxt = num.rotulo(p)
        par.anexo = anexos[sec] if sec < len(anexos) else None
        pars.append(par)
        ppr = p.find(qn('w:pPr'))
        if ppr is not None and ppr.find(qn('w:sectPr')) is not None:
            sec += 1
    if all(p.anexo is None for p in pars):          # sem marcação no cabeçalho: procura "Anexo X" no corpo
        atual, ant = None, None
        for p in pars:
            k = p.key
            m = re.search(r'(?:^|\s)Anexo\s+([A-Z])$', k) if (not p.tabela and len(k) < 40) else None
            m2 = RE_ANEXO_CORPO.match(k) if not p.tabela else None
            if m:
                atual = m.group(1)
            elif m2:
                atual = m2.group(1) or ''
            if (m or m2) and ant is not None and RE_MARCA.match(ant.key):
                ant.anexo = atual                   # "SIGLA 20-10" logo acima de "Anexo A" pertence ao anexo
            p.anexo = atual
            if k:
                ant = p
    return doc, pars

# ----------------------------------------------------------------------------- PDF -> parágrafos
RE_RODAPE = re.compile(r'^(-\s*([A-Z]-)?\d+(\s+de\s+\d+)?\s*-|\d{1,3}|P[áa]gina\s+\d+.*|\d{5}\.\d{6}/\d{4}-\d{2})$')
RE_MARCA = re.compile(r'^([A-Za-z]{2,12}\s+\d{1,3}-\d{1,3}[A-Z]?|Anexo(\s+[A-Z])?|Ap[êe]ndice.*|Continua[çc][ãa]o d.*)$')
RE_INICIO = re.compile(r'^(\d{1,2}(\.\d{1,2})*\.\s|\d{1,2}(\.\d{1,2})*\s*[-–]\s|\d{1,2}\.\d{1,2}\s|\.[a-z]\s|–\s|[a-z]\)\s|[IVXL]{1,5}\)\s|[A-Z]\)\s|Art\.?\s*\d|§|'
                       r'(Assunto|Refer[êe]ncias?|Anexos?|Distribui[çc][ãa]o|C[óo]pias?|Do|Ao)\s*:)')

LIGADURAS = {chr(0xFB00): 'ff', chr(0xFB01): 'fi', chr(0xFB02): 'fl', chr(0xFB03): 'ffi', chr(0xFB04): 'ffl',
             chr(0xFB05): 'st', chr(0xFB06): 'st'}

def limpar_ligaduras(t):
    """Corrige ligaduras que o pdftotext extrai errado (fi, fl, e 'ti' que sai como '@' ou "'")."""
    for k, v in LIGADURAS.items():
        t = t.replace(k, v)
    t = re.sub(r"(?<=[a-zà-ú])[@'](?=[a-zà-ú])", 'ti', t)
    return re.sub(r'_{60,}', '_' * 60, t)                              # linhas de preenchimento longas

FIM_LIGA = re.compile(r'(\b(de|da|do|das|dos|e|a|o|as|os|em|para|com|ao|à|no|na|por|pelo|pela|que|ou)|[(,/-])$', re.I)

def pdf_paragrafos(path):
    """Modo só-texto (último recurso): extrai parágrafos com pdftotext -layout; perde tabelas e alinhamento."""
    txt = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', path, '-'], capture_output=True,
                         text=True).stdout
    paginas = txt.split('\f')
    pars, anexo_atual = [], None
    buf, dir_ant, direita = [], 0, 1
    def fecha():
        if buf:
            t = ''
            for l in buf:
                if t.endswith('-') and l[:1].islower():
                    t = t[:-1] + l
                else:
                    t = (t + ' ' + l).strip()
            pars.append((limpar_ligaduras(t), anexo_buf[0])); buf.clear()
    anexo_buf = [None]
    for pg in paginas:
        linhas = [l.rstrip() for l in pg.split('\n')]
        while linhas and not linhas[-1].strip():
            linhas.pop()
        while linhas and RE_RODAPE.match(linhas[-1].strip()):          # paginação / nº de protocolo
            linhas.pop()
            while linhas and not linhas[-1].strip():
                linhas.pop()
        topo, anexo_pg = 0, None                                       # marcação "SIGLA 03-18 / Anexo A"
        for l in linhas[:5]:
            s = l.strip()
            if not s:
                topo += 1; continue
            if RE_MARCA.match(s):
                m = re.match(r'^Anexo(?:\s+([A-Z]))?$', s)
                if m:
                    anexo_pg = m.group(1) or ''
                topo += 1
            else:
                break
        if anexo_pg is not None and anexo_pg != anexo_atual:
            fecha(); anexo_atual = anexo_pg
        linhas = linhas[topo:]
        tams = sorted(len(l) for l in linhas if l.strip())
        if tams:                                                       # margem direita típica (percentil 80)
            direita = tams[int(0.8 * (len(tams) - 1))]
        for l in linhas:
            s = re.sub(r'\s{2,}', ' ', l.strip())
            if re.match(r'^ANEXO(\s+[A-Z])?\b', s):
                fecha()
                m = re.match(r'^ANEXO\s+([A-Z])\b', s)
                anexo_atual = m.group(1) if m else ''
            if not s:
                fecha(); continue
            if buf:
                continua = (not RE_INICIO.match(s)) and (s[:1].islower() or s[:1] in '(,;' or FIM_LIGA.search(buf[-1]))
                if not continua and (RE_INICIO.match(s) or dir_ant < 0.85 * direita):
                    fecha()
            if not buf:
                anexo_buf[0] = anexo_atual
            buf.append(s); dir_ant = len(l)
        if buf and not (dir_ant >= 0.85 * direita):                    # parágrafo pode continuar na próxima página
            fecha()
    fecha()
    return pars

def pars_de_texto(lista):
    res = []
    for t, anexo in lista:
        p = Par(None)
        p.atoms = [(c, None, None) for c in t]
        p.anexo = anexo
        res.append(p)
    return res

def docx_de_texto(lista):
    """Monta um .docx (padrão documental da instituição) a partir de parágrafos extraídos de PDF (modo só-texto)."""
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(1.5), Cm(2), Cm(2)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(12)
    body = doc.element.body
    pars, anexo_ant = [], None
    for t, anexo in lista:
        para = doc.add_paragraph()
        if anexo is not None and anexo != anexo_ant and pars:
            para.paragraph_format.page_break_before = True
        anexo_ant = anexo
        run = para.add_run(t)
        letras = re.sub(r'[^A-Za-zÀ-ÿ]', '', t)
        caixa_alta = bool(letras) and letras.isupper() and len(t) < 110
        titulo_item = re.match(r'^\d{1,2}\s*[.–-]\s+[A-ZÀ-Ý]', t) and caixa_alta
        if caixa_alta:
            run.bold = not re.match(r'^([A-Z]{2,12}\s+\d{1,3}-\d{1,3}|[A-Z]\))', t)
        if caixa_alta and not titulo_item and not re.match(r'^([A-Z]{2,12}\s+\d{1,3}-\d{1,3}|[A-Z]\))', t):
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif re.match(r'^[A-ZÀ-Ý][A-Za-zÀ-ÿ ]+, [A-Z]{2}\b', t) and anexo is None:  # linha 'Cidade, UF' + data
            para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        else:
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            if re.match(r'^([a-z]\)|\.[a-z]\s)', t):
                para.paragraph_format.first_line_indent = Cm(1.0)
            elif not titulo_item and not re.match(r'^(Assunto|Refer|Anexos|Distribui|[A-Z]\)|[A-Z]{2,12}\s+\d{1,3}-\d{1,3})', t):
                para.paragraph_format.first_line_indent = Cm(0.5)
        para.paragraph_format.space_after = Pt(6)
        par = extrair_atomos(para._p, body)
        par.anexo = anexo
        pars.append(par)
    return doc, pars

# ----------------------------------------------------------------------------- PDF -> DOCX com o layout original
def _fonte(nome):
    n = re.sub(r'^[A-Z]{6}\+', '', nome or '')
    for k, v in (('Times', 'Times New Roman'), ('Calibri', 'Calibri'), ('Carlito', 'Calibri'),
                 ('Arial', 'Arial'), ('Helvetica', 'Arial'), ('Cambria', 'Cambria'), ('Verdana', 'Verdana')):
        if k.lower() in n.lower():
            return v
    return re.split(r'[,-]', n)[0] or 'Times New Roman'

def _linha(l):
    spans = [sp for sp in l['spans'] if sp['text']]
    runs = []
    for sp in spans:
        f = sp['font'] or ''
        runs.append({'t': limpar_ligaduras(sp['text']), 'b': bool(sp['flags'] & 16) or 'Bold' in f,
                     'i': bool(sp['flags'] & 2) or 'Italic' in f, 'sz': round(sp['size'] * 2) / 2, 'f': _fonte(f)})
    x0, y0, x1, y1 = l['bbox']
    return {'x0': x0, 'x1': x1, 'y0': y0, 'y1': y1, 'runs': runs,
            'txt': ''.join(r['t'] for r in runs), 'sz': max([r['sz'] for r in runs] + [1])}

def _juntar_mesma_linha(linhas):
    """Linhas do PDF na mesma altura (ex.: 'HORA DE INÍCIO: ___    LOCAL: ___') viram uma só, com tabulação."""
    linhas.sort(key=lambda l: (round(l['y0']), l['x0']))
    out = []
    for l in linhas:
        if out and abs(l['y0'] - out[-1]['y0']) < 2.5 and l['x0'] >= out[-1]['x1'] - 1:
            o = out[-1]
            gap = l['x0'] - o['x1']
            if gap > 12:
                o.setdefault('tabs', []).append(l['x0'])
                o['runs'].append({'t': '\t', 'b': False, 'i': False, 'sz': o['sz'], 'f': o['runs'][-1]['f']})
            elif gap > 1.5 and not o['txt'].endswith(' ') and not l['txt'].startswith(' '):
                o['runs'].append({'t': ' ', 'b': False, 'i': False, 'sz': o['sz'], 'f': o['runs'][-1]['f']})
            o['runs'] += l['runs']; o['txt'] = ''.join(r['t'] for r in o['runs'])
            o['x1'] = l['x1']; o['y1'] = max(o['y1'], l['y1'])
        else:
            out.append(dict(l))
    return out

def _paragrafos(linhas, L, R):
    """Agrupa linhas em parágrafos pela geometria: continuação só se a linha anterior foi até a margem
    direita (texto justificado), a seguinte começa na margem e não é item/subitem/alínea. Linhas
    centralizadas ou à direita (assinatura, data, marcação) ficam cada uma no seu parágrafo."""
    Wc = max(R - L, 1)
    pars = []
    for l in linhas:
        t = l['txt'].strip()
        centro_l = abs((l['x0'] + l['x1']) / 2 - (L + R) / 2) < 0.04 * Wc and l['x0'] > L + 0.05 * Wc
        cur = pars[-1] if pars else None
        cont = False
        if cur:
            ult = cur['linhas'][-1]
            gap = l['y0'] - ult['y1']
            normal = gap < 0.9 * l['sz']
            if normal and not RE_INICIO.match(t):
                if ult['x1'] >= R - 0.08 * Wc and cur['linhas'][0]['x0'] <= L + 0.3 * Wc and (l['x0'] <= L + 0.08 * Wc or
                                                   (len(cur['linhas']) > 1 and abs(l['x0'] - cur['linhas'][1]['x0']) < 3)):
                    cont = True
                elif centro_l and (cur['centro'] or (ult['x1'] - ult['x0']) > 0.8 * Wc) and \
                        ((ult['x1'] - ult['x0']) > 0.6 * Wc or FIM_LIGA.search(ult['txt'].strip())) and \
                        bool(l['runs'][0]['b']) == bool(ult['runs'][0]['b']):
                    cont = True                      # título centralizado quebrado em duas linhas
                    cur['centro'] = True
        if cont:
            cur['linhas'].append(l)
        else:
            pars.append({'linhas': [l], 'centro': centro_l})
    return pars

def _emitir_par(doc_par, p, L, R, sb):
    from docx.shared import Pt as _Pt
    ls = p['linhas']; Wc = max(R - L, 1)
    f = ls[0]
    pf = doc_par.paragraph_format
    pf.space_before = _Pt(min(max(sb, 0), 48)); pf.space_after = _Pt(0)
    um = len(ls) == 1
    if p['centro']:
        doc_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif um and f['x1'] >= R - 0.03 * Wc and f['x0'] > L + 0.3 * Wc:
        doc_par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    else:
        doc_par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if (not um and ls[0]['x1'] >= R - 0.08 * Wc) else WD_ALIGN_PARAGRAPH.LEFT
        esq = min(l['x0'] for l in ls[1:]) - L if not um else 0
        esq = max(esq, 0)
        pf.left_indent = _Pt(esq)
        pf.first_line_indent = _Pt(max(f['x0'] - L, 0) - esq)
        for x in f.get('tabs', []):
            pf.tab_stops.add_tab_stop(_Pt(x - L))
    if ls and ls[0]['runs']:                         # sem espaços sobrando nas pontas (evita tachado no vazio)
        ls[0]['runs'][0]['t'] = ls[0]['runs'][0]['t'].lstrip()
        ls[-1]['runs'][-1]['t'] = ls[-1]['runs'][-1]['t'].rstrip()
    for k, l in enumerate(ls):
        if k:
            prev = ls[k - 1]['txt']
            if not (prev.endswith('-') and l['txt'][:1].islower()) and not prev.endswith(' '):
                r0 = l['runs'][0]
                rr = doc_par.add_run(' '); rr.font.size = _Pt(r0['sz']); rr.font.name = r0['f']
        for r in l['runs']:
            if r['t'] == '\t':
                doc_par.add_run().add_tab(); continue
            rr = doc_par.add_run(r['t'])
            rr.bold = r['b'] or None; rr.italic = r['i'] or None
            rr.font.size = _Pt(r['sz']); rr.font.name = r['f']

def _tabela(doc, cont, t, linhas_pg, fonte_padrao):
    """Recria a tabela detectada no PDF (grade, mesclagens, alturas e textos das células)."""
    from docx.shared import Pt as _Pt
    from docx.enum.table import WD_ROW_HEIGHT_RULE
    rows = t.rows
    xs = sorted({round(c[0]) for r in rows for c in r.cells if c} | {round(t.bbox[2])})
    col = []
    for x in xs:
        if not col or x - col[-1] > 3:
            col.append(x)
    ncol = len(col) - 1
    tab = cont.add_table(rows=len(rows), cols=ncol)
    tab.style = 'Table Grid'; tab.autofit = False
    for j in range(ncol):
        for cel in tab.columns[j].cells:
            cel.width = _Pt(col[j + 1] - col[j])
    for i, r in enumerate(rows):
        tr = tab.rows[i]
        tr.height = _Pt(max(r.bbox[3] - r.bbox[1], 10)); tr.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    def idx(x, borda):
        return min(range(len(col)), key=lambda k: abs(col[k] - x))
    usados = set()
    for i, r in enumerate(rows):
        for c in r.cells:
            if not c:
                continue
            j0, j1 = idx(c[0], 0), idx(c[2], 1) - 1
            i1 = i
            while i1 + 1 < len(rows) and rows[i1 + 1].bbox[1] < c[3] - 2:
                i1 += 1
            j1 = max(j0, min(j1, ncol - 1))
            if (i, j0) in usados:
                continue
            cel = tab.cell(i, j0)
            if i1 > i or j1 > j0:
                cel = cel.merge(tab.cell(i1, j1))
            for a in range(i, i1 + 1):
                for b in range(j0, j1 + 1):
                    usados.add((a, b))
            dentro = [l for l in linhas_pg if l['x0'] >= c[0] - 2 and l['x1'] <= c[2] + 2 and
                      l['y0'] >= c[1] - 2 and l['y1'] <= c[3] + 2]
            dentro = _juntar_mesma_linha(dentro)
            ps = _paragrafos(dentro, c[0] + 2, c[2] - 2)
            primeiro = True
            for p in ps:
                dp = cel.paragraphs[0] if primeiro else cel.add_paragraph()
                primeiro = False
                _emitir_par(dp, p, c[0] + 2, c[2] - 2, 0)
    return tab

def pdf_para_docx(path, tmp):
    """Converte PDF (com texto) em DOCX reproduzindo o layout do original: fonte e tamanho, negrito,
    centralização, recuos, tabelas com grade e mesclagens, imagens (brasão), bloco de assinatura e
    distribuição linha a linha, marcação '<SIGLA> XX-XX / Anexo X' e quebra de página antes de cada anexo.
    Paginação e marcação das páginas seguintes não são reproduzidas."""
    import pymupdf
    from docx.shared import Pt as _Pt
    pdf = pymupdf.open(path)
    W, H = pdf[0].rect.width, pdf[0].rect.height
    paginas, longos0, longos1 = [], [], []
    for pg in pdf:
        tabs = pg.find_tables().tables
        d = pg.get_text('dict', flags=pymupdf.TEXT_MEDIABOX_CLIP | pymupdf.TEXT_PRESERVE_IMAGES)
        linhas, imgs = [], []
        for bl in d['blocks']:
            if bl['type'] == 1:
                imgs.append(bl); continue
            for l in bl.get('lines', []):
                if ''.join(sp['text'] for sp in l['spans']).strip():
                    linhas.append(_linha(l))
        for l in linhas:
            if len(l['txt']) > 60:
                longos0.append(round(l['x0'])); longos1.append(l['x1'])
        paginas.append((pg, tabs, linhas, imgs))
    from collections import Counter
    L = Counter(longos0).most_common(1)[0][0] if longos0 else 85
    longos1.sort()
    R = longos1[int(0.9 * (len(longos1) - 1))] if longos1 else W - 42
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = _Pt(W), _Pt(H)
    sec.left_margin, sec.right_margin = _Pt(L), _Pt(max(W - R, 20))
    sec.top_margin, sec.bottom_margin = Cm(1.5), Cm(1.5)
    st = doc.styles['Normal']; st.paragraph_format.space_after = _Pt(0)
    fontes = Counter(r['f'] for _, _, ls, _ in paginas for l in ls for r in l['runs'])
    st.font.name = fontes.most_common(1)[0][0] if fontes else 'Times New Roman'
    anexo_atual, primeira = None, True
    for pno, (pg, tabs, linhas, imgs) in enumerate(paginas):
        tb_rects = [pymupdf.Rect(t.bbox) for t in tabs]
        def em_tabela(l):
            cx, cy = (l['x0'] + l['x1']) / 2, (l['y0'] + l['y1']) / 2
            return any(r.x0 - 1 <= cx <= r.x1 + 1 and r.y0 - 1 <= cy <= r.y1 + 1 for r in tb_rects)
        corpo = [l for l in linhas if not em_tabela(l)]
        corpo = _juntar_mesma_linha(corpo)
        # rodapé (paginação/nº de protocolo) e marcação do topo
        corpo = [l for l in corpo if not (l['y0'] > H * 0.88 and RE_RODAPE.match(l['txt'].strip()))]
        topo = [l for l in corpo[:3] if l['y0'] < H * 0.12 and RE_MARCA.match(l['txt'].strip())]
        anexo_pg = None
        for l in topo:
            m = re.match(r'^Anexo(?:\s+([A-Z]))?$', l['txt'].strip())
            if m:
                anexo_pg = m.group(1) or ''
        novo_seg = anexo_pg is not None and anexo_pg != anexo_atual
        if topo and not (novo_seg or pno == 0):
            corpo = [l for l in corpo if l not in topo]   # marcação repetida das páginas seguintes
        if novo_seg:
            anexo_atual = anexo_pg
        itens = [('l', l['y0'], l) for l in corpo] + [('t', t.bbox[1], t) for t in tabs] + \
                [('i', im['bbox'][1], im) for im in imgs if (im['bbox'][2] - im['bbox'][0]) > 15]
        itens.sort(key=lambda x: x[1])
        quebra = novo_seg and not primeira
        y_ant = None
        buf = []
        def descarrega(buf, y_ant):
            nonlocal quebra, primeira
            for p in _paragrafos(buf, L, R):
                dp = doc.add_paragraph()
                if quebra:
                    dp.paragraph_format.page_break_before = True; quebra = False
                sb = 0 if y_ant is None else p['linhas'][0]['y0'] - y_ant - 0.25 * p['linhas'][0]['sz']
                _emitir_par(dp, p, L, R, sb if not primeira or y_ant is not None else 0)
                y_ant = p['linhas'][-1]['y1']
                primeira = False
            return y_ant
        for tipo, y, obj in itens:
            if tipo == 'l':
                buf.append(obj); continue
            y_ant = descarrega(buf, y_ant); buf = []
            if tipo == 't':
                if quebra:
                    dp = doc.add_paragraph(); dp.paragraph_format.page_break_before = True; quebra = False
                _tabela(doc, doc, obj, linhas, st.font.name)
                y_ant = obj.bbox[3]; primeira = False
            else:
                x0, y0, x1, y1 = obj['bbox']
                arq = os.path.join(tmp, f'img_{pno}_{int(y0)}.{obj.get("ext", "png")}')
                open(arq, 'wb').write(obj['image'])
                dp = doc.add_paragraph()
                if quebra:
                    dp.paragraph_format.page_break_before = True; quebra = False
                if abs((x0 + x1) / 2 - (L + R) / 2) < 0.06 * (R - L):
                    dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    dp.paragraph_format.left_indent = _Pt(max(x0 - L, 0))
                try:
                    dp.add_run().add_picture(arq, width=_Pt(x1 - x0))
                except Exception:
                    pass
                y_ant = y1; primeira = False
        y_ant = descarrega(buf, y_ant)
    out = os.path.join(tmp, os.path.splitext(os.path.basename(path))[0] + '_layout.docx')
    doc.save(out)
    return out

def carregar(path, tmp, neutralizar):
    ext = os.path.splitext(path)[1].lower()
    if ext in ('.doc', '.odt', '.rtf', '.docm', '.dotx', '.dot', '.ott'):
        path = soffice(path, 'docx', tmp); ext = '.docx'
    if ext == '.docx':
        return carregar_docx(path, neutralizar)
    if ext == '.pdf':
        if os.environ.get('COMPARAR_PDF_TEXTO'):       # modo antigo: só o texto, layout refeito
            return None, pdf_paragrafos(path)
        try:
            return carregar_docx(pdf_para_docx(path, tmp), neutralizar)
        except ImportError:
            print('PyMuPDF não instalado (pip install pymupdf --break-system-packages); usando só o texto.')
            return None, pdf_paragrafos(path)
    if ext in ('.txt', '.md'):
        lst = [(l.strip(), None) for l in open(path, encoding='utf-8').read().split('\n\n') if l.strip()]
        return None, lst
    sys.exit(f'Formato não suportado: {ext}')

# ----------------------------------------------------------------------------- localização no documento
RE_SUB = re.compile(r'^(\d{1,2}(?:\.\d{1,2}){1,3})\.?(?:\s|$)')
RE_ITEM = re.compile(r'^(\d{1,2})\s*[.–-]\s*(.*)$')
RE_ALI = re.compile(r'^([a-z])\)(?:\s|$)')
RE_SUBALI = re.compile(r'^([IVXL]{1,5})\)(?:\s|$)')
RE_LETRA_REF = re.compile(r'^\t?([A-Z])\)\s')
RE_ART = re.compile(r'^Art\.?\s*(\d+)', re.I)
RE_CAMPO = re.compile(r'^(Assunto|Refer[êe]ncias?|Anexos?|Ap[êe]ndices?|Do|Ao|Para|Cópias?)\s*:', re.I)
RE_TITULO = re.compile(r'^(ORDEM INTERNA|ORDEM DE SERVI[ÇC]O|PORTARIA|OF[ÍI]CIO|MEMORANDO|INSTRU[ÇC][ÃA]O|NORMA|'
                       r'CIRCULAR|COMUNICA[ÇC][ÃA]O|DESPACHO|RELAT[ÓO]RIO|PLANO|ATA\b|CERTIFICADO|DIPLOMA|'
                       r'DECLARA[ÇC][ÃA]O|TERMO|PARECER|NOTA T[ÉE]CNICA|ESTUDO|INFORMA[ÇC][ÃA]O)')
RE_DIST = re.compile(r'^(Distribui[çc][ãa]o|C[óo]pias?)\s*:', re.I)
RE_ANEXO_CORPO = re.compile(r'^ANEXO(?:\s+([A-Z]))?(?:\s*[-–:].*)?$')
RE_FINAL = re.compile(r'VIG[ÊE]NCIA|CANCELAMENTO|DISPOSI[ÇC][ÕO]ES FINAIS|REVOGA')

def rotular(pars):
    st = dict(anexo=None, zona='cabecalho', campo='', item=None, tit='', sub=None, ali=None,
              subali=None, art=None, final=False)
    def reset(anexo):
        st.update(anexo=anexo, zona='cabecalho', campo='', item=None, tit='', sub=None, ali=None,
                  subali=None, art=None, final=False)
    for p in pars:
        t = (p.numtxt + ' ' + p.key).strip() if p.numtxt else p.key
        m_anx = RE_ANEXO_CORPO.match(t) if t else None
        anexo = p.anexo
        if m_anx and not p.tabela:
            anexo = m_anx.group(1) or ''
        if anexo != st['anexo'] and anexo is not None:
            reset(anexo)
        assinatura = False
        if not t:
            p.loc = ''
            continue
        if RE_DIST.match(t):
            st['zona'] = 'distribuicao'
        elif st['zona'] in ('cabecalho', 'titulo') and RE_TITULO.match(t) and not p.tabela:
            st['zona'] = 'titulo'
        elif RE_CAMPO.match(t) and st['item'] is None and not p.tabela:
            st['zona'] = 'campo'; st['campo'] = RE_CAMPO.match(t).group(1).capitalize()
        elif st['zona'] == 'campo' and RE_LETRA_REF.match(t):
            pass
        elif RE_SUB.match(t) and st['zona'] != 'distribuicao':
            st.update(zona='corpo', sub=RE_SUB.match(t).group(1), ali=None, subali=None)
            st['item'] = st['sub'].split('.')[0]
        elif RE_ITEM.match(t) and not RE_SUB.match(t) and st['zona'] != 'distribuicao' and not p.tabela:
            m = RE_ITEM.match(t); resto = m.group(2)
            letras = re.sub(r'[^A-Za-zÀ-ÿ]', '', resto)
            st.update(zona='corpo', item=m.group(1), sub=None, ali=None, subali=None,
                      tit=resto.rstrip('.').strip() if letras and letras.isupper() and len(resto) < 80 else '')
            if RE_FINAL.search(resto):
                st['final'] = True
        elif RE_ALI.match(t) and st['zona'] == 'corpo':
            st.update(ali=RE_ALI.match(t).group(1), subali=None)
        elif RE_SUBALI.match(t) and st['zona'] == 'corpo':
            st['subali'] = RE_SUBALI.match(t).group(1)
        elif RE_ART.match(t):
            st.update(zona='corpo', art=RE_ART.match(t).group(1), item=None, sub=None, ali=None, subali=None)
        elif st['zona'] == 'corpo' and not p.tabela and (
                t.upper() in ('ASSINADO DIGITALMENTE', 'AUTENTICADO DIGITALMENTE')
                or (st['final'] and p.centro and len(t) < 80)):
            assinatura = True
        z = st['zona']
        if assinatura:
            base = 'bloco de assinatura'
        elif z == 'cabecalho':
            base = 'cabeçalho'
        elif z == 'titulo':
            base = 'título'
        elif z == 'campo':
            base = f"campo {st['campo']}"
        elif z == 'distribuicao':
            base = 'distribuição'
        else:
            dono = f"subitem {st['sub']}" if st['sub'] else (f"item {st['item']}" if st['item'] else '')
            if st['subali'] and st['ali']:
                base = f"subalínea {st['subali']} da alínea <u>{st['ali']}</u>" + (f' do {dono}' if dono else '')
            elif st['ali']:
                base = f"alínea <u>{st['ali']}</u>" + (f' do {dono}' if dono else '')
            elif st['sub']:
                base = dono
            elif st['item']:
                base = f"item {st['item']}" + (f" ({st['tit']})" if st['tit'] else '')
            elif st['art']:
                base = f"art. {st['art']}{'º' if int(st['art']) < 10 else ''}"
            else:
                base = 'texto'
        if p.tabela and z in ('corpo', 'campo'):
            base += ' (tabela)'
        elif p.tabela:
            base = 'tabela'
        if st['anexo'] is not None:
            nome = f"Anexo {st['anexo']}".strip()
            base = f'{nome} ({base})' if z in ('cabecalho', 'titulo') else f'{nome}, {base}'
        p.loc = base

# ----------------------------------------------------------------------------- classificação das alterações
ARTIGOS = {'o', 'a', 'os', 'as', 'um', 'uma', 'uns', 'umas'}
CONTRACOES = {'do', 'da', 'dos', 'das', 'no', 'na', 'nos', 'nas', 'ao', 'aos', 'à', 'às', 'pelo', 'pela',
              'pelos', 'pelas', 'dum', 'duma', 'num', 'numa', 'deste', 'desta', 'neste', 'nesta'}
PREPOS = {'de', 'em', 'a', 'para', 'com', 'por', 'sobre', 'entre', 'até', 'ante', 'após', 'perante',
          'sem', 'sob', 'contra', 'desde'} | CONTRACOES
GENERO = [{'o', 'a'}, {'os', 'as'}, {'do', 'da'}, {'dos', 'das'}, {'no', 'na'}, {'nos', 'nas'},
          {'um', 'uma'}, {'pelo', 'pela'}, {'pelos', 'pelas'}, {'ao', 'à'}, {'aos', 'às'},
          {'este', 'esta'}, {'esse', 'essa'}, {'aquele', 'aquela'}, {'o', 'os'}, {'a', 'as'},
          {'do', 'dos'}, {'da', 'das'}, {'no', 'nos'}, {'na', 'nas'}]
TERMINACOES = {'', 's', 'es', 'a', 'o', 'as', 'os', 'm', 'am', 'em', 'ão', 'ões', 'ãos', 'ães', 'is',
               'l', 'r', 'u', 'ou', 'ram', 'e', 'i', 'ria', 'rão', 'rá', 'va', 'vam', 'ndo', 'da', 'do',
               'das', 'dos', 'eis', 'ais', 'al'}

CATEGORIAS = [  # (chave, texto do resumo) - na ordem em que aparecem no resumo
    ('concordancia', 'Alterada a concordância do texto'),
    ('gramatica', 'Corrigidos erros gramaticais / ortográficos'),
    ('regencia', 'Ajustada a regência (preposição)'),
    ('acentuacao', 'Incluída / corrigida a acentuação'),
    ('crase', 'Incluída / corrigida a crase'),
    ('artigo_inc', 'Incluídos artigos'),
    ('artigo_ret', 'Retirados artigos'),
    ('pontuacao', 'Ajustada a pontuação'),
    ('maiusculas', 'Ajustadas maiúsculas / minúsculas'),
    ('numeracao', 'Ajustada a numeração de itens / subitens'),
    ('numeros', 'Alterados números, datas ou valores'),
    ('termo', 'Substituídos termos / palavras'),
    ('reescrita', 'Escrita do texto alterada para melhor entendimento'),
    ('texto_inc', 'Incluída sugestão de texto'),
    ('texto_ret', 'Retirado texto'),
]
ROTULO = dict(CATEGORIAS)

def lev(a, b):
    if len(a) < len(b):
        a, b = b, a
    ant = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(ant[j] + 1, cur[j - 1] + 1, ant[j - 1] + (ca != cb)))
        ant = cur
    return ant[-1]

def par_tipo(a, b):
    """Classifica a troca de UMA palavra por outra."""
    al, bl = a.lower(), b.lower()
    if al == bl:
        return 'maiusculas'
    if sem_acento(al) == sem_acento(bl):
        if bl.startswith('à') and not al.startswith('à'):
            return 'crase'
        if al.startswith('à') and not bl.startswith('à'):
            return 'crase'
        return 'acentuacao'
    if any(ch.isdigit() for ch in a + b):
        return 'numeros'
    if {al, bl} in GENERO:
        return 'concordancia'
    if al in PREPOS and bl in PREPOS:
        return 'regencia'
    pre = len(os.path.commonprefix([sem_acento(al), sem_acento(bl)]))
    if pre >= 3 and al[pre:] in TERMINACOES and bl[pre:] in TERMINACOES:
        return 'concordancia'
    if lev(sem_acento(al), sem_acento(bl)) <= max(1, len(bl) // 5):
        return 'gramatica'
    return 'termo'

def classificar(ant, nov, inicio):
    ow, nw = re.findall(r'\w+', ant), re.findall(r'\w+', nov)
    if not ow and not nw:
        return 'pontuacao'
    if inicio and ow and nw and len(ow) <= 3 and len(nw) <= 3 and all(w.isdigit() for w in ow + nw):
        return 'numeracao'
    if not ow:
        return 'artigo_inc' if all(w.lower() in ARTIGOS | CONTRACOES for w in nw) else 'texto_inc'
    if not nw:
        return 'artigo_ret' if all(w.lower() in ARTIGOS | CONTRACOES for w in ow) else 'texto_ret'
    if ow == nw:
        return 'pontuacao'
    if len(ow) == len(nw):
        tipos = {par_tipo(a, b) for a, b in zip(ow, nw) if a != b}
        if len(tipos) == 1:
            t = tipos.pop()
            return 'termo' if (t == 'termo' and len(ow) > 2) else t
        if tipos <= {'concordancia', 'gramatica', 'acentuacao', 'crase', 'maiusculas', 'regencia'}:
            return 'concordancia' if 'concordancia' in tipos else 'gramatica'
        return 'reescrita' if len(ow) > 2 else 'termo'
    # tamanhos diferentes: só entraram/saíram artigos?
    sm = difflib.SequenceMatcher(None, [w.lower() for w in ow], [w.lower() for w in nw], autojunk=False)
    ins, dele, rep = [], [], False
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'insert':
            ins += nw[j1:j2]
        elif tag == 'delete':
            dele += ow[i1:i2]
        elif tag == 'replace':
            rep = True
    art = ARTIGOS | CONTRACOES
    if not rep and ins and not dele and all(w.lower() in art for w in ins):
        return 'artigo_inc'
    if not rep and dele and not ins and all(w.lower() in art for w in dele):
        return 'artigo_ret'
    if not rep and ins and not dele:
        return 'texto_inc'
    if not rep and dele and not ins:
        return 'texto_ret'
    return 'reescrita'

# ----------------------------------------------------------------------------- diff por palavra
RE_TOK = re.compile(OBJ + r'|\w+|[^\S\n]+|\n|[^\w\s]', re.UNICODE)

def tokens(txt):
    return [(m.start(), m.end(), m.group()) for m in RE_TOK.finditer(txt)]

def chave(t):
    if t.isspace():
        return '\n' if '\n' in t else ' '
    return t

def mesclar(ops, ot, nt):
    """Junta mudanças vizinhas separadas só por espaço/pontuação ou por uma palavrinha,
    para a marcação ficar legível (~~das normas vigentes~~ da norma vigente)."""
    ops = [list(o) for o in ops]
    def palavras(o):
        return sum(1 for i in range(o[1], o[2]) if re.match(r'\w', ot[i][2])) + \
               sum(1 for j in range(o[3], o[4]) if re.match(r'\w', nt[j][2]))
    mudou = True
    while mudou:
        mudou = False
        for k in range(1, len(ops) - 1):
            if ops[k][0] != 'equal' or ops[k - 1][0] == 'equal' or ops[k + 1][0] == 'equal':
                continue
            toks = [nt[j][2] for j in range(ops[k][3], ops[k][4])]
            pal = [t for t in toks if re.match(r'\w', t)]
            junta = (not pal and all(t.isspace() for t in toks)) or \
                    (len(pal) == 1 and len(pal[0]) <= 3 and len(toks) <= 3 and
                     palavras(ops[k - 1]) >= 3 and palavras(ops[k + 1]) >= 3)
            if junta:
                ops[k - 1:k + 2] = [['replace', ops[k - 1][1], ops[k + 1][2], ops[k - 1][3], ops[k + 1][4]]]
                mudou = True
                break
    return ops

# ----------------------------------------------------------------------------- escrita dos runs
ORDEM_RPR = ['rStyle', 'rFonts', 'b', 'bCs', 'i', 'iCs', 'caps', 'smallCaps', 'strike', 'dstrike', 'outline',
             'shadow', 'emboss', 'imprint', 'noProof', 'snapToGrid', 'vanish', 'webHidden', 'color', 'spacing',
             'w', 'kern', 'position', 'sz', 'szCs', 'highlight', 'u', 'effect', 'bdr', 'shd', 'fitText',
             'vertAlign', 'rtl', 'cs', 'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath']

def set_prop(rpr, nome, val=None):
    for el in rpr.findall(qn('w:' + nome)):
        rpr.remove(el)
    if val is False:
        return
    el = OxmlElement('w:' + nome)
    if val is not None:
        el.set(qn('w:val'), val)
    idx = ORDEM_RPR.index(nome)
    for c in rpr:
        n = local(c.tag)
        if n in ORDEM_RPR and ORDEM_RPR.index(n) > idx:
            c.addprevious(el); return
    rpr.append(el)

def preparar_rpr(rpr, tipo):
    r = copy.deepcopy(rpr) if rpr is not None else OxmlElement('w:rPr')
    for n in ('highlight', 'shd'):
        set_prop(r, n, False)
    if tipo == 'ins':
        set_prop(r, 'color', AZUL); set_prop(r, 'strike', False); set_prop(r, 'dstrike', False)
    elif tipo == 'del':
        set_prop(r, 'color', VERM); set_prop(r, 'strike'); set_prop(r, 'dstrike', False)
    return r

def novo_run(texto, rpr, tipo):
    r = OxmlElement('w:r')
    r.append(preparar_rpr(rpr, tipo))
    for parte in re.split(r'(\t|\n)', texto):
        if not parte:
            continue
        if parte == '\t':
            r.append(OxmlElement('w:tab'))
        elif parte == '\n':
            r.append(OxmlElement('w:br'))
        else:
            t = OxmlElement('w:t'); t.text = parte
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            r.append(t)
    return r

def run_objeto(run, tipo):
    r = copy.deepcopy(run)
    if tipo != 'eq':
        rpr = r.find(qn('w:rPr'))
        novo = preparar_rpr(rpr, tipo)
        if rpr is not None:
            r.remove(rpr)
        r.insert(0, novo)
    return r

def escrever(par, seq):
    """seq = [(char, rPr, run_objeto, tipo)] -> substitui os runs do parágrafo."""
    p = par.el
    for r in par.runs:
        if r.getparent() is not None:
            r.getparent().remove(r)
    for h in list(p.iter(qn('w:hyperlink'))):
        if h.find(qn('w:r')) is None and h.getparent() is not None:
            h.getparent().remove(h)
    grupos = []
    for ch, rpr, obj, tipo in seq:
        if obj is not None:
            grupos.append(('obj', obj, tipo)); continue
        if grupos and grupos[-1][0] == 'txt' and grupos[-1][2] is rpr and grupos[-1][3] == tipo:
            grupos[-1][1].append(ch)
        else:
            grupos.append(['txt', [ch], rpr, tipo])
    for g in grupos:
        if g[0] == 'obj':
            p.append(run_objeto(g[1], g[2]))
        else:
            p.append(novo_run(''.join(g[1]), g[2], g[3]))

def colorir_inteiro(par, tipo):
    seq = [(a[0], a[1], a[2], tipo) for a in par.atoms]
    escrever(par, seq)

# ----------------------------------------------------------------------------- comparação de parágrafos
def similaridade(a, b):
    sa, sb = re.findall(r'\w+', a.key.lower()), re.findall(r'\w+', b.key.lower())
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
    if sm.real_quick_ratio() < 0.4 or sm.quick_ratio() < 0.4:
        return 0.0
    return sm.ratio()

def alinhar_bloco(A, B, lim=0.45, reform=False):
    n, m = len(A), len(B)
    if n * m > 40000:
        return [('del', a, None) for a in A] + [('ins', None, b) for b in B]
    S = [[0.0 if (reform and (a.tabela or b.tabela)) else similaridade(a, b) for b in B] for a in A]
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            best = max(dp[i - 1][j], dp[i][j - 1])
            if S[i - 1][j - 1] >= lim:
                best = max(best, dp[i - 1][j - 1] + S[i - 1][j - 1])
            dp[i][j] = best
    ev, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and S[i - 1][j - 1] >= lim and dp[i][j] == dp[i - 1][j - 1] + S[i - 1][j - 1]:
            ev.append(('mod', A[i - 1], B[j - 1])); i -= 1; j -= 1
        elif j > 0 and (i == 0 or dp[i][j] == dp[i][j - 1]):
            ev.append(('ins', None, B[j - 1])); j -= 1
        else:
            ev.append(('del', A[i - 1], None)); i -= 1
    return ev[::-1]

def diff_paragrafo(o, n, mudancas):
    ot, nt = tokens(o.text), tokens(n.text)
    ops = mesclar(difflib.SequenceMatcher(None, [chave(t[2]) for t in ot], [chave(t[2]) for t in nt],
                                          autojunk=False).get_opcodes(), ot, nt)
    seq = []
    def rpr_viz(j):
        if not n.atoms:
            return None
        k = nt[j][0] if j < len(nt) else len(n.atoms) - 1
        return n.atoms[min(k, len(n.atoms) - 1)][1]
    houve = False
    for tag, i1, i2, j1, j2 in ops:
        na = n.atoms[nt[j1][0]:nt[j2 - 1][1]] if j2 > j1 else []
        oa = o.atoms[ot[i1][0]:ot[i2 - 1][1]] if i2 > i1 else []
        if tag == 'equal':
            seq += [(c, r, ob, 'eq') for c, r, ob in na]; continue
        ant, nov = ''.join(a[0] for a in oa), ''.join(a[0] for a in na)
        if not ant.strip() and not nov.strip():
            seq += [(c, r, ob, 'eq') for c, r, ob in na]; continue
        houve = True
        cat = classificar(ant, nov, inicio=(i1 == 0 or j1 == 0))
        mudancas.append({'tipo': cat, 'antigo': ant.strip(), 'novo': nov.strip(), 'local': n.loc})
        fb = rpr_viz(j1)
        seq += [(c, r if r is not None else fb, ob, 'del') for c, r, ob in oa]
        if oa and na and re.match(r'\w', ant[-1:] or ' ') and re.match(r'\w', nov[:1] or ' '):
            seq.append((' ', na[0][1], None, 'eq'))
        seq += [(c, r, ob, 'ins') for c, r, ob in na]
    if houve:
        escrever(n, seq)

def paragrafo_excluido(o, ref_new, doc_body):
    """Cria o w:p que mostra um parágrafo inteiro retirado (vermelho tachado)."""
    if o.el is not None:
        p = copy.deepcopy(o.el)
        ppr = p.find(qn('w:pPr'))
        if ppr is not None:
            for s in ppr.findall(qn('w:sectPr')):
                ppr.remove(s)
            for nm in ppr.findall(qn('w:numPr')):   # evita renumerar a lista nova
                ppr.remove(nm)
        for c in list(p):
            if local(c.tag) != 'pPr':
                p.remove(c)
        fake = Par(p); fake.runs = []
        rpr_fb = ref_new.atoms[0][1] if (ref_new is not None and ref_new.atoms) else None
        prefixo = (o.numtxt + ' ') if o.numtxt else ''
        seq = [(c, rpr_fb if not o.atoms else o.atoms[0][1], None, 'del') for c in prefixo]
        seq += [(c, r, ob, 'del') for c, r, ob in o.atoms]
        escrever(fake, seq)
        return p
    p = OxmlElement('w:p')
    ppr = OxmlElement('w:pPr'); jc = OxmlElement('w:jc'); jc.set(qn('w:val'), 'both'); ppr.append(jc)
    p.append(ppr)
    fake = Par(p)
    rpr_fb = ref_new.atoms[0][1] if (ref_new is not None and ref_new.atoms) else None
    escrever(fake, [(c, rpr_fb, None, 'del') for c, _, _ in o.atoms])
    return p

def eventos_bloco(O, N, lim=0.45, reform=False):
    def k(p):   # em anexo reformulado, célula de tabela nunca casa: a tabela antiga sai inteira tachada
        return '__tabela_%d__' % id(p) if (reform and p.tabela) else p.key
    sm = difflib.SequenceMatcher(None, [k(p) for p in O], [k(p) for p in N], autojunk=False)
    eventos = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            eventos += [('eq', O[i1 + k], N[j1 + k]) for k in range(i2 - i1)]
        elif tag == 'delete':
            eventos += [('del', o, None) for o in O[i1:i2]]
        elif tag == 'insert':
            eventos += [('ins', None, n) for n in N[j1:j2]]
        else:
            eventos += alinhar_bloco(O[i1:i2], N[j1:j2], lim, reform)
    return eventos

def comparar(old_pars, new_pars, body, reformulados=(), ignorar=()):
    """Compara por segmento (principal, Anexo A, Anexo B...). Em anexos 'reformulados' (layout novo),
    tabela antiga não casa com a nova: sai inteira tachada e o conteúdo novo sai em azul."""
    O = [p for p in old_pars if p.key]
    N = [p for p in new_pars if p.key]
    ordem = []
    for p in O + N:
        if p.anexo not in ordem:
            ordem.append(p.anexo)
    ordem.sort(key=lambda a: (a is not None, a or ''))
    eventos = []
    for seg in ordem:
        if seg in ignorar:          # anexo fora da comparação: fica como está no documento novo
            continue
        So = [p for p in O if p.anexo == seg]; Sn = [p for p in N if p.anexo == seg]
        eventos += eventos_bloco(So, Sn, 0.45, seg in reformulados)
    mud, pend, ultimo = [], [], None
    todos_old = [p for p in old_pars if p.key]
    def tabela_de(el):
        t = el.getparent() if el is not None else None
        top = None
        while t is not None and local(t.tag) != 'body':
            if local(t.tag) == 'tbl':
                top = t
            t = t.getparent()
        return top
    def blocos_excluidos(lista, ref):
        """Converte os parágrafos retirados em elementos a inserir; tabela antiga retirada por inteiro
        vira uma cópia da tabela, toda em vermelho tachado."""
        els, feitas = [], set()
        ids = {id(p) for p in lista}
        for od in lista:
            tb = tabela_de(od.el)
            if tb is not None:
                if id(tb) in feitas:
                    continue
                dentro = [p for p in todos_old if p.el is not None and tabela_de(p.el) is tb]
                if all(id(p) in ids for p in dentro):
                    feitas.add(id(tb))
                    cp = copy.deepcopy(tb)
                    for r in cp.iter(qn('w:r')):
                        rp = r.find(qn('w:rPr'))
                        novo = preparar_rpr(rp, 'del')
                        if rp is not None:
                            r.remove(rp)
                        r.insert(0, novo)
                    els.append(cp)
                    continue
            els.append(paragrafo_excluido(od, ref, body))
        return els
    def inserir_antes(n, lista):
        alvo = n.el
        tbn = tabela_de(n.el)
        if tbn is not None:
            primeiro = next((p for p in new_pars if p.el is not None and tabela_de(p.el) is tbn), None)
            if primeiro is n or not any(tabela_de(od.el) is not None for od in lista):
                alvo = tbn                           # não enfiar texto retirado dentro da célula da tabela nova
        els = blocos_excluidos(lista, n)
        ppr = alvo.find(qn('w:pPr')) if local(alvo.tag) == 'p' else None
        pb = ppr.find(qn('w:pageBreakBefore')) if ppr is not None else None
        if pb is not None and els:                   # a quebra de página do anexo passa para o texto retirado
            ppr.remove(pb)
            prim = els[0]
            if local(prim.tag) != 'p':
                prim = OxmlElement('w:p'); els.insert(0, prim)
            pp = prim.find(qn('w:pPr'))
            if pp is None:
                pp = OxmlElement('w:pPr'); prim.insert(0, pp)
            nb = OxmlElement('w:pageBreakBefore'); pst = pp.find(qn('w:pStyle'))
            (pst.addnext(nb) if pst is not None else pp.insert(0, nb))
        for el in els:
            alvo.addprevious(el)
    for tipo, o, n in eventos:
        if tipo == 'del':
            pend.append(o); continue
        if pend:
            inserir_antes(n, pend)
        for od in pend:
            mud.append({'tipo': 'texto_ret', 'antigo': od.key, 'novo': '', 'local': od.loc, 'paragrafo': True})
        pend = []
        if tipo == 'ins':
            colorir_inteiro(n, 'ins')
            mud.append({'tipo': 'texto_inc', 'antigo': '', 'novo': n.key, 'local': n.loc, 'paragrafo': True})
        elif tipo == 'mod':
            diff_paragrafo(o, n, mud)
        ultimo = n
    if pend:
        ancora = None
        if ultimo is not None:
            ancora = tabela_de(ultimo.el) or ultimo.el
        for el in blocos_excluidos(pend, ultimo):
            if ancora is not None:
                ancora.addnext(el); ancora = el
            else:
                sp = body.find(qn('w:sectPr'))
                (sp.addprevious(el) if sp is not None else body.append(el))
    for od in pend:
        mud.append({'tipo': 'texto_ret', 'antigo': od.key, 'novo': '', 'local': od.loc, 'paragrafo': True})
    return mud

# ----------------------------------------------------------------------------- resumo
def resumir(mud):
    linhas = []
    for cat, txt in CATEGORIAS:
        locs, qt = [], 0
        for m in mud:
            if m['tipo'] == cat:
                qt += 1
                l = m['local'] or 'texto'
                if l not in locs:
                    locs.append(l)
        if qt:
            onde = '; '.join(locs[:14]) + (f'; e mais {len(locs) - 14} ponto(s)' if len(locs) > 14 else '')
            linhas.append({'alteracao': f'{txt} ({qt})', 'onde': onde})
    return linhas

def data_br(d=None):
    d = d or datetime.date.today()
    return f'{d.day:02d}/{d.month:02d}/{d.year}'

def add_rico(par, texto, tam=10, cor=None, negrito=False):
    for i, parte in enumerate(re.split(r'<u>(.*?)</u>', texto)):
        if not parte:
            continue
        r = par.add_run(parte); r.font.size = Pt(tam); r.bold = negrito
        if i % 2:
            r.underline = True
        if cor:
            r.font.color.rgb = RGBColor.from_string(cor)

def sombrear(cel, cor='D9D9D9'):
    tcpr = cel._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), cor)
    tcpr.append(shd)

def gerar_resumo_docx(linhas, mud, arq_ant, arq_nov, saida):
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(1.5), Cm(2), Cm(2)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
    st.paragraph_format.space_after = Pt(0)
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_rico(t, 'RESUMO DAS ALTERAÇÕES', 12, negrito=True)
    t.paragraph_format.space_after = Pt(6)
    info = doc.add_paragraph()
    add_rico(info, f'Versão anterior: {os.path.basename(arq_ant)}   |   Versão nova: {os.path.basename(arq_nov)}'
                   f'   |   Comparado em {data_br()}', 9)
    leg = doc.add_paragraph(); leg.paragraph_format.space_after = Pt(6)
    add_rico(leg, 'Legenda: ', 9, negrito=True)
    add_rico(leg, 'texto incluído', 9, cor=AZUL)
    add_rico(leg, ' (azul);  ', 9)
    r = leg.add_run('texto retirado'); r.font.size = Pt(9); r.font.strike = True
    r.font.color.rgb = RGBColor.from_string(VERM)
    add_rico(leg, ' (vermelho tachado).', 9)
    if not linhas:
        add_rico(doc.add_paragraph(), 'Não foram encontradas diferenças de texto entre as versões.', 11)
    else:
        tab = doc.add_table(rows=1, cols=2); tab.style = 'Table Grid'; tab.autofit = False
        larg = [Cm(6.0), Cm(10.5)]
        for i, g in enumerate(tab._tbl.tblGrid.findall(qn('w:gridCol'))):
            g.set(qn('w:w'), str(int(larg[i].twips)))
        for i, h in enumerate(['Alteração', 'Onde']):
            c = tab.rows[0].cells[i]; c.width = larg[i]; sombrear(c)
            add_rico(c.paragraphs[0], h, 10, negrito=True)
        for l in linhas:
            cells = tab.add_row().cells
            for i, txt in enumerate([l['alteracao'], l['onde']]):
                cells[i].width = larg[i]
                add_rico(cells[i].paragraphs[0], txt, 10)
    if mud:
        inc = sum(1 for m in mud if m['antigo'] == '')
        ret = sum(1 for m in mud if m['novo'] == '')
        sub = len(mud) - inc - ret
        tot = doc.add_paragraph(); tot.paragraph_format.space_before = Pt(6)
        add_rico(tot, f'Total: {len(mud)} alterações ({inc} inclusões, {ret} exclusões e {sub} substituições).', 9)
    doc.save(saida)

# ----------------------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('antigo'); ap.add_argument('novo')
    ap.add_argument('-o', '--saida', default='.')
    ap.add_argument('--nome', help='nome-base dos arquivos de saída (padrão: nome do arquivo novo)')
    ap.add_argument('--resumo', help='JSON com o resumo revisado: [{"alteracao": "...", "onde": "..."}]')
    ap.add_argument('--manter-cores', action='store_true', help='não neutraliza cores/realces do original')
    ap.add_argument('--sem-resumo', action='store_true')
    ap.add_argument('--junto', action='store_true', help='resumo como última página do PDF do documento')
    ap.add_argument('--reformulado', action='append', default=[],
                    help='letra de anexo com layout novo: tabela antiga toda tachada + novo todo azul (repetível)')
    ap.add_argument('--ignorar-anexo', action='append', default=[],
                    help='letra de anexo a deixar fora da comparação (ex.: anexo que ainda será juntado)')
    a = ap.parse_args()

    os.makedirs(a.saida, exist_ok=True)
    nome = a.nome or re.sub(r'[^\w\-]+', '_', os.path.splitext(os.path.basename(a.novo))[0])
    tmp = tempfile.mkdtemp(prefix='cmp_')
    neutro = not a.manter_cores

    doc_o, old = carregar(a.antigo, tmp, neutro)
    doc_n, new = carregar(a.novo, tmp, neutro)
    if doc_o is None:
        old = pars_de_texto(old)
    if doc_n is None:
        doc_n, new = docx_de_texto(new)
    rotular(old); rotular(new)

    mud = comparar(old, new, doc_n.element.body, a.reformulado, a.ignorar_anexo)
    for m in mud:
        m['rotulo'] = ROTULO.get(m['tipo'], m['tipo'])
    json.dump(mud, open(os.path.join(a.saida, 'alteracoes.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    docx_out = os.path.join(a.saida, f'{nome}_comparado.docx')
    doc_n.save(docx_out)
    pdf_doc = soffice(docx_out, 'pdf', tmp)

    pdf_out = os.path.join(a.saida, f'{nome}_comparado.pdf')
    pdf_res = os.path.join(a.saida, f'{nome}_resumo_alteracoes.pdf')
    linhas = None
    if not a.sem_resumo:
        linhas = json.load(open(a.resumo, encoding='utf-8')) if a.resumo else resumir(mud)
        json.dump(linhas, open(os.path.join(a.saida, 'resumo_auto.json' if not a.resumo else 'resumo_usado.json'),
                               'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        rdocx = os.path.join(tmp, 'resumo.docx')
        gerar_resumo_docx(linhas, mud, a.antigo, a.novo, rdocx)
        pdf_r = soffice(rdocx, 'pdf', tmp)
    from pypdf import PdfWriter
    if a.junto and linhas is not None:               # documento + resumo num PDF só (só se pedirem)
        w = PdfWriter()
        for pth in (pdf_doc, pdf_r):
            w.append(pth)
        with open(pdf_out, 'wb') as f:
            w.write(f)
    else:                                            # padrão: dois PDFs separados
        shutil.copy(pdf_doc, pdf_out)
        if linhas is not None:
            shutil.copy(pdf_r, pdf_res)
    shutil.rmtree(tmp, ignore_errors=True)

    cont = {}
    for m in mud:
        cont[m['tipo']] = cont.get(m['tipo'], 0) + 1
    print(f'PDF documento: {pdf_out}')
    if linhas is not None and not a.junto:
        print(f'PDF resumo: {pdf_res}')
    print(f'DOCX: {docx_out}\nAlterações: {len(mud)}')
    for k, v in cont.items():
        print(f'  {ROTULO.get(k, k)}: {v}')

if __name__ == '__main__':
    main()
```