# Voiceover + music/SFX plan

All items below are asked in Phase 0. Every item offers **"AI decide
(autonomous)"**: then pick fitting defaults from topic/tone (e.g. calm
deep narrator for documentary-style, energetic for Shorts) and record
the choices in `01-brief.md` + `04-voice-music.md` so the render is
reproducible.

## 1. Where script → speech happens (TTS source)

Ask: **own machine (local TTS) / Sarvam / Deepgram / other site·API /
AI decide.** Skill formats the script for the chosen source:

- **Local:** bundled faceless-shorts Kokoro (`voice.py --list`, default
  `am_michael` for English) or any local engine the user has. Exact
  command + output files. Note model download size (~340MB Kokoro) and
  ask before downloading (install gate).
- **Sarvam / Deepgram / other APIs:** the user provides access themselves
  (their own account/key in their own environment — never ask them to
  paste keys into chat/files). Give exact steps/settings, language codes
  (EN/HI/BN support differs per provider — verify, don't assume), and
  per-scene text files ready to paste/upload.
- **Formatting for any source:** plain spoken text per scene; mark pauses
  (…, line breaks), numbers/dates written as spoken, pronunciation notes
  for names/places (esp. Hindi/Bengali names), SSML only if the provider
  supports it. Word timings via Whisper (`words.py`) for synced captions.

## 2. Voice preset: fixed vs per-video

- **Fixed:** one saved voice per language in the project-root
  `voice-presets.md` (template: EN/HI/BN sections — voice id/name, type,
  expressivity, TTS source). Read it every video; update it only when
  the user changes the preset.
- **Per-video:** choose fresh; still record it in `04-voice-music.md`.

## 3. Voice type + expressivity

Ask (or autonomous): male/female, age feel (young/middle/old), style
(documentary narrator / storyteller / energetic explainer / calm…),
expressivity level (calm / expressive / dramatic) **per scene** where
the script swings (hook vs payoff). Map to the TTS engine's controls
(voice id, speed, pitch/emotion params where supported); if the engine
can't do expressivity, state the workaround (speed/pitch/pauses).

## 4. Single vs multi-voice

Ask (or autonomous): one narrator, or narrator + character voices for
dialogue/re-enactment lines. Multi-voice: cast table in
`04-voice-music.md` (character → preset), per-line voice tags in the
TTS-ready script, separate audio files per voice, mixed with ducking.

## 5. Music + SFX

- Ask: music mood/genre + **beat-sync edits yes/no**, loudness target
  (default −14 LUFS for YouTube; confirm), royalty-free source the user
  prefers, or autonomous.
- `04-voice-music.md` lists per scene: music track/source + license,
  mood/BPM, in/out + loop points, beat timestamps where cuts land,
  SFX cue per event (exact sound, start frame), volume/ducking notes
  (voice clearly above music), and the FFmpeg loudnorm/ducking commands.
- Sourced music must be licensed for the use (record in
  `assets-sources.md`); never rip copyrighted tracks without rights.
- QA checks (see `qa-checklist.md`): BGM category truly fits the scene,
  each SFX matches the specific on-screen event (not just a near category),
  frame-accurate sync of voice/BGM/SFX/visual, silent frames that needed
  sound flagged.
