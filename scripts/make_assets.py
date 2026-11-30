"""Crop and resize the source photo into the three layer images."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "source" / "IMG_4215.jpeg"
OUT = ROOT / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

# Fractions of the cropped artwork; must match the .crop rules in src/index.html
BIRD = (0.12, 0.18, 0.92, 0.82)
WHITE = (0.06, 0.10, 0.62, 0.55)

def crop_frac(im, box):
    w, h = im.size
    return im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))

def save(im, name, width):
    w, h = im.size
    im.resize((width, int(h * width / w))).save(OUT / name, quality=80)

photo = Image.open(SRC)
# Trim frame glare: region measured on a 672px-wide preview, scaled x4
art = photo.crop((40, 40, 2660, 3540))
save(art, "artwork.jpg", 1400)
save(crop_frac(art, BIRD), "bird.jpg", 950)
save(crop_frac(art, WHITE), "white-cluster.jpg", 800)
print("wrote", sorted(p.name for p in OUT.iterdir()))
