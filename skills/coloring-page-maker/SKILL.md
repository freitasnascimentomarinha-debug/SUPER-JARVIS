---
name: coloring-page-maker
description: >
  Faz folhinha de pintar para criança: pega uma imagem encontrada (foto,
  pôster, personagem) e transforma em traço preto e branco para colorir em
  folha A4, ou gera uma folhinha original. Use quando o usuário pedir
  desenho para pintar, folhinha de colorir, transformar foto em desenho
  para colorir, ou imprimir em A4.
---

# Folhinha de Pintar (coloring-page-maker)

Folhinha de pintar em preto e branco para criança, pronta para imprimir
em A4. Duas rotas: **A — fiel e gratuita** (pega uma imagem encontrada e
descolore/transforma em traço) e **B — redesenho por IA** (gera um desenho
novo). Verificado em 2026-12-04 com dois exemplos reais: tartaruguinhas
na praia e Guerreiras de K-Pop.

## Regras de ouro

- **Preto e branco, traço grosso, fundo branco.** Sem cinza, sem
  sombreamento, sem cor — é para a criança pintar.
- **Sempre conferir o resultado visualmente antes de entregar.** Line art
  de foto pode sair falhada, com linhas quebradas ou sujeira de fundo.
- **A4 na horizontal quando a fonte é paisagem** (3508×2480 a 300 DPI):
  o desenho cobre quase a folha inteira. A4 vertical (2480×3508) só quando
  a fonte é retrato. Margem de ~150 px (12 mm).
- **Entregar PNG + PDF.** O PDF é o formato de impressão.
- **Ser honesto sobre fidelidade.** Se a folha foi feita descolorindo uma
  imagem oficial, dizer isso. Se foi redesenhada por IA, dizer que pode
  ter detalhes diferentes do original — nunca afirmar que é o personagem
  oficial quando não for.

## Rota A — fiel e gratuita (imagem encontrada → line art)

A rota do pedido literal: "pegar uma imagem e descolorir". Tudo local,
grátis, sem chave, sem script de repositório. Ferramentas: OpenCV
(instalado no venv `~/workspace/venvs/doc-converters/`) + PIL/numpy.

1. **Achar a imagem.** Buscar a imagem do personagem/cena (image-search)
   e baixar o arquivo. **A fonte decide a qualidade: preferir imagem de
   corpo inteiro, com fundo branco ou simples e figura grande.** Pôster
   recortado corta braço e perna na borda — foi o que aconteceu com a
   Rumi v2 (faltou parte do braço, parte da perna, um pouco do rosto).
   Exemplo bom: imagem oficial de corpo inteiro em fundo branco
   (ex.: standee da Netflix, `~/workspace/refs/rumi-standee.jpg`).
   Guardar a referência em `~/workspace/refs/`.
2. **Recortar só a figura.** Antes de tudo, cortar título, legendas e
   bordas — e, se o fundo for poluído (textura, pontinhos, arabescos),
   recortar rente à figura. Foto com fundo poluído sem recorte vira
   line art suja.
3. **Gerar o traço (OpenCV Canny + fechar as linhas).** Receita
   verificada (v3, 2026-12-04):
   ```python
   import cv2, numpy as np
   img = cv2.imread('referencia.png')
   crop = img[y0:y1, x0:x1]              # só a figura
   gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
   blur = cv2.GaussianBlur(gray, (5,5), 0)
   edges = cv2.Canny(blur, 40, 120)      # se faltar linha fraca, tentar (30, 90)
   closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((3,3), np.uint8), iterations=1)  # fecha os traços
   thick = cv2.dilate(closed, np.ones((3,3), np.uint8), iterations=1)
   out = 255 - thick                     # traço preto em fundo branco
   cv2.imwrite('folhinha-lineart.png', out)
   ```
   Sem OpenCV, o fallback é Sobel com numpy (mesma ideia, linhas mais
   quebradas — preferir Canny). **Limiares mais baixos pegam mais linhas
   fracas mas trazem mais sujeira** — comparar as duas versões e ficar
   com a mais limpa.
4. **Conferir visualmente — checar os membros.** O traço tem que mostrar
   a figura inteira e reconhecível (rosto, roupa, detalhes) **e os
   membros têm que estar completos e fechados: os dois braços, as duas
   pernas, as mãos, os pés.** Se faltar pedaço, trocar a fonte por uma
   de corpo inteiro (não adianta baixar limiar — o que a foto cortou
   não volta) e/ou baixar os limiares do Canny; se sobrar sujeira,
   subir o blur ou recortar mais. Nunca entregar uma folha com membro
   cortado sem avisar.
