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
    return subprocess.run(["xcrun", "simctl", *args], capture_output=True, text=True)


def target(device: str) -> str:
    if not device:
        return "booted"
    data = json.loads(sim("list", "devices", "available", "--json").stdout).get("devices", {})
    for lst in data.values():
        for d in lst:
            if d.get("name") == device:
                return d.get("udid")
    return "booted"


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
        print("  ✓ status bar cleaned (9:41, full bars, 100%)" if r.returncode == 0
              else f"  failed: {r.stderr.strip()}")
    else:
        sim("status_bar", t, "clear")
        print("  ✓ status bar override cleared")


if __name__ == "__main__":
    main()
