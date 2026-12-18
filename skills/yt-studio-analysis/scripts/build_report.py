#!/usr/bin/env python3
"""Build HTML + XLSX reports from a Studio snapshot folder.

Usage:
  python build_report.py <snapshot_dir> [--scope all|several|one]
                         [--ids id1,id2] [--no-xlsx] [--no-html]

Input: <snapshot>/metrics.json (schema in references/report-and-recommendations.md;
optional metrics["scope"] = {"mode": "all|several|one", "video_ids": [...]},
metrics["recommendations"] = [...], per-video diagnosis/timeline/gemini files
under videos/<video-id>/). Videos carry id/title/url/published/views/ctr_pct/
avg_view_pct/duration_sec/content_type etc. — missing fields render as —.

Outputs (in the snapshot folder):
  report-html/  index.html (home) · long-report.html · videos.html (list,
                tabs All/Long/Shorts, click-through) · video-<id>.html ·
                assets/style.css   (offline, no CDN)
  report.xlsx   Home · All videos · Long videos · Shorts · per-video sheets
                (scoped videos) · Traffic & search · Audience ·
                Revenue (if present) · Recommendations · Methods & caveats
                (stdlib-only writer; formatted headers, filters, freeze panes)

Scope mirrors the user's request: all / several (ids) / one — done via
--scope/--ids or metrics["scope"]. Numbers come only from metrics.json.
"""
import html
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

CSS = """
:root{--bg:#0f1420;--panel:#171e2e;--ink:#e8ecf4;--muted:#9aa7bd;--accent:#4f8cff;--line:#2a3549;--good:#2fbf71;--bad:#f0564f}
*{box-sizing:border-box}body{margin:0;font-family:Segoe UI,system-ui,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--accent)}header{background:var(--panel);border-bottom:1px solid var(--line);padding:14px 22px}
header nav a{margin-right:16px;text-decoration:none;font-weight:600}header nav a.active{text-decoration:underline}
main{max-width:1080px;margin:0 auto;padding:24px 22px 60px}
h1{font-size:28px;margin:.2em 0 .4em}h2{margin-top:1.4em;border-bottom:1px solid var(--line);padding-bottom:.2em}
.muted{color:var(--muted)}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:16px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px}
.card .k{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.06em}
.card .v{font-size:24px;font-weight:700;margin-top:4px}
table{border-collapse:collapse;width:100%;margin:12px 0;background:var(--panel)}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;font-size:14px}
th{background:#1d2740;cursor:pointer;user-select:none}
tr[data-href]{cursor:pointer}tr[data-href]:hover{background:#1d2740}
.badge{display:inline-block;padding:2px 8px;border-radius:10px;font-size:11px;background:#26365a}
.badge.good{background:#14532d}.badge.bad{background:#5b211d}
pre{background:var(--panel);border:1px solid var(--line);padding:12px;overflow:auto;border-radius:8px}
.btn{display:inline-block;background:var(--accent);color:#fff;padding:10px 16px;border-radius:8px;text-decoration:none;font-weight:600;margin-right:10px}
.bar{height:10px;background:var(--accent);border-radius:5px}
.tabs button{background:var(--panel);color:var(--ink);border:1px solid var(--line);padding:8px 14px;border-radius:8px;cursor:pointer;margin-right:8px}
.tabs button.on{background:var(--accent)}
input[type=search]{padding:9px 12px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);width:320px;max-width:90%}
header button{background:var(--panel);color:var(--ink);border:1px solid var(--line);padding:6px 12px;border-radius:999px;cursor:pointer;font-weight:600}
:root[data-theme="light"]{--bg:#f3f6fc;--panel:#ffffff;--ink:#16203a;--muted:#5b6b87;--line:#d3dcee}
:root[data-theme="light"] th{background:#dbe7ff}
:root[data-theme="light"] .badge{background:#dbe7ff}
@media print{body{background:#fff;color:#111}header{display:none}}
"""


