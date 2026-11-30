# goose collage

Interactive parallax version of a cut-paper collage. The artwork is split into
depth layers (base photo, white leaf cluster, speckled bird, foreground marks)
that shift independently on mouse move, scroll, and device tilt. Shapes lift on hover.

## Structure

```
goose collage/
├── src/index.html            page, styles, parallax engine
├── scripts/make_assets.py    crops + resizes the source photo into layer images
├── scripts/bundle.py         inlines images into one self-contained dist/index.html
├── assets/source/            put the original photo here (IMG_4215.jpeg, not committed)
├── assets/images/            generated layer images (not committed)
├── dist/                     generated single-file build (not committed)
└── docs/
```

## Build

1. Copy the original photo to `assets/source/IMG_4215.jpeg`
2. `python3 scripts/make_assets.py`
3. Open `src/index.html` in a browser, or run `python3 scripts/bundle.py` for `dist/index.html`

Requires Python 3 and Pillow (`pip install pillow`).
