---
name: "video-ebd-narrado"
description: "Cria vídeo didático narrado de EBD (história da igreja/doutrina): roteiro revisado, voz narrada, cenas animadas com legendas sincronizadas, render no sandbox e publicação no canal/site do usuário. Use quando o usuário pedir um vídeo narrado para EBD a partir de um PPTX/PDF/tema (história da igreja, doutrina, sínodo, confissão de fé)."
---

# Vídeo de EBD narrado

Receita completa de vídeo didático narrado de EBD (1080p, ~11 min, 12 cenas, voz
narrada aprovada pelo usuário). Padrão de qualidade a reproduzir: roteiro
primeiro, depois áudio, depois imagem sincronizada com a voz.

Use junto com uma skill de conteúdo cristão reformado (para checar fatos e
doutrina, sem inventar dados) e com a skill de produção de vídeo do ambiente
(um arquivo por cena, concat com `-c copy`).

## 1. Quando usar
Pedido de vídeo para EBD a partir de um PPTX/PDF/tema (história da igreja,
doutrina, sínodo, confissão de fé). Entrega: MP4 no flow do serviço de voz.
Depois, se o usuário mandar o link do vídeo publicado, publicar no site/canal
dele.

## 2. Fluxo (siga a ordem)
1. Ler o material anexo. Para fatos históricos, conferir em fontes (busca na
   web). Datas, nomes e números só entram se estiverem na fonte.
2. Escrever o roteiro (seção 3) e **mostrar os textos ao usuário antes de gerar
   áudio**. Ele revisa palavra por palavra. Só gerar depois do "pode gerar".
3. Gerar um áudio por cena no serviço de voz (seção 4).
4. Montar as cenas no sandbox (seções 5 a 7).
5. Renderizar uma cena por chamada, juntar, conferir (seção 8).
6. Entregar o link do flow e dizer o nome do nó, o tamanho e a duração. Dizer
   honestamente o que não foi visto (quadros).
7. Publicar só com o link do vídeo e o OK do usuário (seção 10).

## 3. Roteiro: o que fez a narrativa funcionar
- **Abertura com uma pergunta que o ouvinte sente**: exemplo fictício — "Duas
  pessoas ouvem o mesmo Evangelho. Uma crê. A outra não. Por quê?". O vídeo
  inteiro responde isso e volta às "duas pessoas" no meio e no fim.
