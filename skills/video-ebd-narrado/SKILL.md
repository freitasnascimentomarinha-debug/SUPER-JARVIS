---
name: "video-ebd-narrado"
description: "Cria vídeo didático narrado de EBD (história da igreja/doutrina): roteiro revisado, voz ElevenLabs, cenas animadas com legendas sincronizadas, render no sandbox e publicação no site ipbpenha."
---

# Vídeo de EBD narrado (padrão "Dort e a última palavra")

Receita completa do vídeo "Dort e a última palavra" (EBD da Igreja Presbiteriana da Penha, 1080p, ~11 min, 12 cenas, voz Thiago). O Marcus disse: "Ficou perfeito" e "a narrativa tá impecável". Reproduza o mesmo nível: roteiro primeiro, depois áudio, depois imagem sincronizada com a voz.

Use junto com a skill `conteudo-cristao-reformado` (ARA, CFW, sem fatos inventados) e a `video-making` (um arquivo por cena, concat com `-c copy`).

## 1. Quando usar
Pedido de vídeo para EBD a partir de um PPTX/PDF/tema (Reforma, Calvino, Westminster, Knox, outro sínodo, doutrina). Entrega: MP4 no flow do ElevenLabs. Depois, se o Marcus mandar o link do YouTube, publicar no site.

## 2. Fluxo (siga a ordem)
1. Ler o material anexo (`/mnt/user-data/uploads/`). Para fatos históricos, conferir em fontes (WebSearch/WebFetch). Datas, nomes e números só entram se estiverem na fonte.
2. Escrever o roteiro (seção 3) e **mostrar os textos ao Marcus antes de gerar áudio**. Ele revisa palavra por palavra e já corrigiu o rumo várias vezes. Só gerar depois do "pode gerar".
3. Gerar um áudio por cena no ElevenLabs (seção 4).
4. Montar as cenas no sandbox (seções 5 a 7).
5. Renderizar uma cena por chamada, juntar, conferir (seção 8).
6. Entregar o link do flow e dizer o nome do nó, o tamanho e a duração. Dizer honestamente o que não foi visto (quadros).
7. Publicar no site só com o link do YouTube e o OK do Marcus (seção 10).

