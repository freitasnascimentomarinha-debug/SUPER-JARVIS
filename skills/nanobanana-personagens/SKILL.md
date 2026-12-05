---
name: nanobanana-personagens
description: Gerar imagens de personagens fiéis com o Nano Banana no site do Gemini (navegador, grátis) — use quando usuário pedir a imagem de um personagem (de filme, série, jogo, desenho ou qualquer figura conhecida), sozinho ou em cena, e quiser que ele seja reconhecível de verdade.
---

# Nano Banana — Personagens fiéis (site do Gemini, grátis)

## Quando usar
- o usuário pede a imagem de **um personagem** (ou vários) — de filme, série, jogo, desenho, quadrinho — e quer que seja **reconhecível de verdade**, não genérico.
- Vale para cena de ação, retrato, poster, ou qualquer situação com o personagem.
- **Não use** a geração de imagem embutida do Muse para personagem real conhecido: ela foi bloqueada pelo controle de integridade (caso K-pop, 2026-12-04). O caminho é o Nano Banana no navegador.

## Regras de ouro
1. **Referência de verdade, sempre:** sem foto real de referência, o modelo inventa um personagem genérico. Ache a melhor imagem oficial do personagem (poster, standee, still do filme) antes de gerar.
2. **Referência na MESMA mensagem do prompt:** suba as fotos junto com o texto — é isso que prende o personagem.
3. **Prompt em inglês, com ordem explícita de fidelidade:** "keeping each character faithful to her/his reference image (same face, hair, outfit and ...)".
4. **Cena rica e concreta:** lugar, hora, ação, clima — não só "o personagem".
5. **Grátis sempre:** nada de pagamento ou assinatura; se pedir plano pago, pare e avise o usuário.
6. **Verifique com os próprios olhos antes de entregar:** abra a imagem gerada, confira se o personagem está reconhecível e diga honestamente o grau de fidelidade.
7. **Grave a receita:** salve prompt, referências e resultado — a próxima vez é só repetir.

## O método (passo a passo)

1. **Ache as referências:** busque na web a imagem oficial do personagem (prefira corpo inteiro e rosto nítido; poster oficial e standee funcionam bem). Baixe para `~/workspace/refs/`. Até 3 referências por geração.
2. **Abra o Gemini no navegador:** https://gemini.google.com — tarefa de navegador, com a conta Google salva do usuário. Ative a ferramenta **"Criar imagem"** (Nano Banana).
3. **Envie tudo junto:** as referências + o prompt em inglês na mesma mensagem. Modelo de prompt:
   > "The [personagem(ns)] [ação] in [lugar] at [hora/clima], dynamic [estilo] scene, keeping each character faithful to her/his reference image (same face, hair, outfit and [item marcante])."
4. **Geração:** ~1 minuto. Sem recusa, sem cota e sem pagamento no plano grátis (verificado 2026-12-05).
5. **Download:** botão "Baixar imagem no tamanho original". Salve em `~/workspace/your_files/<nome>-nanobanana.jpg`.
6. **Verificação visual:** abra a imagem, confira fidelidade (cabelo, rosto, traje, item marcante) e entregue ao usuário com o veredicto honesto.

## Ressalva honesta (diga ao usuário)

O Nano Banana deixa o personagem **reconhecível, não idêntico**: o rosto sai mais genérico e os trajes são reinterpretados (ex.: no teste K-pop, a Rumi saiu de jaqueta amarela em vez do traje preto/roxo/dourado da referência; as espadas viraram lâminas de energia). Se o usuário julgar perfeito, ótimo — mas nunca prometa "idêntico à referência".

## Caso trabalhado (a prova)

- **Pedido:** as três Guerreiras de K-Pop lutando com demônios (Rumi, Mira, Zoey) — 2026-12-05.
- **Referências:** `~/workspace/refs/rumi-standee.jpg`, `~/workspace/refs/mira-standee.jpg`, `~/workspace/refs/zoey-standee.jpg`.
- **Prompt exato:** "The three warriors fighting demons in a city at night, dynamic action scene, keeping each character faithful to her reference image (same face, hair, outfit and sword)."
- **Resultado:** `~/workspace/your_files/guerreiras-kpop-nanobanana.jpg` (896x1200, 881 KB), conversa "Warriors' Neon Battle" — https://gemini.google.com/app/7e325574cab7d28c
- **Veredicto do usuário:** "Cara, está perfeita essa imagem aí."
- **Receita detalhada:** `~/workspace/receita-nanobanana-guerreiras.md`

## O que NÃO fazer
- Não gere personagem conhecido sem referência real e não chame de "fiel" o que saiu genérico.
- Não use a geração embutida do Muse para contornar o bloqueio de personagem real.
- Não pague nada: o caminho grátis é o site do Gemini no navegador (e o Flow, para vídeo).
