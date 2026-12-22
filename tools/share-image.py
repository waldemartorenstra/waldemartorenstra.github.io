#!/usr/bin/env python3
"""Rebuild og.jpg and og.png from index.html: first face centred, name underneath.

Run: python3 tools/share-image.py     (needs pillow and Google Chrome on macOS)
Then raise ?v= on og:image in index.html, so apps fetch the new picture.
"""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FACE = 0  # 0 = first face
# apps crop to the middle 630x630, so face and name must stay inside it
CSS = """
  :root { --w: 873px !important; }
  body { display: block !important; overflow: hidden; }
  main { position: absolute; top: 4px; left: 193px; }
  address { display: none; }
  header { top: 562px !important; left: 0 !important; width: 1200px; text-align: center; }
  h1 { font-size: 52px !important; white-space: nowrap; }
  h1 span { display: inline !important; }
</style>"""

page = (ROOT / "index.html").read_text()
play = "addEventListener('load', play)"
assert play in page, "index.html: animation start not found"
page = page.replace("url(faces/", f"url({ROOT.as_uri()}/faces/").replace(play, f"show({FACE})").replace("</style>", CSS)
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    (tmp / "og.html").write_text(page)
    subprocess.run([CHROME, "--headless=new", f"--user-data-dir={tmp}/profile", "--hide-scrollbars", "--window-size=1200,630",
                    f"--screenshot={tmp}/og.png", (tmp / "og.html").as_uri()], capture_output=True, timeout=60, check=True)
    im = Image.open(tmp / "og.png").convert("RGB")
assert im.size == (1200, 630)
im.save(ROOT / "og.jpg", quality=90, optimize=True, progressive=True)
im.quantize(128).save(ROOT / "og.png", optimize=True)
print("og.jpg and og.png rebuilt")
