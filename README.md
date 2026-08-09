<h1 align="center">CleanStatusBar</h1>

<p align="center">Overrides a booted simulator's status bar to the App Store-clean look (9:41, full bars, 100% battery) so…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Overrides a booted simulator's status bar to the App Store-clean look (9:41, full bars, 100% battery) so screenshots pass review. Wraps `xcrun simctl status_bar`. Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="CleanStatusBar screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/CleanStatusBar.git
cd CleanStatusBar
```

## Usage

```bash
python3 clean_status_bar.py on  [--device "iPhone 17 Pro"]   # apply clean override
python3 clean_status_bar.py off [--device …]                  # clear override
python3 clean_status_bar.py --about
```

## Requirements

- Xcode command-line tools (`xcrun simctl`)
- Xcode command-line tools (`xcrun`)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**CleanStatusBar** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
