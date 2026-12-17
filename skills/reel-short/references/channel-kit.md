# Channel kit — logo + watermark (ask, reuse, never assume)

Stored once in the project root: assets in `channel-assets/`, settings in
`channel-profile.md` (template beside `voice-presets.md`). Read the
profile every video; ask only what is missing or what the user overrides
this time. A profile section left blank = not decided yet → ask now, or
use the autonomous default and record it.

## Phase 0 question (both items)

**Watermark?** `None · I have one · Create new · AI decide`
**Logo?** `None · I have one · Create new · AI decide`

### If the user has one (either item)
Ask: **location** (path inside the project) **or provide/upload the file**
into `channel-assets/`. Copy/verify it, record type + settings, confirm:
- Watermark: position (platform safe-zones explained — Shorts/Reels UI
  covers the bottom + right rail, so corners differ per format), size
  relative to frame, opacity, timing (whole video / intro-outro only /
  specific scenes), static or animated (fade/slide/pulse).
- Logo: uses on hand — avatar/profile, banner, intro/outro, watermark
  source, thumbnail badge; variants (dark/light, icon-only, lockup).
- File checks: transparency/alpha where needed, aspect ratio (never
  stretch), resolution adequate for the largest export.

### If the user says create — step-by-step wizard
**One stage at a time**: ask one stage, wait for the answer, then the
next. Never dump all questions at once, never invent answers in
non-autonomous mode. In autonomous mode, choose sensibly per topic/
channel theme, present the full spec in the plan, and record it.

Logo stages:
1. **Name/text** — channel/project name + tagline, exact wording.
2. **Concept** — icon/symbol · monogram initials · mascot/character ·
   abstract mark · wordmark only. User describes it or gives a reference
   pic/doc (same object-brief idea as 3D object creation).
3. **Design style** — minimal / bold / neon / outline / gradient /
   vintage / hand-drawn…
4. **Shape & layout** — square badge · circle · horizontal icon+text
   lockup · stacked.
5. **Colours** — hex/names from the user, or derived from their theme.
6. **Font/lettering** — style (sans/serif/display/handwritten), weight,
   case, spacing. Check fonts available on this PC; user may provide a
   font file (record its licence); otherwise offer installed/suggested
   fonts (licence-safe: OFL/system fonts preferred).
7. **Effects** — outline/shadow/glow/gradient; transparent or solid bg.
8. **Sizes & uses** — avatar (e.g. 800×800 / 2048×2048), banner,
   intro/outro, watermark base, thumbnail badge; dark/light variants.

Watermark stages (can run after the logo, reusing its answers):
1. **Source** — the logo itself · a simplified small-size version of the
   logo (recommended: full logos go unreadable tiny) · separate text
   (channel name/@handle) · separate icon.
2. **Text** (if text-based) — exact wording/handle/tagline.
3. **Design** — style, shape (wide/square/circle/cutout), colours,
   **font** (same checks as logo), effects (shadow/outline/glow/stroke).
4. **Placement & look** — position (safe-zone aware), size % of frame,
   opacity, background transparent/solid.
5. **Timing & motion** — whole video / intro-outro / scenes; static or
   fade-in/slide/pulse animation + duration.

### Preview, approval, exports
- Show **2–3 variants** (design mockups) at the relevant stage; user
  picks or revises (loop per stage if they want changes).
- Export deliverables into `channel-assets/`:
  logo — editable SVG source + transparent PNGs (avatar sizes, banner,
  icon-only, dark/light); watermark — transparent PNG at the delivery
  resolution(s) (+ SVG/`code/` source), Shorts/Reels and documentary
  sizes if both are used.
- Generate with code (SVG and/or Pillow/canvas drawing in `code/` or
  `channel-assets/src/`) so the brand is reproducible, not a one-off
  raster. Actual AI-image generation may be used only if available and
  the user agrees; vector/code versions remain the editable masters.
- ⏸ Final approval of the exported files, then record everything in
  `channel-profile.md`: file paths, position/size/opacity/timing/motion,
  colours, font name + licence note, logo→watermark relationship.

## Using it in every video
- Assembly (Phase 5): logo where the profile says (intro/outro/avatar
  uses), watermark via FFmpeg `overlay` with the recorded position/
  size/opacity/timing (enable expression for timing windows; fade via
  `format=auto,fade` on the watermark stream) — never stretch, keep alpha.
- Per-video override only when the user asks; otherwise channel-profile
  settings win over per-video defaults.
- QA (`qa-checklist.md`): watermark present in required windows, correct
  position/size/opacity, alpha intact, legible at small size, never
  covering faces/captions/main subject; logo legible at avatar/thumbnail
  size, dark/light variant correct for its background.
