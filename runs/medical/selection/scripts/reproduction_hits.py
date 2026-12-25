"""The hits of the reproduction net with titles, years and types, for the agent that searches IVF works.

    uv run runs/medical/selection/scripts/reproduction_hits.py

Writes runs/medical/selection/reproduction_hits.tsv (one row per hit line; under a temporary name, then
renamed) and reproduction_titles.tsv (one row per title, most hits first). Nothing is left out: the column
`fiction` says `non-fiction` by IMDb genre, `unknown` when IMDb has no genre or no such id.
"""

import csv
import gzip
import json
from collections import defaultdict

from frame import CACHE, EPISODE_PATH, NONFICTION, OUT, read_imdb, read_titles
from nets import find_classes

HIT_COLUMNS = ("imdb", "type", "title", "year", "genres", "fiction", "series", "series_title", "season", "episode",
               "line", "n_lines", "classes", "terms", "before", "text", "after")
TITLE_COLUMNS = ("imdb", "type", "title", "year", "genres", "fiction", "series", "series_title", "season", "episode",
                 "n_lines", "n_hits", "n_strong_hits", "classes", "examples")


def write_tsv(name: str, columns: tuple[str, ...], rows: list[dict]) -> None:
    temporary = OUT / f".{name}.part"
    with open(temporary, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    temporary.rename(OUT / name)


def main() -> None:
    titles, basics, episodes = read_titles(), read_imdb("title.basics.tsv.gz"), read_imdb("title.episode.tsv.gz")
    hits = defaultdict(list)
    for path in sorted(CACHE.glob("reproduction_*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                hit = json.loads(line)
                hits[hit["imdb"]].append(hit)
    hit_rows, title_rows = [], []
    for imdb, found in sorted(hits.items()):
        b = basics.get(imdb, {"titleType": "unknown", "primaryTitle": "unknown", "startYear": "unknown", "genres": ""})
        path = EPISODE_PATH.search(titles[imdb]["member"])
        if imdb in episodes:
            link = episodes[imdb]
            series, season, number = link["parentTconst"], link["seasonNumber"], link["episodeNumber"]
        elif path:
            series, season, number = f"tt{int(path.group(2)):07d}", path.group(3), path.group(4)
        else:
            series, season, number = "", "", ""
        parent = basics.get(series, {"primaryTitle": "", "genres": ""})
        genres = sorted({g for g in (b["genres"] + "," + parent["genres"]).split(",") if g and g != "\\N"})
        fiction = "unknown" if not genres else "non-fiction" if set(genres) & set(NONFICTION) else "fiction"
        head = {"imdb": imdb, "type": b["titleType"], "title": b["primaryTitle"],
                "year": b["startYear"].replace("\\N", "unknown"), "genres": ",".join(genres), "fiction": fiction,
                "series": series, "series_title": parent["primaryTitle"], "season": season, "episode": number,
                "n_lines": titles[imdb]["lines"]}
        strong, all_classes = [], set()
        for hit in found:
            classes = find_classes("reproduction", hit["text"])
            all_classes |= set(classes)
            if set(classes) - {"weak"}:
                strong.append(hit)
            hit_rows.append(head | {"line": hit["i"], "classes": "|".join(classes),
                                    "terms": "|".join(t for terms in classes.values() for t in terms),
                                    "before": hit["before"], "text": hit["text"], "after": hit["after"]})
        title_rows.append(head | {"n_hits": len(found), "n_strong_hits": len(strong), "classes": "|".join(sorted(all_classes)),
                                  "examples": " | ".join(h["text"][:150] for h in (strong or found)[:3])})
    title_rows.sort(key=lambda r: (-r["n_strong_hits"], -r["n_hits"], r["imdb"]))
    write_tsv("reproduction_titles.tsv", TITLE_COLUMNS, title_rows)
    write_tsv("reproduction_hits.tsv", HIT_COLUMNS, hit_rows)
    n_fiction = sum(r["fiction"] == "fiction" for r in title_rows)
    n_strong = sum(r["fiction"] == "fiction" and r["n_strong_hits"] > 0 for r in title_rows)
    print(f"{len(hit_rows):,} hit lines in {len(title_rows):,} titles; fiction {n_fiction:,}, "
          f"of which {n_strong:,} with a term other than the weak ones")


if __name__ == "__main__":
    main()
