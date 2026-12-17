# Caption design, flow, and animations

Captions are asked in Phase 0 **separately from voiceover language**
(caption language + script form are in `intake-questions.md`). This file
covers how they look, arrive, and move. Defaults are saved as a preset in
project-root `channel-profile.md` → "Captions" and reused every video
unless the user overrides per-video; unfilled preset fields = ask now or
autonomous default recorded in the brief.

## 1. Caption style design (ask, with the current default shown)
- Font family + weight; size as % of frame height / px at delivery res.
- Text colour; **current-word highlight colour** (karaoke style).
- Background: none / solid box / semi-transparent box (+ box colour/opacity).
- Stroke/outline (colour + width), shadow (offset/blur).
- Case: UPPERCASE / normal / sentence. Alignment + screen position.
- Words per line / max 2 lines; opacity; line spacing.
- Font availability/licence: check fonts on this PC (bundled engines ship
  Inter/Caladea/Noto Devanagari etc.); user may provide a font file —
  record licence. Missing glyphs for HI/BN scripts = fix font first.

## 2. Caption flow (how text arrives, synced to word timings)
Present these by name with a one-line description; user picks (or per
story part, §3):
- **Word-by-word karaoke** — one word at a time; current word highlighted.
- **Phrase pop** — 2–4 word chunks appear as each phrase is spoken.
- **Line-by-line** — full line/sentence shown until spoken past.
- **Typewriter** — characters typed at speaking speed.
- **Rolling scroll** — lines scroll up, newest at bottom.

Timing source: Whisper word timings (`words.py` / bundled engines) or the
TTS provider's timings; group words by breath/grammar, never mid-phrase
at commas if avoidable. Flow speed must match reading speed — QA checks
captions never lead/lag the voice audibly.

## 3. Animations — named catalog (present names + descriptions)
`Fade` (opacity in) · `Pop` (quick scale-in) · `Slide Up` · `Typewriter`
· `Karaoke Highlight` (fill current word) · `Word Bounce` · `Word Flip`
(3D rotate per word) · `Blur-In` · `Zoom Punch` (fast scale emphasis) ·
`Stamp/Slam` (bold impact landing) · `Wave` (letters ripple) ·
`Wipe Reveal` (left→right mask) · `Glow Pulse` (neon pulse) ·
`Drop Bounce` (falls in with bounce).

Assignment (default = **by story part**; user can override):
- **Same for whole video** · **By story part** (recommended default:
  Hook / Buildup / Reveal / Payoff / CTA each get a named animation,
  e.g. Hook=`Zoom Punch`, Buildup=`Karaoke Highlight`, Reveal/shocking
  stat=`Stamp`, Payoff=`Fade`, CTA=`Pop` — documents are shorts: for
  documentary, parts = Cold Open / chapter intro / normal narration /
  reveal / payoff / CTA) · **Per scene** (mapped in the plan, approved
  at the plan stop-gate) · **Keyword triggers** (numbers/names/shocking
  words get a special animation, normal words another).

## 4. Implementation mapping (no invented capabilities)
- Bundled engines: faceless-shorts `captions.js` (+ `words.json`/`cues.json`),
  ai-video-editor `captions.py`, stream-clips `subs.py` (word-by-word) —
  implement chosen flow/animation in their caption code per style.
- FFmpeg/ASS route: styled `.ass` instead of plain `.srt` when the design
  needs outline/shadow/karaoke — ASS tags cover fades (`\fad`), moves
  (`\move`), karaoke sweeps (`\kf`), scale/rotate transforms (`\t`);
  burn in with `subtitles=` or ship sidecar per export specs. Plain
  `.srt` only when the chosen design is platform-native simple text.
- Whatever the route, output `subtitles.srt` (and `.ass` if styled) in
  the chosen caption language(s); keep text identical to the script in
  that language (Devanagari/Bengali/Roman per script-form choice).

## 5. QA points
Word-sync accuracy (highlight lands on the spoken word), phrase grouping,
animation speed (readable, not distracting — fast animations only on
short emphasis words), contrast of text/highlight over busy frames,
safe-zones (Shorts/Reels bottom/right UI), spelling in EN/HI/BN.
See `qa-checklist.md` §4.
