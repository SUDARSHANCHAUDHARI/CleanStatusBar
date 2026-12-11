#!/usr/bin/env python3
"""
clean_status_bar.py — CleanStatusBar (SudarshanTechLabs)   [UNVERIFIED — test on your Mac]

Overrides a booted simulator's status bar to the App Store-clean look (9:41, full bars,
100% battery) so screenshots pass review. Wraps `xcrun simctl status_bar`. Stdlib only.

Usage:
  python3 clean_status_bar.py on  [--device "iPhone 17 Pro"]   # apply clean override
  python3 clean_status_bar.py off [--device …]                  # clear override
  python3 clean_status_bar.py --about
"""
import sys
import json
import argparse
import subprocess


ABOUT = ("\n  CleanStatusBar v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def sim(*args):
    try:
        return subprocess.run(["xcrun", "simctl", *args], capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit("  failed: xcrun not found (install Xcode command line tools)")


def target(device: str) -> str:
    if not device:
        return "booted"
    r = sim("list", "devices", "available", "--json")
    try:
        data = json.loads(r.stdout).get("devices", {})
    except (ValueError, AttributeError):
        sys.exit(f"  failed: could not list simulators: {r.stderr.strip()}")
    for lst in data.values():
        for d in lst:
            if d.get("name") == device and d.get("udid"):
                return d["udid"]
    sys.exit(f"  failed: no available simulator named {device!r}")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="CleanStatusBar — 9:41 / full bars for App Store shots")
    ap.add_argument("action", choices=["on", "off"])
    ap.add_argument("--device", default="")
    a = ap.parse_args()
    t = target(a.device)
    if a.action == "on":
        r = sim("status_bar", t, "override",
                "--time", "9:41",
                "--dataNetwork", "wifi", "--wifiMode", "active", "--wifiBars", "3",
                "--cellularMode", "active", "--cellularBars", "4",
                "--batteryState", "charged", "--batteryLevel", "100")
        ok = "  ✓ status bar cleaned (9:41, full bars, 100%)"
    else:
        r = sim("status_bar", t, "clear")
        ok = "  ✓ status bar override cleared"
    if r.returncode != 0:
        sys.exit(f"  failed: {r.stderr.strip()}")
    print(ok)


if __name__ == "__main__":
    main()