def esc(x):
    return html.escape("" if x is None else str(x))


def classify(v):
    t = str(v.get("content_type") or v.get("type") or v.get("format") or "").lower()
    if "short" in t:
        return "Short"
    if "long" in t or t == "video":
        return "Long video"
    d = v.get("duration_sec") or v.get("duration")
    if isinstance(d, (int, float)) and d <= 180:
        return "Short"
    return "Long video"


def md_inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(.+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def md_to_html(text):
    lines, out, i = (text or "").splitlines(), [], 0
    while i < len(lines):
        ln = lines[i].strip()
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in ln.strip("|").split("|")]
            i += 2
            rows = []
    # (table rows collected below in second pass handled inline)
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append("<table><tr>" + "".join(f"<th>{md_inline(c)}</th>" for c in head) + "</tr>")
            for r in rows:
                out.append("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>")
            out.append("</table>")
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            lvl = len(m.group(1)) + 1
            out.append(f"<h{lvl}>{md_inline(m.group(2))}</h{lvl}>")
        elif ln.startswith("- ") or ln.startswith("* "):
            items = []
            while i < len(lines) and lines[i].strip().startswith(("- ", "* ")):
                items.append(f"<li>{md_inline(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif ln:
            out.append(f"<p>{md_inline(ln)}</p>")
        i += 1
    return "\n".join(out)


def svg_chart(points, w=720, h=220):
    pts = [(float(p.get("t_sec", p.get("t", 0))), float(p.get("pct", p.get("pct_left", 0))))
           for p in points if isinstance(p, dict)]
    if len(pts) < 2:
        return "<p class='muted'>No retention curve points recorded for this video (see Studio screenshot evidence).</p>"
    tmax = max(t for t, _ in pts) or 1
    pad = 36
    coords = " ".join(f"{pad + (t / tmax) * (w - 2 * pad):.1f},{h - pad - (v / 100) * (h - 2 * pad):.1f}" for t, v in pts)
    return (f'<svg width="{w}" height="{h}" style="max-width:100%;background:var(--panel);border:1px solid var(--line);border-radius:8px">'
            f'<polyline fill="none" stroke="#4f8cff" stroke-width="3" points="{coords}"/>'
            f'<text x="{pad}" y="18" fill="#9aa7bd" font-size="12">% viewers remaining (Studio drop points)</text>'
            f'<text x="{pad}" y="{h - 8}" fill="#9aa7bd" font-size="12">0s</text>'
            f'<text x="{w - pad - 40}" y="{h - 8}" fill="#9aa7bd" font-size="12">{tmax:.0f}s</text></svg>')


TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
THEME_SCRIPT = ("<script>var t=document.getElementById('themeToggle');"
                "function apply(TH){document.documentElement.dataset.theme=TH;"
                "t.textContent=TH==='light'?'🌙 Dark mode':'☀️ Light mode';"
                "try{localStorage.setItem('cs-theme',TH)}catch(e){}}"
                "var cur='dark';try{cur=localStorage.getItem('cs-theme')||'dark'}catch(e){}apply(cur);"
                "t.onclick=function(){apply(document.documentElement.dataset.theme==='light'?'dark':'light')};"
                "</script>")


def _template(name):
    p = TEMPLATES_DIR / name
    return p.read_text(encoding="utf-8") if p.exists() else None


def page(title, active, body, root_prefix=""):
    nav = [("index.html", "Home"), ("long-report.html", "Long Report"), ("videos.html", "Video List")]
    links = "".join(f'<a href="{root_prefix}{href}" class="{"active" if href == active else ""}">{label}</a>' for href, label in nav)
    nav_html = links + "<button id='themeToggle' type='button'>☀️ Light mode</button>"
    tmpl = _template("page-shell.html.tmpl")
    if tmpl is not None:
        return (tmpl.replace("{{title}}", esc(title))
                    .replace("{{css_href}}", f"{root_prefix}assets/style.css")
                    .replace("{{nav}}", nav_html)
                    .replace("{{body}}", body)
                    .replace("{{theme_script}}", THEME_SCRIPT))
    return (f"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{esc(title)}</title><link rel=\"stylesheet\" href=\"{root_prefix}assets/style.css\"></head>"
            f"<body><header><nav>{nav_html}</nav></header><main>{body}</main>{THEME_SCRIPT}</body></html>")


def kpi_cards(metrics, videos):
    ov = metrics.get("overview") or {}
    cards = []
    def add(k, *keys):
        for key in keys:
            if key in ov and ov[key] is not None:
                cards.append((k, ov[key])); return
        tot = sum(v[k] for v in videos if isinstance(v.get(k), (int, float))) if videos else 0
        if tot:
            cards.append((k, tot))
    add("Views", "views")
    add("Watch time (hrs)", "watch_hours")
    add("Subscribers", "subscribers")
    add("CTR %", "ctr_pct", "ctr")
    add("Avg. view %", "avg_view_pct")
    return "".join(f'<div class="card"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>' for k, v in cards)


def kv_table(d):
    if not isinstance(d, dict) or not d:
        return "<p class='muted'>No data recorded.</p>"
    rows = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in d.items() if not isinstance(v, (dict, list)))
    return f"<table>{rows}</table>"


