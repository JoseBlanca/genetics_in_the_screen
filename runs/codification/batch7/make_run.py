"""Set up the run that codes batch 7 with the shared rules: runs/shared/run_l.

    uv run runs/codification/batch7/make_run.py

Reads works.json (draw_works.py) and writes run_l.works.json here. The run has a neutral name, since coders see the path, and
its works go by id. A work already coded with the shared rules is left out: its coding stands. The dossiers are copied, and for a
series those of its episodes. Stops if the run exists.
"""

import gzip
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DRAWN = Path(__file__).with_name("works.json")
DOSSIERS = ROOT / "works/dossiers"
EPISODES = ROOT / "cache/imdb/title.episode.tsv.gz"
RUN = "runs/shared/run_l"


def read_episodes(series: set[str]) -> dict[str, set[str]]:
    """The ids of the episodes of each series, from the IMDb dump."""
    found = {i: set() for i in series}
    with gzip.open(EPISODES, "rt", encoding="utf-8") as lines:
        for line in lines:
            episode, parent, _ = line.split("\t", 2)
            if parent in found:
                found[parent].add(episode)
    return found


def main() -> None:
    drawn = json.loads(DRAWN.read_text(encoding="utf-8"))["works"]
    rows = [
        {key: w[key] for key in ("imdb_id", "title", "type", "year")}
        | {"stories": "all", "leads": [], "double_coded": w["double_coded"]}
        for w in sorted(drawn, key=lambda w: w["imdb_id"])
        if not w["coded_already"]
    ]
    path = Path(__file__).with_name("run_l.works.json")
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = ["uv", "run", "runs/shared/code/codify.py", "init", "--run", RUN, "--works-file", str(path), "--first-stage", "enrich"]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    folder = ROOT / RUN / "dossiers"
    (folder / "episodes").mkdir(parents=True)
    for w in rows:
        shutil.copy2(DOSSIERS / f"{w['imdb_id']}.md", folder)
    copied = 0
    for episodes in read_episodes({w["imdb_id"] for w in rows if w["type"] == "series"}).values():
        for i in sorted(episodes):
            source = next((p for p in (DOSSIERS / f"episodes/{i}.md", DOSSIERS / f"{i}.md") if p.exists()), None)
            if source is not None:
                shutil.copy2(source, folder / "episodes")
                copied += 1
    print(f"{RUN}: {len(rows)} works, {sum(w['double_coded'] for w in rows)} double-coded, {copied} episode dossiers copied")


if __name__ == "__main__":
    main()
