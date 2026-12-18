# Mandatory asks — STOP-and-ask gates (never skip, never silently default)

**If you are about to do any action in the table without having asked its
question in this conversation and received the user's reply, STOP and ask
now.** "Defaults", "autonomous", "AI decide", efficiency, or a long prompt
from the user do **not** waive rows marked **NOT waivable** — for those,
the only exception is the user *already answered that exact question for
this exact video/render* and the answer is recorded in `01-brief.md`.

| # | Gate (when) | Ask verbatim / include | Waivable? |
|---|---|---|---|
| 1 | **Phase 0 intake** (before plan) | Format, duration, voiceover + caption languages & script form, topic/audience/tone, mode, visuals/style, voice/music/TTS, export specs, watermark/logo, caption design/flow/animations, platforms + same-vs-separate export, CTA — per `intake-questions.md`. Ask only what's unknown. | Only items already answered by the user in this conversation |
| 2 | **Reference understanding** (link / "like this video") | "I understood you want X — correct?" + any unclear points, before Phase 0 | **NOT waivable** if anything is unclear |
| 3 | **Plan approval** ⏸ (after `00-plan.md`) | Present plan; wait approval/edits before research/script/build | **NOT waivable** |
| 4 | **PC readiness missing items** (Pass 1/2) | What's missing (names, why, size, exact install command); show PASS/MISSING table | Installs: **NOT waivable** — never install silently |
| 5 | **Device-power confirmation** (before 3D/heavy) | Show detected CPU/RAM/GPU; "confirm/correct?" + tool/tier justification | **NOT waivable** |
| 6 | **Object briefs** (before creating each object) | Full checklist in `object-and-camera.md` (shape, parts, materials, movement, refs, camera) | Waivable only by explicit autonomous mode for this video |
| 7 | **Channel-kit creation** (logo/watermark create) | One wizard stage at a time (`channel-kit.md`): each stage's question, wait, next | Stage answers: **NOT waivable** (variants pick/revision included) |
| 8 | **Caption/CTA picks** (in plan) | Animation per story part; CTA: skill's 3 drafted options per platform — pick/edit | Pick waivable only if user said autonomous for captions/CTA in Phase 0 |
| 9 | **Lemo-Opuscar fetch** (if Lemo style chosen) | Report library size/time + missing system tools before setup/deps downloads (`source-bundles.md` §4) | Downloads/system tools: **NOT waivable** (no silent system installs) |
| 10 | **Visual preview gate** ⏸ (after build, before render) | Show all-scene contact sheet + sample pics; "Go forward, or revise which scenes?" | **NOT waivable** — no rendering on unapproved visuals |
| 11 | **RENDER GATE** ⏸ (when render time comes) | **"Render on your own machine, or distributed?"** Show render plan (chunks, specs, device estimates, popup monitor). If distributed: device names + access methods (SSH user@host / USB-ADB / other) per `rendering.md`. Wait for the reply + go-ahead before rendering anything. | **NOT waivable.** "Defaults/autonomous" never substitutes. Only exception: user already chose local/distributed **for this render** earlier in this conversation (recorded in brief). Preview *stills* under an approved preview gate (row 10) are not the full render and don't count as this gate — nor do they replace it. |
| 12 | **Draft review** ⏸ (after QA) | Present draft + bundles; wait review/revisions | **NOT waivable** |

Also:
- **Credentials:** never ask for passwords/keys/tokens in chat; users
  authenticate SSH/ADB/TTS/passkeys themselves (handoff).
- **Upstream bundled skills** (`faceless-shorts`, `ai-video-editor`,
  `stream-clips`, fetched Lemo library) are subordinate: if one triggers
  directly, these gates still apply — never follow an upstream
  straight-to-render workflow past rows 3/10/11.
- Record every gate outcome in `01-brief.md` (question → answer, or
  "pre-authorized by user at <quote>").

## Gate log — mandatory record (copy into `01-brief.md` at intake)

Create this table in `01-brief.md` before Phase 0 and keep it updated.
**A phase may start only when every gate up to it is logged as answered.**
A blank NOT-waivable row = STOP and ask now (re-ask short if the user
tried to wave it off — "just do everything" is not an answer to a
NOT-waivable row; "render locally" *is* an answer to row 11).

| Gate | Asked (what/when) | User's answer (quote/short) | Proceed? |
|---|---|---|---|
| 1 Phase 0 intake (all sub-items: format, duration, languages, topic, mode, visuals, voice/TTS, export specs, channel kit, captions, platforms, CTA) | | | |
| 2 Reference understanding (if link/reference) | | | |
| 3 Plan approval ⏸ | | | |
| 4 Installs for missing PC/packages/models | | | |
| 5 Device-power confirm | | | |
| 6 Object briefs (per object) | | | |
| 7 Channel-kit stages (per stage) | | | |
| 8 Caption/CTA picks | | | |
| 9 Lemo fetch (if chosen) | | | |
| 10 Visual preview go-forward ⏸ | | | |
| 11 RENDER own-vs-distributed + go-ahead ⏸ | | | |
| 12 Draft review ⏸ | | | |

## Phase-entry self-check (before EVERY phase, silently)

1. Look at the gate log: is every gate this phase depends on answered?
2. Are you about to act on an assumption the user never confirmed
   ("they probably want…", "defaults…")? That is a skipped ask — go ask.
3. Rule for defaults: **autonomous/defaults applies only *inside* an
   answered question** (e.g. after asking export specs, the user picks
   "AI recommend" → you choose). It never replaces asking a NOT-waivable
   row. For waivable rows, "already answered earlier in this conversation"
   must be quotable in the log.
4. Intake completeness: every sub-question in `intake-questions.md`
   §§1–10 (incl. watermark/logo source, caption animation per story part,
   platform same-vs-separate, CTA goal/drafts) is either asked-and-answered
   or explicitly answered already — "user gave a long prompt" rarely covers
   all §§1–10, so ask the remainder in one message (row 1).
