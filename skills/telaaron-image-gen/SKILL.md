---
name: image-gen
description: >-
  Use this skill whenever the task involves generating, picking, or wiring up
  images for a website, app, slide deck, or document. Triggers include:
  generate a hero image, design an icon set, create an illustration, build an
  asset library for a brand, pick a model (fal.ai / Recraft / Flux / Ideogram /
  Midjourney / DALL-E / Imagen), write image prompts, decide between photo /
  flat-illustration / vector / 3D / hand-drawn, generate Open Graph images,
  favicons or app icons, source background patterns, replace stock photography,
  fix AI-image artifacts, or integrate an image-generation API into code.
  This skill is the *operational* counterpart to a general design skill — it
  decides what to draw, in what style, with which model, and how to ship it
  cohesively across many surfaces of the same product. Trigger proactively
  whenever a build needs imagery or whenever the user mentions hero, icons,
  illustrations, OG images, brand assets, or AI image generation.
---

# Image generation skill

A focused, opinionated skill for generating high-quality images programmatically — and shipping them as a coherent visual system rather than one-off stock-replacement.

This skill complements a general UI/UX-design skill. Where a design skill decides *layout, type, color, hierarchy*, this skill decides *which image to render, in which style, with which model, and how to keep all images on a site/app cohesive*.

---

## §1 — When to load this skill

Load this skill any time the task involves:

- Generating a hero / cover / banner / OG image
- Generating an icon set (flat, line, isometric, duotone)
- Generating illustrations (process, feature, empty-state, about, team)
- Picking between photo / illustration / vector / 3D / hand-drawn
- Choosing a model (fal.ai, Recraft, Flux, Ideogram, OpenAI Images, Imagen, Midjourney)
- Writing prompts that don't produce AI-finger artifacts
- Replacing stock photos with original, brand-aligned assets
- Generating favicons + app icons (1024 → 16 px) from a monogram
- Producing background patterns / textures
- Building a *cohesive set* of images across many pages of the same brand

Skip this skill for: chart/data viz, video, 3D models, code-generated SVG icons, user-uploaded photo editing.

---

## §2 — The decision framework (run before any prompt)

Every image task reduces to five questions, in this order:

1. **Does this surface need an image at all?** Default = no. Add only when it earns the byte budget. (CSS gradient, SVG icon, or initials avatar are usually better than a generated image.)
2. **Which use case is it?** (Hero, service icon, process illustration, OG, favicon, pattern, empty state, about, feature diagram.) Each has different specs — see `normalized-sources/asset-types.md`.
3. **Which style bucket fits the brand?** (Editorial photo, modern flat, vector minimal, 3D, hand-drawn warm, editorial mix.) **Pick one bucket per project and stay in it.** See `normalized-sources/style-buckets.md`.
4. **Which model maximizes quality + cost for this asset?** (Recraft v3 default; Flux Pro for premium photo; Ideogram if image must contain text; OpenAI Images for a known fallback.) See `normalized-sources/model-selection.md`.
5. **How will the asset be hosted, cached, served?** Re-host on your own storage; cache forever; provide accessible alt-text. See `normalized-sources/integration-recipes.md`.

Work through these before prompting. Most bad image-gen output skips (1) and (3) and prompts a generic hero.

---

## §3 — Reference docs in this skill

| You need... | File |
|---|---|
| When to render an asset vs CSS / SVG | `normalized-sources/asset-types.md` |
| Which visual style bucket fits a brand | `normalized-sources/style-buckets.md` |
| Anatomy of a strong prompt | `normalized-sources/prompt-anatomy.md` |
| Which model to use for which job | `normalized-sources/model-selection.md` |
| Node + fal.ai integration recipe (cache, host, retry) | `normalized-sources/integration-recipes.md` |
| Keeping all images on one site cohesive | `normalized-sources/cohesion-rules.md` |
| Hard "do not produce" list (AI hands, stock-smiles, fake logos) | `normalized-sources/negative-cues.md` |
| Recipe for a full-site asset set (hero + icons + OG + favicon) | `normalized-sources/full-site-recipe.md` |
| Reference URLs (live brand asset libraries) | `normalized-sources/live-references.md` |

---

## §4 — Default stack

Unless told otherwise:

- **API:** fal.ai
- **Model:** `fal-ai/recraft-v3` — single API covers `realistic_image`, `digital_illustration`, `vector_illustration`, `icon`. ~$0.04/image, low latency, no warmup.
- **Hosting:** S3-compatible object storage (Supabase Storage, R2, S3). Never link to fal.ai CDN URLs in production.
- **Caching:** generate once per entity, cache forever. Regenerate only on style-bucket change.
- **A11y:** every image has descriptive alt-text or `alt=""` if decorative.

Other recommended models:
- `fal-ai/flux-pro/v1.1` — premium editorial photography
- `fal-ai/ideogram/v2` — when the image MUST contain text (signs, posters)
- `fal-ai/flux/dev` — cheap mass-generation / ideation variants
- OpenAI Images / Google Imagen / Midjourney — if customer is on a different vendor stack

---

## §5 — The output contract

When asked to "generate an image" or "design an asset", do not just write a prompt. Deliver:

1. **Style-bucket decision** — which bucket and why (1–2 sentences).
2. **Asset list** — for full-site jobs, list every asset to be generated (hero, OG, icons by service name, favicon).
3. **Per-asset prompt** — full prompt text including subject + composition + medium + lighting + negative cues.
4. **Model + size + style param** for each.
5. **Hosting + alt-text** plan.
6. **Cohesion check** — confirm all assets share style bucket and color palette.

---

## §6 — Quick install for Claude Code

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/telaaron/claude-image-gen.git ~/.claude/skills/image-gen
```

Then ask Claude any image-generation question; the skill auto-triggers.

For `.skill` bundle deployments:

```bash
git clone https://github.com/telaaron/claude-image-gen.git
cd claude-image-gen
bash scripts/build-skill.sh   # → image-gen.skill in repo root
```
