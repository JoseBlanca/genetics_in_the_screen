"""Contact sheets of current images for review."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[3]
V4 = ROOT / "agents/posters_v4"
d = json.load(open(V4 / "input.json"))
items = [x for x in d if x["image"] != "pending"]
CW, CH, LH, COLS, ROWS = 170, 255, 34, 8, 4
font = ImageFont.load_default(11)
per = COLS * ROWS
out = V4 / "scratch/sheets"; out.mkdir(parents=True, exist_ok=True)
for s in range(0, len(items), per):
    sheet = Image.new("RGB", (COLS * CW, ROWS * (CH + LH)), "#888")
    dr = ImageDraw.Draw(sheet)
    for k, x in enumerate(items[s:s + per]):
        r, c = divmod(k, COLS)
        im = Image.open(ROOT / "data" / x["image"]["file"]).convert("RGB")
        im.thumbnail((CW - 6, CH - 6))
        ox, oy = c * CW + (CW - im.width) // 2, r * (CH + LH) + (CH - im.height) // 2
        sheet.paste(im, (ox, oy))
        w, h = im.size
        if abs(w / h - 2 / 3) > 0.06:  # draw 2:3 crop
            if w / h > 2 / 3:
                cw = h * 2 / 3; x0 = ox + (w - cw) / 2
                dr.rectangle([x0, oy, x0 + cw, oy + h - 1], outline="red", width=2)
            else:
                ch = w * 1.5; y0 = oy + (h - ch) / 2
                dr.rectangle([ox, y0, ox + w - 1, y0 + ch], outline="red", width=2)
        ty = r * (CH + LH) + CH
        dr.text((c * CW + 3, ty), f"{s+k} {x['imdb_id']}", fill="yellow", font=font)
        dr.text((c * CW + 3, ty + 14), x["title"][:26], fill="white", font=font)
    sheet.save(out / f"sheet{s // per:02d}.png")
print(len(items))
