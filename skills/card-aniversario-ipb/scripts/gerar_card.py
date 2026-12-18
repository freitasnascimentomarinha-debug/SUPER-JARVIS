#!/usr/bin/env python3
"""Gera card de aniversário IPB (1080x1080) com foto em círculo dourado.

Uso:
  python3 gerar_card.py --foto foto.jpg --nome "Diácono Luciano" --saida card.jpg
  python3 gerar_card.py --nome "Maria" --saida previa.jpg   # sem foto: placeholder

Opções: --igreja, --mensagem (use \\n), --versiculo, --referencia,
        --crop "x0,y0,x1,y1" (frações 0-1 da foto), --fundo caminho.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
SERIF = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANSR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIFI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--foto")
    ap.add_argument("--nome", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--igreja", default="1ª Igreja Presbiteriana da Penha")
    ap.add_argument("--mensagem", default="Louvamos a Deus por sua vida e por\nseu serviço fiel a Cristo e à Sua igreja.\nQue o Senhor renove suas forças,\nguarde seu coração e faça resplandecer\nsobre você a Sua graça.")
    ap.add_argument("--versiculo", default="“O Senhor te abençoe e te guarde;\no Senhor faça resplandecer o seu rosto\nsobre ti e tenha misericórdia de ti.”")
    ap.add_argument("--referencia", default="Números 6.24–25")
    ap.add_argument("--crop", default="0,0.03,0.82,0.85")
    ap.add_argument("--fundo", default=os.path.join(BASE, "fundo-aniversario-verde.webp"))
    a = ap.parse_args()

    W = 1080
    img = Image.open(a.fundo).convert("RGB").resize((W, W))
    d = ImageDraw.Draw(img, "RGBA")
    def f(p, s): return ImageFont.truetype(p, s)
    def c(t, y, font, fill=(255, 255, 255), sp=6):
        d.multiline_text((W/2+2, y+2), t, font=font, fill=(0, 0, 0, 120), anchor="ma", align="center", spacing=sp)
        d.multiline_text((W/2, y), t, font=font, fill=fill, anchor="ma", align="center", spacing=sp)

    c(a.igreja, 64, f(SANS, 27), (245, 240, 230))
    d.line([(390, 108), (690, 108)], fill=(201, 162, 39), width=3)
    c("Parabéns!", 122, f(SERIF, 84))

    cx, cy, r = 540, 405, 132
    d.ellipse([cx-r-7, cy-r-7, cx+r+7, cy+r+7], fill=(201, 162, 39))
    if a.foto:
        photo = Image.open(a.foto).convert("RGB")
        w, h = photo.size
        x0, y0, x1, y1 = [float(v) for v in a.crop.split(",")]
        photo = photo.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1))).resize((r*2, r*2), Image.LANCZOS)
        mask = Image.new("L", (r*2, r*2), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, r*2, r*2], fill=255)
        img.paste(photo, (cx-r, cy-r), mask)
        d = ImageDraw.Draw(img, "RGBA")
    else:
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(245, 240, 230))
        d.multiline_text((cx, cy-52), "FOTO DO\nANIVERSARIANTE", font=f(SANS, 30),
                         fill=(10, 74, 52), anchor="ma", align="center", spacing=8)

    c(a.nome, 556, f(SERIF, 54))
    c(a.mensagem.replace("\\n", "\n"), 632, f(SANSR, 30), (245, 240, 230), 7)
    c(a.versiculo.replace("\\n", "\n"), 822, f(SERIFI, 27), (255, 213, 79), 5)
    c(a.referencia, 928, f(SANS, 22), (201, 162, 39))

    logo = Image.open(os.path.join(BASE, "ipb-logo-branco.png")).convert("RGBA")
    logo.thumbnail((56, 56))
    img.paste(logo, ((W-logo.width)//2, 972), logo)
    img.save(a.saida, quality=93)
    print("ok", a.saida)

if __name__ == "__main__":
    main()
