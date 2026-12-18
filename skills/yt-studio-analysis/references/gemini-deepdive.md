# Gemini deep-dive — per picked video: context, timeline, drop causes

Only for videos the user picked at gate 3, and only with their per-video
go-ahead (gate 4). **Public videos only** by default: never paste
unlisted/private links into Gemini — for those, ask the user for a
transcript/notes file and work from that instead.

## Browser routine (virtual mouse + keyboard via browser tools)
1. Open Gemini (`https://gemini.google.com`) in a new tab; if sign-in is
   needed, **handoff** — the user signs in themselves (same as Studio).
2. New chat per video. Paste the video URL + the core prompt:

   > "Analyze this YouTube video (<link>). Give me the whole-video
   > context as text: a timestamped timeline (segment by segment: what
   > happens, narration/topic, on-screen text/captions style), the hook
   > in the first 5 and 30 seconds, every question the video raises and
   > where each is answered, mini-peaks/re-hooks with timestamps, the
   > payoff and CTA placement, and the overall structure
   > (hook/buildup/payoff)."

3. **Cross-question follow-ups** (type each, read the answer, iterate):
   - For each Studio drop timestamp: *"What exactly happens at <mm:ss>
     in this video? Why would viewers leave there?"*
   - *"Does the first 30 seconds deliver what the title/thumbnail
     promise? What promise does the hook make?"*
   - *"Where does it drag, repeat, or drift topic? Where does energy peak?"*
   - *"Check it against: 4 S's hook (Subject/Stakes/Simple/Super Clear),
     start at 70% intensity, spike to 100% by 5–10s, stacked mini-peaks,
     question→payoff. Pass or fail each, with timestamps."*
   - Save the full exchange into `videos/<id>/gemini-context.txt`
     (prompts + answers verbatim-ish, edited only for formatting).
4. **Timeline file**: distil into `videos/<id>/timeline.md` — table:
   `start–end | segment | narration/topic | hook/question | visual |
   caption/music | retention at this range (from Studio)`.

## Verify Gemini (never trust blindly)
Gemini can invent timestamps/scenes. Cross-check against ground truth:
the video page (title, chapters, description), its caption track
(transcript with timestamps — open via the browser/YouTube transcript
panel when available), and Studio's own numbers. Mark each timeline row
`verified` / `gemini-only`. If Gemini refuses a link (age/private/login),
fall back to its text prompt with the transcript file the user provides,
and state the limitation.

## Match to our rules → `diagnosis.md`
Combine Studio metrics + verified timeline:
- Rule-match table (`metrics-and-retention.md` §3) with timestamps.
- Retention-curve alignment: each major drop mapped to the timeline
  event at that timestamp → **ranked causes** for bad retention
  (hook/buildup/payoff/event/promise-mismatch/caption-load), each with
  evidence (curve % + timeline row) and confidence.
- Fixes: concrete repost/trial variant (change hook + 1 component),
  title/thumbnail rewrite directions, re-hook insertions at sag zones,
  payoff strengthening — feeding `report-and-recommendations.md`.

Costs honesty: one Gemini deep-dive per video takes several minutes of
browser work; the report states how many videos were deep-dived vs
table-only, and the user can stop/extend at gate 3.