## 3. Roteiro: o que fez a narrativa funcionar
- **Abertura com uma pergunta que o ouvinte sente**: "Duas pessoas ouvem o mesmo Evangelho. Uma crê. A outra não. Por quê?". O vídeo inteiro responde isso e volta às "duas pessoas" no meio (cena 11) e no fim.
- **Sequência**: pergunta; cenário histórico (datas curtas, linha do tempo); personagens e disputa; os cinco pontos do outro lado, explicados em palavras simples; o concílio/sínodo e o que fez; a resposta doutrinária ponto a ponto; consequências históricas (inclusive as injustiças do Estado: "a espada do Estado não é arma do Evangelho"); o que é o movimento hoje; a pergunta de fundo (heresia?); a consequência prática no coração; a objeção e a responsabilidade; fecho pastoral.
- **Um bloco de ideia por cena**, cada cena com 250 a 1.300 caracteres (~20 s a ~2 min). Cena longa demais estoura o render (seção 7): quebre em duas se passar de ~100 s de áudio.
- **Termo técnico: explicar antes, nomear depois.** Cada ponto do adversário vem com "Isto é, ..." em frase curta.
- **Justiça com o outro lado**, sem diluir a conclusão: "É justo dizer: os arminianos negam que a fé seja mérito... e muitos são humildes e dão toda a glória a Deus. Mas, na prática, isso é difícil de sustentar." Isso deu credibilidade à conclusão firme.
- **Contra o orgulho reformado**, antes do fecho: "um reformado também pode se orgulhar, até da doutrina da graça".
- **Fecho**: Ef 2:8-9, convite ("Venha a Cristo", Jo 6:37), "A última palavra na salvação é do Senhor... Somente a Deus a glória."
- **Texto bíblico em ARA**, lido por extenso sem sigla. Fale "Está em Lucas 11" depois da citação. Nunca escreva "Jo 10:28" no texto de áudio.
- **Escreva para ouvir**: frases curtas, números por extenso quando a leitura pedir ("vinte e seis teólogos de oito igrejas"), sem parênteses, sem siglas (diga "Confissão de Fé de Westminster").
- **Conteúdo exato que o Marcus exigiu (respeite a terminologia dele)**:
  - A conclusão é dita direta e sem rodeio: "Ao ensino, chamamos heresia. Às pessoas, não julgamos: quem confia somente em Cristo é salvo por Cristo."
  - Ele disse que "erro grave" só entra ao falar do impasse de hoje, e que alguns preferem esse termo "por conveniência social". Nunca narre o ensino como "erro" no restante.
  - Não escreva "nossa igreja concluiu"; o vídeo é visto só na igreja, então a conclusão é o óbvio da casa.
  - Não escreva que Armínio rejeitava Pelágio (ele diz que isso não passa pano para outra heresia).
  - Não afirme como fato que os reformadores calaram "por pura política", nem que a maioria dos cristãos é assembleiana/wesleyana. Se quiser dizer algo assim, marque como interpretação, ou omita.
  - Argumento lógico para heresia: o ensino repete a raiz de Pelágio; Pelágio foi condenado como herege; logo, levado às últimas consequências, é heresia. Cite os Cânones (que o ensino "traz de volta do inferno o erro pelagiano") e peça ao Marcus conferir a tradução usada na igreja (Cânones III/IV art. 10 e Rejeição II, 3).
  - Na prática: se o homem é agente de parte da ação de ir até Deus por vontade própria, parte da obra passa a ser dele e a glória deixa de ser só de Deus (cena 11). Soma-se o efeito no coração (achar-se melhor, perder misericórdia e paciência com quem não está em Cristo ou se afastou, Gl 6:1 "restaurai com brandura").
  - A objeção "Deus assim é cruel, insensível, determinista" responde-se com Rm 9:20-21 (o Oleiro e o barro, eco de Is 45 e Jr 18), e logo em seguida a responsabilidade: Deus ouve oração (Lc 11:13), intercessão (Rm 8:26; Tg 5:16), e a onisciência de Deus não é desculpa para não evangelizar, orar nem amar (Rm 10:14).
  - Perseverança: o quinto ponto remonstrante estava "em aberto", mas eles começaram a inclinar-se para a perda da salvação, e isso soa estranho: quem nasceu de novo pode morrer? (Jo 10:28).
- **Erros que ele apontou (não repita)**: reescrever o pedido dele com suas palavras; suavizar a conclusão; trocar "heresia" por "erro"; juntar coisas que ele não pediu. Aplique o que ele pediu **literalmente**, mostre o texto, só então gere.
- Fatos que já foram conferidos para Dort e podem servir de modelo de rigor: sínodo aberto em 13/11/1618; presidente Johannes Bogerman; 26 teólogos de 8 igrejas de fora; remonstrantes liderados por Simão Episcópio, sem voto; dispensados por Bogerman em 14/01/1619 após semanas de discursos e disputas sobre o rito; mais de cem pastores perderam o cargo; Oldenbarnevelt decapitado após tribunal político (não pelo sínodo); Grócio fugiu num baú de livros; remonstrantes toleradas por volta de 1630.

