#!/usr/bin/env python3
"""Render the Open Graph images (assets/og-image.png, assets/og-image-cs.png).

Layout: logo lockup (assets/logo-symbol.svg + the site's NextBlade wordmark), headline, motto, and a
real screenshot of the app's Home screen (tools/og/app-home-<lang>.png, taken from the app build with
demo data). Rendered by Google Chrome headless at 1200 x 630.

    python3 tools/build_og.py
"""
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

COPY = {
    "en": ("The operative logbook for surgeons",
           "Log a case, follow your own experience, prepare for the next operation."),
    "cs": ("Operační deník pro chirurgy",
           "Zapište výkon, sledujte vlastní zkušenost, připravte se na další operaci."),
}

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: SG; font-weight: 600; src: url({a}/fonts/space-grotesk-600.woff2); }}
@font-face {{ font-family: In; font-weight: 400; src: url({a}/fonts/inter-400.woff2); }}
@font-face {{ font-family: In; font-weight: 500; src: url({a}/fonts/inter-500.woff2); }}
html, body {{ margin: 0; width: 1200px; height: 630px; overflow: hidden; background: #0C3B35; }}
.lines {{ position: absolute; inset: 0; }}
.left {{ position: absolute; left: 80px; top: 128px; width: 640px; color: #F2F6F4; }}
.brand {{ display: flex; align-items: center; gap: 14px; font: 600 30px/1 SG; letter-spacing: -0.01em; }}
.brand img {{ width: 60px; height: 60px; margin: -6px 0; }}
h1 {{ font: 600 64px/1.12 SG; letter-spacing: -0.02em; margin: 34px 0 26px; }}
p {{ font: 400 25px/1.45 In; color: #BFD3CD; margin: 0 0 26px; }}
.motto {{ font: 500 21px/1 In; color: #8EF2CC; }}
.phone {{ position: absolute; left: 758px; top: 70px; width: 352px; height: 640px; border-radius: 52px;
          background: #10201D; padding: 11px; box-sizing: border-box; }}
.screen {{ width: 330px; height: 620px; border-radius: 42px; overflow: hidden;
           background: url({shot}) top center / 330px auto no-repeat; }}
</style></head><body>
<svg class="lines" viewBox="0 0 1200 630" fill="none" stroke="#5FC4B4">
  <path d="M640 270 C 860 220, 1060 140, 1220 20" stroke-width="1.4" opacity=".35"/>
  <path d="M700 300 C 900 250, 1080 170, 1220 90" stroke-width="1" opacity=".18"/>
</svg>
<div class="left">
  <div class="brand"><img src="{a}/logo-symbol.svg" alt="">NextBlade</div>
  <h1>{h}</h1>
  <p>{s}</p>
  <div class="motto">Every case, a little better.</div>
</div>
<div class="phone"><div class="screen"></div></div>
</body></html>"""


def main() -> None:
    a = (ROOT / "assets").as_uri()
    for lang, (h, s) in COPY.items():
        shot = (ROOT / "tools" / "og" / f"app-home-{lang}.png").as_uri()
        out = ROOT / "assets" / ("og-image.png" if lang == "en" else "og-image-cs.png")
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "og.html"
            page.write_text(TEMPLATE.format(a=a, shot=shot, h=h, s=s))
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", "--allow-file-access-from-files",
                            "--window-size=1200,630", f"--screenshot={out}", page.as_uri()],
                           check=True, capture_output=True)
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
