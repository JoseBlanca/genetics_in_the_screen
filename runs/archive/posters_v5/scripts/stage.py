"""Stage chosen posters and write manifest.json (v4 format)."""
import io, json
from PIL import Image, ImageChops
from tools import *
info = json.load(open(V5 / "scratch/cand_info.json"))
TITLES = {"tt0629187": "Born Bad", "tt0629670": "Identity", "tt5902028": "Genes", "tt1376282": "Unloved",
          "tt0708514": "Cardassians", "tt0708611": "The Abandoned", "tt0708779": "Suddenly Human",
          "tt0779668": "Lisa the Simpson", "tt1242460": "We Need to Talk About Kevin"}
# imdb: (site, file, crop: None | "trim" | centre x fraction, what, note)
D = {
 "tt0629187": ("sr", "Датотека:Law & Order Season 4.jpg", None, "Law & Order season 4 DVD cover, sr.wikipedia season article",
               "Same cover as en File:LawAndOrder_S4.jpg (267x374) but larger."),
 "tt0629670": ("en", "File:L&O SVU season 6 DVD.jpg", None, "Law & Order: SVU season 6 DVD cover, en.wikipedia episode/season article", ""),
 "tt5902028": ("en", "File:LawAndOrderSVU S18.jpg", None, "Law & Order: SVU season 18 DVD cover, en.wikipedia episode/season article", ""),
 "tt1376282": ("en", "File:Law and order uk series 1 dvd.jpg", "trim", "Law & Order: UK series 1 DVD cover, en.wikipedia series article; white margins trimmed",
               "The file is a square with white margins; trimmed to the cover (about 0.72 width/height)."),
 "tt0708514": ("en", "File:Guldukat.jpg", None, "Character still: Gul Dukat, en.wikipedia Cardassian article",
               "No episode still or DS9 season 2 cover on any Wikipedia. Dukat appears in the episode (the orphan-relocation plot is his). Alternative: Garak still en File:Elim_Garak_DS9_The_way_of_the_warrior.jpg (dark, 315x315); es File:Garak.jpg is fan art."),
 "tt0708611": ("ro", "Fișier:Jem'hadar.jpg", 0.47, "Character still: a Jem'Hadar soldier, ro.wikipedia Jem'Hadar article; cropped to 2:3",
               "The episode is about a Jem'Hadar foundling (genetically engineered soldier). No episode still or DS9 season 3 cover on any Wikipedia. Alternative: Odo stills (en File:Odo.jpg)."),
 "tt0708779": ("pt", "Ficheiro:Suddenly Human - Star Trek The Next Generation.png", 0.43, "Episode still: Endar embracing Jono, Picard behind, pt.wikipedia episode infobox; cropped to 2:3",
               "Alternative: TNG season 4 Blu-ray cover (en File:Star_Trek_TNG_S4_Blu_Ray.jpg, delta logo only)."),
 "tt0779668": ("en", "File:The Simpsons season 9.jpg", None, "The Simpsons season 9 DVD cover (Lisa), en.wikipedia season article",
               "Alternatives: episode still en File:Lisa_the_Simpson.jpeg (320x240, landscape); collector's Lisa-head box en File:Simpsons_s9_-_Lisa.jpg."),
 "tt1242460": ("fi", "Tiedosto:We Need to Talk About Kevin 2011 poster.jpg", None, "Theatrical poster (US), fi.wikipedia film article",
               "Replaces the landscape green title-card image. Alternatives: ko poster (Swinton and Miller faces, 250x356), sr/az festival poster."),
}
NONE = {}
staged = V5 / "staged"; staged.mkdir(exist_ok=True)
man = []
for imdb, title in TITLES.items():
    cur = json.load(open(ROOT / f"data/titles/{imdb}.json"))["image"]
    cur_page = cur["source_page"] if cur != "pending" else "pending"
    if imdb in NONE:
        man.append({"imdb_id": imdb, "title": title, "status": "none", "source_page": cur_page,
                    "what": "no better image than the current one", "note": NONE[imdb]}); continue
    site, f, cx, what, note = D[imdb]
    key = f"{site}|{f}"
    im = Image.open(info[key]["path"]).convert("RGB")
    W, H = im.size
    if cx == "trim":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 20 else 0)
        im = im.crop(diff.getbbox())
    elif cx is not None and W / H > 2 / 3:
        cw = round(H * 2 / 3); x0 = min(max(round(cx * W - cw / 2), 0), W - cw)
        im = im.crop((x0, 0, x0 + cw, H))
    b = io.BytesIO(); im.save(b, "PNG")
    w, h = save_webp(b.getvalue(), staged / f"{imdb}.webp")
    man.append({"imdb_id": imdb, "title": title, "status": "new", "source_page": info[key]["desc"],
                "image_url": info[key]["url"], "width": w, "height": h, "what": what,
                "note": ((note + " ") if note else "") + f"Previous: {cur_page}."})
json.dump(man, open(V5 / "manifest.json", "w"), indent=1, ensure_ascii=False)
for m in man: print(m["imdb_id"], m["status"], m.get("width"), m.get("height"))
