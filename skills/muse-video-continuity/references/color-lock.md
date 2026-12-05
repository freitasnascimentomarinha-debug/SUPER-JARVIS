# Colour Lock — Skin Tone and Exposure Across Joins

## The problem
The first join can be perfect and the second terrible. The usual
cause is not the face: it is the grade. The generator re-lights the
scene in segment N+1 — warmer, brighter, or flatter — and the same
face reads as a different person. A cross-dissolve cannot hide a
colour shift; it makes it visible for half a second.

## Generation-side lock
1. Put skin tone and exposure in the frozen sheet, e.g.:
   "fair skin, warm neutral tone, same exposure as the approved
   still, do not brighten or warm the skin."
2. Start every chained segment with a 1-second settle beat: hold
   the exact chained first frame still before any camera move or
   new action.
3. Never change framing, lighting, and action in one segment. A
   pull-back to a wide shot re-lights the scene; put the pull-back
   in its own segment, after the dialogue beat has landed.

## Post-side lock: `bin/color_lock.py`
Reinhard colour transfer in CIELAB, one LUT for the whole clip:

```bash
python3 bin/color_lock.py --ref segment-N.mp4 --in segment-N+1.mp4 \
    --out segment-N+1-matched.mp4 [--strength 1.0] [--samples 12]
```

- `--ref` is the segment whose look is correct (usually the
  previous one, or segment 1 as the hero of the whole film).
- `--strength` 1.0 matches fully, 0.5 halfway. Start at 1.0 for a
  bad join; if the result looks overcooked, drop to 0.7 and
  re-check, never below 0.5 for a join fix.
- The script prints the Lab mean/std of both clips before and
  after, and writes a `.cube` LUT next to the output.
- It copies the audio untouched and writes a faststart MP4.

## Verify the fix
1. Extract the first frame of the matched segment and the last
   frame of the reference segment; view them side by side.
2. Check skin tone first, then overall exposure, then background.
3. If skin still reads wrong at strength 1.0, **reshoot the
   segment** with the settle beat and the skin-tone line in the
   prompt. Do not stack a second colour pass on top — it crushes
   contrast and makes skin waxy.
