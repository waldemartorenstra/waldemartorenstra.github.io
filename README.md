# waldemartorenstra.nl

One-page placeholder for Waldemar Torenstra: seven expressions as ASCII
embroidery on white. It holds one face, flicks through them all, then lands on
the next. Visitors who ask for reduced motion get one still face.
Plain HTML and CSS plus a few lines of script, no build step.

- `index.html`: the page, including every face as real text; `HOLD` and `FLICK` set the timing
- `faces/`: one colour pixel per character, generated
- `og.jpg`: preview image for shared links; keep face and name inside the middle square, apps crop to it. After changing it, raise `?v=` in `index.html` (`og.png` is the same picture; old cached previews still point to it, so keep it)
- `tools/*.jpg`: the embroidered portraits (AI-generated from photos), shown in name order
- `tools/ascii.py`: rebuilds everything from those: `python3 tools/ascii.py`

Preview: open `index.html` in a browser.

Domain and DNS are at Flexwebhosting. Leave the MX, TXT and wildcard (`*`)
records alone: `mail.waldemartorenstra.nl` only resolves through the wildcard.

## Adding or changing a face

1. Have an image model redraw a photo as embroidery, 1536 x 1024, with an existing
   `tools/*.jpg` as the second reference image. The prompt that worked:
   "Redraw the man in the first image as a machine-embroidered portrait, in exactly the
   thread technique, stitch size, colours, contrast, scale and framing of the second image,
   which shows the same man. The face, head angle and expression come from the first image.
   Plain dark charcoal crew-neck sweatshirt, no print, no text. Eyes at the same height,
   face centred, whole hair in frame, shoulders off the bottom edge. Flat pure white background."
2. Save it as `tools/<number>-<name>.jpg`; the number sets the order.
3. Run `python3 tools/ascii.py`, and `python3 tools/share-image.py` if the first face changed.

## Publishing

A push to `main` goes live on GitHub Pages within a minute or two. `CNAME` ties the
site to the domain, so leave it in place.
