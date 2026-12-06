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

## The consistency method — the secret (Marcus 2026-12-05)

The point is not any one detail (the gem, the cap, the colour) —
it is the method that holds the character together across segments
and across videos. This is the reusable core; the cases below are
applications of it. Use it for every multi-segment video, whatever
the character is.

1. **Freeze before generating.** One character sheet, pasted
   verbatim into every prompt, never paraphrased. One approved
   still (the avatar image, when the user chose one), attached to
   every segment. Two wordings, two faces.
2. **Chain by last frame.** The previous segment's last frame is
   the first image input of the next segment (plus
   `resume_from_snapshot_id`). The frame file lives in
   `~/workspace`, never `/tmp` — `/tmp` is wiped on restarts.
3. **Describe contrastively.** Name what the character is AND what
   it is not ("deep magenta-pink metallic skin, NOT bright red;
   smooth face with fine circuit lines, NOT segmented robot
   plates; smooth neck, NO exposed wires"). A long description
   without the "NOT" drifts toward the model's generic prior.
4. **Signature details get their own paragraph.** Anything that
   identifies the character — a gem, a crown, a cap, a scar, a
   logo — is named in a dedicated paragraph with "MUST be clearly
   visible in every shot, never omit or cover". When a detail
   drops, name it LOUDER (stronger wording, its own paragraph),
   do not just repeat the sheet.
5. **Verify every segment before stitching.** Side-by-side
   close-ups of the join (face/head crops, e.g.
   `crop=480:480:240:60` on a mid-segment frame) plus a Lab
   measurement against the reference (`bin/color_lock.py` prints
   both) and a color lock before the stitch.
6. **Fix drift by reshooting ONE segment.** When a segment drifts:
   stop making new segments; diagnose with the close-up
   comparison; name the missing or wrong detail explicitly;
   regenerate ONLY the affected segment; re-verify it; re-stitch.
   Never accept the drift, never regenerate the whole video for
   one detail.
7. **Restore the signature when the face drifts.** If the face
   itself shifts, put the character's most recognizable feature
   back at the start of the next segment (sunglasses on, cap on,
   gem visible) — the eyes are where the model drifts most, and
   the signature feature makes the face read as the same character
   again.
8. **Keep it simple.** One character, one action per segment, one
   clean scene, waist-up with the face large in frame. Crowds,
   clutter and full-body shots are where continuity goes to die.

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
- **Never generate a later segment before the reference clip exists.** A segment generated standalone — without the previous segment's last frame and without the approved still — invents its own character. Real case (2026-12-05, family video): segment 5 was generated by Muse while the Flow segments 1–4 were still rendering; the character (silver/blue body, glowing pale-blue face) had nothing to do with the user's chosen Vision avatar (red synthetic face, gold headphones, black tuxedo), and the clip was discarded. Wait for the reference clip, extract its last frame, and chain from it (§3). Generating the last scene "to get ahead" is not saving time — it is making a clip that cannot be used.
- **When the user chose a specific avatar, the avatar image IS the approved still.** Attach the actual image file to every segment (§1). A text description alone does not hold a chosen face — it invents a new one. Same real case: the text-only description produced a different character even though the sheet said "Vision-like". The Flow prompts in that project had the same flaw (text-only), so the Flow clips needed the avatar image as reference too.
- **Famous character → generate with Muse first, never Flow first.** Google Flow blocks generation from an image of a famous character ("pode violar nossas políticas contra a geração de imagens de pessoas famosas") — tested twice (2026-12-05, Vision avatar): the block is triggered by the reference IMAGE, not the text (the name-free retry failed identically), and the blocked credits are refunded. Do not waste turns retrying Flow with reworded prompts. Route: `media.generate_video` with the avatar/character image as reference input — Muse accepted the Vision avatar and held the character across all 5 chained segments of the family video. Standing rule from the user (2026-12-05): "Quando for personagem assim famoso, você tenta gerar já por aqui."
- **Full-body framing needs its own FRAMING paragraph, not a line in the camera section.** Two attempts with "full-body wide shot" in the camera line both came back waist-up — the model defaults to medium shots for talking heads. The third attempt worked: a standalone "FRAMING — MANDATORY" block stating the camera is far back, the character occupies only the central half of the frame height, shoes and floor visible below, empty wall above, and "if legs/shoes are outside the frame the shot is WRONG. No medium shot, no waist-up shot, no close-up." Real case (2026-12-05, family video v2): attempts 1–2 waist-up, attempt 3 with the dedicated paragraph full body head to shoes.
- **Quoted dialogue in the prompt makes the model say the script.** Putting the exact pt-BR lines in quotes in the Sound field produced dialogue matching the script nearly verbatim (verified by transcription: all 5 segments; only "Marcus"→"Marcos" as a Whisper artifact). The model generates voice + mouth together, so the speech is lip-synced by construction — no separate lip-sync step is needed for these clips.
- **Never narrate over generated dialogue.** The video model generates its own voice track; adding a narration mix creates two voices talking at once. Deliver the original audio only. Real case (2026-12-05, family video v1): narration + the model's own dialogue = the user: "é uma coisa ou outra".
- **One character in a clean office holds better than a crowded living room.** Crowd scenes crop people at the frame edges ("personagens cortados") and fill the scenery with objects that don't make sense; a single character in a tidy office holds framing, costume and scenery across segments. Real case (2026-12-05): v1 living-room family scenes rejected; v2 office-alone approved as the redo direction.
- **Likeness: the image leads, the text must describe contrastively.** A long, detailed character description can push the model toward its generic prior (v2: "red synthetic face" → generic bright-red robot, robot neck with visible machinery). What restored the likeness (v3 test, 2026-12-05): describing the avatar's actual traits AND what it is not — "deep magenta-pink metallic skin, NOT bright red; smooth synthetic face with fine engraved circuit lines, NOT segmented robot plates; a smooth neck fully covered by his white shirt collar, NO exposed wires, NO gears, NO mechanical parts visible in the neck". The v1 character (short prompt + image) matched the avatar exactly; the v2 character (long six-part prompt) did not. When likeness matters, keep the prompt short, let the reference image lead, and name the exact color and neck. Waist-up (half body) is fine for likeness — the face stays large in frame.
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
- **The opening frames can be unsettled — check them, then trim, don't regenerate.** The model can need a few frames to settle the signature details: in the bom dia status video (2026-12-06) the first frame had NO sunglasses and NO headphones, and they popped in at ~0.25 s. Diagnosis: a montage of the first second (`ffmpeg -vf "fps=4,scale=320:320,tile=5x1" -t 1.3`) shows exactly when each detail appears. Fix: trim the unsettled head (`-ss 0.3` — the dialogue starts at ~1 s, so nothing is lost) plus a short fade-in (`fade=t=in:st=0:d=0.2`), re-encode 720p `yuv420p`. Re-verify: the new first frame shows the full character, and re-transcribe the audio to confirm the dialogue is intact. Result: the user said "Perfeito". Lesson: a late-popping detail is a trim, not a reshoot — always check the first second, not only the middle of the clip.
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
- **Notas de casos — desvios do modelo (dez/2026, vídeo de
  descanso do Jarvis).** Três desvios reais, confirmados em
  close-ups pelo agente e pelo usuário:
  1. **A joia da testa pode renderizar amarelo-esverdeada
     pálida** em vez de amarelo vivo — no v1 do descanso ela saiu
     esverdeada perto da joia. Correção que funcionou (v2):
     "solid, flat, saturated GOLDEN-YELLOW stone, like amber —
     NOT glowing, NOT a light, NOT green". Verificar sempre com
     close-up da cabeça antes de aprovar.
  2. **O modelo copia a joia da testa para as mãos** — hexágono
     amarelo no dorso da mão segurando a caneca + pedras coloridas
     nos dedos da outra mão. Dois parágrafos reforçados de HANDS
     ("COMPLETELY PLAIN... NO gem, NO yellow stone, NO hexagon...
     Do NOT copy the forehead gem onto the hand") NÃO resolveram.
     Workaround NÃO testado: esconder as mãos (ex.: sob o
     cobertor, sem caneca). O usuário aprovou o v2 mesmo com o
     defeito na mão ("Está muito boa, pode ser essa daí") — ou
     seja, defeito aceito naquele vídeo, não resolvido.
  3. **Um arco fino de headphone sobre o topo insiste em
     aparecer** apesar de "NO headband" no prompt. Aceito pelo
     usuário quando joia + coroa ficam visíveis (caso do vídeo de
     bom dia: "Perfeito") — não é defeito quando os detalhes de
     assinatura estão no lugar.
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

## Short-video recipe that worked (Jarvis family, 2026-12-05)

One 10-second take is the tool's max. Longer = chain segments by last
frame + `resume_from_snapshot_id`, stitch with 0.5 s `xfade` dissolves
and `acrossfade` for audio. The recipe that finally matched the user's
avatar, after two rejected versions:

- **Reference:** the avatar image attached to EVERY segment. For a
  chained segment, the FIRST image input is the previous segment's
  last frame, the SECOND is the avatar image.
- **Character block (paste verbatim, contrastive):** "a friendly
  android assistant with deep magenta-pink metallic skin, NOT bright
  red; smooth synthetic face with fine engraved circuit lines, NOT
  segmented robot plates; a prominent yellow hexagonal Infinity Stone
  gem in a silver mount on the center of his forehead, always visible;
  silver-gray metallic crown panels on the top and sides of his head;
  dark aviator sunglasses; gold over-ear headphone cups on the sides
  of his head, no headband over the top; a smooth neck fully covered
  by his white shirt collar, NO exposed wires, NO gears, NO mechanical
  parts visible in the neck; black tuxedo with gold-embroidered
  lapels, white shirt, black bow tie, magenta-pink synthetic hands
  with circuit lines, black dress shoes." (The gem wording was
  strengthened 2026-12-05: "a small yellow hexagonal gem" let the
  model treat it as minor and drop it; "prominent ... always
  visible" holds it.)
- **Framing:** medium shot, waist-up, face large and clear in the
  frame — likeness needs the face big. Full body only with a dedicated
  FRAMING paragraph (see the rule above); waist-up is the reliable
  default.
- **Dialogue:** the exact pt-BR lines in quotes in the Sound field —
  the model says them nearly verbatim and lip-syncs by construction
  (voice + mouth are generated together). Never narrate over the
  generated dialogue.
- **Scene:** one character alone in a clean office (desk, open laptop,
  bookshelf, plant, window, daylight); no crowd, no clutter, no
  gibberish text, no religious statues, no flags.
- **Consistency is the priority (Marcus 2026-12-05):** if the
  character drifts between segments, stop making new segments and fix
  the drift first — "não adianta fazer mais trecho se você muda o
  personagem". The full method is in "The consistency method" above;
  the gem case below is one application of it. When the face drifts,
  restore the avatar's signature at the start of the next segment:
  the dark aviator sunglasses back on — the eyes are where the model
  drifts most, and covering them makes the face read as the same
  character (worked 2026-12-05: seg2 v2 with sunglasses measured
  Lab a Δ0.45 vs Δ0.99 without, and looked like the avatar again).
- **Head details are the identity (Marcus 2026-12-05):** the yellow
  hexagonal Infinity Stone gem in a silver mount on the forehead plus
  the silver crown panels are the character's signature. The model
  can drop them — seg2 v2 lost the gem and the crown to a headphone
  headband across the top of the head, and Marcus spotted it. Name
  them in a dedicated HEAD paragraph ("MUST be clearly visible in
  every shot, never omit or cover"), forbid a headband across the top
  of the head, and verify with a head close-up crop
  (`crop=480:480:240:60` on a mid-segment frame) BEFORE stitching.
- **Case: the missing Infinity Stone (2026-12-05, v3 → v4) — one
  application of the method above.** The user said the character
  still drifted and pointed at the head: the gem was missing.
  Diagnosis: extract a head close-up from segment 1 AND from the
  suspect segment (`ffmpeg -vf "select='eq(n\,72)',
  crop=480:480:240:60"`) and look at them side by side — segment 1
  showed the yellow gem in its silver mount plus the silver crown;
  segment 2 showed a plain magenta forehead with a headphone
  headband across the top instead. Cause: the model had used the top
  of the head for the headphone band and dropped the gem and crown.
  Fix, in order: (1) write a dedicated HEAD paragraph at the top of
  the prompt — "his head must be IDENTICAL to the head in the
  attached first image. A prominent yellow hexagonal Infinity Stone
  gem set in a silver mount on the center of his forehead — this
  yellow gem MUST be clearly visible in every shot, it is his most
  important feature, never omit it. Silver-gray metallic crown
  panels on the top and sides of his head. Gold over-ear headphone
  cups on the sides of his head only, NO headband across the top of
  his head"; (2) regenerate ONLY the affected segment (the rest of
  the video stays untouched — do not regenerate everything for one
  detail); (3) verify the new segment with the same head close-up
  crop before stitching; (4) color-lock it against segment 1 and
  re-stitch. Result: the gem was back in the 3 s close-up, the
  user said "melhorou bastante". The gem is the example, not the
  lesson — the lesson is the method: diagnose with close-ups, name
  the missing detail louder, reshoot one segment.
- **Reference frames live in `~/workspace`, never `/tmp`:** `/tmp`
  is wiped on service restarts (twice on 2026-12-05). Extract last
  frames to `~/workspace/your_files/` and use that path as the image
  input.
- **Delivery:** re-encode to 720p `yuv420p` for WhatsApp (`ffmpeg
  scale=720:720,format=yuv420p`, `+faststart`); verify decode and
  transcribe the audio before delivering.
- **Single-take short (greeting/status) — worked 2026-12-06 (bom dia).** One 10 s take, no chaining: the approved still (`~/workspace/your_files/curto-last-frame.png`) as the image input, short prompt (HEAD paragraph + character block verbatim + waist-up framing + clean office scene + quoted pt-BR dialogue in Sound). Delivery checklist before handing over: (a) extract a mid-segment frame (3 s) and LOOK at it — gem, crown, sunglasses, headphones, tuxedo all present; (b) transcribe the audio (faster-whisper, pt) and confirm the dialogue matches the script; (c) re-encode 720×720 `yuv420p` `+faststart`; (d) CHECK THE OPENING FRAMES — see the cold-open rule below.
- **Limits:** 10 s per take (Muse), 8 s (Flow/Veo); a 30 s single take
  without cuts does not exist in either. Famous-character reference
  images are blocked by Flow's policy — generate with Muse.

## Output contract
- The stitched video file, plus the individual segment files kept.
- The frozen character sheet used, so the next video can reuse it.
- A join report: for each join, same/different on face, costume,
  set, light — and which segments were reshot, if any.
