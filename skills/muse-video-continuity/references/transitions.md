# Transitions — ffmpeg Recipes for Muse Video

## Extract the last frame of a segment
Use the last frame as the first-frame image input of the next segment.
PNG, same resolution as the video:

```bash
ffmpeg -y -loglevel error -sseof -0.1 -i segment-N.mp4 -vframes 1 segment-N-last.png
```

## Extract the first frame (for join verification)

```bash
ffmpeg -y -loglevel error -i segment-N.mp4 -vframes 1 segment-N-first.png
```

## Stitch with cross-dissolves (default: 0.5 s fade)
Two segments (each 10 s, 1280x720, 24 fps, h264 + aac). The
`xfade` offset is `duration(segment 1) - fade_duration`:

```bash
ffmpeg -y -i seg1.mp4 -i seg2.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=9.5[v]; \
   [0:a][1:a]acrossfade=d=0.5[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -c:a aac stitched.mp4
```

Three segments: chain the filter. Segment 1 (10 s) + segment 2
(10 s) with a 0.5 s dissolve becomes 19.5 s; the second dissolve
offset is `19.5 - 0.5 = 19.0`:

```bash
ffmpeg -y -i seg1.mp4 -i seg2.mp4 -i seg3.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=9.5[x1]; \
   [x1][2:v]xfade=transition=fade:duration=0.5:offset=19.0[v]; \
   [0:a][1:a]acrossfade=d=0.5[a1]; \
   [a1][2:a]acrossfade=d=0.5[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -c:a aac stitched.mp4
```

Notes:
- Always re-encode on an xfade stitch (`-c:v libx264`); `-c copy`
  cannot dissolve.
- Keep every segment the same resolution, frame rate, and codec
  before stitching, or the xfade will fail.
- Fade duration: 0.5 s is the default. Use 0.3 s for a brisk cut,
  1.0 s for a dreamy/slow transition. Never exceed 1 s — it reads
  as a mistake.
- A hard cut is only for an intentional angle change. When in
  doubt, dissolve.
- Audio: `acrossfade` needs matching sample rates; if it fails,
  add `aresample=48000` before each audio input.
```

## Frame-check a join
Extract the last frame of segment N and the first frame of segment
N+1, then view them side by side. Same face, costume, set, light,
screen position = the join holds.
