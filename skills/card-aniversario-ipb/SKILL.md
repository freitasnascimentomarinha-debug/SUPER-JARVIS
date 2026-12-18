---
name: card-aniversario-ipb
description: Card de aniversário IPB estilo Instagram para WhatsApp — fundo verde profissional com balões, bolo e presente, foto em círculo dourado, mensagem pastoral cristocêntrica e versículo. Aprovado pelo Marcus em 18/12/2026 (card do Diácono Luciano).
---

# Card de aniversário IPB — parabéns WhatsApp, balões bolo presente, foto em círculo

Gera card quadrado 1080×1080 de parabéns para membro da igreja, padrão
Instagram/marketing, para o Marcus encaminhar no grupo do WhatsApp.
**Sempre mandar primeiro só para o Marcus ver** — nunca direto ao grupo.

## O padrão aprovado (18/12/2026, Diácono Luciano)

- Fundo verde-esmeralda profissional (gerado por IA, `assets/fundo-aniversario-verde.webp`):
  balões dourados/brancos/menta nos cantos superiores, **bolo com velinhas só
  de um lado** (inferior esquerdo), **caixa de presente vermelha com laço
  dourado do outro** (inferior direito), confetes finos nas bordas, moldura
  dourada. **Nunca desenhar balão/bolo/confete com PIL** — fica pixelado e o
  Marcus reprova ("tá muito feio, parecendo pixel"). Elemento decorativo novo
  = gerar fundo novo com `media.image_gen` (centro vazio, sem texto) e compor
  o texto por cima com PIL (fidelidade de texto).
- Topo: nome da igreja pequeno ("1ª Igreja Presbiteriana da Penha") + fio dourado.
- "Parabéns!" em serifada grande branca.
- Foto do aniversariante em **círculo com aro dourado**, afastada o bastante
  para ver o rosto inteiro (boca e queixo) — crop largo, não close. Conferir
  na imagem; se cortar o queixo, abrir o crop.
- Nome em serifada (ex.: "Diácono Luciano").
- Mensagem pastoral **bem cristocêntrica** (padrão no script; adaptar ao cargo/pessoa).
- Versículo em itálico dourado + referência (padrão Números 6.24–25).
- Logo IPB branco pequeno no rodapé, **com margem da borda** (nunca encostado
  na margem — correção do Marcus). Logo oficial de `assets/ipb-logo-branco.png`,
  nunca redesenhar.
- Exemplo aprovado: `assets/exemplo-diacono-luciano.jpg`.

## Como gerar

```bash
python3 ~/workspace/custom-skills/card-aniversario-ipb/scripts/gerar_card.py \
  --foto <foto-do-aniversariante> --nome "Diácono Luciano" \
  --saida ~/workspace/your_files/card-<nome>.jpg
```

- Sem foto ainda: rodar sem `--foto` para prévia com placeholder e mostrar o
  layout ao Marcus antes.
- `--crop "x0,y0,x1,y1"` (frações da foto) ajusta o enquadramento do rosto;
  padrão `0,0.03,0.82,0.85` (afastado). Rosto à direita/centro: deslocar x.
- `--mensagem`, `--versiculo`, `--referencia`, `--igreja` personalizam.
- **Verificação visual obrigatória**: ler a imagem gerada antes de enviar
  (rosto inteiro, texto sem corte, logo com margem).
- Entrega: áudio curto + imagem em bolha separada (share-ready), só ao Marcus.
