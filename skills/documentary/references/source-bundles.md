# Bundled source skills — index and when to use each

Location in this project: `<project-root>/source-skills/`. Look there
first; also check this skill folder for a bundled `sources/` copy. If
neither exists, run in core mode (own code/prompts) and tell the user.

Precedence: user instruction > `content-system.md` > this skill's
pipeline/gates > source bundle instructions. Where a bundle says
"install automatically" or fixes lengths/styles, our ask-first gates and
the user's Phase-0 answers win.

Documentary focus: `ai-video-editor` (edit-footage mode, Data Story /
Chalk Talk / Warm Canvas styles, Hindi handling) and the
`faceless-shorts` engines (Paper Atlas for history/maps, Deep Dive 3D
for science, Night File for mystery) reused per chapter are primary.
`stream-clips` is used only in "documentary from a long source" mode
(find/listen/pick segments) — its vertical-clip outputs belong to the
`reel-short` skill.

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

## Licences (from bundle READMEs)

Bundle code/drawings/sounds are original/free for use in videos;
Inter font SIL OFL 1.1; Kokoro-82M Apache-2.0; faster-whisper/Whisper
MIT; Three.js MIT (vendor copies include `LICENSE-three.txt`). Sourced
stock/web/music assets still need per-asset licence/credit records in
`assets-sources.md`.
