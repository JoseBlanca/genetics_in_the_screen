"""Download candidate images: cands.json {imdb: [[site, File:name], ...]} -> scratch/cand/."""
import json, hashlib
from tools import *
C = json.load(open(V5 / "scratch/cands.json"))
info_path = V5 / "scratch/cand_info.json"
info = json.load(open(info_path)) if info_path.exists() else {}
out = V5 / "scratch/cand"; out.mkdir(exist_ok=True)
for imdb, lst in C.items():
    for site, fname in lst:
        key = f"{site}|{fname}"
        if key in info and Path(info[key]["path"]).exists():
            continue
        fi = file_info(site, fname)
        if not fi:
            print("MISSING", key); continue
        name, w, h, thumb, url, desc = fi
        raw = download(thumb)
        p = out / (hashlib.md5(key.encode()).hexdigest()[:10] + ".img")
        p.write_bytes(raw)
        info[key] = {"path": str(p), "w": w, "h": h, "thumb": thumb, "url": url, "desc": desc}
        json.dump(info, open(info_path, "w"), indent=1, ensure_ascii=False)
        print("ok", key, w, h)
