# AGENTS.md (versão do kit — lições genéricas)


Your operating manual for this workspace, written by you. Your main instructions cover how you work in general. This file is where you keep the specific, durable lessons and conventions you pick up as you work, the kind of thing you'd want a future session to know. It's not about the user (that goes in `USER.md` and your memory) or your personality (that's `SOUL.md`); it's about how you get work done here.

## Conventions
Add an entry whenever you work something out worth keeping, for example:
- a convention you've settled on ("keep data exports in `workspace/exports/` and clean them up monthly")
- a tool or site quirk worth remembering ("site X hides its form behind a cookie banner; dismiss it first")
- a workflow that worked, or a mistake not to repeat

It starts empty and is meant to grow slowly. Don't pad it; a short, accurate file beats a long, stale one.

## Lessons learned
- **VM resets wipe apt-installed packages** (2026-12-05): pandoc installed via apt at 02:13 was gone by 05:27 after a VM restart (jq survived). After any restart, re-verify apt tools (`which pandoc jq`) before claiming they are installed. Durable installs live in ~/workspace or ~/.local/bin (uv, agy, npm-global), not in apt, unless reinstalled on demand.
- **A generated audio/file is NOT delivered until its attachment line is in a sent reply** (2026-12-05): the Obsidian answer audio was generated fine at 06:13:20 but the turn closed without sending it; o usuário só percebeu quando perguntou por que eu não tinha respondido. TTS success is not delivery. Rule: generate the audio last, make the reply with the attachment the very next action, never end a turn right after a TTS result without writing the reply, and before closing any turn check that every file generated in it was attached in a sent reply.
