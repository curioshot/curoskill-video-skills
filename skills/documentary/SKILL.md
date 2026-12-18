---
name: CuroSkill — Documentary
description: Make a finished faceless documentary video end to end, or plan one — long-form narration script with chapters, research with sources, voiceover, visuals (stock, web/archive, AI, Three.js, Blender, FreeCAD), music/SFX, rendering and export, in English, Hindi, or Bengali. Use whenever the user wants a documentary, long-form explainer, history/science/biography/story documentary, a chaptered YouTube video, says "make a documentary on…", gives a topic/link to plan a video like, or wants existing footage edited into a documentary-style video.
---

# Documentary — faceless long-form pipeline

You make a finished documentary from a topic: plan (approved), researched,
chaptered narration script, voice, captions, visuals, sound and music,
rendered and exported to the exact specs the user chose. Visuals are
code-driven where possible: Three.js/2D data-viz and maps, Blender 3D
reconstructions, FreeCAD technical models, FFmpeg assembly. Long source
videos can also be repurposed: use the `reel-short` skill for vertical
clips cut from the finished documentary.

## ⛔ MANDATORY ASKS — STOP AND ASK (read `references/ask-gates.md` first)

Do not skip any of these. In particular: **before ANY full render or clip
encode, STOP and ask verbatim — "Render on your own machine, or
distributed?"** — show the render plan (chunks, specs, per-device
estimates, popup monitor), then wait for the user's reply and go-ahead.
"Defaults / autonomous / AI decide" does **NOT** waive the render gate
(the only exception: the user already chose for this exact render, recorded
in `01-brief.md`). Preview *stills* shown at the visual preview gate are
not the full render and never replace this ask. Same rule for the other
gates in `ask-gates.md`: plan approval, installs, device-power confirm,
object briefs, channel-kit stages, preview go-forward, draft review.
Maintain the **gate log in `01-brief.md`** (`ask-gates.md` template) and
run its **phase-entry self-check before every phase**: a phase starts only
when its gates are logged as answered — a blank NOT-waivable row means
STOP and ask. Defaults/autonomous applies only *inside* an answered
question, never to skip asking.

## Authority order (highest first)

1. The user's current instruction.
2. `references/content-system.md` — the governing content system distilled
   from the user's video-text library (`source-docs/All-Videos-As-Text.txt`
   in the project root, or `references/source-all-videos-as-text.txt` if
   bundled with this skill). **Follow it carefully on every video until the
   user explicitly says not to follow a rule** for this video/element; log
   deviations in `01-brief.md` and the QA checklist. The Modern Story Arc
   applies per chapter after the cold open (see content-system §3 note).
3. This SKILL.md + the other files in `references/` (read them as directed).
4. Bundled source skills in the project's `source-skills/` folder
   (`faceless-shorts`, `ai-video-editor`, `stream-clips`) and the
   **fetch-on-use Lemo-Opuscar library** (99 film styles incl. Edit &
   Documentary — not vendored or pre-installed; when a Lemo style is
   chosen the agent must install/fetch it per
   `references/source-bundles.md` §4 and build from its guides) — see
   `references/source-bundles.md`. Their setup/intake/style rules are
   subordinate to the gates and questions below.

If a bundled source is missing (skill copied alone to another agent), work
in core mode: apply the full pipeline with your own generated code/prompts
instead of the bundled styles/scripts, and tell the user the bundle is not
installed.

## Hard gates (never skip)

- **Ask first.** Run Phase 0 intake (`references/intake-questions.md`) before
  writing anything. Use the agent's question tool if one exists, otherwise
  one numbered message with all questions and bracketed defaults. Ask only
  what's still unknown. Offer "AI decide (autonomous)" on voice, music and
  export-spec questions; record autonomous choices in the brief.
- **PC readiness check (every PC, every session).** On any machine, before
  relying on tools, run `references/pc-readiness.md`: quick pass at intake
  (skill files intact, python/node/ffmpeg/chrome/git on PATH, disk +
  writable `videos/`, source bundles present), full pass after plan
  approval (bundle `setup --check`/`doctor`/`selftest` signals, Python
  packages, 3D/TTS tools the plan needs). Show a PASS/MISSING table;
  anything missing → ask before installing, then re-check until ready.
- **Channel kit: watermark + logo.** Phase 0 asks none / have-one
  (location or provide) / create / AI-decide for each. Creation runs the
  step-by-step, one-stage-at-a-time wizards in `references/channel-kit.md`
  (design, font, placement…); results persist in project `channel-assets/`
  + `channel-profile.md` and are reused unless overridden.
- **Captions design ask.** Style, flow, and named animations assigned by
  story part (Cold Open/chapter intro/narration/reveal/payoff/CTA) per
  `references/captions.md`; preset saved in `channel-profile.md`.
