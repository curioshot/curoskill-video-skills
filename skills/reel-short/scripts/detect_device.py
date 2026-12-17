#!/usr/bin/env python3
"""Read-only device/spec detection for the device-power justification.

Prints one JSON object: platform, CPU, RAM, disk, GPU (best effort),
Python version, and which tools are on PATH. No installs, no writes.
Usage: python detect_device.py
"""
import ctypes
import json
import os
import platform
import shutil
import subprocess
import sys


def ram_gb():
    if sys.platform.startswith("win"):
        class MS(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                        ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                        ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                        ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
        m = MS()
        m.dwLength = ctypes.sizeof(MS)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
            return {"total_gb": round(m.ullTotalPhys / 1e9, 1),
                    "available_gb": round(m.ullAvailPhys / 1e9, 1),
                    "load_pct": m.dwMemoryLoad}
    try:
        pages = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")
        return {"total_gb": round(pages / 1e9, 1)}
    except Exception:
        return {}


def tools():
    import glob as _glob
    names = ["ffmpeg", "ffprobe", "node", "deno", "git", "bash", "blender",
             "freecad", "FreeCAD", "chrome", "google-chrome", "msedge", "adb", "ssh"]
    out = {}
    # Windows apps are often installed but not on PATH (Chrome, Git Bash,
    # Blender, FreeCAD) — check their standard install locations too.
    candidates = {
        "chrome": [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                   r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                   os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe")],
        "msedge": [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                   r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"],
        "git": [r"C:\Program Files\Git\cmd\git.exe"],
        "bash": [r"C:\Program Files\Git\bin\bash.exe"],
        "blender": _glob.glob(r"C:\Program Files\Blender Foundation\*\blender.exe"),
        "freecad": _glob.glob(r"C:\Program Files\FreeCAD*\bin\FreeCAD.exe"),
        "FreeCAD": _glob.glob(r"C:\Program Files\FreeCAD*\bin\FreeCAD.exe"),
    }
    for n in names:
        found = shutil.which(n)
        if not found:
            for c in candidates.get(n, []):
                if c and os.path.exists(c):
                    found = c
                    break
        out[n] = found
    return out


def gpu():
    if sys.platform.startswith("win"):
        try:
            out = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name) -join '; '"],
                capture_output=True, text=True, timeout=20)
            return out.stdout.strip()
        except Exception:
            return ""
    return ""


def main():
    disk = shutil.disk_usage(os.getcwd())
    print(json.dumps({
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "cpu_count": os.cpu_count(),
        "cpu": platform.processor() or "unknown",
        "ram": ram_gb(),
        "disk_cwd_free_gb": round(disk.free / 1e9, 1),
        "disk_cwd_total_gb": round(disk.total / 1e9, 1),
        "gpu": gpu(),
        "tools_on_path": tools(),
        "note": "Read-only check. Show this to the user and get confirmation/correction before 3D or heavy rendering.",
    }, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
