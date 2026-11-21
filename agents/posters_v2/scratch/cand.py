"""Download candidates for viewing: uv run cand.py SHEET.png site:File_name ... (saved to scratch/cand/)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from wp import fileinfo, download, save_webp, PV
out = sys.argv[1]; items = sys.argv[2:]
cd = PV / "scratch" / "cand"; ims = []
for k, it in enumerate(items):
    site, name = it.split(":", 1)
    try:
        fi = fileinfo(site, name); raw = download(fi["thumb"])
        p = cd / f"{k:02d}.webp"; save_webp(raw, p); ims.append((it, fi, Image.open(p)))
    except Exception as ex:
        print("FAIL", it, ex)
cols = 6; W, H = 230, 345
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 30)), "white"); d = ImageDraw.Draw(sheet)
for k, (it, fi, im) in enumerate(ims):
    im.thumbnail((W - 6, H - 6)); x, y = (k % cols) * W, (k // cols) * (H + 30)
    sheet.paste(im, (x + 3, y + 3)); d.text((x + 3, y + H), f"{k} {it[:34]}", fill="black"); d.text((x + 3, y + H + 12), f"{fi['w']}x{fi['h']}", fill="black")
    print(k, it, fi["w"], fi["h"], fi["page"])
sheet.save(out)
