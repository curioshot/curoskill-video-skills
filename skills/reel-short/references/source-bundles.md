# Bundled source skills — index and when to use each

Location in this project: `<project-root>/source-skills/`. Look there
first; also check this skill folder for a bundled `sources/` copy. If
neither exists, run in core mode (own code/prompts) and tell the user.

Precedence: user instruction > `content-system.md` > this skill's
pipeline/gates > source bundle instructions. Where a bundle says
"install automatically" or fixes lengths/styles, our ask-first gates and
the user's Phase-0 answers win.

## 1. `faceless-shorts` — new faceless shorts (primary for this skill)

- `SKILL.md` upstream + `README.md`; scripts: `setup.sh`, `selftest.sh`,
  `new_video.sh`, `voice.py` (local Kokoro, `--list`), `words.py`
  (Whisper word timings), `estimate.py` (word→duration).
- 6 styles, each `styles/<style>/STYLE.md` + `style-sheet.png` +
  complete runnable `example/` (Three.js vendor, `src/core/` engine,
  `shots.js`, captions/timing modules, `tools/capture.mjs` + `mix.py`):
  - `deep-dive` Deep Dive 3D — "what happens if" body/science, sunlit 3D,
    x-ray journeys (30–45s examples)
  - `night-file` Night File 3D — mystery/true-crime, dark single-light 3D
  - `inside-out` Inside Out — flat 2D x-ray explainers, bold captions
  - `stick-story` Stick Story — "what would you do if" survival steps
  - `paper-atlas` Paper Atlas — history in cut paper + maps
  - `tall-tale` Tall Tale 3D — funny true stories, 2D people in 3D world
- Read the chosen style's `STYLE.md` **in full** before planning that
  video. Adapt example lengths to the user's chosen duration, languages
  (Kokoro voices are English-first — Hindi/Bengali voiceover goes through
  the chosen TTS source in `voice-and-music.md`), caption language, and
  content-system rules. Windows: scripts run in Git Bash.
- Contact-sheet self-check (`selftest.sh` / capture checks) feeds QA.

## 2. `ai-video-editor` — edit-my-footage mode

- `SKILL.md` upstream; `scripts/`: `setup.py` (check first), `transcribe.py`
  (faster-whisper; EN `small.en`, Hindi/mixed `large-v3-turbo` — warn on
  CPU time/size before downloading), `cut.py` (silence cuts natural 0.3s /
  tight 0.15s; mistake/retake cuts — show list for approval first),
  `captions.py`, `preview.py` (stills), `render.py` (final MP4).
- 7 styles in `styles/` (`style.json`/`style.md`/`base.js` each):
  Warm Canvas (default talking-head), Creator Motion Graphics, Clean Tech,
  Software Walkthrough, Data Story, Chalk Talk, Pop Info; design space
  1280×720; `references/story-guide.md` + `example-story-warm-canvas.js`
  define how to write the per-video graphics code (`story.js`).
- Fonts in `assets/fonts/` incl. Noto Sans Devanagari (Hindi captions:
  Devanagari or Roman per user choice).
- ffmpeg installed separately (Windows: `winget install Gyan.FFmpeg`) —
  ask before any system install.

## 3. `stream-clips` — clip-a-long-video/stream mode

- `SKILL.md` upstream; entry `scripts/streamclips.py`
  (`setup` → READY, `doctor`, `find`, `produce`, …), modules in
  `scripts/sc/`: `discover`, `listen` (Whisper tiny + volume, chat-replay
  speed where available), `highlights` + `brains` (AI picks moments —
  reaction/skill/funny/reveal/take/tip/story, 1–100 score, snapped to
  word boundaries), `frame` (9:16 stack/crop/blur), `subs` (word-by-word),
  `titlecard`, `media` (download/sync by audio match), `produce`.
- Outputs per clip: vertical MP4 (≤1080p source), title bar, word
  captions, −14 LUFS, `POSTING.md` (caption/hashtags/why/timestamp),
  `clips.json`, `checks/*.jpg` frames.
- Rights: only clip creators who allow clipping; age-restricted/sub-only
  sources need the user's own browser login (handoff, never bypass).

## 4. `lemo-opuscar` — fetch-on-use film-style library (not vendored, not pre-installed)

Upstream: https://github.com/lemomo-ai/lemo-opuscar (Lemomo/LemoLab) — 99
code-drawn film styles in 15 categories (`styles/<style>/STYLE.md` each +
demo film), guided by `$LIB/AGENTS.md`, `$LIB/DIRECTOR.md`, `$LIB/TECHNIQUE.md`.
**This repo does not vendor or pre-install it** (library is ~200MB; docs are
CC BY-NC 4.0 — see Licences). It is used like this:

- **When to use:** the user names a Lemo style, picks "Lemo-Opuscar library"
  in Phase 0, or autonomous mode selects a Lemo style as clearly best for
  the topic (explainers, data stories, painting/sketch/print/cartoon/3D
  miniature/data-map looks… — see `visual-methods.md`).
- **Agent must install/fetch it then** (after the PC-readiness check; report
  size/time and any missing system tools in the plan — Node 20+, FFmpeg 7+,
  Python 3.11+/uv — and don't install system software silently):
  1. Get the wrapper skill: copy upstream `plugin/skills/lemo-opuscar/`
     (`SKILL.md` + `scripts/setup.sh`) into this agent's skills folder
     (Claude Code may instead use the plugin marketplace:
     `claude plugin marketplace add lemomo-ai/lemo-opuscar` +
     `claude plugin install lemo-opuscar@lemolab`).
  2. Run `sh "<wrapper>/scripts/setup.sh"` (Windows: Git Bash) — clones/
     updates the library to `~/lemo-opuscar` and prints `LIB=<path>`;
     then `setup.sh deps` early (background ok), `deps voice`/`deps music`
     only if the chosen style/film needs them.
  3. Follow `$LIB/AGENTS.md`: pick style (or help the user choose by
     category/topic), read that style's `STYLE.md` + DIRECTOR/TECHNIQUE
     guides, treatment → build in this video's folder (map upstream's
     `<name>/` project folder onto `videos/<slug>/`, tools run from `$LIB`
     with absolute project paths) → stills/contact-sheet → render/mix.
     Fetch a style's demo source only per upstream rules (after
     `TREATMENT.md`, except Edit & Documentary styles before treatment).
  4. Styles marked ✦ need an image generator the user provides (check
     readiness per `$LIB/AGENTS.md`); without one, pick another style.
- Our gates still govern: your Phase 0 answers, plan stop-gate, content
  system, object briefs, visual preview gate, render gate + popup,
  QA/export specs, and per-platform bundles override upstream defaults
  (e.g. their 1920×1080@24 default yields to your chosen specs).
  Upstream's own "make a style your own" flow creates user styles in
  `~/lemo-my-styles/` — offer it when the user wants a lasting custom
  style; record the result in `channel-profile.md`.

## Licences (from bundle READMEs)

Bundle code/drawings/sounds are original/free for use in videos;
Inter font SIL OFL 1.1; Kokoro-82M Apache-2.0; faster-whisper/Whisper
MIT; Three.js MIT (vendor copies include `LICENSE-three.txt`). Sourced
stock/web/music assets still need per-asset licence/credit records in
`assets-sources.md`.
Lemo-Opuscar (fetched on use, not vendored): code MIT; docs/style prompts
CC BY-NC 4.0 with upstream's permission to make your own films (incl.
commercial/client films) — but selling/redistributing the library docs,
whole or adapted, as a product needs a commercial licence from Lemomo.
Credit Lemo-Opuscar by Lemomo (LemoLab) when sharing adapted docs.
