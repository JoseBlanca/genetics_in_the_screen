"""Set up the small trial of the rules on applied knowledge of nature: runs/shared/run_o.

    uv run runs/nature_applied/make_trial.py

Eight works read for the list and left out of it, so that no work of the list is spent on the trial; chosen by the
session to cover the rules' hard cases, not drawn. All double-coded. Not for coders: why each was chosen stays here.
Stops if one of them is in the list, or if the run exists.
"""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
LISTS = HERE / "lists.json"
RUN = "runs/shared/run_o"
WORKS = (
    ("tt0062322", "Dry Summer", "film", 1963),  # farming and water; a private feud over them
    ("tt0093117", "Tadpole and the Whale", "film", 1988),  # one animal; study and practice together
    ("tt0102545", "No Telling", "film", 1991),  # farming without poisons, beside experiments on animals
    ("tt0183620", "Out of the Wilderness", "film", 1998),  # a flock removed, and a raven somebody keeps
    ("tt0488320", "Negadon: The Monster from Mars", "film", 2005),  # making habitable; harm nobody meant
    ("tt0612018", "Alpha Male", "episode", 2005),  # wildlife caught for fear of a disease
    ("tt1436562", "Rio", "film", 2011),  # conservation by breeding: the border with genetics
    ("tt8411144", "Kaappaan", "film", 2019),  # a plague released on purpose, and those who fight it
)


def main() -> None:
    listed = {work["imdb_id"] for work in json.loads(LISTS.read_text(encoding="utf-8"))["applied"]}
    if both := listed & {work[0] for work in WORKS}:
        msg = f"{LISTS}: works of the list in the trial: {sorted(both)}"
        raise ValueError(msg)
    rows = [
        {
            "imdb_id": i,
            "title": title,
            "type": kind,
            "year": year,
            "stories": "all",
            "leads": [],
            "double_coded": True,
        }
        for i, title, kind, year in WORKS
    ]
    path = HERE / "run_o.works.json"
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
    (ROOT / RUN / "dossiers/episodes").mkdir(parents=True)


if __name__ == "__main__":
    main()