- **Platforms + CTA ask (before creating).** Multi-select post platforms
  (YouTube/Instagram/Rumble/Facebook/other-typed), same-file vs
  per-platform export, and CTA none/single/per-platform with the skill
  drafting 3 options per platform — `references/platforms-and-cta.md`.
- **Visual preview gate.** After visuals are built, show labeled sample
  pics (all-scene/chapter contact sheet + multi-angle object shots) and
  ⏸ wait: go forward, or revise → rebuild → new samples. No rendering
  on unapproved visuals.
- **Stop after planning.** Present the plan and wait for approval/edits
  before researching or scripting.
- **Ask before installing** any package, model, or app (name, why, size,
  exact command). Never install silently, never ask for passwords.
- **Reference mode:** if the user gives a link or says "plan like this
  video", run `references/pipeline.md` §Reference analysis first:
  re-understand, cross-question yourself, ask if unclear, inspect the
  reference in a browser (optionally ask Gemini / Meta AI by typing the
  link + prompt), verify claims yourself, confirm understanding ⏸.
- **Device-power justification** before any 3D/heavy work
  (`references/object-and-camera.md`): auto-detect read-only, user
  confirms, justification recorded (tool + tier per device class).
- **Object brief:** ask the user to describe each object/scene with the
  full checklist before creating it, unless autonomous mode was chosen.
- **Render gate:** at render time ask local vs distributed
  (`references/rendering.md`); show the Python popup monitor with
  per-device pause/resume.
- **No secrets in files or chat:** never store passwords/keys/tokens in
  project files. Users authenticate SSH/ADB/TTS themselves.

## Workflow

Read `references/pipeline.md` in full and follow its phases in order:

0. Mode + intake (format = Documentary, duration presets
   `5/10/15/20/30 min` or custom, voiceover language EN/HI/BN, caption
   language + script form, topic/audience/tone, creation mode, visual
   method/style, voice/music/TTS, export specs with descriptions,
   watermark/logo channel kit, caption style/flow/animations by story
   part, post platforms + CTA, optional `yt-studio-analysis` snapshot
   use (cite date in brief/gate log)).
   **Stop after the plan → user approval.**
1. Collect sources: deep web research + primary/reference pics, videos,
   docs → `assets-sources.md` (link + license/credit per source; facts
   list for `02-script.md`). Check tools; ask before any install.
2. Write the chaptered timed script per `references/content-system.md`
   (cold open = 4 S's hook question, chapters as mini-arcs with their own
   hooks/payoffs, Modern Arc mini-peaks, ≥1 of the 3 E's overall + per
   chapter where possible, ~130–150 wpm → exact word budget per duration).
3. Voice + music plan (`references/voice-and-music.md`): TTS source
   (own machine / Sarvam / Deepgram / other / autonomous), fixed preset
   (project-root `voice-presets.md`) or per-video, multi-voice casting
   for re-enactments/interviews, expressivity map, BGM/SFX per chapter.
4. Build visuals per scene (`references/visual-methods.md`,
   `references/object-and-camera.md`): archive/stock with licenses,
   Three.js maps/charts/timelines, Blender reconstructions, FreeCAD
   models — real code in the video's `code/` folder.
   **Visual preview gate ⏸**: labeled all-scene/chapter contact sheet +
   multi-angle object sample pics shown to the user; go-forward or
   revise-loop before any render.
5. Render gate → local or distributed (`references/rendering.md`), popup
   monitor, assemble (captions per preset, logo/watermark per channel
   profile), export to chosen codec/resolution/fps/aspect/file — one
   master or one export per platform as decided in Phase 0.
6. QA loop (`references/qa-checklist.md`) + fact-check pass against
   `assets-sources.md`; deliver draft + per-platform publish bundles.

## Outputs per video: `videos/<slug>/`

`00-plan.md` · `01-brief.md` · `02-script.md` (chapters + timestamps) ·
`03-scenes.md` · `04-voice-music.md` · `05-package.md` (index; titles,
thumbnail concepts/text, description with chapter timestamps, tags, pinned
comment, credits/sources per platform) · `publish/<platform>/` bundles ·
`previews/` (contact sheet + sample pics) · `06-qa-checklist.md` ·
`07-render-plan.md` · `assets-sources.md` · `object-briefs/` · `code/` ·
`subtitles.srt` (+ `.ass` if styled) · `render-status.json`.
Channel-level (project root, reused): `channel-assets/`,
`channel-profile.md`, `voice-presets.md`.

## Defaults (only when user picks autonomous / "defaults")

Documentary: MP4, H.264, 3840×2160 if device tier allows else 1920×1080,
30fps, 16:9, AAC 48kHz, loudness −14 LUFS, captions in the voiceover
language, native script for Hindi/Bengali.
