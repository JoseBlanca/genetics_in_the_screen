import json, sys, pathlib
d = pathlib.Path(__file__).parent
b = json.loads(pathlib.Path(sys.argv[1]).read_text())
for name in ("texts_patch", "evaluation"):
    p = d / f"{name}.json"
    cur = json.loads(p.read_text()) if p.exists() else {}
    for k, v in b[name].items():
        if name == "texts_patch":
            v = {f: {"text": t, "origin": "ai", "reviewed": "no", "sources": b["src"][k]} if f != "title.en" else t for f, t in v.items()}
        else:
            v.setdefault("sources", b["src"][k])
            if "practitioners" in v:
                v.setdefault("amendments", [])
        cur[k] = v
    p.write_text(json.dumps(cur, ensure_ascii=False, indent=1))
    print(name, len(cur))
