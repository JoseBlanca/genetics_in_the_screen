"""Copy the staged posters into data/images and update each entry's image field."""
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from PIL import Image
from update_entry import update_entry

ROOT = Path(".")
m = json.loads((ROOT / "agents/posters_v3/manifest.json").read_text())
ok = fail = 0
for x in m:
    if x["status"] != "new":
        continue
    i = x["imdb_id"]
    src = ROOT / f"agents/posters_v3/staged/{i}.webp"
    w, h = Image.open(src).size
    shutil.copy2(src, ROOT / f"data/images/{i}.webp")
    try:
        update_entry(i, {"image": {"file": f"images/{i}.webp", "width": w, "height": h,
                                   "source_page": x["source_page"], "reviewed": "no"}})
        ok += 1
    except Exception as e:
        fail += 1
        print("FAIL", i, e)
print("applied", ok, "failed", fail)
