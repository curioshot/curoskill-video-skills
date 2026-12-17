# QA loop — self cross-questioning while making the video

Run continuously: after each object/scene is built, after assembly, and
before final export/delivery. Record every item in `06-qa-checklist.md`
with **pass / fix / ask-user**, evidence (timestamp/frame/file), and fix
applied. Loop fix → re-check until pass; if a fix needs the user's
decision (device limits, cost, rights, taste), stop and ask ⏸ — never
silently accept a mismatch, never declare "done" with unchecked items.

## 1. Requirement match (objects & scenes, 2D/3D/other)

Cross-question item by item against the brief + object brief:
shape/dimensions, parts, materials/colours, movement, environment,
camera intent, style sheet. *What is missing, extra, wrong, or
different from what the user asked?* Fix in the owning phase.

## 2. Object perfectness / completeness

Every domain present and finished: geometry/model · texture/material ·
lighting · rig/animation/physics · camera · scale vs real object ·
environment/props · render settings. Hunt for: missing parts, holes,
intersecting geometry, wrong proportions, flat/unlit areas, low-res
textures, animation pops, unfinished regions. Compare against Phase-1
reference pics/docs.

## 3. Content-system compliance (txt rules)

- Hook passes the **4 S's**? Subject/Stakes/Simple/Super Clear.
- Hook sparks **one question**; payoff answers exactly that question?
- **Modern Arc**: ≥70% intensity in first 5s, 100% spike by 5–10s
  (contrast/contrarian/shocking stat), mini-peaks stacked after?
- Buildup re-hooks every few seconds — where would a viewer drop?
  (Steep-early = hook, mid-decline = buildup, end-drop = payoff.)
- ≥1 of the **3 E's** delivered and named? Watch-time optimized?
- Visual effects match Video-1 categories with a purpose — anything
  reading as generic "AI slop"? Heavy-effect/device check passed?
- CTA present and single/clear? Per chosen platform: correct CTA type/
  goal for that platform, keyword spelling exact, links real or honest
  `<your link>` placeholders, spoken CTA consistent with same-file vs
  per-platform export decision (`platforms-and-cta.md`)?

## 4. Sync (frame-accurate, when each element exists)

- **Voice** ↔ lips/action/cuts: words land on the right visual; pauses
  at scene changes; no cut-off words.
- **BGM** ↔ beats: if beat-sync chosen, cuts land on beats; music
  in/out/loop points don't clash with voice entries.
- **SFX** ↔ events: impact sounds on the exact impact frame; whooshes
  on transitions; **per-frame SFX audit** — list frames that need sound,
  frames wrongly silent, duplicated or mis-timed sounds.
- **Captions** ↔ voice timing (word-level where available); caption
  language/script as chosen; spelling-checked EN/HI/BN. Flow matches
  preset (karaoke/phrase/line/typewriter/rolling) and the named animation
  for that story part is actually used, at readable speed, with preset
  font/colours/background/contrast (`captions.md`)?

## 5. Category-fit exactness (not approximate)

Cross-question: *Does this BGM truly match this scene's category/mood,
or is it only roughly close? Does this SFX match the specific event, or
is it a generic near-match (e.g. wrong whoosh for a punch)?* "Close but
not perfect" = fix. Same test for stock footage, AI prompts, and fonts.

## 6. Things the user didn't ask about (catch what they missed)

Continuity between scenes (object state, colours, lighting) · factual
claims + sources · export specs actually delivered (ffprobe: codec,
resolution, fps, aspect, duration, loudness −14 LUFS target) · 9:16
caption/UI safe-zones · file naming/folder tidiness · rights/credits
for every sourced asset · anything else you notice — add it as a new
checklist row instead of letting it slide.

## 7. Preview gate, channel kit, platform bundles

- Visual preview gate ⏸ happened before rendering: all-scene/chapter
  contact sheet + object shots shown, user said go-forward (or waived,
  noted); revisions looped with fresh sample pics.
- Logo/watermark per `channel-profile.md`: correct files/position/size/
  opacity/timing, alpha intact, aspect unstretched, legible at delivery
  size, never covering faces/captions/subject; logo legible at avatar/
  thumbnail size with correct dark/light variant.
- Publish bundles complete per chosen platform in `publish/<platform>/`
  (title, description with chapters/credits, YT Studio tags as
  comma-separated metadata — not hashtags — hashtags, thumbnail text,
  pinned comment); separate exports match their bundles where chosen.

## 8. Delivery gate

All rows pass (or user-waived, noted), draft exported, package files
complete (`05-package.md`), render-status finished. Present the draft
for user review ⏸; revisions re-enter at the owning phase and re-run
the affected QA rows.
