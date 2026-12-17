#!/usr/bin/env python3
"""Render popup monitor (stdlib Tkinter only).

Reads a render-status.json (see references/rendering.md) and shows overall
progress, per-device frames/fps/ETA and CPU/RAM/heat/storage (stats are
expected to be refreshed into the JSON every 30s by the render workers).
Pause/Resume buttons append commands to <status>.commands.json.

Usage:
  python render_monitor.py [path/to/render-status.json]
  python render_monitor.py --selftest [path/to/render-status.json]

Closing this window never kills the render.
"""
import json
import os
import sys
import time

try:
    import tkinter as tk
    from tkinter import ttk
except Exception:  # headless fallback: still usable as a status printer
    tk = None


def load_status(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return {"target_fps": None, "elapsed_sec": 0, "devices": []}


def fmt_eta(sec):
    if sec is None or sec < 0:
        return "—"
    sec = int(sec)
    h, r = divmod(sec, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def summarize(st):
    devs = st.get("devices", [])
    total = sum(d.get("total_frames", 0) for d in devs)
    done = sum(d.get("done_frames", 0) for d in devs)
    fps = sum(d.get("render_fps", 0.0) for d in devs)
    active = sum(1 for d in devs if d.get("status") == "rendering")
    remaining = max(total - done, 0)
    eta = (remaining / fps) if fps > 0 else None
    return {
        "total": total, "done": done, "remaining": remaining,
        "pct": (100.0 * done / total) if total else 0.0,
        "fps": fps, "eta_sec": eta, "active": active,
        "elapsed_sec": st.get("elapsed_sec", 0),
        "target_fps": st.get("target_fps"),
    }


def send_command(status_path, device, action):
    cmd_path = os.path.splitext(status_path)[0] + ".commands.json"
    cmds = []
    try:
        with open(cmd_path, "r", encoding="utf-8-sig") as f:
            cmds = json.load(f)
    except Exception:
        cmds = []
    cmds.append({"device": device, "action": action, "ts": time.time()})
    tmp = cmd_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cmds, f, indent=1)
    os.replace(tmp, cmd_path)


def print_selftest(path):
    st = load_status(path)
    s = summarize(st)
    print(f"status file: {path}")
    print(f"overall: {s['done']}/{s['total']} frames ({s['pct']:.1f}%), "
          f"render fps={s['fps']:.2f}, target fps={s['target_fps']}, "
          f"elapsed={fmt_eta(s['elapsed_sec'])}, ETA={fmt_eta(s['eta_sec'])}, "
          f"active devices={s['active']}/{len(st.get('devices', []))}")
    for d in st.get("devices", []):
        print(f"  {d.get('name','?')}: {d.get('status','?')} "
              f"{d.get('done_frames',0)}/{d.get('total_frames',0)} "
              f"chunk={d.get('chunk','-')} fps={d.get('render_fps',0):.2f} "
              f"eta={fmt_eta(d.get('eta_sec'))} cpu={d.get('cpu_pct','-')}% "
              f"ram={d.get('ram_pct','-')}% heat={d.get('heat_c','-')} "
              f"storage_free={d.get('storage_free_gb','-')}GB "
              f"updated={d.get('updated_at','-')}")
    print("SELFTEST OK")


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    path = args[0] if args else "render-status.json"
    if "--selftest" in argv:
        print_selftest(path)
        return 0
    if tk is None:
        print("Tkinter unavailable; printing status instead:")
        print_selftest(path)
        return 0

    root = tk.Tk()
    root.title("Render monitor — closing this window does NOT stop the render")
    root.attributes("-topmost", True)

    head = tk.Label(root, text="", font=("Segoe UI", 11, "bold"), anchor="w")
    head.pack(fill="x", padx=8, pady=(8, 0))
    bar = ttk.Progressbar(root, maximum=100)
    bar.pack(fill="x", padx=8, pady=4)

    cols = ("Device", "Status", "Chunk", "Frames", "Render FPS", "ETA",
            "CPU%", "RAM%", "Heat", "Storage free")
    tree = ttk.Treeview(root, columns=cols, show="headings", height=10)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=90, anchor="center")
    tree.column("Device", width=160, anchor="w")
    tree.column("Chunk", width=130, anchor="w")
    tree.pack(fill="both", expand=True, padx=8, pady=4)

    btns = tk.Frame(root)
    btns.pack(fill="x", padx=8, pady=(0, 8))
    tk.Label(btns, text="Selected device:").pack(side="left")
    tk.Button(btns, text="Pause", command=lambda: act("pause")).pack(side="left", padx=4)
    tk.Button(btns, text="Resume", command=lambda: act("resume")).pack(side="left", padx=4)
    tk.Button(btns, text="Pause all",
              command=lambda: act("pause", all_=True)).pack(side="left", padx=8)
    tk.Button(btns, text="Resume all",
              command=lambda: act("resume", all_=True)).pack(side="left", padx=4)
    foot = tk.Label(root, text="", anchor="w")
    foot.pack(fill="x", padx=8, pady=(0, 8))

    rows = {}

    def act(action, all_=False):
        if all_:
            for d in load_status(path).get("devices", []):
                send_command(path, d.get("name", "?"), action)
        else:
            sel = tree.selection()
            if not sel:
                foot.config(text="Select a device row first.")
                return
            send_command(path, rows.get(sel[0], "?"), action)
        foot.config(text=f"Command sent: {action} (workers poll every few seconds)")

    def refresh():
        st = load_status(path)
        s = summarize(st)
        head.config(text=(
            f"{s['done']}/{s['total']} frames ({s['pct']:.1f}%) · "
            f"render {s['fps']:.1f} fps · target {s['target_fps'] or '-'} fps · "
            f"elapsed {fmt_eta(s['elapsed_sec'])} · remaining {fmt_eta(s['eta_sec'])} · "
            f"rendering devices: {s['active']}/{len(st.get('devices', []))}"))
        bar["value"] = s["pct"]
        for item in tree.get_children():
            tree.delete(item)
        rows.clear()
        for i, d in enumerate(st.get("devices", [])):
            tot, dn = d.get("total_frames", 0), d.get("done_frames", 0)
            vals = (d.get("name", "?"), d.get("status", "?"), d.get("chunk", "-"),
                    f"{dn}/{tot}", f"{d.get('render_fps', 0):.1f}",
                    fmt_eta(d.get("eta_sec")),
                    d.get("cpu_pct", "-"), d.get("ram_pct", "-"),
                    ("N/A" if d.get("heat_c") is None else f"{d['heat_c']}°C"),
                    f"{d.get('storage_free_gb', '-')} GB")
            iid = tree.insert("", "end", values=vals)
            rows[iid] = d.get("name", "?")
        foot.config(text=f"Status file: {path} · device stats refresh every 30s · "
                         f"last update {time.strftime('%H:%M:%S')}")
        root.after(5000, refresh)

    refresh()
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
