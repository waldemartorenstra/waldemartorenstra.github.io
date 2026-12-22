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