def build_html(snap, metrics, videos, deep_ids):
    out = snap / "report-html"
    (out / "assets").mkdir(parents=True, exist_ok=True)
    _css = _template("style.css") or CSS
    (out / "assets" / "style.css").write_text(_css, encoding="utf-8")
    rng = metrics.get("range") or {}
    ch = metrics.get("channel") or {}
    scope_note = f"Scope: {esc((metrics.get('scope') or {}).get('mode') or 'all')} · {len(videos)} video(s)"
    by_views = sorted(videos, key=lambda v: v.get("views") or 0, reverse=True)
    top = "".join(f'<li><a href="video-{esc(v.get("id"))}.html">{esc(v.get("title"))}</a> — {esc(v.get("views"))} views</li>' for v in by_views[:5])
    _top_ids = {v.get("id") for v in by_views[:5]}
    _bot = [v for v in by_views[-5:] if v.get("id") not in _top_ids]
    bottom = "".join(f'<li><a href="video-{esc(v.get("id"))}.html">{esc(v.get("title"))}</a> — {esc(v.get("views"))} views</li>' for v in _bot)
    recs = metrics.get("recommendations") or []
    rec_html = "".join(f"<li>{md_inline(str(r))}</li>" for r in recs) or "<li>No recommendations recorded in metrics.json yet.</li>"
    traffic = ((metrics.get("traffic") or {}).get("sources") or [])
    tmax = max([s.get("views") or s.get("pct") or 0 for s in traffic if isinstance(s, dict)] or [1])
    traffic_html = ""
    for s in traffic:
        if isinstance(s, dict):
            val = s.get("views") or s.get("pct") or 0
            traffic_html += f"<p>{esc(s.get('name') or s.get('source'))}: {esc(val)}</p><div class='bar' style='width:{max(2, int(100 * float(val) / (tmax or 1)))}%'></div>"
    bottom_html = f"<h2>Lowest videos</h2><ul>{bottom}</ul>" if bottom else ""
    home = (f"<h1>{esc(ch.get('name') or 'YouTube channel')} — Studio analysis</h1>"
            f"<p class='muted'>{esc(rng.get('label') or '')} {esc(rng.get('start') or '')} → {esc(rng.get('end') or '')} · {scope_note} · generated {esc(metrics.get('generated_at'))}.</p>"
            f"<div class='cards'>{kpi_cards(metrics, videos)}</div>"
            f"<p><a class='btn' href='long-report.html'>Long Video Report</a><a class='btn' href='videos.html'>Short Videos &amp; Video List</a></p>"
            f"<h2>Top videos</h2><ul>{top}</ul>{bottom_html}"
            f"<h2>Traffic sources</h2>{traffic_html or '<p class=muted>No traffic data recorded.</p>'}"
            f"<h2>Headline recommendations</h2><ul>{rec_html}</ul>")
    (out / "index.html").write_text(page("Home — Studio analysis", "index.html", home), encoding="utf-8")

    report_md = snap / "report.md"
    if report_md.exists():
        long_body = md_to_html(report_md.read_text(encoding="utf-8", errors="replace"))
    else:
        long_body = ("<h1>Long report</h1><p>No report.md in snapshot — generated from metrics.json.</p>"
                     f"<h2>Overview</h2>{kv_table(metrics.get('overview'))}"
                     f"<h2>Audience</h2>{kv_table(metrics.get('audience'))}")
    if metrics.get("revenue_if_shown") is not None:
        long_body += f"<h2>Revenue (sensitive — local only)</h2>{kv_table(metrics.get('revenue_if_shown'))}"
    long_body += ("<h2>Methods &amp; caveats</h2><p>Numbers are copied from YouTube Studio pages read in the "
                  "user's logged-in browser for the range above. Retention charts use recorded drop points. "
                  "Gemini timeline claims are marked verified/unverified on each video page.</p>")
    (out / "long-report.html").write_text(page("Long Report — Studio analysis", "long-report.html", long_body), encoding="utf-8")

    rows = ""
    for v in videos:
        shape = esc(v.get("retention_shape") or "—")
        rows += (f'<tr data-href="video-{esc(v.get("id"))}.html" data-type="{esc(classify(v))}">'
                 f'<td><a href="video-{esc(v.get("id"))}.html">{esc(v.get("title"))}</a></td>'
                 f'<td>{esc(v.get("published"))}</td><td>{esc(classify(v))}</td><td>{esc(v.get("views"))}</td>'
                 f'<td>{esc(v.get("ctr_pct"))}</td><td>{esc(v.get("avg_view_pct"))}</td><td>{esc(v.get("avg_view_duration_sec"))}</td>'
                 f'<td><span class="badge">{shape}</span></td></tr>')
    js = """<script>
function filt(){const q=document.querySelector('#q').value.toLowerCase();const t=document.querySelector('.tabs .on').dataset.t;
document.querySelectorAll('#vt tbody tr').forEach(r=>{r.style.display=(r.dataset.type===t||t==='All')&&(!q||r.innerText.toLowerCase().includes(q))?'':'none'})}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.tabs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');filt()});
document.querySelector('#q').addEventListener('input',filt);
document.querySelectorAll('#vt tbody tr').forEach(r=>r.onclick=()=>location.href=r.dataset.href);
document.querySelectorAll('#vt th').forEach((th,i)=>th.onclick=()=>{const tb=document.querySelector('#vt tbody');const rows=[...tb.rows];
const num=rows.every(r=>!isNaN(parseFloat(r.cells[i].innerText)));rows.sort((a,b)=>{const x=a.cells[i].innerText,y=b.cells[i].innerText;
return num?parseFloat(y)-parseFloat(x):y.localeCompare(x)});rows.forEach(r=>tb.appendChild(r))});
</script>"""
    videos_body = (f"<h1>Video list</h1><p class='muted'>{scope_note}. Click a row (or title) for its analysis. Click a column header to sort.</p>"
                   f"<p><input type='search' id='q' placeholder='Search title…'></p>"
                   f"<p class='tabs'><button data-t='All' class='on'>All</button><button data-t='Long video'>Long videos</button><button data-t='Short'>Shorts</button></p>"
                   f"<table id='vt'><thead><tr><th>Title</th><th>Published</th><th>Type</th><th>Views</th><th>CTR %</th><th>Avg %</th><th>Avg sec</th><th>Retention shape</th></tr></thead><tbody>{rows}</tbody></table>{js}")
    (out / "videos.html").write_text(page("Videos — Studio analysis", "videos.html", videos_body), encoding="utf-8")

    for v in videos:
        vid = str(v.get("id"))
        vdir = snap / "videos" / vid
        pts = v.get("retention_points") or [{"t_sec": d.get("t_sec"), "pct": d.get("pct_left")} for d in (v.get("drop_timestamps") or []) if isinstance(d, dict)]
        body = f"<p><a href='videos.html'>← Video list</a></p><h1>{esc(v.get('title'))}</h1>"
        body += f"<p class='muted'>{esc(classify(v))} · published {esc(v.get('published'))} · <a href='{esc(v.get('url'))}'>Watch on YouTube</a></p>"
        body += f"<div class='cards'>{''.join(f'<div class=\"card\"><div class=\"k\">{esc(k)}</div><div class=\"v\">{esc(val)}</div></div>' for k, val in [('Views', v.get('views')), ('CTR %', v.get('ctr_pct')), ('Avg % viewed', v.get('avg_view_pct')), ('Avg sec', v.get('avg_view_duration_sec')), ('Watch hrs', v.get('watch_hours'))] if val is not None)}</div>"
        body += f"<h2>Retention</h2>{svg_chart(pts)}<p>Shape: <span class='badge'>{esc(v.get('retention_shape') or '—')}</span></p>"
        body += f"<h2>All recorded metrics</h2>{kv_table(v)}"
        for fname, heading in [("diagnosis.md", "Diagnosis"), ("timeline.md", "Timeline (Gemini, verified rows marked inside)"), ("studio-metrics.md", "Studio metrics notes")]:
            f = vdir / fname
            if f.exists():
                body += f"<h2>{heading}</h2>" + md_to_html(f.read_text(encoding="utf-8", errors="replace"))
        ctx = vdir / "gemini-context.txt"
        if ctx.exists():
            body += "<h2>Gemini context (raw capture)</h2><pre>" + esc(ctx.read_text(encoding="utf-8", errors="replace")[:12000]) + "</pre>"
        elif vid not in deep_ids:
            body += "<p class='muted'>Table-level analysis only — no Gemini deep-dive for this video (not in the user's picks).</p>"
        (out / f"video-{vid}.html").write_text(page(str(v.get("title")), "videos.html", body), encoding="utf-8")
    return out


