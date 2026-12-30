"""Word screen of all 107 MT-A1 entries for makers who want somebody dead or dying back, or a child. Finds candidates to
read; it decides nothing. Writes screen_hits.csv (entry, original group, words found).
Run: uv run runs/explore/moral_resolution_figure/screen.py"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
WORDS = {"dead": r"\bdead\b|\bdied\b|decease|\blate (?:wife|husband|son|daughter)|bring\w* back|brought back|reviv|resurrect|reborn|grie[fv]|bereav|\blost (?:son|daughter|wife|child|brother|sister)",
         "dying": r"\bdying\b|terminal|only way .{0,30}surviv|save (?:his|her|their|\w+'s) (?:life|son|daughter|wife|mother|father)|fatal|cancer|leuk",
         "child": r"\bto have (?:a|his|her|their)\b.{0,20}(?:child|son|baby)|infertil|steril|childless|pregnan|embryo|surrogate|wanted .{0,10}(?:son|child)|\bbirth"}
rows = []
for r in csv.DictReader((ROOT / "runs/explore/moral_resolutions/entries.csv").open(encoding="utf-8")):
    if r["code"] != "MT-A1":
        continue
    i, n = r["entry"].split("#")
    e = json.loads((ROOT / f"works/codings/{i}/conflicts.json").read_text(encoding="utf-8"))["entries"][int(n)]
    f = json.loads((ROOT / f"works/codings/{i}/facts.json").read_text(encoding="utf-8"))
    orders = set(e["evidence"]["actions"]) | {a for p in e["poles"] for a in p["acts"]}
    text = " ".join([r["conflict"], *(p["at_stake"] for p in e["poles"]), *(a["evidence"] for a in f["actions"] if a["order"] in orders), *e["evidence"]["dossier"]])
    if r["type"] != "series":
        text += " " + f["central_conflict"]
    hits = {k: sorted({m.group(0).lower() for m in re.finditer(p, text, re.I)}) for k, p in WORDS.items()}
    rows.append({"entry": r["entry"], "group": r["ground"], "resolution": r["resolution"], **{k: "|".join(v) for k, v in hits.items()}})
with (HERE / "screen_hits.csv").open("w", encoding="utf-8", newline="") as out:
    w = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), {k: sum(bool(r[k]) for r in rows if r["group"] != "child_or_love") for k in WORDS})
