#!/usr/bin/env python3
"""Build a model's PDF guide: python3 tools/build-guide.py hifi-control-board

Turns models/<name>/guides/source/guide.html into models/<name>/guides/<name>-guide.pdf.
Needs Google Chrome or Chromium. The shared styling is models/_template/guides/guide.css.
"""
import pathlib, shutil, subprocess, sys

name = sys.argv[1]
guides = pathlib.Path(__file__).resolve().parent.parent / "models" / name / "guides"
mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
chrome = next((c for c in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", mac)) if c), None)
if not chrome:
    sys.exit("Google Chrome or Chromium was not found.")
out = guides / f"{name}-guide.pdf"
subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files", f"--print-to-pdf={out}",
                (guides / "source" / "guide.html").as_uri()], check=True, capture_output=True)
print(out)