# ---------- minimal stdlib XLSX writer ----------
def _col(n):
    s = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def _sheet_xml(rows):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" state="frozen"/>'
           '<selection pane="bottomLeft" activeCell="A2" sqref="A2"/></sheetView></sheetViews><sheetData>']
    for ri, row in enumerate(rows, 1):
        out.append(f'<row r="{ri}">')
        for ci, val in enumerate(row, 1):
            ref = f"{_col(ci)}{ri}"
            style = ' s="1"' if ri == 1 else ""
            if val is None or val == "":
                continue
            if isinstance(val, bool):
                out.append(f'<c r="{ref}"{style} t="b"><v>{1 if val else 0}</v></c>')
            elif isinstance(val, (int, float)):
                out.append(f'<c r="{ref}"{style}><v>{val}</v></c>')
            else:
                out.append(f'<c r="{ref}"{style} t="inlineStr"><is><t>{xml_escape(str(val))}</t></is></c>')
        out.append("</row>")
    out.append("</sheetData>")
    if rows and len(rows[0]) > 1:
        out.append(f'<autoFilter ref="A1:{_col(len(rows[0]))}1"/>')
    out.append("</worksheet>")
    return "".join(out)


def _clean_sheet_name(name, used):
    name = re.sub(r"[\\/*?:\[\]]", " ", str(name)).strip()[:31] or "Sheet"
    base, i = name, 2
    while name in used:
        suffix = f" {i}"
        name = (base[:31 - len(suffix)] + suffix)
        i += 1
    used.add(name)
    return name


