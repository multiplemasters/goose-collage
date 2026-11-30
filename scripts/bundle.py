"""Inline the layer images into a single self-contained dist/index.html."""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / "src" / "index.html").read_text()
for name in ("artwork.jpg", "bird.jpg", "white-cluster.jpg"):
    data = base64.b64encode((ROOT / "assets" / "images" / name).read_bytes()).decode()
    html = html.replace(f"../assets/images/{name}", f"data:image/jpeg;base64,{data}")
out = ROOT / "dist" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print("wrote", out)
