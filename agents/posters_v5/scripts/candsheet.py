import json, sys
from PIL import Image, ImageDraw, ImageFont
from tools import *
C = json.load(open(V5 / "scratch/cands.json")); info = json.load(open(V5 / "scratch/cand_info.json"))
ids = sys.argv[2].split(",") if len(sys.argv) > 2 else list(C)
cells = [(i, s, f) for i in ids for s, f in C[i]]
CW, CH, LH, COLS = 200, 300, 30, 7
rows = (len(cells) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS*CW, rows*(CH+LH)), "#777"); dr = ImageDraw.Draw(sheet); font = ImageFont.load_default(11)
for k, (i, s, f) in enumerate(cells):
    r, c = divmod(k, COLS)
    key = f"{s}|{f}"
    if key in info:
        im = Image.open(info[key]["path"]).convert("RGB"); im.thumbnail((CW-6, CH-6))
        sheet.paste(im, (c*CW+(CW-im.width)//2, r*(CH+LH)+(CH-im.height)//2))
        dim = f"{info[key]['w']}x{info[key]['h']}"
    else: dim = "?"
    dr.text((c*CW+3, r*(CH+LH)+CH), f"{k} {i} {s} {dim}", fill="yellow", font=font)
    dr.text((c*CW+3, r*(CH+LH)+CH+14), f[5:35], fill="white", font=font)
sheet.save(V5 / f"scratch/cand_{sys.argv[1]}.png")
