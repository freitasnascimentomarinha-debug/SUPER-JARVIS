# NOTE — faster-whisper, local import (2026-12-04)

- The upstream skill's commands assume `./scripts/transcribe` (the repo's own
  Python CLI wrapper). That script was NOT imported: the safe import method
  copies .md data only and never fetches or executes repo scripts.
- On this VM, the equivalent engine is the bundled helper from the
  `transcribe-recordings` skill:
  `python3 /opt/muse/assets/audio/transcribe_chunks.py --input <audio>
  --model ~/workspace/models/whisper-small --output-dir <dir> --language pt`
  (omit `--language` for auto-detection; use `en` for the user's English
  practice notes).
- SETUP DECISION (pending the user): `faster-whisper` is NOT installed on the VM
  and no Whisper model is on disk (`~/workspace/models/` holds only
  `restoration/`). Running a local re-transcription needs `pip install
  faster-whisper` + a model download (small ~500 MB; VM RAM was tight,
  ~470 MB free at last check — one short voice note at a time).
- INSTALLED 2026-12-04 (The user approved: "pode instalar na sua máquina"):
  faster-whisper 1.2.1 in a venv at `~/workspace/venvs/faster-whisper/`
  (system pip install failed: Debian's typing_extensions 4.10.0 has no RECORD
  file, so pip could not uninstall it — venv avoids touching system packages).
  Model: Systran/faster-whisper-small, 464 MB at
  `~/workspace/models/whisper-small/` (model.bin 483 MB + config.json +
  tokenizer.json). Use the VENV python, not system python3:
  `~/workspace/venvs/faster-whisper/bin/python
  /opt/muse/assets/audio/transcribe_chunks.py --input <audio>
  --model ~/workspace/models/whisper-small --output-dir <dir>
  --language pt|en`. VERIFIED 2026-12-04 on two real garbled notes, ~9 s each,
  no OOM: upload-6dd817b6.ogg (platform: Vietnamese-looking garbage "Vậy chôm
  nay, mi") → en run: "What's your name?"; upload-51628f66.ogg (platform:
  "Doa sua name") → en run: "Okay, let's test it out. Watch your name."
  (tail "Watch your name" is the model hearing "What's your name" — the user
  later re-sent it clearly as "That's what your name is"). Engine is ready
  for routine use on garbled voice notes, one short note at a time.
- USE FOR THE USER: when a WhatsApp voice note's auto-transcript looks garbled,
  re-transcribe the saved .ogg file locally with `--language pt` (or `en`),
  `--initial-prompt` for context, `--denoise --normalize` for noisy audio.
  Compare with the auto-transcript; ask for a re-send if still unclear
  instead of guessing.
- CAVEAT from the upstream README: the skill's URL/YouTube input path
  (yt-dlp/ffmpeg) has a known command-injection risk flag from scanners.
  Only ever transcribe LOCAL files (The user's voice notes); never feed it URLs.
- The Agentman draft had the `metadata.openclaw` object block removed
  (Agentman rejects object metadata); the local SKILL.md stays verbatim.
