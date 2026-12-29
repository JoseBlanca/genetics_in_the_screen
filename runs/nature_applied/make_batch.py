"""Set up the run that codes the list of applied knowledge of nature: runs/shared/run_p, 100 works.

    uv run runs/nature_applied/make_batch.py

Reads lists.json and writes run_p.works.json here. The run has a neutral name, since coders see the path, and its
works go by id. 20 works at random are double-coded, as in the other batches. Dossiers made for other codings are
copied, to be completed: the ones of the shared runs first, else those of the site. Stops if the run exists.
"""

import json
import random
import shutil
import subprocess
from pathlib import Path

from votes import HERE, ROOT, read_sample

SHARED = ROOT / "runs/shared"
SITE_DOSSIERS = ROOT / "works/dossiers"
RUN = "runs/shared/run_p"
SEED = 20270703
N_WORKS = 100
N_DOUBLE = 20
# tvMiniSeries: only a two-part film, the one the naturalists' run also set up as a film
TYPES = {
    "movie": "film",
    "tvMovie": "film",
    "video": "film",
    "tvMiniSeries": "film",
    "tvEpisode": "episode",
}


def find_dossier_folder(imdb_id: str) -> Path | None:
    """The folder of the newest settled run that has the work's dossier, else the site's, else none."""
    meta = SHARED / "codings" / imdb_id / "meta.json"
    if meta.exists():
        return ROOT / json.loads(meta.read_text(encoding="utf-8"))["run"] / "dossiers"
    return SITE_DOSSIERS if (SITE_DOSSIERS / f"{imdb_id}.md").exists() else None


def main() -> None:
    works = {
        w["imdb_id"]: w for w in json.loads((HERE / "lists.json").read_text(encoding="utf-8"))["applied"]
    }
    if len(works) != N_WORKS:
        msg = f"lists.json: {len(works)} different works, not {N_WORKS}"
        raise ValueError(msg)
    sample = read_sample()
    double = set(random.Random(SEED).sample(sorted(works), N_DOUBLE))
    rows = [
        {
            "imdb_id": i,
            "title": works[i]["title"],
            "type": TYPES[sample[i]["type"]],
            "year": works[i]["year"],
            "stories": "all",
            "leads": [],
            "double_coded": i in double,
        }
        for i in sorted(works)
    ]
    path = HERE / "run_p.works.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = [
        "uv",
        "run",
        "runs/shared/code/codify.py",
        "init",
        "--run",
        RUN,
        "--works-file",
        str(path),
        "--first-stage",
        "enrich",
    ]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    folder = ROOT / RUN / "dossiers"
    (folder / "episodes").mkdir(parents=True)
    copied = [
        shutil.copy2(source, folder)
        for i in sorted(works)
        if (origin := find_dossier_folder(i))
        for source in (origin / f"{i}.md", origin / f"{i}.enrichment.md")
        if source.exists()
    ]
    print(f"{RUN}: {len(rows)} works, {len(double)} double-coded, {len(copied)} dossier files copied")


if __name__ == "__main__":
    main()
