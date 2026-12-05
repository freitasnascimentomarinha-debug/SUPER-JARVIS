---
name: image-restoration
description: Restore and improve image quality on this VM — denoise, upscale, sharpen, and repair old or low-resolution photos with the tools already installed (ffmpeg, GraphicsMagick, PIL) and the AI upscaler path (Real-ESRGAN / GFPGAN / CodeFormer) when its install is approved. Use when o usuário asks to restore a photo, improve image quality, upscale pixels, sharpen, or denoise.
---

# Image Restoration — quality improvement on this VM

O usuário's ask, 2026-12-04: restauração de imagem, fotografia, melhoria de qualidade de imagem, melhoria de pixel. Everything runs on THIS VM (O usuário's standing no-computer rule) — nothing is installed on his computer.

## What this VM can do TODAY (no install needed)

- **ffmpeg 8.1.2** — `scale` (lanczos upscale), `unsharp`, `hqdn3d`, `nlmeans`, `bm3d` denoisers.
- **GraphicsMagick 1.3.46** (`gm`) — `gm convert` resize, `-unsharp`, `-despeckle`, `-enhance`.
- **Python 3.12 + PIL 10.2.0 + numpy 1.26.4** — `ImageFilter.UnsharpMask`, `ImageEnhance`, `ImageOps.autocontrast`, LANCZOS resize. WebP and JPEG 2000 supported.
- **NOT installed:** ImageMagick (`convert`/`magick`), OpenCV (`cv2`), any AI upscaler binary.
- **NO GPU on this VM** (no VGA device, no `/dev/dri`, no Vulkan). Upscayl and `realesrgan-ncnn-vulkan` need a Vulkan GPU and will NOT run here. The AI path that works here is CPU: PyTorch CPU or ONNX Runtime.
- **RAM is tight:** 7.7 GB total, ~470 MB available at check time. Upscale one image at a time, tile large images, prefer modest output sizes.

## Order of operations (restore first, polish second)

1. **Denoise** (only if noisy) — never sharpen noise.
2. **Upscale** (AI when available, lanczos otherwise).
3. **Face restore** (GFPGAN / CodeFormer) — only for degraded faces; never on already-good footage.
4. **Sharpen / polish** — unsharp mask, contrast, colour.
5. **Colour grade** — last.

Never overwrite the original. Save as `<name>-restored.png` (PNG: JPEG re-encoding right after an upscale undoes some of the gain).

## Recipes — tools already on the VM

### ffmpeg: lanczos upscale + sharpen (single image)

```bash
ffmpeg -y -i input.jpg -vf "scale=3840:2160:flags=lanczos,unsharp=5:5:1.0:5:5:0.0" output.png
```

### ffmpeg: denoise then sharpen

```bash
ffmpeg -y -i input.jpg -vf "hqdn3d=4:3:6:4.5,unsharp=5:5:0.8:5:5:0.0" output.png
```

For heavy noise use `nlmeans` instead of `hqdn3d` (slower, stronger).

### GraphicsMagick: resize + unsharp + despeckle

```bash
gm convert input.jpg -resize 400% -despeckle -unsharp 0x1.5+1.0+0 -quality 95 output.png
```

### PIL: gentle enhance (contrast, colour, sharpness)

```python
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
im = Image.open("input.jpg").convert("RGB")
im = ImageOps.autocontrast(im, cutoff=1)
im = ImageEnhance.Color(im).enhance(1.1)
im = ImageEnhance.Contrast(im).enhance(1.05)
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=3))
im.save("output.png")
```

### PIL: high-quality lanczos upscale

```python
from PIL import Image
im = Image.open("input.jpg")
w, h = im.size
im.resize((w * 4, h * 4), Image.LANCZOS).save("output-4x.png")
```

## AI path — needs o usuário's approval to install (separate decision)

None of this is installed yet. Sizes are approximate downloads; disk on this VM is 149 GB free, so size is not the blocker — the decision is o usuário's.

| Tool | What it does | Approximate size |
|---|---|---|
| PyTorch CPU (`pip install torch --index-url https://download.pytorch.org/whl/cpu`) | Runs Real-ESRGAN / GFPGAN / CodeFormer on CPU | ~210 MB download (must use the CPU index — the default PyPI install pulls ~2.9 GB of CUDA wheels) |
| `pip install realesrgan` (+ basicsr, facexlib) | Real-ESRGAN Python package | tens of MB |
| `RealESRGAN_x4plus.pth` | General 4x photo upscaler model | 67 MB |
| `RealESRGAN_x4plus_anime_6B.pth` | 4x model for anime / line art / flat colour | 18 MB |
| `GFPGANv1.4.pth` | Face restoration model | 349 MB |
| `codeformer.pth` | Face restoration, controllable fidelity | 377 MB |
| GFPGAN face detection + parsing helpers | Face alignment/parsing models GFPGAN needs | ~390 MB extra |
| ONNX Runtime (`pip install onnxruntime`, ~18–26 MB wheel) | Lighter CPU alternative to PyTorch; runs the `.onnx` versions of GFPGAN (340 MB, fp16 170 MB) and CodeFormer (377 MB, fp16 189 MB) | ~20 MB + models |

GPU-only options that do **NOT** run on this VM (no GPU/Vulkan): Upscayl AppImage (~248 MB + ~150 MB models) and `realesrgan-ncnn-vulkan` portable build (~50 MB). Do not install them here unless the VM gains a GPU.

## Model selection (from video-upscaling / face-restoration)

- **Photos / mixed content:** `RealESRGAN_x4plus`, 4x. Do not upscale a source that is already 1080p+ for a 1080p target, or 4K — it wastes compute and can add artifacts.
- **Anime / illustration / line art:** `RealESRGAN_x4plus_anime_6B`. Photo models smear line art.
- **Denoise strength:** 0.5 default, 0.8 for very noisy inputs.
- **Faces:** CodeFormer default fidelity **0.5** (balanced restoration + identity). 0.3 for very degraded faces, 0.7 for light cleanup, 0.0 only when identity doesn't matter. GFPGAN is the faster, less controllable alternative.
- **Face restore BEFORE face enhance** — restore first, polish second.

## Quality checklist (before calling a restore done)

- [ ] Restored image is sharper and cleaner than the input
- [ ] Identity preserved — the person is still recognizably the same
- [ ] No hallucinated features (extra eyes, wrong skin texture, teeth artifacts)
- [ ] Skin texture natural, not plastic / over-smoothed
- [ ] No invented text — upscalers hallucinate glyph detail; re-OCR and re-typeset text-heavy images instead
- [ ] Original preserved untouched; output saved as a new file

## Related skills

- `face-restoration` — CodeFormer vs GFPGAN decision guide (local only, AGPL-3.0 source).
- `video-upscaling` — Real-ESRGAN model selection, denoise, face enhancement (local only, AGPL-3.0 source).
- `upscale-image` — Upscayl CLI workflow and model list (needs a Vulkan GPU — not this VM).
- `esrgan-super-resolution` — Real-ESRGAN ×4 reference (Python path).
- `image-enhancer` — general enhancement workflow (analyse, upscale, sharpen, denoise, batch).
- `image-styles` — the 7 style prompt patterns (drawing, cinematic, anime, Van Gogh, cartoon, B&W, watercolor).
