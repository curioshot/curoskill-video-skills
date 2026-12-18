<div align="center">

# 🎬 CuroSkill — Faceless Reel & Shorts + Documentary Video Skills

**Two portable agent skills that take a video from a topic (or a link) to a finished, exported video — plan, script, voiceover, visuals, music, rendering, QA — in English, Hindi, and Bengali.**

[![Skills](https://img.shields.io/badge/skills-2%20%7C%20reel--short%20%2B%20documentary-blue)](#skills)
[![Agents](https://img.shields.io/badge/OpenCode%20·%20Claude%20Code%20·%20Codex%20·%20Gemini%20%2F%20Antigravity-compatible-brightgreen)](#works-in)
[![Format](https://img.shields.io/badge/SKILL.md-agentskills%20standard-orange)](#works-in)
[![Voice](https://img.shields.io/badge/voiceover-EN%20·%20HI%20·%20BN-purple)](#languages)
[![Three.js](https://img.shields.io/badge/Three.js-visuals-black)](#skills)
[![Blender](https://img.shields.io/badge/Blender-3D-orange)](#skills)
[![FreeCAD](https://img.shields.io/badge/FreeCAD-models-blue)](#skills)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-rendering-green)](#rendering--local-or-distributed-with-a-live-popup)
[![Whisper](https://img.shields.io/badge/Whisper-captions-lightgrey)](#bundled-engines-source-skills)

</div>

---

## Why CuroSkill

Most AI video tools jump straight to generation. CuroSkill behaves like a
production pipeline with a director who asks first, stops after planning,
checks the machine, justifies every technical choice — and cross-questions
itself while the video is being made:

- **Ask first, always** — format, duration, voiceover *and* caption
  language (separately), voice/music/TTS source, and export specs
  (codec, resolution, fps, aspect ratio, file type), each option explained
  in plain words. Every fuzzy choice also offers **"AI decide
  (autonomous)"**.
- **⏸ Stop after planning** — the plan is approved by you before any
  research, script, or rendering happens.
- **Mandatory-ask gates, never silently skipped** (`references/ask-gates.md`
  in each skill) — e.g. before *any* full render the agent must stop and
  ask **"Render on your own machine, or distributed?"** and wait for your
  go-ahead; "defaults/autonomous" never waives it. Same non-waivable
  pattern for installs, device-power confirmation, object briefs,
  visual-preview go-forward, and draft review. Enforcement is mechanical:
  every video's `01-brief.md` carries a **gate log** (all 12 gates), and
  the agent runs a phase-entry self-check before each phase — a phase
  starts only when its gates are logged as answered by you.
- **Governed by a proven content system** — the rules distilled from
  `source-docs/All-Videos-As-Text.txt` (see [Content system](#content-system)).
- **PC readiness, proven not assumed** — on *any* PC, the skill verifies
  its own files, packages, tools, models and disk space, shows you a
  PASS/MISSING table, and asks before installing anything.
- **Device-power justified** — 3D/heavy work is matched to the actual
  CPU/RAM/GPU (auto-detected, confirmed by you), per scene and per device.
- **You approve the details** — object briefs, render-or-distribute
  choices, and draft reviews are all checkpoints, never silent guesses.
- **Self-cross-questioning QA** — requirement match, object completeness,
  frame-accurate BGM/SFX/voice/visual sync, exact (not approximate)
  category fit, per-frame SFX audit, and checks for things you didn't
  think to ask about.

## Skills

| Skill (`skills/`) | Makes | Length presets | Also does |
|---|---|---|---|
| **`reel-short`** — CuroSkill — Reel & Shorts | YouTube Shorts / Reels / TikTok, 9:16 | 30s · 45s · 55s · 60s · 75s · 120s (or custom) | Clip a long video/stream into vertical clips · edit footage with motion graphics · remake a reference video |
| **`documentary`** — CuroSkill — Documentary | Long-form faceless documentaries, 16:9 | 5 · 10 · 15 · 20 · 30 min (or custom) | Chaptered cold-open structure · edit footage into documentary style · restructure a long source into chapters |
| **`yt-studio-analysis`** — CuroSkill — YouTube Studio Analysis | Your channel's evidence, 15 min–1 h | Last 28d / 90d (custom) | Studio retention/CTR/traffic/audience diagnosis · Gemini per-video timeline deep-dives for videos you pick · recommendations that feed the next video's plan |

Both skills share: research with cited sources and license/credit logging,
timed scripts (~130–150 wpm word budgets that sum exactly to your chosen
duration), EN/HI/BN voiceover with separate caption language and script
form, visuals via stock / web / AI / **real generated code** (Three.js,
Blender Python, FreeCAD Python, FFmpeg) and export to your exact specs.

### Try it

> "Make a 55s Reel: what happens if you hold your breath? Hindi voiceover,
> English captions, AI decide the rest."
>
> "Plan a documentary like this video: \<link\>"
>
> "Edit my video `C:\path\clip.mp4` — cut the mistakes, Warm Canvas style,
> Devanagari captions."
>
> "Clip this stream: \<link\> — funniest moments, 3 clips."

## How it works

```
Phase 0  ASK        format · duration · voiceover + caption languages ·
                    topic · mode · visuals · voice/music/TTS · export specs ·
                    logo/watermark · caption design · platforms + CTA
         ── plan ──⏸ STOP: you approve before anything is produced
Phase 1  SOURCES    web research + reference pics/videos/docs (licensed,
                    credited) · PC-readiness Pass 2 · installs only if you say yes
Phase 2  SCRIPT     timed scene table — 4 S's hook, Q&A payoff,
                    Modern Arc mini-peaks, 3 E's of value
Phase 3  SOUND      TTS-ready text (local / Sarvam / Deepgram / other),
                    fixed or per-video voice preset, expressivity map,
                    multi-voice casting, BGM/SFX per scene, beat-sync, loudness
Phase 4  BUILD      object briefs from you → Three.js / Blender / FreeCAD /
                    stock / web / AI scenes; micro-detail camera per scene
         ── ⏸ VISUAL PREVIEW: all-scene contact sheet shown to you;
            go forward or revise loop (no rendering on unapproved visuals)
Phase 5  RENDER     ⏸ your machine or distributed (SSH / USB-ADB devices),
                    live Python popup monitor with per-device Pause/Resume,
                    assembly + export to your codec/resolution/fps/aspect
Phase 6  QA         self cross-questioning loop → draft for your review ⏸
```

Per-video outputs land in `videos/<slug>/`: plan, brief, timed script,
scenes, voice/music plan, publishing package (titles, thumbnail/cover
text, description, hashtags, pinned comment, chapter timestamps),
QA checklist, render plan + live `render-status.json`, licensed-source
log, object briefs, all generated code, and `subtitles.srt`.

## Content system

Rules distilled from the five creator videos transcribed in
[`source-docs/All-Videos-As-Text.txt`](source-docs/All-Videos-As-Text.txt);
the skills follow them on every video **until you explicitly say not to
follow one** (deviations are logged, never silent):

- **The 4 S's of hooks** — Subject, Stakes, Simple (3rd-grade words),
  Super Clear (short, punchy, active).
- **Hook → Buildup → Payoff as Q&A** — the hook asks one question; the
  payoff answers exactly that question.
- **Modern Story Arc** — start at 70% intensity in the first 5s, spike to
  100% by 5–10s (contrast / contrarian take / shocking stat), then stack
  mini-peaks. No slow traditional build. (Documentaries: cold open +
  per-chapter mini-arcs.)
- **Watch time is the #1 metric** — re-hook every few seconds; diagnose
  retention shapes (steep early drop = hook problem, mid decline =
  buildup, end drop = payoff).
- **3 E's of value** — every video delivers Entertainment, Education,
  and/or Emotion.
- **Borrow winning formats, repost winners** (change 1–2 components),
  **Trial Reels**-style variant testing.
- **10 visual-effect categories** from liquid cursor reveals to particle
  disintegration to agentic self-building scenes — matched to each
  scene's job, never decorative "AI slop", and always device-justified.

## Works in

Standard `SKILL.md` (agentskills) format — one canonical copy per skill,
mirrored by `tools/sync_skills.py` into every tool's project folder:

| Tool | Project folder | Global folder (under your home) |
|---|---|---|
| OpenCode | `.opencode/skills/` | `.config/opencode/skills/` |
| Claude Code | `.claude/skills/` | `.claude/skills/` |
| Codex | `.agents/skills/`, `.codex/skills/` | `.codex/skills/` |
| Gemini CLI / Antigravity | `.agents/skills/`, `.gemini/skills/`, `.antigravity/skills/` | `.gemini/skills/` |
| Other agentskills-standard agents | `.agents/skills/` | `.agents/skills/` |

```bash
python tools/sync_skills.py   # mirror canonical skills/ into all folders above
```

> **Edit only the canonical folders** (`skills/reel-short/`,
> `skills/documentary/`) and re-run the sync — mirrors are generated.

### Bundled engines (`source-skills/`)

Three complete upstream skills are vendored and indexed by ours
(`references/source-bundles.md` in each skill):
**faceless-shorts** — 6 code-drawn styles (Deep Dive 3D, Night File 3D,
Inside Out, Stick Story, Paper Atlas, Tall Tale 3D) with local voice and
word-timing scripts · **ai-video-editor** — Whisper cutting + 7 motion
graphics styles (Warm Canvas, Data Story, Chalk Talk, …) ·
**stream-clips** — long video/stream → scored vertical clips. Copy these
folders next to a globally installed skill to carry the engines along;
without them the CuroSkill skills still run in core mode.

**Lemo-Opuscar (fetch-on-use, not vendored/installed):** the skills also
know the [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) library
of 99 code-drawn film styles. Pick a Lemo style in Phase 0 (or let the
skill recommend one) and the agent installs/fetches the library at that
point (`~/lemo-opuscar`, wrapper setup + deps), then builds from its
`AGENTS.md`/`DIRECTOR.md`/`TECHNIQUE.md` + style sheet under CuroSkill's
gates and specs. Code MIT; docs CC BY-NC 4.0 — credit Lemomo (LemoLab).

## Requirements — checked, not assumed

The skills run a two-pass **PC readiness check** on every machine
(`references/pc-readiness.md`): skill files intact, then the tools and
packages the approved plan needs. Typical needs, all free/open-source:

- **Always:** Python 3.10+ · FFmpeg/FFprobe · Node 22+ (browser capture modes)
- **Faceless engine:** Git Bash (Windows) · Kokoro voice + Whisper models
  (~1–2 GB, downloaded only with your approval)
- **Editing engine:** `faster-whisper`, `playwright`, `numpy`, `pillow`
- **3D (only if chosen):** Blender and/or FreeCAD — matched to your
  device-power tier first
- **Clipping:** `yt-dlp`, OpenCV, Deno or Node
- **Distributed rendering:** SSH access / ADB for phones — credentials
  always stay with you; skills never store passwords or keys

## Languages

- **Voiceover:** English · Hindi (Devanagari or Roman) · Bengali
  (Bengali script or Roman) — single or all-three versions, scene-synced.
- **Captions:** chosen separately — same as voiceover, English-only,
  Hindi-only, Bengali-only, bilingual, or none; word-level timings where
  the engine supports them.
- **TTS source:** your own machine (local) · Sarvam · Deepgram · other —
  or autonomous. Fixed narrator presets per language persist in
  [`voice-presets.md`](voice-presets.md).

## YouTube Studio analysis

`yt-studio-analysis` reads **your own channel** in YouTube Studio through
your logged-in browser (you sign in yourself — no credentials stored):
channel health, traffic/search, audience language & geography, revenue
if shown and included, and a per-video table. You then **pick which
video(s)** get a Gemini deep-dive (whole-video context, txt timeline,
drop-point causes cross-questioned, verified against the real video) —
matched against the content system (4 S's, Q&A, Modern Arc, retention
shapes) to explain *why* retention is bad and what to fix. Output is a
dated, git-ignored report in `channel-analysis/<date>/`; recommendations
and proposed `channel-profile.md` updates apply only after your approval,
and both video skills can cite the latest snapshot in their Phase 0.

```bash
python skills/yt-studio-analysis/scripts/new_snapshot.py   # scaffold today's snapshot
python skills/yt-studio-analysis/scripts/build_report.py channel-analysis/<date>  # HTML site + XLSX workbook
```

Reports come as a static HTML site (home, long-form report, searchable
video list with All/Long/Shorts tabs, click-through per-video analysis
pages with retention charts and Gemini timelines) — with an optional
**React Bits** presentation app (Particles, SplitText, BlurText, CountUp,
SpotlightCard, TiltedCard; fetched on use via the shadcn CLI, built in the
snapshot, never committed) for a designed demo — **and** an XLSX workbook
(Home, All/Long/Shorts tables, per-video sheets, traffic, audience,
revenue-if-included, recommendations) — scoped to exactly what you asked
to analyze (all / several / one video).

## Channel kit, captions, platforms & CTAs

- **Logo & watermark** — asked in Phase 0: none / you have one (give its
  location or provide the file) / create it step-by-step (one stage at a
  time: concept, design, shape, colours, font, effects, placement…).
  Saved in `channel-assets/` + `channel-profile.md` and reused on every
  video; the profile records whether the watermark is the logo, a
  simplified version of it, or separate text.
- **Captions** — design (font, colours incl. word highlight, background,
  stroke/shadow), flow (karaoke / phrase-pop / line / typewriter /
  rolling), and named animations (`Pop`, `Stamp`, `Karaoke Highlight`,
  `Zoom Punch`, `Wave`, `Wipe Reveal`…) assigned **by story part**
  (Hook / Buildup / Reveal / Payoff / CTA) — saved as a preset.
- **Platforms & publish bundles** — choose where you'll post *before*
  creating (YouTube / Instagram / Rumble / Facebook / other, multi-select;
  same file or per-platform export). Each platform gets a copy-paste
  bundle beside its video in `publish/<platform>/`: title, description/
  caption, tags (incl. **YT Studio tags**), hashtags, cover/thumbnail
  text, pinned comment.
- **CTAs** — none / single / different per platform; tailored wording
  styles per platform (direct, question, comment-keyword, benefit…);
  the skill drafts 3 options per platform for you to pick.

## Rendering — local or distributed, with a live popup

At render time the skill asks: **your machine, or distributed?** For
distributed renders you list devices ("my PC + phone over USB/ADB +
SSH machine, user `xxxx`…"); work is chunked per scene/frame-range and
merged with QA per chunk. Either way, a **Python popup monitor** (stdlib
Tkinter, no install) shows total/done/remaining frames, per-device
render FPS, timeline and ETA, plus per-device CPU/RAM/heat/storage
refreshed every 30s — with **Pause/Resume per device** (and all).
Closing the popup never kills the render.

## Repository layout

```
skills/                 canonical CuroSkill skills (SKILL.md + references/ + scripts/)
  reel-short/             pipeline, content-system, intake, visuals, objects+camera,
                          voice/music, rendering, QA, pc-readiness, source index
  documentary/            same system, chaptered documentary structure
source-docs/            All-Videos-As-Text.txt — the governing content-system source
source-skills/          vendored upstream engines (read their licences)
tools/sync_skills.py    mirror canonical skills into every agent's folders
voice-presets.md        fixed narrator voices per language (EN/HI/BN)
channel-profile.md      logo/watermark/caption presets (reused every video)
channel-assets/         logo & watermark files + editable sources (created at runtime)
videos/<slug>/          per-video production outputs (created at runtime, git-ignored)
channel-analysis/<date>/  YouTube Studio snapshots + reports (runtime, git-ignored — may contain revenue)
```

Agent folders (`.opencode/`, `.claude/`, `.agents/`, `.codex/`,
`.gemini/`, `.antigravity/`) are **generated by the sync script** and
git-ignored — run it once after cloning.

## Development

```bash
python tools/sync_skills.py --dry-run   # preview mirroring
python tools/sync_skills.py             # mirror canonical skills everywhere
python skills/reel-short/scripts/detect_device.py        # read-only PC check (JSON)
python skills/reel-short/scripts/render_monitor.py --selftest render-status.json
```

Edit canonical skills only; keep `references/content-system.md` aligned
with `source-docs/All-Videos-As-Text.txt` unless the owner directs a
change. Bundled upstream engines keep their own READMEs/licences.

## Status

Production-ready as a skill package inside this repository (structure,
cross-references, mirror sync, scripts and bundled sources verified).
Honest limitation: end-to-end pilot renders per mode are the next
certification step — the skills' own readiness checks will walk any new
PC through missing packages/tools with your approval.

## Tags / Topics

`ai-video` · `faceless-video` · `youtube-shorts` · `instagram-reels` ·
`tiktok` · `documentary` · `video-generation` · `text-to-video` ·
`voiceover` · `captions` · `subtitles` · `hindi` · `bengali` ·
`threejs` · `blender` · `freecad` · `ffmpeg` · `whisper` ·
`motion-graphics` · `ai-agent` · `agent-skills` · `skill-md` ·
`opencode` · `claude-code` · `codex` · `antigravity` · `gemini-cli` ·
`python` · `automation` · `content-creation` · `distributed-rendering`

(The 20 most relevant are also applied as GitHub repository topics —
GitHub caps topics at 20; the initial release is tagged `v0.1.0`.)

## Licence

No licence file yet — all rights reserved by the owner by default.
Vendored bundles under `source-skills/` carry their own licences
(e.g. Inter OFL, Kokoro Apache-2.0, Whisper/Three.js MIT); sourced
stock/web/music assets must be license-recorded per video
(`assets-sources.md`).
