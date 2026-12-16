"""Apply posters_v4: copy the staged posters (status new) and remove flagged logo or title-card images."""
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from PIL import Image
from update_entry import update_entry

m = json.loads(Path("agents/posters_v4/manifest.json").read_text())
ok = removed = fail = 0
for x in m:
    i = x["imdb_id"]
    img = Path(f"data/images/{i}.webp")
    try:
        if x["status"] == "new":
            src = Path(f"agents/posters_v4/staged/{i}.webp")
            w, h = Image.open(src).size
            shutil.copy2(src, img)
            update_entry(i, {"image": {"file": f"images/{i}.webp", "width": w, "height": h,
                                       "source_page": x["source_page"], "reviewed": "no"}})
            ok += 1
        elif x["status"] == "none" and x["what"].startswith("current image flagged") and img.exists():
            update_entry(i, {"image": "pending"})
            img.unlink()
            removed += 1
    except Exception as e:
        fail += 1
        print("FAIL", i, e)
print("applied", ok, "removed", removed, "failed", fail)
