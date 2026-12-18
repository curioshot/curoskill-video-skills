# Report, metrics.json, recommendations gate, feed-forward

## Outputs (in `channel-analysis/<YYYY-MM-DD>/`, scaffolded by `scripts/new_snapshot.py`)
- `01-brief.md` — gate log (`ask-gates.md`) + range/channel identity.
- `metrics.json` — machine-readable numbers exactly as read:
  `{generated_at, range:{start,end,label}, channel:{id,name}, overview:{…},
  traffic:{sources:[],search_terms:[]}, audience:{geo:[],languages:[],
  devices:[],new_vs_returning:{}}, revenue_if_shown:{…}|null,
  scope:{mode:"all|several|one",video_ids:[...]}, recommendations:[...],
  videos:[{id,title,url,published,content_type:"long|short",duration_sec,
  views,impressions,ctr_pct,watch_hours,avg_view_duration_sec,avg_view_pct,
  likes,comments,shares,subs,retention_shape,
  retention_points:[{t_sec,pct}],drop_timestamps:[{t_sec,pct_left}]}],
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

## Build HTML + XLSX (after report.md/metrics.json are written)

Run `scripts/build_report.py <snapshot-dir>` (scope from `metrics.scope`
or `--scope/--ids`) to generate, beside the report. **Templates live in
the skill** (`templates/page-shell.html.tmpl`, `templates/style.css`,
`templates/metrics.example.json`, map in `templates/VARIABLES.md`): every
title/value is a variable sourced from `metrics.json` (+ per-video files)
— the agent places values there, the builder substitutes them in; edit
the template files to rebrand future reports:
- `report-html/` — static multi-page site: `index.html` home (KPIs,
  top/bottom, traffic, headline recommendations), `long-report.html`
  (this report rendered), `videos.html` (searchable/sortable list with
  All/Long/Shorts tabs), `video-<id>.html` per in-scope video (metrics,
  retention SVG chart from recorded points, diagnosis/timeline/Gemini
  sections when present), `assets/style.css`. Offline, no CDN.
- `report.xlsx` — Home · All videos · Long videos · Shorts · per-video
  sheets (scoped videos) · Traffic & search · Audience · Revenue-if-shown
  · Recommendations · Methods. Stdlib writer (no install needed);
  formatted headers, filters, frozen panes.
Scope mirrors the ask: all → every video in `metrics.videos`; several/one
→ only `scope.video_ids` (skill sets this from the user's gate-3 picks).
QA: open the HTML (links work from `file://`), read the XLSX back, and
spot-check numbers against `metrics.json` before presenting (gate 7).

## Optional React Bits presentation (designed demo / showcase)

When the user asks for a more designed/realistic presentation, build an
**additional** React report app in the snapshot (never replacing the
static HTML/XLSX defaults): `report-react/` (Vite + React, `base: './'`),
data bound from the same `metrics.json`.

- Fetch components the upstream way — `npx shadcn@latest add
  @react-bits/<Name>-JS-CSS` (or copy source by hand from
  github.com/DavidHDev/react-bits `src/content/…`) into
  `report-react/src/components/reactbits/`. Components proven in the
  demo: `Particles` (hero background), `SplitText` (hero title),
  `BlurText` (subtitle/recommendations), `CountUp` (KPI numbers),
  `SpotlightCard` (KPI cards), `TiltedCard` (video cards → detail).
  Deps per component (gsap/@gsap/react for SplitText, motion for
  BlurText/CountUp) — install into the demo app only, report cost first.
- **Classic-JSX gotcha (learned):** these sources compile to
  `React.createElement` — add `import React from 'react';` to every
  copied component file *and* to `App.jsx`, or the page renders blank
  with "React is not defined".
- Build with `npm run build`; present `report-react/dist/index.html`.
  Views: Home (particles hero + animated KPIs + traffic + tilted video
  cards) · Long report · Video list (search/tabs) · per-video detail
  (retention chart, rule-match, causes/fixes, timeline).
- **Licence:** React Bits is MIT + Commons Clause — use in apps is fine,
  but do not sell/redistribute the components themselves. Copied sources
  live only in the git-ignored snapshot; never commit them to this repo.

## metrics.json upkeep
Append-only per snapshot folder (one date = one folder). Never edit
numbers after the fact — regenerate from Studio if a page was misread,
and note the correction in `report.md` Limitations.
