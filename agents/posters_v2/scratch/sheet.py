"""Contact sheet of staged images: uv run sheet.py OUT.png ID..."""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw
PV = Path(__file__).resolve().parents[1]
out, ids = sys.argv[1], sys.argv[2:]
cols = 6; W, H = 230, 345
rows = (len(ids) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 20)), "white")
d = ImageDraw.Draw(sheet)
for k, i in enumerate(ids):
    im = Image.open(PV / "staged" / f"{i}.webp"); im.thumbnail((W - 6, H - 6))
    x, y = (k % cols) * W, (k // cols) * (H + 20)
    sheet.paste(im, (x + 3, y + 3)); d.text((x + 3, y + H), i, fill="black")
sheet.save(out)
