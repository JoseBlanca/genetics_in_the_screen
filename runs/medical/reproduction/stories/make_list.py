"""List the works to code: the films and episodes of run_c, and the story drawn of each series, with its own date.

    uv run runs/medical/reproduction/stories/make_list.py

Reads `drawn.json`, run_c's works.json and the IMDb tables in `cache/imdb`; writes `list.json` and prints the periods.
A story in one episode is that episode; a longer one is dated by its first episode with a year.
"""

import csv
import gzip
import json
from collections import Counter
from collections.abc import Set as AbstractSet
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
IMDB = ROOT / "cache/imdb"
OUT_BY_RULING = {"tt0008825"}  # Sacrifice (the curator, 2026-12-29)
# Picket Fences: the evidence of run_c is of "Cross Examination", but was filed under the next episode, "Strangers",
# because the two subtitle files of OPUS are swapped (found on 29 December 2026)
RIGHT_EPISODE = {"tt0674723": "tt0674678"}
PERIODS = ((1978, "before 1978"), (1990, "1978-1989"), (2010, "1990-2009"), (9999, "2010 on"))


def read_rows(name: str, wanted: AbstractSet[str]) -> dict[str, dict[str, str]]:
    """The rows of the wanted titles, by id; only their lines are parsed, since the tables have millions."""
    with gzip.open(IMDB / name, "rt", encoding="utf-8") as file:
        header = next(file)
        lines = [line for line in file if line[: line.index("\t")] in wanted]
    rows = csv.DictReader([header, *lines], delimiter="\t", quoting=csv.QUOTE_NONE)
    return {row["tconst"]: row for row in rows}


def get_period(year: int) -> str:
    return next(name for end, name in PERIODS if year < end)


def main() -> None:
    draw = json.loads((HERE / "drawn.json").read_text(encoding="utf-8"))
    works = json.loads((ROOT / "runs/shared/run_c/works.json").read_text(encoding="utf-8"))["works"]
    for d in draw["drawn"]:
        d["episodes"] = [RIGHT_EPISODE.get(e, e) for e in d["episodes"]]
    wanted = {e for d in draw["drawn"] for e in d["episodes"]}
    with ProcessPoolExecutor(max_workers=2) as pool:
        titles = pool.submit(read_rows, "title.basics.tsv.gz", wanted)
        episodes = pool.submit(read_rows, "title.episode.tsv.gz", wanted)
        basics, parents = titles.result(), episodes.result()
    rows = [
        {
            "imdb_id": w["imdb_id"],
            "title": w["title"],
            "type": w["type"],
            "year": w["year"],
            "series": "not_applicable",
            "episodes": [],
            "date": "as listed",
        }
        for w in works
        if w["type"] != "series" and w["imdb_id"] not in OUT_BY_RULING
    ]
    for d in draw["drawn"]:
        wrong = [e for e in d["episodes"] if e in parents and parents[e]["parentTconst"] != d["imdb_id"]]
        if wrong:
            print("not an episode of its series:", d["title"], wrong)
        years = {
            e: int(basics[e]["startYear"])
            for e in d["episodes"]
            if e in basics and basics[e]["startYear"].isdigit()
        }
        one = len(d["episodes"]) == 1 and len(d["rows"]) == 1
        rows.append(
            {
                "imdb_id": d["episodes"][0] if one else d["imdb_id"],
                "title": f"{d['title']}: {basics[d['episodes'][0]]['primaryTitle']}"
                if one and d["episodes"][0] in basics
                else d["title"],
                "type": "episode" if one else "story",
                "year": min(years.values()) if years else d["year"],
                "series": d["imdb_id"],
                "episodes": d["episodes"],
                "date": "first episode" if years else "NO EPISODE YEAR: the series' year in the list",
                "listed_year": d["year"],
                "where": d["where"],
                "what": d["what"],
            }
        )
    (HERE / "list.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(rows), Counter(r["type"] for r in rows), "different ids:", len({r["imdb_id"] for r in rows}))
    print(Counter(get_period(r["year"]) for r in rows))
    for r in rows:
        if r["series"] != "not_applicable" and (
            get_period(r["year"]) != get_period(r["listed_year"]) or "NO" in r["date"]
        ):
            print(r["title"], r["listed_year"], "->", r["year"], r["date"], r["where"][0][:60])


if __name__ == "__main__":
    main()
