"""For given IMDb ids, list every portrait image (ratio<=0.85) on their articles in many languages."""
import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import qid, entity, page_files
LANGS = ["ru", "it", "uk", "he", "fa", "ar", "ja", "zh", "ko", "pt", "tr", "az", "hu", "pl", "sr", "fi", "el", "ca", "id", "vi", "th", "en", "es", "fr", "de"]
seen = set()
for imdb in sys.argv[1:]:
    for q in qid(imdb):
        e = entity(q)
        print("#####", imdb, e["label"], flush=True)
        for l in LANGS:
            if l not in e["links"]: continue
            try:
                real, pi, files = page_files(l, e["links"][l])
            except Exception as ex:
                print("  skip", l, ex); continue
            for f in files:
                if f["r"] <= 0.85 and f["w"] >= 150 and (l, f["name"]) not in seen:
                    seen.add((l, f["name"]))
                    print(f"  {l} {f['r']} {f['w']}x{f['h']} {f['name']}", flush=True)
