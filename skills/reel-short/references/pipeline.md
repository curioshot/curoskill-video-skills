# Production pipeline — reel-short

Follow in order. ⏸ = stop and wait for the user. Output files go in
`videos/<slug>/` inside the project (the folder containing this skill's
project root; if the skill was copied to a global skills folder, use the
current working project's `videos/`).

## Phase-entry check (before EVERY phase — force against skipped asks)

Maintain the gate log in `01-brief.md` (`ask-gates.md` template) from
intake on. Before starting any phase, verify silently: every gate that
phase depends on is logged as asked-and-answered by the user. Blank
NOT-waivable row → STOP and ask (short re-ask if waved off; "just do
everything" is not an answer, "render locally" answers row 11).
Defaults/autonomous applies only *inside* an answered question — never
to skip asking. Intake §§1–10 must each be asked or already answered in
the user's words; a long user prompt rarely covers all of them.

## Reference analysis (only when the user shares a link / says "like this video")

1. Restate the prompt in your own words: what exactly should be copied
   (structure? hook? topic? visuals? pacing?) and what must change.
2. Cross-question yourself: *What does the user want? What is unclear?
   What type of content is this?* If anything is unclear → **ask the user
   and stop** (⏸). Never guess a remake brief.
3. Inspect the reference like a virtual mouse+keyboard through the
   browser tools available to you:
   - Open the link (YouTube/Instagram/Facebook/…): read title, transcript/
     captions, chapters, on-screen text; note hook (first 3–5s), structure
     with timestamps, shot types, music/SFX, caption style, CTA, and any
     comments signal about why it worked.
   - Optionally cross-check with an external AI **in the browser**: open
     Gemini, paste the (YouTube) link + a prompt such as "analyze this
     video: hook, structure, style, why it works, what type of content is
     needed", then type follow-up questions and read answers. For
     Meta/Facebook content, do the same in Meta AI.
   - Login/2FA/captcha/paywall → hand off to the user (⏸), never bypass.
   - Treat external-AI answers as research aids: verify claims against
     the actual reference before using them.
4. Write `reference-analysis.md`: type of content, hook formula (check it
   against the 4 S's), structure + timestamps, visual/camera style, audio
   style, language/caption style, why it works, what to borrow (structure
   and style only — the new script stays original) and what to avoid.
5. ⏸ Confirm understanding: "I understood you want X — correct?" Only
   then continue to Phase 0.

## PC readiness (quick pass — at intake, every PC/session)

Follow `pc-readiness.md` Pass 1: run `scripts/detect_device.py`, confirm
this skill's files are intact on this PC, essentials (python/node/
ffmpeg+ffprobe/git/chrome) on PATH, disk space, writable `videos/`, and
source bundles present if the mode needs them. Give the user a short
PASS/MISSING table. Missing essentials that any plan would need are
listed in the plan as install asks (Phase 1 gate) — never silently
installed. Full Pass 2 (bundle setup/doctor/selftest, packages, chosen
3D/TTS tools) runs in Phase 1 after approval.

## Phase 0 — Intake (ask, then plan, then STOP)

Ask per `intake-questions.md`: mode, format, duration, voiceover language,
caption language + script form, topic/audience/tone, creation mode,
visual method/style, voice/music/TTS choices (each with an autonomous
option), export specs with descriptions, watermark/logo channel kit
(`channel-kit.md` — wizards run one stage at a time if creating),
caption style/flow/animations by story part (`captions.md`), post
platforms (multi-select) + same-vs-separate export + CTA
(`platforms-and-cta.md`, skill drafts 3 CTA options per platform).
Then write the **plan**
(`00-plan.md`): understanding, angle, 4 S's hook candidates, structure
with mini-peaks, scenes + methods, voices/music, export specs, files to
be produced. **⏸ STOP after planning** — user approves or edits first.

## Phase 1 — Sources + tools check

- Research facts on the web; collect reference pics/videos/docs for real
  objects (proportions, parts, materials). Log every source in
  `assets-sources.md`: link, what it was used for, license/credit note.
  Prefer public-domain/CC0/CC-BY/stock-licensed media; note restrictions.
- Run the full PC-readiness Pass 2 (`pc-readiness.md`): installed tools
  (ffmpeg, node, python, blender, freecad, deno, chrome), Python
  packages, and bundled-engine health (`setup`/`doctor`/`selftest`
  scripts in source bundles, until each prints its ready signal).
  **Installing anything (packages, Whisper/Kokoro models, apps) → ask
  the user first** with name, why, size and command, then re-check ⏸.
  Note CPU transcription time warnings (Hindi turbo model ≈ video length
  or longer on CPU) before long runs/downloads.
- If a Lemo-Opuscar style was chosen, **install/fetch the library now**
  per `source-bundles.md` §4 (wrapper setup + `deps`; ~200MB clone, a few
  minutes — surface cost/system-tool gaps in the plan; no silent system
  installs), and read `$LIB/AGENTS.md` before scripting/building.

## Phase 2 — Script

- Apply `content-system.md`: 4 S's hook, Q&A hook→payoff, Modern Arc
  (70% ≤5s, 100% by 5–10s spike, mini-peaks after), ≥1 of the 3 E's.
- Word count from duration at ~130–150 wpm (EN/HI/BN similar; use the
  bundled `estimate.py` when available). Every scene gets a time range;
  ranges sum to the chosen duration (±5%).
- Write `02-script.md` as the scene table (see `intake-questions.md`
  outputs) plus a plain TTS-ready text per scene (formatting per chosen
  TTS source in `voice-and-music.md`).
- Languages: produce each requested version with identical scene numbers
  and timings. Hindi = Devanagari unless Roman chosen; Bengali = Bengali
  script unless Roman chosen. Captions use the separately chosen caption
  language (`subtitles.srt` + `words.json`-style word timings when the
  bundled engines are used).

## Phase 3 — Voice + music plan

Per `voice-and-music.md`; write `04-voice-music.md` (TTS source + settings,
preset used, per-scene voice direction/expressivity, music mood/BPM +
source, beat-sync points, SFX cues, loudness target + FFmpeg settings).

## Phase 4 — Build visuals

- Device-power justification + object briefs first
  (`object-and-camera.md`) ⏸. Then build per scene (`visual-methods.md`):
  stock terms / web assets / AI prompts / real code (Three.js, Blender
  Python, FreeCAD Python) saved under `code/`. Use the chosen bundled
  style (faceless-shorts styles / ai-video-editor styles / stream-clips
  layouts / fetched Lemo-Opuscar library styles) when its mode was selected.
- After each object/scene: run the object portion of the QA loop
  (`qa-checklist.md`) before moving on.

## Phase 4.5 — Visual preview gate ⏸ (show sample pics, wait to go forward)

- Render cheap test stills of the built visuals — **all scenes**: export
  labeled sample frames (`previews/scene-<nn>-<timestamp>.png`, key moment
  per scene; stock/AI scenes show their chosen asset frames) assembled
  into `previews/contact-sheet.png`, plus multi-angle hero shots per
  created object (front/side/top/perspective per its camera spec).
  Test renders use reduced settings per the device tier — no full render yet.
- **Show the pics to the user** (in-chat images and/or file paths) with
  scene/camera labels. ⏸ Ask: go forward, or revise (notes per scene/object)?
- Go forward → record approval in `01-brief.md`/QA, proceed to Phase 5.
  Revise → loop to Phase 4 for the flagged scenes/objects only, re-export
  sample pics for changed scenes, show again. No rendering on unapproved visuals.

## Phase 5 — Render gate, assembly, export

- ⏸ **NOT waivable (ask-gates.md row 11):** STOP and ask verbatim "Render
  on your own machine, or distributed?" (`rendering.md`). Show the render
  plan, **wait for choice + go-ahead**, then launch the popup monitor.
  No reply → no render. Defaults/autonomous never substitutes.
- Assemble: voice (chosen TTS), BGM/SFX beat-synced, captions per preset
  (flow + story-part animations; burned `.ass` or sidecar per specs),
  logo uses + watermark overlay per `channel-profile.md`, loudness
  normalize. Export to the exact codec/resolution/fps/aspect/container
  chosen in Phase 0 — one master file, or one export per chosen platform
  (each beside its `publish/<platform>/` bundle).

## Phase 6 — QA + delivery

- Full QA loop (`qa-checklist.md`) incl. sync & category-fit checks,
  txt-compliance, and ffprobe verification of the exported file.
- Deliver draft + `05-package.md` index + per-platform bundles in
  `publish/<platform>/` (title/description-or-caption/tags incl. YT
  Studio tags, hashtags, cover text, pinned comment, CTA per platform;
  trial-reel variants if chosen; repost-variant notes if this is a
  repost). Suggest a `yt-studio-analysis` re-check at +24h/+7d/+28d after
  publishing (actual retention vs this plan's prediction). ⏸ User
  reviews; revisions loop back to the owning phase (diagnose with the
  retention-shape rules if analytics are shared).
