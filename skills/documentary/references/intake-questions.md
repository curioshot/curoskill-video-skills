# Phase 0 intake — what to ask (with descriptions so the user can choose)

Ask in ONE message (question tool if available, else numbered list).
Ask only what is unknown; show bracketed defaults; the user can say
"defaults" / "AI decide". Every voice/music/export item also accepts
**"AI decide (autonomous)"** — then you choose and record it in the brief.

## 1. Mode + format + duration
- Mode: **New faceless documentary** (research→script→voice→visuals) ·
  **Edit my footage** (talking-head/interview edit, cuts + motion
  graphics in documentary style) · **Documentary from a long source**
  (restructure a long video/stream/podcast into a chaptered documentary) ·
  **Reference remake** (user gives a link — run reference analysis first).
- Format: **Documentary** (YouTube long-form default). If the user
  actually wants Short/Reel/TikTok, redirect to the `reel-short` skill
  (or offer it for clips cut from this documentary later).
- Duration: `5 min · 10 min · 15 min · 20 min · 30 min` or custom.
  Explain: 5–10 min = single-story explainer, few chapters;
  15–30 min = multi-chapter deep dive with room for sub-questions,
  re-enactments and data segments. Word budget ≈ duration × 130–150.

## 2. Topic, audience, tone
Topic (or "you pick ideas"), target audience, tone (calm / energetic /
dramatic / funny …), the one CTA at the end. If the content system needs
a winning format, note candidate formats from reference research.

## 3. Languages (ask separately — voice ≠ captions)
- **Voiceover language:** English / Hindi / Bengali / all three versions.
- **Caption language:** same as voiceover / English only / Hindi only /
  Bengali only / bilingual / none.
- **Script form** (for Hindi/Bengali): native script (Devanagari /
  Bengali — best for TTS + proper captions) / Roman (Hinglish/Banglish —
  English letters) / both side-by-side.

## 4. Visual method + style
- Method: **Auto (best per scene)** / Stock + archive only / Web sources /
  AI images-video / Three.js / Blender / FreeCAD / specific mix. (Auto is
  recommended; per-scene justification still goes in `03-scenes.md`.)
- Style bundle (by mode): faceless-shorts styles adapted to chapters —
  Deep Dive 3D, Night File 3D, Inside Out, Stick Story, Paper Atlas
  (history/maps — strong documentary fit), Tall Tale 3D;
  ai-video-editor styles — Warm Canvas, Creator Motion Graphics,
  Clean Tech, Software Walkthrough, Data Story (charts/counters),
  Chalk Talk, Pop Info; **Lemo-Opuscar library** (99 film styles incl.
  Edit & Documentary / Data & Maps categories — per chapter or film-wide;
  agent must fetch/install it before building, `source-bundles.md` §4);
  stream-clips only if restructuring a long source. Or "AI recommend
  from topic".

## 5. Voice + music (detail in `voice-and-music.md`)
TTS source (own machine / Sarvam / Deepgram / other site·API / AI decide),
fixed preset vs per-video, voice type + expressivity (or autonomous),
single vs multi-voice, music mood, beat-sync yes/no, loudness target.

## 6. Export specs — ALWAYS explain each option in one line when asking
- **File type:** `.mp4` best for YouTube/Reels, works everywhere ·
  `.mov` high quality, Apple/editing favourite, bigger · `.webm` small
  web file · `.mkv` archive/master, not for direct upload.
- **Codec:** **H.264** safest, every platform accepts it ·
  **H.265/HEVC** same quality ~half size, slower render ·
  **VP9/AV1** most efficient (YouTube/web), slowest ·
  **ProRes** editing master only, huge files.
- **Resolution:** 2160p/4K 3840×2160 sharpest+heaviest ·
  1080p Full HD 1920×1080 standard · 720p fast/smallfile ·
  1080×1920 vertical (only if a vertical cut is also ordered).
- **Frame rate:** 24fps cinematic · 25fps standard PAL (India/BD) ·
  30fps smooth standard · 50/60fps extra smooth, fast motion.
- **Aspect ratio:** 16:9 widescreen YouTube/TV (documentary default) ·
  9:16 vertical Shorts/Reels/TikTok · 1:1 square · 4:5 portrait feed.
- **Other:** audio codec (AAC recommended), bitrate quality vs file-size,
  stereo/mono, loudness (−14 LUFS YouTube default). Explain each briefly.
- Re-confirm these specs at the render gate; never silently change them.

## 7. Channel kit — watermark + logo (`channel-kit.md`)
For each: None / I have one (ask location or provide file into
`channel-assets/`) / Create new (step-by-step wizard, one stage at a
time: concept, design/style, shape, colours, **font**, effects,
placement/size/opacity/timing) / AI decide. Saved + reused via
`channel-profile.md`; logo↔watermark relationship asked explicitly.

## 8. Caption design, flow, animations (`captions.md`)
Style (font/weight/size, colours incl. highlight, background/stroke/
shadow, case, alignment, words-per-line), flow (karaoke / phrase pop /
line-by-line / typewriter / rolling), named animations catalog
(Pop, Stamp, Karaoke Highlight, Zoom Punch, Wave, Wipe Reveal…), assigned
**by story part** (Cold Open / chapter intro / narration / reveal /
payoff / CTA) by default — or same whole-video / per-scene / keyword
triggers. Preset saved to `channel-profile.md`.

## 9. Platforms + publish bundle + CTA (`platforms-and-cta.md`)
- Post platforms (**multi-select**, before creating): YouTube /
  Instagram / Rumble / Facebook / Other (type platform name).
- Same file for all / separate export per platform / AI recommend.
- CTA: none / single / different per platform / AI recommend; goal +
  wording-style options per platform; skill drafts 3 per platform for
  the user to pick/edit in the plan. Placement confirmed (spoken /
  on-screen / pinned / description / end screen).

## 10. Channel evidence — YouTube Studio snapshot (optional)
Ask: use the latest `yt-studio-analysis` snapshot (`channel-analysis/<date>/`,
cite its date in the brief + gate log row 1) / run a fresh Studio analysis
first (via the `yt-studio-analysis` skill) / none. If used: topic/format/
duration/language/caption/CTA choices must justify deviations from its
baseline + recommendations at the plan stop-gate.

## Outputs the skill must produce (per video)

`videos/<slug>/`: `00-plan.md` (approved plan) · `01-brief.md` (all Phase-0
answers + autonomous choices + txt deviations) · `02-script.md` (chaptered
timed script: chapter | time | voiceover | on-screen caption | visual |
music/SFX, chapter timestamps) ·
`03-scenes.md` (per-scene build instructions/assets/code paths) ·
`04-voice-music.md` · `05-package.md` (index of per-platform bundles;
titles, thumbnail concepts/text, description with chapter timestamps +
credits/sources, tags, pinned comment) · `publish/<platform>/` bundles ·
`previews/` (contact sheet + sample pics) · `06-qa-checklist.md` ·
`07-render-plan.md` · `assets-sources.md` · `object-briefs/` ·
`code/` (Three.js HTML/JS, Blender/FreeCAD Python, FFmpeg commands) ·
`subtitles.srt` · `render-status.json`.
