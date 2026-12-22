#!/usr/bin/env python3
"""Turn every tools/*.jpg into an ASCII face in index.html + faces/<name>.png.

Run: python3 tools/ascii.py     (needs pillow + numpy, macOS for the Courier font)
Files show in name order. Each cell gets the glyph whose shape best matches the
stitches under it; faces/<name>.png holds one colour pixel per character.
"""
import html, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
COLS = 240            # characters per line; index.html's --cols and --rows must match
W, H = 12, 18         # sampling cell = 0.6em x 0.9em, as in the CSS
CROP_BOTTOM = 0.93    # keep the top 93%
EVEN, TONE = 0.45, 0.85  # shadow lift; higher TONE = lighter portrait
COLOUR, DYE = 1.35, 1.2   # saturation; higher DYE = darker thread
FONT = "/System/Library/Fonts/Supplemental/Courier New Bold.ttf"
GLYPHS = " .,:;'`-~=+*/\\|()<>vxzYVXKZNWM#%&"  # mostly strokes and crosses, so it reads as stitches

font = ImageFont.truetype(FONT, 20)
masks = []
for glyph in GLYPHS:
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((0, -3), glyph, font=font, fill=255)
    masks.append(np.asarray(m.filter(ImageFilter.GaussianBlur(1.6)), float).ravel() / 255)
masks = np.array(masks)
ink = masks.mean(1); masks /= ink.max(); ink = ink / ink.max()


def face(path):
    im = Image.open(path).convert("RGB")
    im = im.crop((0, 0, im.width, int(im.height * CROP_BOTTOM)))
    rows = round(COLS * W * im.height / im.width / H)
    big = im.resize((COLS * W, rows * H), Image.LANCZOS)

    def cells(a):
        return a.reshape(rows, H, COLS, W, -1).swapaxes(1, 2).reshape(rows * COLS, H * W, -1)

    grey = big.convert("L")
    lum = np.asarray(grey.filter(ImageFilter.UnsharpMask(8, 120, 0)), float) / 255
    # even out the light across the face (wide blur), so the shaded side keeps its detail
    local = np.asarray(grey.filter(ImageFilter.GaussianBlur(COLS * W / 22)), float) / 255
    dark = np.clip(0.97 - lum + EVEN * (local - 0.62) * (local < 0.62) * (lum > 0.2), 0, 1) ** TONE
    target = cells(dark)[..., 0]

    # tone first, stitch direction second
    tone = (target.mean(1)[:, None] - ink[None]) ** 2
    shape = (target**2).mean(1)[:, None] + (masks**2).mean(1)[None] - 2 * target @ masks.T / (H * W)
    pick = (tone * 6 + shape).argmin(1)

    c = cells(np.asarray(big, float)).mean(1)
    paper = c.mean(1) > 244
    mid = c.mean(1, keepdims=True)
    c = 255 * (np.clip(mid + (c - mid) * COLOUR, 0, 255) / 255) ** DYE
    pick[paper] = 0; c[paper] = 255
    Image.fromarray(c.reshape(rows, COLS, 3).astype("uint8")).save(ROOT / f"faces/{path.stem}.png", optimize=True)

    art = "\n".join("".join(r) for r in np.array(list(GLYPHS))[pick].reshape(rows, COLS))
    return f'<pre style="--thread: url(faces/{path.stem}.png)">\n{html.escape(art, quote=False)}</pre>'


faces = [face(p) for p in sorted((ROOT / "tools").glob("*.jpg"))]
page = ROOT / "index.html"
src = page.read_text()
new, n = re.subn(r"(<main[^>]*>).*?(</main>)", lambda m: "\n".join([m[1], *faces, m[2]]), src, flags=re.S)
rows = Image.open(next((ROOT / "faces").glob("*.png"))).height
assert n == 1 and f"--cols: {COLS}; --rows: {rows};" in src, "index.html: <main>, --cols or --rows out of step"
page.write_text(new)
print(len(faces), "faces")
