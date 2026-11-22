import json, sys
from PIL import Image, ImageDraw, ImageFont
from tools import V5
info = json.load(open(V5 / "scratch/cand_info.json"))
keys = sys.argv[2].split(";")
ims = []
for k in keys:
    im = Image.open(info[k]["path"]).convert("RGB")
    ims.append((k, im))
W = 3; cw = 460; ch = 380
sheet = Image.new("RGB", (W*cw, ((len(ims)+W-1)//W)*(ch+20)), "#777"); dr = ImageDraw.Draw(sheet)
for n, (k, im) in enumerate(ims):
    r, c = divmod(n, W)
    t = im.copy(); t.thumbnail((cw-10, ch-10))
    sheet.paste(t, (c*cw, r*(ch+20)))
    s = t.width / im.width
    # grid lines every 10% for crop decision
    for g in range(1, 10):
        x = c*cw + int(t.width*g/10); dr.line([x, r*(ch+20), x, r*(ch+20)+t.height], fill=(255,255,0), width=1)
    dr.text((c*cw+3, r*(ch+20)+ch), f"{n} {k[:40]} {im.size}", fill="white", font=ImageFont.load_default(12))
sheet.save(V5 / f"scratch/show_{sys.argv[1]}.png")
