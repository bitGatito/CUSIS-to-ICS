#!/usr/bin/env python3
"""Build unpacked Chrome and Firefox versions of the extension in dist/."""

import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BROWSERS = ("chrome", "firefox")

SHARED_FILES = (
    "background.js",
    "popup.html",
    "popup.js",
    "scripts/content.js",
)
SHARED_DIRS = ("icons",)

# Embedded files in the extension package should not be executable.
EXECUTABLE_BITS = 0o111


def copy_item(source: Path, destination: Path) -> None:
    if source.is_dir():
        shutil.copytree(source, destination)
    else:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def build_browser(browser: str) -> tuple[Path, Path]:
    manifest_path = ROOT / f"manifest.{browser}.json"
    with manifest_path.open(encoding="utf-8") as manifest_file:
        manifest = json.load(manifest_file)

    output_dir = DIST / browser
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    for relative_path in SHARED_FILES:
        copy_item(ROOT / relative_path, output_dir / relative_path)
    for relative_path in SHARED_DIRS:
        copy_item(ROOT / relative_path, output_dir / relative_path)

    copy_item(manifest_path, output_dir / "manifest.json")

    for path in output_dir.rglob("*"):
        if path.is_file():
            path.chmod(path.stat().st_mode & ~EXECUTABLE_BITS)

    version = manifest["version"]
    archive_path = DIST / f"cusis-calendar-exporter-{version}-{browser}.zip"
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(output_dir.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(output_dir).as_posix())

    return output_dir, archive_path


def main() -> None:
    DIST.mkdir(exist_ok=True)
    for browser in BROWSERS:
        output_dir, archive_path = build_browser(browser)
        print(f"{browser}: {output_dir.relative_to(ROOT)} -> {archive_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
