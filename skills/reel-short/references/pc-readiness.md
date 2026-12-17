# PC readiness check — run on every PC, every session

Never assume a machine is set up because another one was, or because it
worked last time. The skill must **prove** this PC has the skill, the
packages, and everything the chosen mode/tool needs — before relying on
them. Two passes:

## Pass 1 — quick check at intake (Phase 0, takes seconds)

Run this skill's `scripts/detect_device.py` (read-only) and verify:

1. **The skill itself is present and intact on this PC:** this `SKILL.md`,
   all `references/` files it points to, and `scripts/` exist in the
   folder the agent loaded it from. If the skill was copied globally
   (e.g. `~/.claude/skills/reel-short/`), confirm no files were lost in
   the copy; if something is missing, tell the user and work only with
   what exists (or stop if `SKILL.md` core instructions are gone).
2. **Runtime essentials on PATH:** `python` (version), `node`,
   `ffmpeg` + `ffprobe`, `git` (for Git-Bash scripts on Windows),
   a Chromium/Chrome for headless capture (if Three.js/video-editor
   modes will be used), `deno` (only for stream-clips downloads).
3. **Disk + permissions:** enough free disk for models/outputs (Whisper/
   Kokoro models ≈ 0.5–1.6GB each, plus per-video renders), and the
   project `videos/` folder is writable.
4. **Source bundles (if the chosen mode needs them):** check
   `<project>/source-skills/faceless-shorts|ai-video-editor|stream-clips`
   exists and is complete (their `SKILL.md`, `scripts/`, `styles/`). If
   missing → core mode for that part, and tell the user.

Report a short PASS/MISSING table in your first reply that involves tools.

## Pass 2 — full check after plan approval (Phase 1, before building)

Check everything the **approved plan actually needs**:

| Need | Check |
|---|---|
| Python packages | `ai-video-editor`: faster-whisper, playwright, numpy, pillow (`scripts/setup.py --check`). `faceless-shorts`: its venv + Kokoro + Whisper models (`setup.sh` → "All set", then `selftest.sh` → "SELFTEST PASSED" — view the contact sheet it names). `stream-clips`: `streamclips setup` → READY, `doctor` anytime |
| 3D tools (only if chosen) | `blender --version`, `freecad --version` on PATH |
| Lemo-Opuscar (only if a Lemo style is chosen) | library fetched at `~/lemo-opuscar` (`AGENTS.md`/`DIRECTOR.md`/`TECHNIQUE.md` readable, `LIB=` printed by wrapper setup), `deps` done (voice/music only if needed), system tools Node 20+ / FFmpeg 7+ / Python 3.11+; ✦ styles: image-generator readiness check per `$LIB/AGENTS.md`. Not pre-installed by this repo — agent installs/fetches it when the style is chosen (`source-bundles.md` §4) |
| Distributed devices (only at render gate) | per-device: SSH/ADB connection test + remote tool versions (see `rendering.md`) |
| TTS source (only if chosen) | local engine command runs / API reachable with the *user's own* credentials (never ask for keys in chat) |
| Network (only if needed) | web research / model download reachable |

## Missing anything → ask, install, re-check

- ⏸ **Ask before installing/downloading anything** (package, model, app):
  name, why the plan needs it, size, exact command. Official/free routes
  only (winget/brew/pip/apt/pipx as per bundle READMEs); user supplies
  passwords themselves.
- After any install, **re-run the same check** (and bundle self-tests)
  until it prints its ready signal; only then proceed.
- If the user declines an install, adapt the plan (lighter tool/tier or
  core mode), record the change in `01-brief.md`, and re-confirm at the
  planning stop-gate level if the change alters the approved plan.

## Record + repeat triggers

Write the result (date, PC name, PASS/MISSING per item, install
approvals) into `01-brief.md` under "PC readiness". Re-run the relevant
pass whenever: a new PC/device is used, the mode or tool changes
(e.g. Blender appears at Phase 4), a distributed device joins at the
render gate, or a tool fails mid-work (a missing package/model is a
prime suspect — check before debugging anything else).
