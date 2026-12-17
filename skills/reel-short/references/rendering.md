# Rendering — local vs distributed + live popup monitor

## A. Render gate (asked when render time comes) ⏸ — NOT waivable

**STOP. Before rendering anything (full frames, clip encodes — preview
stills already approved at the visual preview gate don't count), ask the
user verbatim: "Render on your own machine, or distributed rendering?"**
Show the render plan first (chunks/scenes, output specs, per-device time
estimates, popup monitor) and **wait for their choice + go-ahead**.
"Defaults/autonomous/AI decide" never substitutes for this ask — the only
exception is the user already choosing for this exact render earlier in
the conversation (record it in `01-brief.md`). If no reply: do not render.
(See `ask-gates.md` row 11.)

### Option A — own machine
Use the confirmed device-power tier (`object-and-camera.md`), show
estimated frames/time + output specs, render locally.

### Option B — distributed
Ask the user to list devices in a fill-in reply, e.g.:

> Device name/type — access method — specs/tools if known
> *"My PC (local) + my phone on USB with ADB + the computer with SSH,
> username `xxxx` + other…"*

Record per device in `07-render-plan.md` (never secrets):
name/type · access (SSH `user@host[:port]` / USB-ADB / LAN / other) ·
OS · CPU/RAM/GPU/storage · tools present · assigned chunks.
**Security:** passwords/private keys/API tokens are never typed in chat
or saved to files — the user authenticates via their SSH key/agent,
phone USB-debugging confirmation, or their own terminal (handoff).
First step per device: read-only connection test (`ssh host true` /
`adb devices` / tool `--version` checks), result shown to the user.

Plan before starting ⏸: split work into independent chunks (per-scene or
frame ranges — natural for Three.js capture and Blender frames; segments
for FFmpeg encodes), assign by device power, per-device commands
(SSH/ADB push-pull of project chunks), merge step on the main machine
(FFmpeg concat + loudnorm + captions), chunk QA (frame count, duration,
codec/resolution match), fallback rule (failed/slow chunk → reassign
locally or to another device, reason logged), per-device time estimates.

## B. Python popup monitor (shown during every render)

Skill generates/launches `scripts/render_monitor.py` (stdlib Tkinter,
no install) from `<video>/code/` or the skill's `scripts/` folder,
reading `<video>/render-status.json`. Closing the popup never kills the
render; the monitor can be reopened from the same status file.
If no display is available, the same status is written to
`render-status.json` + a log the user can tail.

Status file (written by every worker — main machine aggregates remote
device reports into it):

```json
{"target_fps": 30, "elapsed_sec": 0,
 "devices": [{"name": "My PC", "status": "rendering|paused|done|error|waiting",
   "chunk": "scenes 3-5", "done_frames": 0, "total_frames": 0,
   "render_fps": 0.0, "eta_sec": 0,
   "cpu_pct": 0, "ram_pct": 0, "heat_c": null, "storage_free_gb": 0,
   "updated_at": "ISO-time"}]}
```

Popup shows:
- **Overall:** total/done/remaining frames, progress timeline %, combined
  render speed (labelled "render fps", distinct from target video fps),
  elapsed + remaining time (ETA).
- **Per device:** name, device count actively rendering, its chunk,
  done/total frames, its render fps, its timeline %, its ETA, status.
- **Per device stats, refreshed every 30 seconds:** CPU %, RAM, heat/
  temperature (`null` → "N/A", never invent a temperature), storage free.
  Sources: local OS stats here; SSH read-only commands remotely;
  ADB/`/proc` on phones. Frame progress from worker logs (Blender frame
  log, FFmpeg `-progress`, Three.js/Chromium capture counter file).

## C. Pause / Resume (popup buttons)

- **Per-device Pause/Resume + Pause/Resume-all**, local and distributed.
- Buttons write commands to `<status>.commands.json`
  (`{"device": "...", "action": "pause|resume"}`); each worker polls it.
- Pause takes effect at the next frame/chunk boundary; finished frames
  are checkpointed (per-frame files or resumable segments) so resume
  continues from the first unfinished frame — never restarts finished
  work. If a tool cannot pause safely mid-render, say so in the render
  plan and pause between chunks instead of faking it.
- Keep chunks small enough that pause/ETA are meaningful (aim: a chunk
  finishes in minutes, not hours, on the assigned device).
