---
name: "muse-video-continuity"
description: "Keep the same character, set and motion across multi-segment AI videos and make the cuts invisible: frozen character sheets, last-frame chaining, one approved still, and ffmpeg cross-dissolve stitching. Use when a video has more than one segment and the joins look wrong, faces drift, or the character changes between shots."
---

# Muse Video Continuity — Multi-Segment Joins That Hold

## Purpose
One 10-second clip can look perfect. A sequence does not: every
generation re-invents the face, the costume, the light and the set unless
something carries them across the cut. This skill is about what carries
them, adapted to Muse's built-in video generation
(`media.generate_video`, which takes text and image inputs and a
`resume_from_snapshot_id`).

Sources: `svenkatreddy/universal-video-skills` (character-consistency)
and `layerai/skills` (layer-video-continuity, MIT). Their ideas are
rewritten here for Muse's tools; neither skill is copied verbatim.

## Diagnosis: why the joins failed
- `resume_from_snapshot_id` alone carries generation context, not
  pixels. It is the weakest carrier. The next segment still starts
  from zero visually.
- A hard `ffmpeg concat -c copy` cut exposes every mismatch: a face
  that shifted, light that changed, a pose that jumped.
- Paraphrasing the character description between segments creates a
  second character. Two wordings, two faces.

Three things carry continuity, strongest first:
1. **The last frame of the previous segment as the first frame of
   the next** (image input).
2. **One approved still** of the character, attached to every segment.
3. **One frozen description**, pasted verbatim into every prompt.

## Workflow

### 0. Freeze the character sheet before generating anything
Write one canonical block per recurring character and set
(`references/character-sheet.md`): face, build, hair, wardrobe,
setting, light direction. Physical and stable only — never
expressions, poses, or momentary lighting. This text is pasted
**verbatim** into every segment prompt. Verbatim. Never paraphrase,
summarize, or "improve" it mid-project. If it must change, change the
sheet and bump its version.

### 1. Make one approved still
Generate a single still of the character with
`media.generate_image` (or pick the best frame of segment 1) and
approve it with the user. This still is attached as an image input to
**every** segment that shows the character, unchanged. Never
regenerate the reference image mid-sequence.

### 2. Write the shot list first
One line per segment, before generating anything:
- **One action per segment.** A segment that must show a door
  opening, a reaction, and a line of dialogue will do none of them
  well. Split it.
- **Screen direction.** If the hero exits frame right, they enter
  the next segment from frame left. State it in both prompts.
- **Eyeline and light.** Name the light direction once and repeat it
  verbatim in every segment of the scene.
- **Cut type.** A continuous action chains on the last frame. A cut
  to a new angle does **not** chain: start it from the approved still
  or the frozen sheet, or the new angle inherits the old composition.

### 3. Chain by last frame (the core fix)
For segment N+1:
1. Extract the **last frame** of segment N (see
   `references/transitions.md` for the exact ffmpeg command).
2. Pass that PNG as the **first image input** of
   `media.generate_video`, followed by the text prompt. The prompt
   must say, in its first line: "This video starts exactly on the
   attached frame. Continue the motion from it without changing
   anything in it: same face, same costume, same set, same light."
3. Also pass segment N's `snapshot_id` as `resume_from_snapshot_id`.
4. Paste the frozen character sheet verbatim and the approved still
   as a second image input.
5. Keep one model and one set of settings for the whole sequence.

### 4. Stitch with cross-dissolves, not hard cuts
Join segments with `ffmpeg xfade` (0.5 s `fade`) and `acrossfade`
for audio (see `references/transitions.md`). A hard cut is only for
an intentional angle change. The dissolve hides the small pose and
light shifts that even a chained generation leaves behind.

### 5. Verify at every join, before delivering
Extract the last frame of segment N and the first frame of segment
N+1 and look at them side by side (`references/continuity-checklist.md`).
Check: same face, same costume, same set, same light direction,
same screen position. Drift caught at the join is a reshoot of
segment N+1; drift caught at delivery is a disaster. Never "fix it
in the edit" — re-generate the segment.

### 6. Lock the colour (skin tone is the giveaway)
A dissolve hides a pose shift. It does **not** hide a skin-tone or
exposure shift: if segment N+1 renders the same face warmer,
paler, or darker, the cut reads as a different person. Two locks,
generation-side and post-side (see `references/color-lock.md`):
- **Generation-side:** the frozen sheet must name the skin tone
  and the exposure explicitly ("fair skin, warm neutral tone, same
  exposure as the approved still, do not brighten or warm the
  skin"), and the segment must start with a 1-second **settle
  beat** — hold the exact chained first frame still before any
  camera move or new action, so the first frames cannot drift.
  Never change framing, lighting, and action in the same segment
  where the dialogue lands.
- **Post-side:** before stitching, run `bin/color_lock.py` with the
  previous segment as `--ref` and the new segment as `--in`. It
  measures Lab mean/std from sampled frames and bakes one 33^3
  `.cube` LUT for the whole clip, applied with ffmpeg `lut3d`, so
  the grade cannot flicker. Then re-check the join frames. If the
  skin still reads wrong after a full-strength match, reshoot the
  segment — do not stack more correction on top.

## Rules that don't bend
- **One description, frozen.** Two wordings, two faces.
- **Never chain across a new angle.** Chain only continuous action.
- **Never regenerate reference images mid-sequence.**
- **One action per segment.**
- **Skin tone is part of the frozen sheet.** Name it and the
  exposure in the sheet ("fair skin, warm neutral tone, same
  exposure as the approved still"). A face that changes colour is a
  face that changed person.
- **Headwear is part of the frozen sheet.** Name the cap/hat
  explicitly and check it in the first AND last frame of every
  segment. A skullcap that appears or vanishes between frames is
  the most visible continuity failure there is. (Real case: the
  monk's black pileolus was present in segments 1–2 and absent in
  segment 3, and the dissolve made it pop in and out.)
- **If the model cannot hold a small detail through a framing
  change, remove the detail from the design.** Two failed retries
  proved the point: the same skullcap rendered black, then absent,
  then purple, appearing mid-shot. Deleting it from the frozen
  sheet and regenerating every segment without it is the only
  deterministic fix — a missing detail cannot pop in or out.
- **The namesake attractor returns when the famous line is
  spoken.** Three attempts at the "Aqui estou" segment all drifted
  the face toward Martin Luther King Jr. mid-shot (mustache,
  darker skin) — once with a pull-back, once with a hand-on-chest
  gesture, once in a fully static close-up with explicit
  "NO mustache / fair skin" instructions. The pull-back-only
  segment without dialogue held the face fine. Lesson: keep
  dialogue segments short and close, and if the face drifts on
  the famous line, shoot that beat without the face in frame
  (wide shot from behind, voice over the image) instead of
  retrying the same close-up.
- **Name collisions:** never put a famous person's full name in a
  prompt when a namesake exists — the model will pull the more
  famous face. Describe the person instead ("a fair-skinned German
  monk in 1517, tonsure, as in Lucas Cranach's portraits") and let
  the sheet carry the identity. (Real case: "Martin Luther" kept
  rendering Martin Luther King Jr.; the name-free description
  fixed it.)
- **Honesty first:** the agent cannot hear audio and can only
  partly see motion. Say what was frame-checked and hand audio,
  lip-sync, and motion smoothness to the user for final approval.
  Never claim a join is perfect — report what was verified.

## Output contract
- The stitched video file, plus the individual segment files kept.
- The frozen character sheet used, so the next video can reuse it.
- A join report: for each join, same/different on face, costume,
  set, light — and which segments were reshot, if any.