5. **Montar em A4.** Receita verificada (PIL):
   ```python
   from PIL import Image
   src = Image.open('folhinha-lineart.png').convert('RGB')
   W, H = (3508, 2480) if src.width >= src.height else (2480, 3508)
   margin = 150
   scale = min((W-2*margin)/src.width, (H-2*margin)/src.height)
   nw, nh = int(src.width*scale), int(src.height*scale)
   page = Image.new('RGB', (W, H), 'white')
   page.paste(src.resize((nw, nh), Image.LANCZOS), ((W-nw)//2, (H-nh)//2))
   page.save('folhinha-A4.png')
   page.save('folhinha-A4.pdf', 'PDF', resolution=300.0)
   ```
6. **Conferir a página A4 visualmente** e entregar PNG + PDF.

### Exemplos prontos (verificados 2026-12-04)

- **Tartaruguinhas bebês na praia** (gerada): 4 tartaruguinhas,
  castelinho de areia, caranguejo, estrela-do-mar, sol sorrindo.
  `~/workspace/imagine_media/folhinha-tartaruguinhas-A4-paisagem.png`
  e `.pdf` (A4 paisagem).
- **Guerreiras de K-Pop** (imagem oficial descolorida): pôster oficial
  da Netflix em `~/workspace/refs/kpop-demon-hunters-poster.png` —
  Mira (cabelo rosa em rabo alto, camiseta "WON'T MISS", saia amarela),
  Rumi (cabelo lilás em coque alto, jaqueta bomber amarela, shorts
  jeans), Zoey (coques trançados com franja, bustiê verde floral,
  saia azul). Recorte (x 70–1130, y 250–1200), Canny (40, 120).
  `~/workspace/imagine_media/folhinha-guerreiras-kpop-A4-paisagem.png`
  e `.pdf` (A4 paisagem).

## Rota D — combinar técnicas: personagem + cenário

Uma folha só com a figura fica uma folha em branco — combinar a
personagem descolorida (Rota A) com um cenário gerado (Rota B), para
a criança colorir o show inteiro, não só a figura. Verificado
2026-12-04 (Rumi no palco de K-pop).

1. **Gerar o cenário em line art, sem personagem.** Prompt para o
   gerador de imagem: cena em preto e branco para colorir (palco de
   show, cidade ao fundo, holofotes, estrelas, notas musicais), traço
   preto grosso em fundo branco, sem sombreamento, sem cinza, sem cor,
   **sem pessoas**, com o centro vazio para a figura. Limiar para P&B
   puro (pixels < 200 viram preto, o resto branco).
2. **Fechar a espada (ou qualquer objeto translúcido).** Lâmina
   brilhante/translúcida não tem borda dura na foto — o Canny não acha
   o traço. Reparo honesto: desenhar a borda que falta como linha reta
   (a lâmina é reta na foto), ligando o cabo até a ponta. Ex.: Rumi
   v4, linha de (1085, 890) até (950, 1945), 3 px.
3. **Montar com máscara da silhueta.** A máscara sai da foto colorida
   (fundo branco puro): pixel não-branco = figura; dilatar um pouco
   (5×5) para cobrir a lâmina translúcida. Compor: onde está a máscara,
   o traço da figura; fora dela, o traço do cenário — assim nenhuma
   linha do cenário atravessa o corpo da figura.
4. **Posicionar a figura no cenário.** A figura tem que **pisar** no
   chão do cenário: escalar e alinhar os pés com a linha do piso
   (ex.: Rumi a 80%, pés em y 1755 no canvas 1500×2000, no piso do
   palco). Figura pequena demais flutua; grande demais cobre o cenário
   todo. Conferir visualmente antes de entregar.

Quando a foto tem fundo muito poluído ou o traço sai falhado, redesenhar
por IA no plano grátis — **avisando que pode mudar detalhes** e que o
plano grátis tem teto diário. Prompt documentado e testado (guias
públicos, 2026): *"Turn this photo into a printable coloring page for a
5-year-old: clean bold black outlines on a pure white background, no
shading, no grey, no color, large simple shapes."* Opções: ChatGPT
(plano grátis aceita foto) ou Google Gemini / Nano Banana (edição de
foto só para 18+). **Limite observado:** reproduzir um personagem com
fidelidade via geração foi bloqueado uma vez pelo check de integridade
da ferramenta de mídia (2026-12-04) — nesse caso, usar a Rota A.

**Canva — testado e aprovado (2026-12-04):** o conector do Canva
(`upload-asset-from-url` com a URL pública da foto + `generate-image`
com a foto como referência MEDIA e o prompt acima) devolveu uma
folhinha limpa da Rumi: traço fechado, espada inteira, braços, pernas
e botas completos — mais limpa que o Canny. **Mas é redesenho:**
a trança mudou de lugar, os patches da jaqueta ficaram diferentes, as
botas perderam os detalhes. Usar quando a limpeza importar mais que a
fidelidade exata; usar a Rota A quando a fidelidade à foto importar
mais. Arquivo: `~/workspace/imagine_media/folhinha-rumi-canva-A4.png`
e `.pdf`. **Figma — testado e não serve (2026-12-04):** o conector
tem 30 ferramentas e nenhuma converte foto em traço (nem `generate_figma_design`,
que precisa de um arquivo existente e não aceita imagem de referência).
O único caminho no Figma seria um plugin de terceiros no editor, que
precisa de login no navegador.

