# Report templates + variables — how the agent fills a report

The report **files live in this skill** (`templates/`). Titles and values
are **variables**: the agent never hard-codes a channel's data into HTML.
It places values into `metrics.json` (structure/schema in
`metrics.example.json`, the worked demo) and per-video text files, runs
`scripts/build_report.py <snapshot>`, and the builder substitutes the
variables into the templates below. The user then just opens the result.

## Template files
| File | Used for |
|---|---|
| `page-shell.html.tmpl` | Every HTML page's shell — placeholders `{{title}}`, `{{css_href}}`, `{{nav}}`, `{{body}}`, `{{theme_script}}` |
| `style.css` | All report styling (dark default + `[data-theme="light"]` white mode). Edit here to rebrand every future report |
| `metrics.example.json` | The variable schema + worked demo values. Copy → `<snapshot>/metrics.json`, replace all values |
| `VARIABLES.md` | This map |

To customize look/titles: edit `style.css` / `page-shell.html.tmpl` in the
skill (then re-sync mirrors if distributing) — builders fall back to
built-in copies if a template file is missing, so a lone copied script
still runs.

## Variable map (metrics.json → rendered report)
| Variable (metrics field) | Appears as |
|---|---|
| `channel.name` | Home `<h1>`, page titles |
| `range.label/start/end`, `generated_at` | Subtitle line on Home; report headers |
| `scope.mode`, scoped `videos[]` | Which pages/sheets exist (all/several/one) |
| `overview.*` (views, watch_hours, subscribers, ctr_pct, avg_view_pct) | Home KPI cards (CountUp in React demo) |
| `traffic.sources[]`, `traffic.search_terms[]` | Home traffic bars; XLSX Traffic sheet |
| `audience.geo/languages/devices/new_vs_returning` | Long report + XLSX Audience sheet |
| `revenue_if_shown.*` (only if user included it) | Long report section + XLSX Revenue sheet (sensitive/local) |
| `recommendations[]` | Home headlines; Recommendations sheet |
| `videos[].title/url/published/views/ctr_pct/avg_view_pct/avg_view_duration_sec/likes/comments/shares/subs/retention_shape` | Video list rows, home top/bottom, XLSX tables |
| `videos[].retention_points[]` / `drop_timestamps[]` | Retention SVG chart on the video page |
| `videos/<id>/diagnosis.md` | Diagnosis section (rule-match, causes, fixes) |
| `videos/<id>/timeline.md` | Timeline section/table |
| `videos/<id>/gemini-context.txt` | Raw Gemini capture section (deep-dive videos only) |
| `videos/<id>/studio-metrics.md` | Extra Studio notes section when present |
| `deep_dives[]` | Marks which videos have Gemini sections vs table-level note |
| `report.md` (snapshot) | Long Report page body (rendered markdown) |

## Agent filling rules
1. Start from `scripts/new_snapshot.py` → edit `metrics.json` values from
   pages actually read in Studio (numbers only from pages read — see
   `../references/privacy-and-safety.md`); write per-video
   diagnosis/timeline files for deep-dived picks.
2. Set `scope` to the user's ask (all/several/one + picked ids).
3. Run `scripts/build_report.py <snapshot>`; verify no `{{` placeholders
   remain in generated HTML and spot-check numbers vs `metrics.json`.
4. Optional designed presentation: the React Bits app (see
   `../references/report-and-recommendations.md`) consumes the same
   variables — data binding replaces demo constants in its `App.jsx`.
