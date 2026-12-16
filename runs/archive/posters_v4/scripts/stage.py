import io, json
from PIL import Image
from tools import *
from decisions import D, KEEP, NONE
info = json.load(open(V4 / "scratch/cand_info.json"))
inp = {x["imdb_id"]: x for x in json.load(open(V4 / "input.json"))}
staged = V4 / "staged"; staged.mkdir(exist_ok=True)
man = []
for imdb, x in inp.items():
    cur = x["image"]
    cur_page = cur["source_page"] if cur != "pending" else "pending"
    if imdb in D:
        site, f, cx, what, note = D[imdb]
        key = f"{site}|{f}"
        if key not in info:
            fi = file_info(site, f); name, w, h, thumb, url, desc = fi
            p = V4 / "scratch/cand" / (f.replace("/", "_")[5:] + ".img"); p.write_bytes(download(thumb))
            info[key] = {"path": str(p), "w": w, "h": h, "thumb": thumb, "url": url, "desc": desc}
            json.dump(info, open(V4 / "scratch/cand_info.json", "w"), indent=1, ensure_ascii=False)
        raw = open(info[key]["path"], "rb").read()
        if cx is not None:
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            W, H = im.size
            if W / H > 2 / 3:
                cw = round(H * 2 / 3); x0 = min(max(round(cx * W - cw / 2), 0), W - cw)
                im = im.crop((x0, 0, x0 + cw, H))
            b = io.BytesIO(); im.save(b, "PNG"); raw = b.getvalue()
        w, h = save_webp(raw, staged / f"{imdb}.webp")
        man.append({"imdb_id": imdb, "title": x["title"], "status": "new", "source_page": info[key]["desc"],
                    "image_url": info[key]["url"], "width": w, "height": h, "what": what,
                    "note": ((note + " ") if note else "") + f"Previous: {cur_page}."})
    elif imdb in NONE:
        man.append({"imdb_id": imdb, "title": x["title"], "status": "none", "source_page": cur_page,
                    "what": "pending" if cur == "pending" else "current image flagged (logo/title card/non-poster)", "note": NONE[imdb]})
    else:
        man.append({"imdb_id": imdb, "title": x["title"], "status": "keep", "source_page": cur_page,
                    "what": "current image reviewed: poster or cover art" if imdb not in KEEP else "current image kept, with reservations",
                    "note": KEEP.get(imdb, "")})
json.dump(man, open(V4 / "manifest.json", "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(m["status"] for m in man))
