![CUSIS Calendar Exporter](icons/icon128.png)
# CUSIS Calendar Exporter

## Overview

The extension helps export CUSIS classes to an ICS file. It supports both Chrome and Firefox from a shared codebase.

## Build the extension

Requires Python 3.

```bash
python3 scripts/build.py
```

This creates browser-specific unpacked extensions and store-ready archives in `dist/`:

- `dist/chrome/` and `dist/cusis-calendar-exporter-<version>-chrome.zip`
- `dist/firefox/` and `dist/cusis-calendar-exporter-<version>-firefox.zip`

## Load the unpacked extension

### Chrome

1. Clone this repository and run `python3 scripts/build.py`
2. Open `chrome://extensions`, enable **Developer mode**, and click **Load unpacked**
3. Select the `dist/chrome` directory

### Firefox

1. Clone this repository and run `python3 scripts/build.py`
2. Open `about:debugging#/runtime/this-firefox`
3. Click **Load Temporary Add-on…** and select `dist/firefox/manifest.json`

Temporary add-ons are removed when Firefox restarts. For permanent installation, submit `dist/cusis-calendar-exporter-<version>-firefox.zip` to [addons.mozilla.org](https://addons.mozilla.org/developers/) for signing.
