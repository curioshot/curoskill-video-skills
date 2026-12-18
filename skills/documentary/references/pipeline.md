# Production pipeline — documentary

Follow in order. ⏸ = stop and wait for the user. Output files go in
`videos/<slug>/` inside the project (if this skill was copied to a global
skills folder, use the current working project's `videos/`).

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

1. Restate the prompt in your own words: what should be copied (subject?
   structure? narration style? visuals? pacing?) and what must change.
2. Cross-question yourself: *What does the user want? What is unclear?
   What type of content is this documentary?* If anything is unclear →
   **ask the user and stop** (⏸). Never guess a documentary brief.
3. Inspect the reference like a virtual mouse+keyboard through the
   browser tools available to you:
   - Open the link: title, transcript/captions, chapters, cold open,
     chapter structure with timestamps, narration style, shot types,
     B-roll/archive use, music/SFX, lower-thirds, captions, CTA, credits.
   - Optionally cross-check with an external AI **in the browser**: open
     Gemini, paste the (YouTube) link + "analyze this documentary: hook,
     chapter structure, narration style, visuals, why it works, what
     type of content is needed", then type follow-ups. For
     Meta/Facebook content, do the same in Meta AI.
   - Login/2FA/captcha/paywall → hand off to the user (⏸), never bypass.
   - Treat external-AI answers as research aids; verify against the
     actual reference and your own sources.
4. Write `reference-analysis.md`: content type, cold-open formula (check
   against the 4 S's), chapter map + timestamps, visual/camera style,
   audio style, language/caption style, why it works, what to borrow
   (structure/style only — script original) and what to avoid.
5. ⏸ Confirm understanding: "I understood you want X — correct?" Only
   then continue to Phase 0.

## PC readiness (quick pass — at intake, every PC/session)

Follow `pc-readiness.md` Pass 1: run `scripts/detect_device.py`, confirm
this skill's files are intact on this PC, essentials (python/node/
ffmpeg+ffprobe/git/chrome) on PATH, disk space (documentary renders and
Whisper models are GB-scale), writable `videos/`, and source bundles
present if the mode needs them. Give the user a short PASS/MISSING
table. Missing essentials are listed in the plan as install asks
(Phase 1 gate) — never silently installed. Full Pass 2 (bundle
setup/doctor/selftest, packages, chosen 3D/TTS tools) runs in Phase 1.

## Phase 0 — Intake (ask, then plan, then STOP)

Ask per `intake-questions.md`: creation mode (New faceless documentary /
Edit my footage into documentary / Documentary from a long source),
duration (`5/10/15/20/30 min` or custom), voiceover + caption languages
and script form, topic/audience/tone (and sensitivity notes for true
events/people), visual method/style, voice/music/TTS, export specs with
descriptions, watermark/logo channel kit (`channel-kit.md` — wizards one
stage at a time if creating), caption style/flow/animations by story part
(`captions.md`), post platforms (multi-select) + same-vs-separate export
+ CTA (`platforms-and-cta.md`, 3 drafted options per platform). Then
write the **plan** (`00-plan.md`): understanding,
research questions, chapter outline with a hook question + payoff per
chapter, mini-peak map, scenes + methods, voices/music, export specs.
**⏸ STOP after planning** — user approves or edits first.

## Phase 1 — Sources + tools check

- Research facts on the web (prefer primary/reliable sources; triangulate
  contested claims); collect reference pics/videos/docs for real objects,
  places, people (proportions, likeness only where rights allow). Log
  every source in `assets-sources.md`: link, used-for, license/credit,
  and the fact(s) it supports. Respect likeness/privacy and archive
  rights; note restrictions and any "fair use for review" items for the
  user to decide.
- Run the full PC-readiness Pass 2 (`pc-readiness.md`): installed tools
  (ffmpeg, node, python, blender, freecad, deno, chrome), Python
  packages, and bundle health (`setup`/`doctor`/`selftest`, until each
  prints its ready signal). **Installing anything (packages, Whisper
  models ~0.5–1.6GB, apps) → ask first** with name, why, size, command,
  then re-check ⏸. Warn on CPU transcription/render times
  before long runs (Hindi turbo ≈ video length or longer on CPU).
- If Lemo-Opuscar styles were chosen (per chapter or film-wide),
  **install/fetch the library now** per `source-bundles.md` §4 (wrapper
  setup + `deps`; Edit & Documentary styles fetch demo tools before
  treatment) and read `$LIB/AGENTS.md` + each style's `STYLE.md`.

## Phase 2 — Script (chaptered)

- Cold open: 4 S's hook (Subject/Stakes/Simple/Super Clear) posing the
  documentary's central question; title tease. Then chapters, each a
  mini-arc: chapter hook (question) → buildup with mini-peaks → chapter
  payoff (answer), ending on the full answer + CTA. Apply `content-system.md`
  (modern arc per chapter + cold open; one slow traditional build is not
  the default — viewers must never wait 10 minutes for the first peak).
- Word budget from duration at ~130–150 wpm; per-chapter + per-scene time
  ranges summing to the chosen duration (±5%). Scene table columns as in
  `intake-questions.md`; plus plain TTS-ready text per scene.
- Languages: each requested version with identical chapter/scene numbers
  and timings. Hindi = Devanagari unless Roman chosen; Bengali = Bengali
  script unless Roman chosen. Captions in the chosen caption language.

## Phase 3 — Voice + music plan

Per `voice-and-music.md`; write `04-voice-music.md`: TTS source +
settings, preset/casting (narrator + any re-enactment/interview voices),
per-chapter expressivity map, BGM mood per chapter + sources/licenses,
beat-sync points (chapter titles, reveals), SFX cues, loudness target.

## Phase 4 — Build visuals

- Device-power justification + object briefs first
  (`object-and-camera.md`) ⏸ (documentaries often need Blender/FreeCAD
  reconstructions and Three.js maps/charts — justify per scene class).
- Build per scene (`visual-methods.md`) in `code/` — Lemo-Opuscar styles
  (when chosen) follow `$LIB/AGENTS.md` + style sheets from the fetched
  library; run the object/scene portion of QA (`qa-checklist.md`) after
  each build. Archive/stock
  segments: record exact in/out timestamps + license in the scene table.

## Phase 4.5 — Visual preview gate ⏸ (show sample pics, wait to go forward)

- Render cheap test stills — **all scenes/chapters**: labeled sample
  frames (`previews/scene-<nn>-<timestamp>.png`) into
  `previews/contact-sheet.png` (per chapter if long), plus multi-angle
  hero shots per created object; stock/archive scenes show chosen frames.
  Reduced settings per device tier — no full render yet.
- **Show the pics to the user** with labels. ⏸ Go forward, or revise
  (notes per scene/object)? Revise → rebuild flagged scenes only →
  fresh sample pics → show again. No rendering on unapproved visuals.

## Phase 5 — Render gate, assembly, export

- ⏸ **NOT waivable (ask-gates.md row 11):** STOP and ask verbatim "Render
  on your own machine, or distributed?" (`rendering.md`); show the render
  plan, wait for choice + go-ahead — no reply, no render. Long renders
  are chunked per chapter/scene-range so pause/resume and device
  assignment work.
- Assemble: voice, BGM/SFX, captions per preset (flow + story-part
  animations), logo/watermark per `channel-profile.md`,
  lower-thirds/credits as scripted; loudness normalize; export to the
  exact Phase-0 specs — one master or per-platform exports. Also export
  a chapter-timestamp list for the description/package.

## Phase 6 — QA + delivery

- Full QA (`qa-checklist.md`) incl. fact-check pass (every factual claim
  traced to `assets-sources.md`), sync/category-fit, txt compliance,
  ffprobe verification of the final file.
- Deliver draft + `05-package.md` index + per-platform bundles in
  `publish/<platform>/` (titles, thumbnail concepts + text, description
  with chapters/credits, YT tags, hashtags, pinned comment, CTA per
  platform). Offer to
  cut Shorts/Reels from the finished documentary via the `reel-short`
  skill, and a `yt-studio-analysis` re-check at +24h/+7d/+28d after
  publishing (actual retention vs prediction). ⏸ User reviews;
  revisions re-enter at the owning phase.