## 4. Áudio no ElevenLabs
- Ferramentas: `creative_create_flow`, nós de fala, `creative_update_node`, `creative_run_flow_nodes`, `creative_get_flow_node`, `account_get_usage`. Carregue os esquemas com ToolSearch.
- Voz: **Thiago** (`voice_id` ELBrtmIkk40wCZ5YnlwM), modelo `eleven_v4`, `mp3_44100_128`. O Marcus aprovou essa voz; só mude se ele pedir.
- **Um nó de fala por cena**, em um mesmo flow. Nome do nó = número da cena.
- **Sempre `generations_count=1`.** O padrão é 2 takes e dobra o custo.
- Custo medido: **1 crédito por caractere** (um texto de 1.063 caracteres custou 1.063). O vídeo de Dort tem ~10 mil caracteres. O plano Creator tem 121.356 por ciclo. Informe o saldo com `account_get_usage` (`character_count` usado e `character_limit`).
- Para mudar uma cena: `creative_update_node` com o texto novo, depois `creative_run_flow_nodes` só naquele nó. Não rode todos de novo.
- **Cuidado ao copiar o áudio para o sandbox**: só copie depois que a geração terminou. Se copiar cedo, vem o áudio antigo e a sincronia falha (aconteceu na cena 12: 15/22 âncoras). Confira com ffprobe se a duração mudou e se o número de âncoras fecha.
- Gerar também uma imagem de apoio (nó de imagem) e/ou usar imagens históricas de domínio público (Wikimedia Commons); o rodapé final diz "Imagens históricas: domínio público (Wikimedia Commons)". Não baixar foto de figura pública da web para o arquivo.

## 5. Sandbox (`creative_execute_sandbox`)
- Offline; tem ffmpeg, ffprobe, PIL, numpy. Cobra por segundo de execução. Teto de 180 s por comando. Processo em segundo plano morre entre chamadas. `pkill` não existe.
- Falha intermitente "failed to prepare workspace": sem custo, espere e repita com comando menor. **Nunca duas chamadas ao mesmo tempo na mesma sessão.**
- Reaproveite a sessão (`session_id`) para manter `/workspace/dort` (código), `/workspace/in` (áudios `s01.mp3`...`s12.mp3` e `img.jpg`) e `/workspace/w` (cenas `sceneNN.mp4`).
- Entradas: `inputs=[{node_id, filename:'s05.mp3'}]`. Saídas: tudo em `$OUT` vira nó no flow.
- Use `size="large"` (4 vCPU) só para render; ~2x mais rápido e 2x o preço.
- Comando que passa de `wait_seconds` volta `status: running` com `run_id`: use `creative_get_sandbox_run` (wait até 180) e não repita o comando.

## 6. Motor de vídeo (recriar em `/workspace/dort/build.py`)
Visual: 1920x1080, 30 fps, fonte FreeSerif, paleta `NAVY (11,17,32)`, `GOLD (214,175,98)`, `CREAM (242,232,208)`, `RED (150,52,40)`, `SOFT (30,42,72)`. Fundo = imagem histórica desfocada, escurecida, com tinta azul e vinheta, com zoom lento (Ken Burns). Sobre o fundo entram **camadas PNG** em momentos exatos da fala. Legenda queimada, centralizada embaixo.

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
- Em `size=large`, `PAR=4`, o render leva ~1,0 a 1,6x a duração da cena. Cena de ~100 s de áudio levou 107 s; cena de ~125 s levou 167 s (perto do teto de 170 s).
- **Renderize UMA cena por chamada** quando tiver mais de ~80 s. Cenas curtas (≤45 s) podem ir juntas (ex.: `ONLY=5,10`).
- Use `timeout 170 python3 build.py`. Se estourar, a saída vem **vazia** e o arquivo da cena fica com a data antiga: confira o horário do `sceneNN.mp4` antes de dar por concluído.
- Refaça só as cenas que mudaram e junte tudo de novo com `concat -c copy` (a skill `video-making` manda isso).

## 8. Conferência antes de entregar
1. Todas as cenas com âncoras `X/X`.
2. Duração total e resolução: `ffprobe` (esperado 1920x1080, h264+aac).
3. Duração de cada áudio mudou quando o texto mudou; créditos cobrados ≈ número de caracteres.
4. Extraia 1 quadro por cena nova para olhar o layout (texto cortado, sobreposição com legenda). Se não for possível ver os quadros, diga isso ao Marcus e peça que confira as telas novas.
5. Nomeie as versões `..._v2.mp4`, `..._v3.mp4`. O arquivo antigo continua no flow.

