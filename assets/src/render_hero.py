"""Render hero.html to the README's hero, assets/hero-{dark,light}.png.

    uv run --with playwright python assets/src/render_hero.py

Uses Google Chrome ($CHROME, else macOS's path) and needs the network for the fonts. Not a test.
"""

import os
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME)
    for theme in ("dark", "light"):
        page = browser.new_page(viewport={"width": 1200, "height": 600}, device_scale_factor=2)
        page.goto(f"{(HERE / 'hero.html').as_uri()}?theme={theme}", wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=HERE.parent / f"hero-{theme}.png")
        page.close()
    browser.close()