**Canva — cena de ação em grupo (2026-12-04, aprovado):** para
vários personagens juntos numa cena de ação, subir cada personagem
como referência separada e gerar com todas juntas. Receita verificada
(três guerreiras de K-pop):
1. Subir cada foto pelo `upload-asset-from-url` (URL pública) e guardar
   os `media_id`s. Ex.: Rumi `MAHczwOokBw` (standee Netflix),
   Mira `MAHcz95tGr4`, Zoey `MAHcz9_uKtI`.
2. `generate-image` com as três referências MEDIA e o prompt:
   *"Create a printable black and white coloring page for a child
   featuring the three girls from the reference photos together in one
   dynamic action scene fighting demons: [personagem 1] in the center
   with [arma], [personagem 2] on the left with [arma], [personagem 3]
   on the right, all in dynamic fighting poses, demons with glowing
   eyes in the background, city skyline at night, energy slashes and
   stars around them. Clean bold black outlines on a pure white
   background, no shading, no grey, no color, large simple shapes,
   keep each character as in the reference photos, full bodies."*
3. Poll de `get-generate-image-job` até SUCCESS; **baixar a imagem
   pelo `--json-output-file`** — as URLs nas saídas das ferramentas
   vêm com o token redatado (`token=<redacted>`) e o download direto
   falha; o arquivo JSON no disco tem a URL verdadeira.
4. Conferir visualmente: os três personagens reconhecíveis e de corpo
   inteiro, cena de ação legível, traços fechados. Arquivo:
   `~/workspace/imagine_media/folhinha-tres-guerreiras-acao-A4.png`
   e `.pdf` (A4 retrato, composição em camadas).

## Rota C — sites gratuitos (sem instalar nada)

Quando não der para fazer local, estes sites fazem foto → line art no
navegador, grátis, sem cadastro e sem marca d'água (verificados por
pesquisa em 2026-12-04, não testados ao vivo): **Makerfern**
(makerfern.com/coloring-page-maker — o melhor: traçado ilimitado no
próprio aparelho, A4 + PNG/PDF), **Image To Outline**
(worldons.com/tools/image-to-outline — preset "Coloring page", PDF A4),
**QiLing Tools** (qilingtools.com/en/image/line-art — sem limite),
**utilitykit.tools** (Sobel, PNG ou PDF A4), **AI Print Works**
(aiprintworks.com/tools/photo-to-coloring-page — pipeline DoG
documentado). **Canva** (já conectado ao usuário) também tem gerador
gratuito de página de colorir a partir de foto enviada. Com teto e por
isso fora da lista principal: Mimi Panda (2 grátis/7 dias), OpenColor,
ColorArt.ai, renoise.ai, Moda.app, Adobe Firefly.

## O que NÃO importar

Pesquisa em 2026-12-04 (skills.sh, X, comunidade chinesa de Muse no
Telegram — só o que é público, o grupo é fechado): **não existe skill
popular e gratuita que faça isso** — o teto da categoria é 55 installs.

- `dn-scribe/graphic-skills@coloring-book-generator` (55 installs, a
  mais baixada) — roda scripts e precisa de chave paga OpenAI/Gemini.
  Não instalar (regra de só-grátis + método seguro). O método dela
  (traço grosso, imagem de referência, pronto para imprimir) está
  aplicado nesta skill.
- `bedardandy/coloring-book-skill` (28) — desenha personagens
  originais paramétricos em vetor, não converte foto encontrada.
- `delorenj/creating-coloring-books` (13), `sundial-org/coloring-page`
  (5), `openclaw/coloring-page` (2) — pequenos, sem conversor de foto.
- `jdhruv14/line-art-animation` (196) — animação de line art em vídeo,
  não página de colorir.
- ComfyUI (Img2DrawingAssistants, LineartStandard, Anyline+MistoLine)
  — nós gratuitos de line art, mas exigem ComfyUI + GPU + modelos;
  não cabem nesta VM.
- X: nenhum post verificável recuperado; "o que o pessoal usa" vem de
  guias e roundups, não de posts do X. Comunidade chinesa: nenhum guia
  de colorir encontrado no que é público.

## Skills relacionadas

- `image-styles` — estilos de imagem quando a folhinha for gerada
  (não descolorida). `school-tutor` §8 — visual em movimento para
  ensinar; folhinha de pintar é outro trabalho (imprimir e colorir).