## 9. Padrões de tela já aprovados (reaproveite)
- **Cena 1**: título grande em 3 linhas ("Quem tem a / ÚLTIMA PALAVRA / na salvação?"), filete dourado, e uma linha menor com local e datas quando a voz chega.
- **Linha do tempo**: ano grande dourado sobre bolinha, legenda creme embaixo, cada marco entra com `slide=30` quando a voz fala o fato.
- **Cartão de ponto**: caixa creme com número em círculo vermelho e frase curta (um por artigo/ponto). Frase de cartão ≤ ~52 caracteres a fonte 44.
- **Três cartões lado a lado** (caixa azul escura, borda dourada, título dourado, corpo creme).
- **Faixa inferior de destaque** (y 770–850): resume a tese da cena ("Ao ensino, heresia. Às pessoas, não julgamos.").
- **Citação bíblica**: referência em dourado no topo, texto em itálico creme grande, visível enquanto a voz lê (`t_in` na frase, `t_out` na seguinte).
- **Diagrama de decisão** (cena 11): nós arredondados e setas, "A mesma ajuda da graça" → "Uma creu" / "A outra não" → "O que fez a diferença?" → balões "Fui mais humilde...".
- **Fecho**: fundo azul liso, cruz desenhada, versículo central, "Somente a Deus a glória." em dourado grande, e por último o crédito pequeno ("Imagens históricas: domínio público (Wikimedia Commons) · Baseado na apresentação ...") com `s.extra=3.2`.
- Sem emojis; tipografia serifada; margens iguais; contraste alto.

## 10. Publicação no site ipbpenha
Só depois de o Marcus subir no YouTube (não listado) e mandar o link. O sandbox do ElevenLabs é offline e não publica no YouTube, e não há conector do YouTube ligado.
```bash
cd /home/claude/ipbpenha && git pull -q   # repo freitasnascimentomarinha-debug/ipbpenha
pip install -q --break-system-packages -r requirements.txt   # se o Django faltar
python manage.py publicar --secao doutrina-biblica --categoria video \
  --video "https://youtu.be/XXXX" --titulo "..." --subtitulo "..." --resumo "..." \
  --referencia "Ef 2.8-9; Jo 6.37" --tags ... --skill video-making
python manage.py checar_conteudo && python manage.py test
git add conteudo/ dados/versoes_arquivos.json && git commit && git push
```
- O Marcus liberou o push quando mandou o link e disse "pode subir". Sem esse pedido, mostre o resultado e peça o OK.
- PDFs de apoio vão em `--categoria documento --pdf arquivo.pdf`. Para materiais de história da igreja, use `--frase` com uma frase da época **tirada do próprio material** (ex.: Lutero em Worms: "...a minha consciência está presa à Palavra de Deus."; lema de Calvino "Cor meum tibi offero, Domine, prompte et sincere"; Knox sobre Genebra: "A mais perfeita escola de Cristo..."). Não invente citação; o PDF avisa quando a frase é duvidosa (ex.: "Aqui estou, não posso fazer outra coisa" talvez tenha sido acrescentada depois).
- Informe: caminho da página, campos preenchidos por conta própria (subtítulo, resumo, tags), e que o endereço no ar não foi aberto.

## 11. Comunicação com o Marcus
- Português do Brasil, direto, sem enrolar. Mostre o texto novo da cena e o custo em créditos antes de gerar; ele aprova com "pode gerar".
- Diga o saldo de créditos quando ele perguntar (uso em `character_count`).
- Diga o que **não** foi conferido (quadros de tela, endereço publicado).
- Lembrete padrão no fim do vídeo de doutrina: conferir a citação de documento confessional na tradução usada pela igreja.
- Ele quer sistemas que se repetem: ofereça transformar cada novo vídeo em skill atualizada.