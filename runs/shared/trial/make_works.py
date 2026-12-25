"""Write the works files of the runs, copy the dossiers that exist. What each run is: runs.md.

    uv run runs/shared/trial/make_works.py

run_a: the new trial works; run_b: genetics works coded again; run_c: the evidence of the reproduction works. The run
folders are made first by codify.py init, from the works files this script writes (`init` is called here). The reason
why a work was chosen stays in runs/shared/trial and never goes into a run. Types, series titles and episode lists
come from the IMDb dump. Stops if a run exists: it never overwrites one.
"""
import gzip
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TRIAL = ROOT / "runs/shared/trial"
DOSSIERS = ROOT / "works/dossiers"
IMDB = ROOT / "cache/imdb"
TYPES = {"tvEpisode": "episode", "tvSeries": "series", "tvMiniSeries": "series"}  # every other type is a film
SELECTED = ("before_1990", "from_1990_group_A_first_150_in_random_order", "from_1990_group_B_only")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_basics(ids):
    """{id: (type, title)} of the titles in the IMDb dump."""
    found = {}
    with gzip.open(IMDB / "title.basics.tsv.gz", "rt", encoding="utf-8") as h:
        for line in h:
            i, kind, title, _ = line.split("\t", 3)
            if i in ids:
                found[i] = (TYPES.get(kind, "film"), title)
    return found


def read_episodes(series):
    """{series id: ids of its episodes}"""
    found = {i: set() for i in series}
    with gzip.open(IMDB / "title.episode.tsv.gz", "rt", encoding="utf-8") as h:
        for line in h:
            i, parent, _ = line.split("\t", 2)
            if parent in found:
                found[parent].add(i)
    return found


def make_reproduction(work, title, year, titles, others, basics):
    """A reproduction work; a series is coded only for its stories on the field, with the known episodes as leads."""
    kind, name = basics[work]
    if kind != "series":
        assert not others, (work, others)
        return {"imdb_id": work, "title": title, "type": kind, "year": int(year), "stories": "all", "leads": []}
    listed = [f"{basics[i][1]} ({i})" for i in titles if i != work] or ([title] if title != name else [])
    return {"imdb_id": work, "title": name, "type": kind, "year": int(year), "stories": "reproductive",
            "leads": listed + list(others)}


def make_whole(work, kind):
    return {"imdb_id": work["imdb_id"], "title": work["title"], "type": kind, "year": work["year"], "stories": "all", "leads": []}


def main():
    trial = load(TRIAL / "works.json")
    picked = load(ROOT / "runs/medical/reproduction/selected.json")
    selected = [w for group in SELECTED for w in picked[group]]
    order = load(ROOT / "runs/medical/reproduction/order.json")
    titles = {w["work"]: w["titles"] for group in ("before_1990", "from_1990_in_random_order") for w in order[group]}
    ids = {w["work"] for w in selected} | {i for w in selected for i in titles.get(w["work"], [])}
    ids |= {i for w in trial["reproduction"] for i in [w["imdb_id"], *w["titles"]]}
    ids |= {w["imdb_id"] for w in trial["medical"] + trial["mind"]}
    basics = read_basics(ids)

    new = [make_whole(w, TYPES.get(w["type"], "film")) for w in trial["medical"] + trial["mind"]]
    new += [make_reproduction(w["imdb_id"], w["title"], w["year"], w["titles"], [], basics) for w in trial["reproduction"]]
    # sorted by id: the order of the works must not tell the groups apart
    runs = {
        "run_a": sorted((w | {"double_coded": True} for w in new), key=lambda w: w["imdb_id"]),
        "run_b": sorted((make_whole(w, w["type"]) | {"double_coded": False}
                         for w in trial["genetics_random"] + trial["genetics_chosen"]), key=lambda w: w["imdb_id"]),
        "run_c": [make_reproduction(w["work"], w["title"], w["year"], titles.get(w["work"], []), w["other_titles"], basics)
                  | {"double_coded": False} for w in selected],
    }
    assert {name: len(works) for name, works in runs.items()} == {"run_a": 36, "run_b": 20, "run_c": 199}
    episodes = read_episodes({w["imdb_id"] for works in runs.values() for w in works if w["type"] == "series"})
    for name, works in runs.items():
        path = TRIAL / f"{name}.works.json"
        path.write_text(json.dumps(works, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        run = ROOT / "runs/shared" / name
        subprocess.run(["uv", "run", "runs/shared/code/codify.py", "init", "--run", str(run), "--works-file", str(path),
                        "--first-stage", "enrich"], cwd=ROOT, check=True)
        (run / "dossiers/episodes").mkdir(parents=True)
        copied = {"dossiers": 0, "enrichments": 0, "episodes": 0}
        for w in works:
            for suffix, label in ((".md", "dossiers"), (".enrichment.md", "enrichments")):
                source = DOSSIERS / f"{w['imdb_id']}{suffix}"
                if source.exists():
                    shutil.copy2(source, run / "dossiers")
                    copied[label] += 1
            for i in sorted(episodes.get(w["imdb_id"], ())):
                if w["stories"] != "all" and not any(i in lead for lead in w["leads"]):
                    continue  # every episode with a dossier is coded: a dossier on another field would add its episode
                source = DOSSIERS / f"episodes/{i}.md"
                source = source if source.exists() else DOSSIERS / f"{i}.md"  # an episode with an entry of its own
                if source.exists():
                    shutil.copy2(source, run / "dossiers/episodes")
                    copied["episodes"] += 1
        kinds = [w["type"] for w in works]
        print(name, len(works), {k: kinds.count(k) for k in sorted(set(kinds))}, copied)


if __name__ == "__main__":
    main()