- **Sequência** (exemplo fictício, tema "o sínodo de Valdoria"): pergunta;
  cenário histórico (datas curtas, linha do tempo); personagens e disputa; os
  pontos do outro lado, explicados em palavras simples; o concílio/sínodo e o
  que fez; a resposta doutrinária ponto a ponto; consequências históricas
  (inclusive as injustiças do Estado: "a espada do Estado não é arma do
  Evangelho"); o que é o movimento hoje; a pergunta de fundo; a consequência
  prática no coração; a objeção e a responsabilidade; fecho pastoral.
- **Um bloco de ideia por cena**, cada cena com 250 a 1.300 caracteres (~20 s a
  ~2 min). Cena longa demais estoura o render (seção 7): quebre em duas se
  passar de ~100 s de áudio.
- **Termo técnico: explicar antes, nomear depois.** Cada ponto do outro lado
  vem com "Isto é, ..." em frase curta.
- **Justiça com o outro lado**, sem diluir a conclusão: reconheça o que o outro
  lado acerta e onde seus defensores são sinceros, e só então sustente a
  conclusão firme. Isso dá credibilidade ao vídeo.
- **Contra o orgulho do próprio lado**, antes do fecho: lembre que quem defende
  a doutrina certa também pode se orgulhar — até da própria doutrina.
- **Fecho**: texto bíblico central, convite ("Venha a Cristo"), e a conclusão
  em uma frase ("A última palavra na salvação é do Senhor... Somente a Deus a
  glória.").
- **Texto bíblico na tradução adotada pelo usuário**, lido por extenso sem
  sigla. Fale "Está em Lucas 11" depois da citação. Nunca escreva "Jo 10:28" no
  texto de áudio.
- **Escreva para ouvir**: frases curtas, números por extenso quando a leitura
  pedir ("vinte e seis teólogos de oito igrejas"), sem parênteses, sem siglas
  (diga "Confissão de Fé de Westminster").
- **Respeite a terminologia do usuário literalmente**: aplique o que ele pediu
  sem reescrever com suas palavras, sem suavizar a conclusão e sem juntar coisas
  que ele não pediu. Mostre o texto, só então gere.
- **Marque interpretação como interpretação**: não afirme como fato o que é
  leitura histórica controversa (motivações políticas, maiorias estatísticas).
  Se quiser dizer algo assim, marque como interpretação, ou omita.
- **Erros a não repetir**: reescrever o pedido do usuário com suas palavras;
  suavizar a conclusão; trocar o termo que ele escolheu por um mais brando;
  juntar coisas que ele não pediu.

## 4. Áudio no serviço de voz
- Ferramentas: criação de flow, nós de fala, atualização de nó, execução de
  nós, leitura de nó e consulta de uso. Carregue os esquemas com ToolSearch.
- Voz: **a voz aprovada pelo usuário** (configure o `voice_id` nas configurações
  do projeto; só mude se ele pedir). Modelo e formato de saída conforme o
  serviço (ex.: modelo v4, mp3 44,1 kHz 128 kbps).
- **Um nó de fala por cena**, em um mesmo flow. Nome do nó = número da cena.
- **Sempre `generations_count=1`.** O padrão é 2 takes e dobra o custo.
- Custo: em geral **1 crédito por caractere** — informe o custo estimado antes
  de gerar e o saldo com a consulta de uso (`character_count` usado e
  `character_limit`).
- Para mudar uma cena: atualize o nó com o texto novo, depois execute só
  naquele nó. Não rode todos de novo.
- **Cuidado ao copiar o áudio para o sandbox**: só copie depois que a geração
  terminou. Se copiar cedo, vem o áudio antigo e a sincronia falha. Confira com
  ffprobe se a duração mudou e se o número de âncoras fecha.
- Gere também uma imagem de apoio (nó de imagem) e/ou use imagens históricas de
  domínio público (ex.: Wikimedia Commons); o rodapé final diz "Imagens
  históricas: domínio público (Wikimedia Commons)". Não baixar foto de figura
  pública da web para o arquivo.

## 5. Sandbox (`creative_execute_sandbox`)
- Offline; tem ffmpeg, ffprobe, PIL, numpy. Cobra por segundo de execução. Teto
  de 180 s por comando. Processo em segundo plano morre entre chamadas. `pkill`
  não existe.
- Falha intermitente "failed to prepare workspace": sem custo, espere e repita
  com comando menor. **Nunca duas chamadas ao mesmo tempo na mesma sessão.**
- Reaproveite a sessão (`session_id`) para manter `/workspace/<projeto>`
  (código), `/workspace/in` (áudios `s01.mp3`...`s12.mp3` e `img.jpg`) e
  `/workspace/w` (cenas `sceneNN.mp4`).
- Entradas: `inputs=[{node_id, filename:'s05.mp3'}]`. Saídas: tudo em `$OUT`
  vira nó no flow.
- Use `size="large"` (4 vCPU) só para render; ~2x mais rápido e 2x o preço.
- Comando que passa de `wait_seconds` volta `status: running` com `run_id`: use
  a consulta de execução do sandbox (wait até 180) e não repita o comando.

## 6. Motor de vídeo (recriar em `/workspace/<projeto>/build.py`)
Visual: 1920x1080, 30 fps, fonte serifada, paleta `NAVY (11,17,32)`,
`GOLD (214,175,98)`, `CREAM (242,232,208)`, `RED (150,52,40)`,
`SOFT (30,42,72)`. Fundo = imagem histórica desfocada, escurecida, com tinta
azul e vinheta, com zoom lento (Ken Burns). Sobre o fundo entram **camadas PNG**
em momentos exatos da fala. Legenda queimada, centralizada embaixo.

### 6.1 Esqueleto e utilidades
```python
import os, sys, re, subprocess, math, bisect
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
E = os.environ.get
AUD = E('AUD','/workspace/in'); WORK = E('WORK','/workspace/w')
ONLY = [int(x) for x in E('ONLY','').split(',') if x]; PAR = int(E('PAR','4')); PREV = int(E('PREV','0'))
W,H,FPS = 1920,1080,30; LEAD,TAIL = 0.4,0.6
NAVY=(11,17,32); GOLD=(214,175,98); CREAM=(242,232,208); RED=(150,52,40); SOFT=(30,42,72)
# S = [("1","","texto da cena 1"), ...]  em narr.py (o terceiro item é o texto falado)
def F(sz,b=0,i=0):  # FreeSerif/Bold/Italic
    fp={(0,0):'FreeSerif.ttf',(1,0):'FreeSerifBold.ttf',(0,1):'FreeSerifItalic.ttf',(1,1):'FreeSerifBoldItalic.ttf'}[(b,i)]
    for base in ('/usr/share/fonts/truetype/freefont/','/usr/share/fonts/opentype/freefont/'):
        if os.path.exists(base+fp): return ImageFont.truetype(base+fp,sz)
    return ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','FreeSerif'+(':bold' if b else '')+(':italic' if i else '')]).decode(),sz)
def cv(): c=Image.new('RGBA',(W,H),(0,0,0,0)); return c,ImageDraw.Draw(c)
def wrap(d,t,font,maxw):
    L,cur=[],''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=font)<=maxw: cur=x
        else: L.append(cur); cur=w
    if cur: L.append(cur)
    return L
def para(d,x,y,t,font,fill,maxw,lh=None,align='l'):
    lh=lh or int(font.size*1.28)
    for ln in wrap(d,t,font,maxw):
        d.text((x,y),ln,font=font,fill=fill,anchor='ma' if align=='c' else 'la'); y+=lh
    return y
def rr(d,box,r,fill=None,outline=None,width=0): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def arrow(d,p,q,col,w=6,head=26):
    d.line((p,q),fill=col,width=w); a=math.atan2(q[1]-p[1],q[0]-p[0])
    d.polygon([q]+[(q[0]-head*math.cos(a+s),q[1]-head*math.sin(a+s)) for s in (.45,-.45)],fill=col)
def card(im,w,h,ang=0,centering=(.5,.3)):   # foto com moldura creme+dourada
    im=ImageOps.fit(im.convert('RGB'),(w,h),Image.LANCZOS,centering=centering)
    im=ImageOps.expand(ImageOps.expand(im,6,GOLD),12,CREAM).convert('RGBA')
    return im.rotate(ang,expand=True,resample=Image.BICUBIC) if ang else im
def mk_bg(im,bright=.3,blur=2,tint=.35,size=(3840,2160),cy=.5):  # 4K para o zoom não pixelar
    a=ImageOps.fit(im.convert('RGB'),size,Image.LANCZOS,centering=(.5,cy))
    if blur: a=a.filter(ImageFilter.GaussianBlur(blur*size[0]/1920))
    a=ImageEnhance.Brightness(a).enhance(bright); a=Image.blend(a,Image.new('RGB',size,NAVY),tint)
    m=Image.radial_gradient('L').resize(size).point(lambda v:int(v*.6))
    return Image.composite(Image.new('RGB',size,(0,0,0)),a,m)
def plain_bg(c1=SOFT):  # fundo liso com vinheta, para cenas de diagrama
    m=ImageOps.invert(Image.radial_gradient('L').resize((W,H)))
    return Image.composite(Image.new('RGB',(W,H),c1),Image.new('RGB',(W,H),NAVY),m.point(lambda v:int(v*.75)))
```

### 6.2 Sincronia pelo áudio real (a peça que torna o vídeo "perfeito")
O tempo de cada fala vem do **áudio gerado**, não de estimativa. `silencedetect` acha as pausas; as pausas entre frases são casadas com os finais de frase do texto por programação dinâmica; o resto é interpolado por peso de caracteres (vírgula/;/: pesam 3).
```python
def detect(path):
    p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',path,'-af','silencedetect=noise=-33dB:d=0.2','-f','null','-'],stderr=subprocess.PIPE,text=True).stderr
    out,st=[],None
    for ln in p.splitlines():
        m=re.search(r'silence_start: ([\d.]+)',ln)
        if m: st=float(m.group(1))
        m=re.search(r'silence_end: ([\d.]+)',ln)
        if m and st is not None: out.append((st,float(m.group(1)))); st=None
    if st is not None: out.append((st,1e9))
    return out

class Tm:
    def __init__(s,text,adur,path):
        s.text,s.adur=text,adur; sil=detect(path) if path else []
        ss,se,inner=0.0,adur,[]
        for a,b in sil:
            if a<0.08: ss=min(b,adur)
            elif b>=adur-0.12: se=a
            elif b-a>=0.27: inner.append((a+LEAD,b+LEAD))
        s.ss,s.se=ss+LEAD,se+LEAD
        ends=[m.end() for m in re.finditer(r'[.?!](?=\s)',text)]
        base=[1+(2 if c in ',;:' else 0) for c in text]; cum0=[0.0]
        for w in base: cum0.append(cum0[-1]+w)
        n,m=len(ends),len(inner); tot0=cum0[-1]
        pred=[s.ss+(s.se-s.ss)*(cum0[e]+7*k)/(tot0+7*n) for k,e in enumerate(ends)]
        mid=[(a+b)/2 for a,b in inner]; INF,C=1e9,1.5
        dp=[[0.0]*(m+1) for _ in range(n+1)]
        for i in range(n+1):
            for j in range(m+1):
                if i==0 and j==0: continue
                best=INF
                if i>0 and j>0:
                    c=abs(pred[i-1]-mid[j-1])
                    if c<=4.0: best=dp[i-1][j-1]+c
                if i>0: best=min(best,dp[i-1][j]+C)
                if j>0: best=min(best,dp[i][j-1]+C)
                dp[i][j]=best
        i,j,pairs=n,m,[]
        while i>0 or j>0:
            if i>0 and j>0 and abs(pred[i-1]-mid[j-1])<=4.0 and abs(dp[i][j]-(dp[i-1][j-1]+abs(pred[i-1]-mid[j-1])))<1e-9: pairs.append((i-1,j-1)); i-=1; j-=1
            elif i>0 and abs(dp[i][j]-(dp[i-1][j]+C))<1e-9: i-=1
            else: j-=1
        pairs.reverse(); s.matched,s.nends,s.nsil=len(pairs),n,m
        matched={ei for ei,_ in pairs}; unm={ends[k] for k in range(n) if k not in matched}
        cum=[0.0]
        for p_,w in enumerate(base): cum.append(cum[-1]+w+(7 if (p_+1) in unm else 0))
        s.cum=cum; knots=[(0,s.ss)]
        for ei,sj in pairs: knots+=[(ends[ei],inner[sj][0]),(ends[ei],inner[sj][1])]
        knots.append((len(text),s.se)); s.kp=[k[0] for k in knots]; s.kt=[k[1] for k in knots]
    def at(s,pos):
        k=bisect.bisect_right(s.kp,pos)-1
        if k>=len(s.kp)-1: return s.kt[-1]
        p1,p2=s.kp[k],s.kp[k+1]
        if p2==p1: return s.kt[k]
        return s.kt[k]+(s.kt[k+1]-s.kt[k])*(s.cum[pos]-s.cum[p1])/(s.cum[p2]-s.cum[p1])
    def T(s,sub):   # tempo em que a frase `sub` começa; KeyError se a frase não existe no texto
        i=s.text.find(sub)
        if i<0: raise KeyError(sub)
        return round(s.at(i),2)
```
**Regra de ouro**: o log de cada cena imprime `ancoras X/Y`. Tem de ser **X = Y**. Se faltar âncora, o áudio é de outra versão do texto: pare e confira.

### 6.3 Cena e camadas
```python
class Sc:
    def __init__(s,i,tm): s.i,s.tm,s.layers,s.bg,s.zoom,s.extra=i,tm,[],None,(1.0,1.0,.5,.5),0.0
    def T(s,sub): return s.tm.T(sub)
    def put(s,c,t_in,t_out=None,d=.6,slide=0,ax='y'):  # camada PNG que aparece quando a fala chega em t_in
        bb=c.getchannel('A').getbbox()
        if bb: s.layers.append(dict(im=c.crop(bb),x=bb[0],y=bb[1],t_in=t_in,t_out=t_out,d=d,slide=slide,ax=ax))
```
Cada cena é uma função `scN(s)`: define `s.bg=mk_bg(...)` e `s.zoom=(z0,z1,fx,fy)` (ex.: (1.0,1.06,.5,.5)), e chama `s.put(canvas, s.T('frase da narração'), t_out=s.T('outra frase'), slide=30)`. `s.extra=3.2` estende a cena no fim (usado no cartão de créditos).

### 6.4 Legendas queimadas
```python
def cues(text):   # uma legenda por frase; frase com mais de 108 caracteres é cortada na vírgula mais próxima do meio
    out=[]
    for m in re.finditer(r'.+?(?:[.?!](?=\s|$)|$)',text,re.S):
        a,b=m.start(),m.end()
        while a<b and text[a]==' ': a+=1
        out+=split_long(text,a,b)
    return out
def split_long(text,a,b,maxc=108):
    seg=text[a:b].rstrip()
    if len(seg)<=maxc: return [(a,a+len(seg))]
    cand=[a+m.end() for m in re.finditer(r'[,;:]\s',seg)] or [a+m.end() for m in re.finditer(r'\s',seg)]
    mid=a+len(seg)/2; k=min(cand,key=lambda p:abs(p-mid))
    return split_long(text,a,k)+split_long(text,k,a+len(seg))
SUBH=240; SUBY=H-60-240   # faixa da legenda: y 780 a 1020
def sub_png(txt,path):    # fonte 44, caixa escura arredondada, texto creme, ancorado embaixo
    im=Image.new('RGBA',(W,SUBH),(0,0,0,0)); d=ImageDraw.Draw(im)
    if txt:
        f=F(44); lines=wrap(d,txt,f,1560); lh=58; hh=len(lines)*lh+30
        ww=max(d.textlength(l,font=f) for l in lines)+70; y0=SUBH-hh
        rr(d,((W-ww)/2,y0,(W+ww)/2,SUBH),20,fill=(8,12,24,190))
        for n,l in enumerate(lines): d.text((W/2,y0+15+n*lh),l,font=f,fill=CREAM,anchor='ma')
    im.save(path)
```
A legenda ocupa aproximadamente y 870 a 1020 (2 linhas). **Todo conteúdo da tela fica acima de y≈860.** Faixas inferiores de destaque usam y 770–850.

### 6.5 Render de uma cena (ffmpeg)
- `total = áudio + LEAD(0.4) + TAIL(0.6) + s.extra`; `N = round(total*FPS)`.
- Fundo: `zoompan=z='z0+(z1-z0)*on/N':x='(iw-iw/zoom)*fx':y='(ih-ih/zoom)*fy':d=N:s=1920x1080:fps=30`.
- Cada camada: `format=rgba,loop=loop=-1:size=1,fade=t=in:st=t_in:d=d:alpha=1` e, se tiver `t_out`, `fade=t=out:st=t_out:d=0.5:alpha=1`; `overlay` com `enable='between(t,t_in,fim)'`. `slide` desloca a camada com `slide*pow(max(0,1-(t-t_in)/d),2)` (entrada suave).
- Legendas: lista `ffconcat` com um PNG por frase, cada um começando em `tm.at(inicio_da_frase)` e acabando 0.03 s antes da próxima; depois faz `overlay` em y=SUBY.
- Vídeo: `fade` de entrada e saída de 0.35 s, `libx264 -preset veryfast -crf 18 -pix_fmt yuv420p`, 30 fps. Áudio: `adelay` de LEAD, `apad`, `atrim` até `total`, AAC 160k 44,1 kHz estéreo.
- Escreva em `sceneNN.tmp.mp4` e renomeie para `sceneNN.mp4` só se o ffmpeg saiu com 0.
- Modo prévia: `PREV=1` (metade da resolução, `ultrafast`, crf 30) para testar o layout rápido.
- Cada cena imprime: `cena N: Xs, ancoras A/B (pausas n), camadas, legendas`.

## 7. Limites de tempo do render (aprendido na prática)
- Em `size=large`, `PAR=4`, o render leva ~1,0 a 1,6x a duração da cena. Cena de ~100 s de áudio levou ~107 s; cena de ~125 s levou ~167 s (perto do teto de 170 s).
- **Renderize UMA cena por chamada** quando tiver mais de ~80 s. Cenas curtas (≤45 s) podem ir juntas (ex.: `ONLY=5,10`).
- Use `timeout 170 python3 build.py`. Se estourar, a saída vem **vazia** e o arquivo da cena fica com a data antiga: confira o horário do `sceneNN.mp4` antes de dar por concluído.
- Refaça só as cenas que mudaram e junte tudo de novo com `concat -c copy` (a skill de produção de vídeo manda isso).

## 8. Conferência antes de entregar
1. Todas as cenas com âncoras `X/X`.
2. Duração total e resolução: `ffprobe` (esperado 1920x1080, h264+aac).
3. Duração de cada áudio mudou quando o texto mudou; créditos cobrados ≈ número de caracteres.
4. Extraia 1 quadro por cena nova para olhar o layout (texto cortado, sobreposição com legenda). Se não for possível ver os quadros, diga isso ao usuário e peça que confira as telas novas.
5. Nomeie as versões `..._v2.mp4`, `..._v3.mp4`. O arquivo antigo continua no flow.

## 9. Padrões de tela já aprovados (reaproveite)
- **Cena 1**: título grande em 3 linhas, filete dourado, e uma linha menor com local e datas quando a voz chega.
- **Linha do tempo**: ano grande dourado sobre bolinha, legenda creme embaixo, cada marco entra com `slide=30` quando a voz fala o fato.
- **Cartão de ponto**: caixa creme com número em círculo vermelho e frase curta (um por artigo/ponto). Frase de cartão ≤ ~52 caracteres a fonte 44.
- **Três cartões lado a lado** (caixa azul escura, borda dourada, título dourado, corpo creme).
- **Faixa inferior de destaque** (y 770–850): resume a tese da cena.
- **Citação bíblica**: referência em dourado no topo, texto em itálico creme grande, visível enquanto a voz lê (`t_in` na frase, `t_out` na seguinte).
- **Diagrama de decisão**: nós arredondados e setas, pergunta central e balões com as respostas possíveis.
- **Fecho**: fundo azul liso, símbolo desenhado, versículo central, frase final em dourado grande, e por último o crédito pequeno ("Imagens históricas: domínio público (Wikimedia Commons) · Baseado na apresentação ...") com `s.extra=3.2`.
- Sem emojis; tipografia serifada; margens iguais; contraste alto.

## 10. Publicação
Só depois de o usuário subir o vídeo no seu canal (ex.: YouTube, não listado) e mandar o link, e com o OK dele. O sandbox do serviço de voz é offline e não publica no YouTube, e não há conector de publicação ligado por padrão.
- O usuário liberou a publicação quando mandou o link e disse "pode subir". Sem esse pedido, mostre o resultado e peça o OK.
- Informe: caminho da página, campos preenchidos por conta própria (subtítulo, resumo, tags), e que o endereço no ar não foi aberto.
- Para materiais de apoio (PDFs), publique como documento vinculado ao vídeo.
- Para citações históricas de apoio, use uma frase da época **tirada do próprio material** (ex.: Lutero em Worms, lema de Calvino, Knox sobre Genebra). Não invente citação; quando a frase for duvidosa, avise (ex.: "Aqui estou, não posso fazer outra coisa" talvez tenha sido acrescentada depois).

## 11. Comunicação com o usuário
- Português do Brasil, direto, sem enrolar. Mostre o texto novo da cena e o custo em créditos antes de gerar; ele aprova com "pode gerar".
- Diga o saldo de créditos quando ele perguntar (uso em `character_count`).
- Diga o que **não** foi conferido (quadros de tela, endereço publicado).
- Lembrete padrão no fim do vídeo de doutrina: conferir a citação de documento confessional na tradução adotada pelo usuário.
- Ele quer sistemas que se repetem: ofereça transformar cada novo vídeo em skill atualizada.
