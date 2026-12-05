#!/usr/bin/env python3
"""Match the colour of a target clip to a reference clip, so two AI-generated
segments cut together without a skin-tone or exposure jump.

Method: Reinhard colour transfer in CIELAB. Sample frames from both clips,
measure the mean and standard deviation of L, a and b, then map every colour
of the target with (v - mean_in) / std_in * std_ref + mean_ref, per channel.
One correction is computed for the whole clip and baked into a 33x33x33
.cube LUT, so the grade cannot flicker frame to frame; ffmpeg applies the
LUT with lut3d. Audio is copied untouched.

Usage:
    python3 color_lock.py --ref REF.mp4 --in TARGET.mp4 --out OUT.mp4
        [--strength 1.0] [--samples 12] [--lut-size 33]

Strength 1.0 matches the reference fully, 0.5 goes halfway, 0 leaves the
clip unchanged. Needs: ffmpeg, numpy, Pillow. Writes the .cube next to the
output so it can be reused or opened in an editor.
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

# sRGB D65 matrices (standard IEC 61966-2-1 values).
RGB2XYZ = np.array(
    [[0.4124, 0.3576, 0.1805],
     [0.2126, 0.7152, 0.0722],
     [0.0193, 0.1192, 0.9505]]
)
XYZ2RGB = np.linalg.inv(RGB2XYZ)
WHITE = np.array([0.95047, 1.0, 1.08883])


def _srgb_to_linear(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _linear_to_srgb(c):
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(np.maximum(c, 0.0), 1 / 2.4) - 0.055)


def _f(t):
    return np.where(t > 0.008856, np.cbrt(np.maximum(t, 0.0)), 7.787 * t + 16 / 116)


def _f_inv(t):
    return np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)


def rgb_to_lab(rgb):
    """rgb: float array (..., 3) in 0..1. Returns Lab (..., 3)."""
    lin = _srgb_to_linear(rgb)
    xyz = lin @ RGB2XYZ.T
    xyz = xyz / WHITE
    fx, fy, fz = _f(xyz[..., 0]), _f(xyz[..., 1]), _f(xyz[..., 2])
    return np.stack([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)], axis=-1)


def lab_to_rgb(lab):
    """Lab (..., 3) -> sRGB float array (..., 3) in 0..1."""
    fy = (lab[..., 0] + 16) / 116
    fx = fy + lab[..., 1] / 500
    fz = fy - lab[..., 2] / 200
    xyz = np.stack([_f_inv(fx), _f_inv(fy), _f_inv(fz)], axis=-1) * WHITE
    lin = xyz @ XYZ2RGB.T
    return np.clip(_linear_to_srgb(lin), 0.0, 1.0)


def sample_frames(video, count, width, tmpdir, tag):
    """Extract `count` evenly spaced frames at `width` px. Returns [paths]."""
    out = []
    for i in range(count):
        # Sample at (i + 0.5) / count through the clip.
        path = os.path.join(tmpdir, f"{tag}-{i:02d}.png")
        frac = (i + 0.5) / count
        dur = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", video],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        t = float(dur) * frac
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t),
             "-i", video, "-vf", f"scale={width}:-1", "-vframes", "1", path],
            check=True,
        )
        out.append(path)
    return out


def lab_stats(paths):
    """Mean and std of L, a, b over all sampled frames."""
    pixels = []
    for p in paths:
        img = Image.open(p).convert("RGB")
        arr = np.asarray(img, dtype=np.float64) / 255.0
        pixels.append(rgb_to_lab(arr).reshape(-1, 3))
    all_px = np.concatenate(pixels, axis=0)
    return all_px.mean(axis=0), all_px.std(axis=0)


def build_lut(mean_in, std_in, mean_ref, std_ref, size, strength):
    """33^3 .cube LUT implementing the Lab transfer at `strength`."""
    grid = np.linspace(0, 1, size)
    r, g, b = np.meshgrid(grid, grid, grid, indexing="ij")
    rgb = np.stack([r.ravel(), g.ravel(), b.ravel()], axis=1)
    lab = rgb_to_lab(rgb)
    std_in = np.where(std_in < 1e-6, 1.0, std_in)
    matched = (lab - mean_in) / std_in * std_ref + mean_ref
    blended = lab + (matched - lab) * strength
    out = lab_to_rgb(blended)
    return out.reshape(size, size, size, 3)


def write_cube(path, lut):
    size = lut.shape[0]
    with open(path, "w") as f:
        f.write("# color_lock LUT: Reinhard Lab transfer\n")
        f.write(f"LUT_3D_SIZE {size}\n")
        f.write("DOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        # .cube order: red fastest, then green, then blue.
        for bi in range(size):
            for gi in range(size):
                for ri in range(size):
                    r, g, b = lut[ri, gi, bi]
                    f.write(f"{r:.6f} {g:.6f} {b:.6f}\n")


def main():
    ap = argparse.ArgumentParser(description="Match a clip's colour to a reference clip.")
    ap.add_argument("--ref", required=True, help="reference clip (the look to match)")
    ap.add_argument("--in", dest="target", required=True, help="target clip to correct")
    ap.add_argument("--out", required=True, help="output clip")
    ap.add_argument("--strength", type=float, default=1.0, help="0..1, default 1.0")
    ap.add_argument("--samples", type=int, default=12, help="frames sampled per clip")
    ap.add_argument("--lut-size", type=int, default=33, help="LUT grid size")
    args = ap.parse_args()

    if not (0.0 <= args.strength <= 1.0):
        ap.error("strength must be between 0 and 1")

    with tempfile.TemporaryDirectory() as tmp:
        ref_frames = sample_frames(args.ref, args.samples, 320, tmp, "ref")
        tgt_frames = sample_frames(args.target, args.samples, 320, tmp, "tgt")
        mean_ref, std_ref = lab_stats(ref_frames)
        mean_in, std_in = lab_stats(tgt_frames)

    print(f"reference Lab mean {np.round(mean_ref, 2)} std {np.round(std_ref, 2)}")
    print(f"target    Lab mean {np.round(mean_in, 2)} std {np.round(std_in, 2)}")

    lut = build_lut(mean_in, std_in, mean_ref, std_ref, args.lut_size, args.strength)
    cube = os.path.splitext(args.out)[0] + ".cube"
    write_cube(cube, lut)
    print(f"wrote LUT: {cube}")

    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", args.target,
         "-vf", f"lut3d=file={cube}:interp=tetrahedral",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "copy",
         "-movflags", "+faststart", args.out],
        check=True,
    )
    print(f"wrote: {args.out}")


if __name__ == "__main__":
    main()
