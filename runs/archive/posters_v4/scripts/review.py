import json, sys
from PIL import Image, ImageDraw, ImageFont
from tools import V4, ROOT
man = [m for m in json.load(open(V4 / "manifest.json")) if m["status"] == "new"]
CW, CH, LH, PAIRS = 150, 225, 30, 5
font = ImageFont.load_default(11)
rows = (len(man) + PAIRS - 1) // PAIRS
W = PAIRS * (2 * CW + 16)
sheet = Image.new("RGB", (W, rows * (CH + LH)), "#666"); dr = ImageDraw.Draw(sheet)
def put(im, x, y):
    im = im.convert("RGB"); im.thumbnail((CW - 4, CH - 4))
    sheet.paste(im, (x + (CW - im.width) // 2, y + (CH - im.height) // 2))
for k, m in enumerate(man):
    r, c = divmod(k, PAIRS)
    x, y = c * (2 * CW + 16), r * (CH + LH)
    old = ROOT / "data/images" / f"{m['imdb_id']}.webp"
    if old.exists() and "pending" not in m["note"][-20:]:
        put(Image.open(old), x, y)
    else:
        dr.text((x + 40, y + 100), "(pending)", fill="white", font=font)
    put(Image.open(V4 / "staged" / f"{m['imdb_id']}.webp"), x + CW, y)
    dr.text((x + 3, y + CH), f"{k} {m['imdb_id']}  old | new", fill="yellow", font=font)
    dr.text((x + 3, y + CH + 14), m["title"][:44], fill="white", font=font)
sheet.save(V4 / "review.png")
# split copies for viewing
for i in range(0, rows, 6):
    sheet.crop((0, i * (CH + LH), W, min(rows, i + 6) * (CH + LH))).save(V4 / f"scratch/review_{i//6}.png")
print(len(man), sheet.size)
