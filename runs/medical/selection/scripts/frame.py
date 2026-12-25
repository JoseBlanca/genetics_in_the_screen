"""Join the scan with IMDb: the sampling frame, and what was left out, by reason.

    uv run runs/medical/selection/scripts/frame.py

Reads cache/medical/scan/titles_*.jsonl.gz and cache/imdb/. Writes runs/medical/selection/frame.tsv.gz (one row per
subtitle file kept), dropped.tsv.gz (id, reason) and frame_counts.md.
A unit is a film, or a series: `unit` is the film's id or the series' id, so an episode carries its series.
"""

import csv
import gzip
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / "cache" / "medical" / "scan"
IMDB = ROOT / "cache" / "imdb"
OUT = ROOT / "runs" / "medical" / "selection"

NONFICTION = ("Documentary", "News", "Reality-TV", "Game-Show", "Talk-Show")
NOT_A_FILM = ("videoGame", "podcastEpisode", "podcastSeries", "musicVideo")
MIN_LINES = 100  # guessed: below this the dialogue cannot show what drives the story
EPISODE_PATH = re.compile(r"/(\d+)_(\d+)_(\d+)_(\d+)/")
COLUMNS = ("imdb", "unit", "kind", "type", "title", "series_title", "season", "episode", "year", "genres",
           "lines", "words", "member")


def read_titles() -> dict[str, dict]:
    titles = {}
    for path in sorted(CACHE.glob("titles_*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                if row["imdb"] in titles:
                    message = f"{path}: {row['imdb']} twice"
                    raise ValueError(message)
                titles[row["imdb"]] = row
    return titles


def read_imdb(name: str) -> dict[str, dict[str, str]]:
    with gzip.open(IMDB / name, "rt", encoding="utf-8") as f:
        return {r["tconst"]: r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}


def classify(row: dict, basics: dict, episodes: dict, with_episodes: set[str]) -> tuple[str, dict]:
    """The reason a file is left out ('' if kept), and its frame row."""
    imdb = row["imdb"]
    if "error" in row:
        return "damaged file", {}
    if imdb not in basics:
        return "id not in IMDb (site's internal ids, withdrawn titles)", {}
    b = basics[imdb]
    if b["titleType"] in NOT_A_FILM:
        return "video game", {}
    link = episodes.get(imdb)
    path = EPISODE_PATH.search(row["member"])
    series, season, number = "", "", ""
    if link:
        series, season, number = link["parentTconst"], link["seasonNumber"], link["episodeNumber"]
    elif path and b["titleType"] == "tvEpisode":
        series, season, number = f"tt{int(path.group(2)):07d}", path.group(3), path.group(4)
    if b["titleType"] == "tvEpisode" and not series:
        return "episode of an unknown series", {}
    parent = basics.get(series, {"genres": "", "primaryTitle": "", "isAdult": "0"})
    genres = {g for g in (b["genres"] + "," + parent["genres"]).split(",") if g and g != "\\N"}
    for g in NONFICTION:
        if g in genres:
            return f"non-fiction: {g}", {}
    if b["isAdult"] == "1" or parent["isAdult"] == "1" or "Adult" in genres:
        return "pornography (IMDb adult flag)", {}
    is_series = b["titleType"] in ("tvSeries", "tvMiniSeries")
    if is_series and imdb in with_episodes:
        return "file under a series' own id, and the series has episode files", {}
    if not genres:
        return "no genre in IMDb, so fiction cannot be told", {}
    if row["lines"] < MIN_LINES:
        return f"fewer than {MIN_LINES} lines of dialogue", {}
    kind = "series" if series or is_series else "film"
    return "", {"imdb": imdb, "unit": series or imdb, "kind": kind, "type": b["titleType"], "title": b["primaryTitle"],
                "series_title": parent["primaryTitle"] if series else "", "season": season, "episode": number,
                "year": b["startYear"] if b["startYear"] != "\\N" else "unknown",
                "genres": ",".join(sorted(genres)), "lines": row["lines"], "words": row["words"],
                "member": row["member"]}


def main() -> None:
    titles, basics, episodes = read_titles(), read_imdb("title.basics.tsv.gz"), read_imdb("title.episode.tsv.gz")
    with_episodes = {episodes[i]["parentTconst"] for i in titles if i in episodes}
    kept, dropped = [], []
    for imdb in sorted(titles):
        reason, row = classify(titles[imdb], basics, episodes, with_episodes)
        if reason:
            dropped.append((imdb, reason))
        else:
            kept.append(row)
    with gzip.open(OUT / "frame.tsv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(kept)
    with gzip.open(OUT / "dropped.tsv.gz", "wt", encoding="utf-8") as f:
        f.write("imdb\treason\n" + "".join(f"{i}\t{r}\n" for i, r in dropped))
    films = [r for r in kept if r["kind"] == "film"]
    series = {r["unit"] for r in kept if r["kind"] == "series"}
    lines = ["# Frame counts", "", f"Files in the corpus (one per IMDb id): {len(titles):,}", "", "| Left out | Files |",
             "|---|---|"]
    lines += [f"| {reason} | {n:,} |" for reason, n in Counter(r for _, r in dropped).most_common()]
    lines += [f"| **all** | {len(dropped):,} |", "",
              f"Kept: {len(kept):,} files: {len(films):,} films and {len(kept) - len(films):,} episodes "
              f"of {len(series):,} series.", "", "| Period | Films | Episodes | Series with an episode then |", "|---|---|---|---|"]

    def decade(r: dict) -> str:
        return "unknown" if r["year"] == "unknown" else "before 1930" if int(r["year"]) < 1930 else f"{r['year'][:3]}0s"
    for d in sorted({decade(r) for r in kept}, key=lambda d: (d != "before 1930", d)):
        rows = [r for r in kept if decade(r) == d]
        n_films = sum(r["kind"] == "film" for r in rows)
        lines.append(f"| {d} | {n_films:,} | {len(rows) - n_films:,} | {len({r['unit'] for r in rows if r['kind'] == 'series'}):,} |")
    (OUT / "frame_counts.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
