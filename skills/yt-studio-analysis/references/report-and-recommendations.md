# Report, metrics.json, recommendations gate, feed-forward

## Outputs (in `channel-analysis/<YYYY-MM-DD>/`, scaffolded by `scripts/new_snapshot.py`)
- `01-brief.md` — gate log (`ask-gates.md`) + range/channel identity.
- `metrics.json` — machine-readable numbers exactly as read:
  `{generated_at, range:{start,end,label}, channel:{id,name}, overview:{…},
  traffic:{sources:[],search_terms:[]}, audience:{geo:[],languages:[],
  devices:[],new_vs_returning:{}}, revenue_if_shown:{…}|null,
  videos:[{id,title,url,published,views,impressions,ctr_pct,watch_hours,
  avg_view_duration_sec,avg_view_pct,likes,comments,shares,subs,
  retention_shape,drop_timestamps:[{t_sec,pct_left}]}],
  deep_dives:[{video_id,gemini_context_file,timeline_file,diagnosis_file}]}`.
  Missing ⇒ `null`, never guessed numbers.
- `report.md` — template below. `screenshots/` — evidence frames.
- `videos/<video-id>/` — per picked video (see `gemini-deepdive.md`).

## report.md template
1. **Header**: channel, date range, generated date, deep-dive picks.
2. **Executive summary** (≤10 lines): channel health vs baseline, the
   one biggest leak (hook/buildup/payoff/title), the one format to copy.
3. **Channel health**: overview/traffic/audience/revenue-if-shown tables.
4. **Per-video table**: all videos in range with the §2 diagnosis shape
   per video (table-level; deep-dive videos marked ◆).
5. **Deep-dive findings** (per picked video): rule-match table, ranked
   drop causes with timestamps, title/thumbnail promise check.
6. **Audience/language insights**: geo/language/device implications for
   EN/HI/BN voiceover + caption choices; new-vs-returning strategy note.
7. **Recommendations (prioritized)**: numbered, each tied to evidence
   ("because video X lost 38% by 0:12 at the intro title card…"). Include
   copy-this-format, fix-this-hook, repost/trial candidates, topics to
   drop, duration/platform/CTA implications.
8. **Proposed channel-profile updates** (exact diff text): baseline
   performance band, winning/losing formats, audience preferences,
   caption lessons. Nothing applied until gate 6 approval.
9. **Limitations**: pages unread, Gemini-unverified rows, ranges mixed,
   small-sample warnings.

## Recommendations gate ⏸ (ask-gates row 6)
Present recommendations + the exact proposed `channel-profile.md` edits.
Apply edits only on approval; rejected items stay report-only. Then
row 7: user reviews `report.md` before feed-forward is used.

## Feed-forward into the video skills
- `reel-short`/`documentary` Phase 0 now asks (intake §10): use latest
  snapshot? (path/date), run a fresh analysis first (via this skill), or
  none. Chosen snapshot is cited in `01-brief.md` + gate log row 1.
- `channel-profile.md` §YouTube baseline (once approved) is read by both
  skills like voice presets: topic/format/language/duration/CTA defaults
  must justify deviation from baseline evidence at the plan stop-gate.
- Post-publish: suggest re-running this skill at +24h/+7d/+28d for a
  newly published video; compare its retention shape to the plan's
  prediction and log prediction-vs-actual in the new snapshot's report.

## metrics.json upkeep
Append-only per snapshot folder (one date = one folder). Never edit
numbers after the fact — regenerate from Studio if a page was misread,
and note the correction in `report.md` Limitations.
