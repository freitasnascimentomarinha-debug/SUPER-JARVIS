---
name: qwen3-tts-clone-dramatico
description: Voz dramática grátis via clonagem no Qwen3-TTS (demo Hugging Face): clona a entrega emocional de um áudio de referência do ElevenLabs v4 e gera falas novas em português. Use quando precisar de voz dramática sem gastar créditos do ElevenLabs.
---

# Qwen3-TTS — clone dramático (plano B grátis)

## O que funciona (testado 2026-12-04)
- **Voice Clone (Base)** no demo https://huggingface.co/spaces/Qwen/Qwen3-TTS, modelo 1.7B, idioma Portuguese: clona a voz E a entrega emocional do áudio de referência. A emoção sobrevive a texto novo, mas mais fraca que o ElevenLabs v4 ("sobreviveu um pouquinho").
- **Referência:** o clip dramático do v4 `elevenlabs-dramatico-teste-1.mp3` (voz Adam R, 8.88s, raiva → sussurro → riso), com a transcrição exata: "Não! Isso não vai ficar assim! Mas escuta... vem cá, bem pertinho... Haha, conseguiu! Agora sim!"
- **Como gerar:** aba Voice Clone (Base) → upload da referência → Reference Text = transcrição exata → Target Text = frase nova (texto puro, SEM tags) → idioma Portuguese → "Clone & Generate" → baixar pelo botão do player (Gradio). Sem conta, sem pagamento; fila ZeroGPU ~1 min por geração.

## O que NÃO funciona (testado)
- **CustomVoice + Style Instruction** ("speak angrily at first, then whispering, then laughing"): NÃO pegou emoção nenhuma. Instrução escrita não funciona no demo.
- **Sussurro o tempo todo:** NÃO funciona. Mesmo com referência 100% sussurrada (v4, 7.76s), o clone não soou sussurrando. Não insistir.
- **Fish Audio:** geração funciona sem login, mas o playground NÃO permite baixar o áudio; plano grátis só 7 min/mês. Rejeitado.
- **ElevenLabs Turbo:** lê as tags em voz alta, sem emoção. Só o v4 serve para drama.

## Regra de ouro
Emoção no Qwen vem do áudio de referência, nunca de instrução escrita. Para drama forte, use ElevenLabs v4 (plano Creator, 121k créditos/mês). O Qwen é plano B grátis, emoção mais fraca.
