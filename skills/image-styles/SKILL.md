---
name: image-styles
description: Ready-to-use prompt patterns for eight image styles — drawing, cinematic, anime, Van Gogh, cartoon, black and white, watercolor, Pixar 3D — built on the prompt-craft rules of ai-image-prompting.
---

# Image Styles — 8 ready prompt patterns

Estilos do usuário, pedidos em 2026-12-04: desenho, cinematográfico, anime, Van Gogh, cartoon, preto e branco, aquarela, pixar 3d — todo tipo de estilo de imagem.

## How to use

Every style below has a **verbatim style block** (English — prompts are written in English for the image model, the brief can stay in pt-BR). Build the prompt as:

`[STYLE BLOCK] + [SUBJECT] + [COMPOSITION]`

Prompt anatomy (from ai-image-prompting): subject (what) + action/context (doing what, where) + style (how it looks) + composition/lighting (framing, mood) + technical (aspect ratio, quality). Never write a style as a single vague word — "cinematic" alone is not direction; the concrete vocabulary inside each block is the direction.

**Series rule:** when making several images in one style, paste the style block verbatim every time and change only the subject. Consistency comes from repetition, not luck.

**General negatives (add when needed):** `no text, no watermark, no extra limbs, no distorted hands, no logo`.

## 1. Desenho (drawing / pencil sketch)

Style block:
> hand-drawn pencil sketch, graphite on textured paper, visible sketch lines, cross-hatching shading, loose expressive strokes, warm paper tone, monochrome graphite

Use for: portraits, studies, storyboards, anything that should feel drawn by hand. Works best with a single subject and a plain or lightly sketched background.

## 2. Cinematográfico (cinematic)

Style block:
> 35mm film still, shallow depth of field, golden-hour rim light, muted teal-and-orange grade, subtle film grain, dramatic chiaroscuro, widescreen composition

Use for: dramatic scenes, posters, anything that should feel like a frame from a movie. Compose for the final ratio from the start (16:9 for a film frame).

## 3. Anime

Style block:
> anime illustration, clean cel shading, bold black outlines, large expressive eyes, vibrant saturated colours, detailed anime background, soft glowing light, dynamic composition

Use for: characters, scenes with energy, fan-style illustrations. Keep the background detailed — flat backgrounds make anime prompts look cheap.

## 4. Van Gogh

Style block:
> in the style of Vincent van Gogh, thick impasto brushstrokes, swirling expressive strokes, vivid yellows and deep blues, post-impressionist oil painting, textured canvas, emotional sky

Use for: landscapes, night scenes, portraits with feeling. The swirling sky is the signature — ask for it explicitly when the scene has sky in it.

## 5. Cartoon

Style block:
> bold cartoon illustration, thick clean outlines, flat bright colours, exaggerated proportions, playful expressive characters, simple shapes, sticker style

Use for: fun, shareable images, mascots, kids' content. Flat colours and thick outlines are what separate cartoon from generic illustration — keep both in the block.

## 6. Preto e branco (black and white)

Style block:
> black and white photography, high-contrast monochrome, deep blacks and bright whites, rich grey tones, dramatic side lighting, subtle film grain, timeless documentary look

Use for: portraits, street scenes, anything where the mood matters more than the colour. Rule from design-taste-frontend: B&W is one deliberate frame — never make two near-identical frames and call one of them B&W.

## 7. Aquarela (watercolor)

Style block:
> watercolour painting, soft translucent washes, bleeding edges, visible paper texture, delicate brush strokes, light airy palette, white paper highlights, loose painterly composition

Use for: soft, gentle images — flowers, landscapes, children's illustrations, invitations. Keep the palette light; heavy dark colours fight the watercolour look.

## 8. Pixar 3D (3D estilo Pixar)

Style block:
> Pixar-style 3D animation, soft rounded forms, big expressive eyes, smooth subsurface skin, cinematic studio lighting, vibrant but balanced colours, high-detail 3D render, charming toy-like characters, warm emotional storytelling look

Use for: characters, family-friendly scenes, mascots, anything that should feel like a frame from a modern 3D animated film. Keep forms soft and rounded — sharp edges and realistic skin break the Pixar look; the big expressive eyes are the signature, so frame faces clearly.

## Workflow

1. **Brief first.** What is the image for, what must it communicate, what style, what dimensions? Write the brief before prompting.
2. **Draft the full prompt.** Style block + subject + composition/lighting + technical (aspect ratio).
3. **Generate 4–8 variations.** Judge which direction is closest, then iterate on that one.
4. **Iterate one variable at a time.** Change the style term OR the composition OR the subject detail — not all three.
5. **Save what works.** When a style block + subject combination lands, save it as a template: `[STYLE] + [SUBJECT] + [COMPOSITION]`.

## Pitfalls

- **Vague style words.** "Beautiful", "stunning", "masterpiece" add nothing. Concrete visual description does the work.
- **Text in images.** AI mangles text — never prompt critical text into the generation; add typography in post.
- **Style drift in a series.** Slightly different style terms each prompt produce a mismatched set. Lock the block verbatim.
- **One-shot expectations.** Prompting is iterative — professionals run dozens of generations per final image.
