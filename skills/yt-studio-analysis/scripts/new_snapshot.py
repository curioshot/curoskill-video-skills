#!/usr/bin/env python3
"""Scaffold a dated YouTube Studio analysis snapshot folder.

Usage:
  python new_snapshot.py [YYYY-MM-DD] [--dir PATH] [--force]

Creates <project>/channel-analysis/<date>/ by default (project root =
three levels above this script's folder... i.e. skills/yt-studio-analysis/
scripts/ -> project root), with 01-brief.md (gate log), report.md
(skeleton from references/report-and-recommendations.md), metrics.json
(empty schema), screenshots/, videos/, raw/ subfolders.
channel-analysis/ is git-ignored (may contain revenue data).
"""
import datetime
import json
import sys
from pathlib import Path

BRIEF = """# Studio analysis brief — {date}

## Gate log (fill as gates complete; blank NOT-waivable row = stop)

| Gate | Asked | User's answer | Proceed? |
|---|---|---|---|
| 1 Intake (range/depth/revenue/focus) | | | |
| 2 Login completed by user (handoff) | | | |
| 3 Deep-dive video picks (links) | | | |
| 4 Gemini go-ahead per picked video (public only) | | | |
| 5 Downloads/exports approved (if any) | | | |
| 6 Recommendations + channel-profile edits approved | | | |
| 7 Report reviewed | | | |

- Channel (confirm on screen after login):
- Date range:
- Revenue included (if shown):
- Initial focus:
"""

REPORT = """# YouTube Studio analysis — {date}

## 1. Executive summary
## 2. Channel health (overview / traffic / audience / revenue if shown)
## 3. Per-video table + retention-shape diagnosis
## 4. Deep-dive findings (per picked video: rule-match, drop causes)
## 5. Audience / language insights
## 6. Recommendations (prioritized, evidence-linked)
## 7. Proposed channel-profile.md updates (apply only after approval)
## 8. Limitations (unread pages, unverified Gemini rows, small samples)
"""

METRICS = {
    "generated_at": None,
    "range": {"start": None, "end": None, "label": None},
    "channel": {"id": None, "name": None},
    "overview": {},
    "traffic": {"sources": [], "search_terms": []},
    "audience": {"geo": [], "languages": [], "devices": [], "new_vs_returning": {}},
    "revenue_if_shown": None,
    "videos": [],
    "deep_dives": [],
}


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    date = args[0] if args else datetime.date.today().isoformat()
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        print(f"Invalid date (want YYYY-MM-DD): {date}")
        return 2
    if "--dir" in argv:
        base = Path(argv[argv.index("--dir") + 1])
    else:
        base = Path(__file__).resolve().parents[3] / "channel-analysis"
    snap = base / date
    if snap.exists() and "--force" not in argv:
        print(f"Already exists (use --force to overwrite files): {snap}")
        return 1
    (snap / "screenshots").mkdir(parents=True, exist_ok=True)
    (snap / "videos").mkdir(parents=True, exist_ok=True)
    (snap / "raw").mkdir(parents=True, exist_ok=True)
    (snap / "01-brief.md").write_text(BRIEF.format(date=date), encoding="utf-8")
    (snap / "report.md").write_text(REPORT.format(date=date), encoding="utf-8")
    (snap / "metrics.json").write_text(json.dumps(METRICS, indent=1), encoding="utf-8")
    print(f"Snapshot scaffolded: {snap}")
    print("Next: complete gate 1 in 01-brief.md, then login handoff in browser.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
