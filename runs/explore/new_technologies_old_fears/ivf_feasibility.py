"""What the independent sample of assisted-reproduction works can already say, without anybody reading for this question:
its size by period, IMDb genres, techniques, the evidence files. Not a coding.
Run: uv run runs/explore/new_technologies_old_fears/ivf_feasibility.py"""
import json
from pathlib import Path

import pandas as pd

ROOT, OUT = Path(__file__).resolve().parents[3], Path(__file__).parent
M = ROOT / "runs/medical/reproduction"
raw = json.loads((M / "candidates.json").read_text(encoding="utf-8"))
raw = raw if isinstance(raw, list) else next(v for v in raw.values() if isinstance(v, list))
by_id = {c["imdb_id"]: c for c in raw}
dossiers = {p.stem: len(p.read_text(encoding="utf-8").split()) for p in (ROOT / "runs/shared/run_c/dossiers").glob("*.md")}
coded = {p.name for p in (ROOT / "works/codings").iterdir()} | {p.name for p in (ROOT / "runs/shared/codings").iterdir()}
rows = []
for part, works in json.loads((M / "selected.json").read_text(encoding="utf-8")).items():
    for w in works:
        c = by_id.get(w["work"], {})
        year = int(str(w["year"])[:4])
        genres = c.get("genres") or []
        rows.append({"imdb_id": w["work"], "title": w["title"], "year": year, "part": part, "group": w["group"], "techniques": "|".join(w["techniques"]), "genres": "|".join(genres) if genres else "unknown",
                     "period": "to 1977" if year < 1978 else "1978-89" if year < 1990 else "1990-2009" if year < 2010 else "2010 on", "dossier_words": dossiers.get(w["work"], 0), "coded": w["work"] in coded})
works = pd.DataFrame(rows).sort_values(["year", "imdb_id"])
works.to_csv(OUT / "ivf_sample.csv", index=False, lineterminator="\n")
use = works[works.part != "before_1990_not_enough_known"]
out = []
for p in ("to 1977", "1978-89", "1990-2009", "2010 on"):
    g = use[use.period == p]
    known = g[g.genres != "unknown"]
    has = lambda *n, k=known: int(k.genres.map(lambda s: bool(set(s.split("|")) & set(n))).sum())  # noqa: E731
    tech = lambda *n, g=g: int(g.techniques.map(lambda s: any(x in s.lower() for x in n)).sum())  # noqa: E731
    out.append({"period": p, "works": len(g), "with_dossier": int((g.dossier_words > 0).sum()), "median_dossier_words": int(g.dossier_words[g.dossier_words > 0].median()), "coded": int(g.coded.sum()),
                "genres_known": len(known), "sci-fi or horror": has("Sci-Fi", "Horror"), "comedy": has("Comedy"), "drama": has("Drama"), "ivf": tech("ivf", "in vitro", "embryo transfer"),
                "insemination or donor": tech("inseminat", "donor", "donat", "sperm"), "artificial womb": tech("womb", "hatcher", "ectogen")})
pd.DataFrame(out).to_csv(OUT / "ivf_by_period.csv", index=False, lineterminator="\n")
pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_rows", 99, "display.max_colwidth", 60)
print(pd.DataFrame(out).to_string())
print(works[works.year < 1990][["year", "title", "genres", "techniques", "part", "dossier_words"]].to_string())
