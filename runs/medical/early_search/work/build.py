"""Scratch: records*.tsv + the IMDb rows -> ../found.json. Stops on any id the table does not have.
Columns, tab separated: id (or unknown:Title:Original:Year:Type), country, technique, role, certainty,
what happens, sources read (space separated), sources seen only as a search excerpt, search that led to it, note."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROLES = set(["drives the story", "secondary strand", "only mentioned", "unclear"])
rows = []
for path in sorted(HERE.glob("records*.tsv")):
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if line.strip() and not line.startswith("#"):
            c = line.rstrip("\n").split("\t")
            if len(c) != 10 or c[3] not in ROLES or c[4] not in ("high", "medium", "low") or "" in c:
                sys.exit("bad row " + path.name + ":" + str(n) + " " + str(len(c)) + " " + str(c[:5]))
            rows.append(c)
ids = set(c[0] for c in rows)
if len(ids) != len(rows):
    sys.exit("duplicate ids: " + str([c[0] for c in rows if [r[0] for r in rows].count(c[0]) > 1]))
info, episodes = dict(), dict()
with open(HERE / "pre1990.tsv", encoding="utf-8") as f:
    for line in f:
        c = line.split("\t")
        if c[0] in ids:
            info[c[0]] = c
with open(HERE / "episodes_pre1990.tsv", encoding="utf-8") as f:
    for line in f:
        c = line.rstrip("\n").split("\t")
        if c[0] in ids:
            episodes[c[0]] = c
found = []
for c in rows:
    if c[0].startswith("unknown:"):
        _, title, original, year, kind = c[0].split(":")
        imdb_id, series, episode = "unknown", "not applicable", "not applicable"
    else:
        if c[0] not in info:
            sys.exit("not in the IMDb table before 1990: " + c[0])
        b = info[c[0]]
        imdb_id, kind, title, original, year = b[0], b[1], b[2], b[3], b[5]
        e = episodes.get(imdb_id)
        series = e[6] + " (" + e[1] + ")" if e else "not applicable"
        episode = "S" + e[2] + "E" + e[3] if e and e[2].isdigit() else ("unknown" if e else "not applicable")
    found.append(dict(
        imdb_id=imdb_id, title=title, original_title=original, year=int(year) if year.isdigit() else year,
        type=kind, series=series, episode=episode, country=c[1], technique=c[2], role_in_story=c[3],
        certainty=c[4], what_happens=c[5], sources_read=[] if c[6] == "none" else c[6].split(),
        sources_seen_only_as_search_excerpt=[] if c[7] == "none" else c[7].split(),
        search_that_led_to_it=c[8], note=c[9]))
found.sort(key=lambda r: (r["year"] if isinstance(r["year"], int) else 9999, r["title"]))
(HERE.parent / "found.json").write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(found), "records")
if "-v" in sys.argv:
    for r in found:
        print(r["imdb_id"], r["year"], r["type"], r["title"], "/", r["original_title"], "|", r["series"], r["episode"],
              "|", r["country"], "|", r["role_in_story"], "|", r["certainty"])
