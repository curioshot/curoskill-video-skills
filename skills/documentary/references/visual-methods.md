# Visual methods — choose per scene, justify in `03-scenes.md`

For every scene pick the best method for that scene's job (or the user's
explicit method choice). Record: method, category (content-system §7 when
an effect is used), asset/code path, license/credit if sourced.

| Method | Use when | Skill outputs |
|---|---|---|
| Stock image/video | Real footage exists and is licensable | Exact search terms (multiple phrasings), source sites, license note; download only licensed assets the user has rights to |
| Web source | Public-domain / CC / archive / news reference fits | URL, what to take, license + credit line in `assets-sources.md`; never strip attribution |
| AI image/video | No suitable footage exists | Ready-to-paste prompt (subject, style, camera, lighting, aspect, negative prompt), keeping the chosen style sheet |
| Three.js (2D/3D canvas) | Animation, data viz, maps, timelines, explainers, the Video-1 effect categories, bundled faceless styles | Real HTML/JS project in `code/` (deterministic: seeded RNG, frame = pure function of t), capture via headless Chrome/Playwright, then FFmpeg |
| Blender | 3D scenes, product/object reconstruction, physics | Scene plan + Blender Python script in `code/`, render settings by device tier (see `object-and-camera.md`), frame-range chunks for distributed render/pause |
| FreeCAD | Technical/architectural accurate models (dimensions matter) | Model plan + FreeCAD Python script in `code/`, export mesh/step for Blender/Three.js |
| FFmpeg | Cuts, concat, captions, resize/crop to 9:16, loudness, encode | Exact commands in `code/` (and `07-render-plan.md`), verified with ffprobe |

## Bundled style engines (project `source-skills/`, see `source-bundles.md`)

- **faceless-shorts** (new faceless documentary mode): 6 complete styles
  with engines (canvas drawing + Three.js), `words.py` word-timing,
  `voice.py`, `estimate.py`, `selftest.sh` contact-sheet QA. Read the
  chosen style's `STYLE.md` in full before building; the styles ship as
  25–60s shorts — reuse their scenes/engines per chapter and stitch them
  into the documentary's chapter structure/timings, in the user's chosen
  languages (Kokoro voices are English-first — Hindi/Bengali voiceover
  goes through the chosen TTS source in `voice-and-music.md`).
- **ai-video-editor** (edit-footage mode): 7 motion-graphic styles drawn
  in code over the footage (1280×720 design space), `transcribe.py` /
  `cut.py` / `captions.py` / `preview.py` stills / `render.py`.
- **stream-clips** (clip mode): discover → listen (Whisper + volume/chat
  spikes) → pick scored moments → frame 9:16 (stack/crop/blur) →
  captions, title bar, −14 LUFS, `POSTING.md`, frame `checks/`.

## Scene table format (in `02/03-scenes.md`)

`Time | Voiceover (exact words) | On-screen caption | Visual (method +
category + asset/code) | Camera (object↔camera, see object-and-camera) |
Music/SFX cue`

## Lemo-Opuscar library (fetch-on-use style source)
Documentaries may use Lemo-Opuscar styles per chapter or film-wide —
notably its **Edit & Documentary** category (archive footage/photos/
documents/data cut and credited by code), Data & Maps, Instruments &
Evidence, and 3D/Miniature reconstructions. When chosen, the agent
**must install/fetch the library first** per `source-bundles.md` §4
(wrapper setup → `~/lemo-opuscar` → `deps`; Edit & Documentary demo
tools fetched *before* treatment), then build following `$LIB/AGENTS.md`
+ style `STYLE.md` under CuroSkill gates/specs. Scene table records:
Lemo style + `$LIB` path (+ chapter mapping). ✦ styles need a
user-provided image generator — check readiness or re-pick the style.

## Preview stills + channel overlays
- Every build must be able to export a cheap still frame at any scene
  timestamp (Three.js/canvas capture, Blender/FreeCAD render, archive/
  stock frame) — the Phase 4.5 visual preview gate contact sheet is
  built from these (`pipeline.md`).
- Logo placement (intro/outro) and watermark overlay follow
  `channel-kit.md` + `channel-profile.md` — clear of captions/lower-thirds.

## Anti-slop rule

Every effect must have a stated purpose tied to the script beat it serves
(content-system §7 category). Random decorative effects, or effects that
slow weak devices without payoff, fail QA.
