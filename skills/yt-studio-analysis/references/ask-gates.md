# Mandatory asks — yt-studio-analysis gates (never skip, never silently default)

Maintain the gate log below in `channel-analysis/<date>/01-brief.md`,
created by `scripts/new_snapshot.py`. A step may start only when its
gates are logged as answered. Defaults/autonomous applies only *inside*
an answered question — never to skip asking a NOT-waivable row.

| # | Gate (when) | Ask / include | Waivable? |
|---|---|---|---|
| 1 | **Intake** (before browser work) | Date range (28d/90d/custom), depth (channel only / +per-video table / +deep-dives), revenue include-or-not (default: include if shown), initial focus (whole channel / named videos / let data decide) | Only items already answered by user in this conversation |
| 2 | **Login** ⏸ | Hand off browser: user signs in themselves (passkey/2FA). Agent never asks for or handles credentials | **NOT waivable** — no login, no analysis |
| 3 | **Deep-dive video selection** ⏸ (after content table) | Present candidates with direct links + reasons (worst drop / outlier / newest / user-named); user picks which video(s) | **NOT waivable** |
| 4 | **Gemini go-ahead per video** | Confirm sending this video's link to Gemini (public videos only; unlisted/private → transcript file instead) | **NOT waivable** per video |
| 5 | **Downloads/exports** (if any) | Ask before downloading CSVs/models anything beyond screenshots/read data; where files will be saved (git-ignored folder) | **NOT waivable** for installs; exports: ask first |
| 6 | **Recommendations + profile updates** ⏸ | Present prioritized recommendations and exact proposed `channel-profile.md` edits; apply only on approval | **NOT waivable** |
| 7 | **Report review** ⏸ | Present report path + headline findings; user reviews before feed-forward into video planning | **NOT waivable** |

## Gate log (copy into `01-brief.md`)

| Gate | Asked | User's answer | Proceed? |
|---|---|---|---|
| 1 Intake (range/depth/revenue/focus) | | | |
| 2 Login completed by user | | | |
| 3 Deep-dive video picks (links) | | | |
| 4 Gemini go-ahead per picked video | | | |
| 5 Downloads/exports (if any) | | | |
| 6 Recommendations + profile edits approved | | | |
| 7 Report reviewed | | | |

Phase-entry check before every phase: blank NOT-waivable row = STOP and
ask. "Just analyze everything" is not an answer to rows 2–4/6 (it does
not pick videos, log anyone in, or approve profile edits).