def build_xlsx(path, sheets):
    used, names, sheet_files = set(), [], []
    for name, rows in sheets:
        clean = _clean_sheet_name(name, used)
        names.append(clean)
        sheet_files.append(_sheet_xml(rows))
    ct = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
          '<Default Extension="xml" ContentType="application/xml"/>',
          '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
          '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>']
    for i in range(len(names)):
        ct.append(f'<Override PartName="/xl/worksheets/sheet{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    ct.append("</Types>")
    wb_sheets = "".join(f'<sheet name="{xml_escape(n)}" sheetId="{i+1}" r:id="rId{i+1}"/>' for i, n in enumerate(names))
    wb = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
          f'<sheets>{wb_sheets}</sheets></workbook>')
    wb_rels = "".join(f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i+1}.xml"/>' for i in range(len(names)))
    wb_rels += f'<Relationship Id="rId{len(names)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
              '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
              '<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts>'
              '<fills count="3"><fill><patternFill patternType="none"/></fill>'
              '<fill><patternFill patternType="gray125"/></fill>'
              '<fill><patternFill patternType="solid"><fgColor rgb="FF1F4E79"/></patternFill></fill></fills>'
              '<borders count="1"><border/></borders>'
              '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
              '<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
              '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1"/></cellXfs></styleSheet>')
    root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                 '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "".join(ct))
        z.writestr("_rels/.rels", root_rels)
        z.writestr("xl/workbook.xml", wb)
        z.writestr("xl/_rels/workbook.xml.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   + wb_rels + "</Relationships>")
        z.writestr("xl/styles.xml", styles)
        for i, sx in enumerate(sheet_files):
            z.writestr(f"xl/worksheets/sheet{i+1}.xml", sx)


def video_rows(videos):
    head = ["ID", "Title", "URL", "Published", "Type", "Views", "Impressions", "CTR %",
            "Watch hours", "Avg % viewed", "Avg seconds", "Likes", "Comments", "Shares", "Subs", "Retention shape"]
    rows = [head]
    for v in videos:
        rows.append([v.get("id"), v.get("title"), v.get("url"), v.get("published"), classify(v),
                     v.get("views"), v.get("impressions"), v.get("ctr_pct"), v.get("watch_hours"),
                     v.get("avg_view_pct"), v.get("avg_view_duration_sec"), v.get("likes"),
                     v.get("comments"), v.get("shares"), v.get("subs"), v.get("retention_shape")])
    return rows


def build_xlsx_report(snap, metrics, videos, deep_ids):
    sheets = []
    ov = metrics.get("overview") or {}
    home = [["CuroSkill YouTube Studio Analysis"], ["Channel", (metrics.get("channel") or {}).get("name")],
            ["Range", f"{(metrics.get('range') or {}).get('start')} → {(metrics.get('range') or {}).get('end')}"],
            ["Scope", f"{(metrics.get('scope') or {}).get('mode') or 'all'} · {len(videos)} video(s)"], []]
    home += [[k, v] for k, v in ov.items() if not isinstance(v, (dict, list))]
    sheets.append(("Home", home))
    sheets.append(("All videos", video_rows(videos)))
    sheets.append(("Long videos", video_rows([v for v in videos if classify(v) == "Long video"])))
    sheets.append(("Shorts", video_rows([v for v in videos if classify(v) == "Short"])))
    for v in videos:
        rows = [["Field", "Value"]] + [[k, val] for k, val in v.items() if not isinstance(val, (dict, list))]
        drops = v.get("retention_points") or v.get("drop_timestamps") or []
        if drops:
            rows += [[], ["Retention points"], ["t_sec", "pct_left"]]
            for d in drops:
                if isinstance(d, dict):
                    rows.append([d.get("t_sec", d.get("t")), d.get("pct", d.get("pct_left"))])
        vdir = snap / "videos" / str(v.get("id"))
        for fname in ("diagnosis.md", "timeline.md"):
            f = vdir / fname
            if f.exists():
                rows += [[], [fname]]
                rows += [[line] for line in f.read_text(encoding="utf-8", errors="replace").splitlines()]
        sheets.append((f"{v.get('id')} {str(v.get('title'))[:18]}".strip(), rows))
    tr = metrics.get("traffic") or {}
    trows = [["Traffic sources"]]
    for s in tr.get("sources") or []:
        trows.append([s.get("name") or s.get("source"), s.get("views") or s.get("pct")])
    trows += [[], ["Search terms"]]
    for s in tr.get("search_terms") or []:
        trows.append([s.get("term") or s.get("query"), s.get("views")])
    sheets.append(("Traffic & search", trows))
    au = metrics.get("audience") or {}
    arows = [["Audience"]]
    for key in ("geo", "languages", "devices"):
        arows.append([key])
        for item in au.get(key) or []:
            if isinstance(item, dict):
                arows.append([item.get("name") or item.get("label"), item.get("pct") or item.get("views")])
            else:
                arows.append([item])
    sheets.append(("Audience", arows))
    if metrics.get("revenue_if_shown") is not None:
        rev = metrics["revenue_if_shown"]
        rrows = [["Revenue (sensitive — local only)"]]
        if isinstance(rev, dict):
            rrows += [[k, v] for k, v in rev.items() if not isinstance(v, (dict, list))]
        else:
            rrows.append([rev])
        sheets.append(("Revenue (sensitive)", rrows))
    sheets.append(("Recommendations", [["#", "Recommendation"]] +
                    [[i + 1, r] for i, r in enumerate(metrics.get("recommendations") or [])]))
    sheets.append(("Methods & caveats", [["Item", "Detail"],
                    ["Source", "YouTube Studio pages read in the user's logged-in browser"],
                    ["Range", f"{(metrics.get('range') or {}).get('start')} → {(metrics.get('range') or {}).get('end')}"],
                    ["Retention charts", "Built from recorded drop points (t_sec, pct_left)"],
                    ["Gemini claims", "Verified/unverified marked per video page"],
                    ["Limitations", metrics.get("limitations") or "See report.md Limitations section"]]))
    out = snap / "report.xlsx"
    build_xlsx(out, sheets)
    return out


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    snap = Path(args[0]).expanduser().resolve()
    mpath = snap / "metrics.json"
    if not mpath.exists():
        print(f"metrics.json not found in {snap} — run new_snapshot.py / fill metrics first.")
        return 1
    metrics = json.loads(mpath.read_text(encoding="utf-8-sig"))
    all_videos = metrics.get("videos") or []
    scope = metrics.get("scope") or {}
    mode = scope.get("mode") or "all"
    ids = scope.get("video_ids") or []
    if "--scope" in argv:
        mode = argv[argv.index("--scope") + 1]
    if "--ids" in argv:
        ids = [x for x in argv[argv.index("--ids") + 1].split(",") if x]
    if mode in ("several", "one") and ids:
        wanted = set(str(x) for x in ids)
        videos = [v for v in all_videos if str(v.get("id")) in wanted]
    else:
        videos = list(all_videos)
    metrics["scope"] = {"mode": mode, "video_ids": [str(v.get("id")) for v in videos]}
    deep_ids = {str(d.get("video_id")) for d in (metrics.get("deep_dives") or []) if isinstance(d, dict)}
    if "--no-html" not in argv:
        out = build_html(snap, metrics, videos, deep_ids)
        print(f"HTML report: {out} (index.html, long-report.html, videos.html, {len(videos)} video page(s))")
    if "--no-xlsx" not in argv:
        out = build_xlsx_report(snap, metrics, videos, deep_ids)
        print(f"XLSX report: {out} (scope={mode}, {len(videos)} video(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
