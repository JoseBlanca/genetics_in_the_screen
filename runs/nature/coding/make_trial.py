"""Set up the small trial of the naturalists' rules (rules_draft.md, 6.4): runs/shared/run_j.

    uv run runs/nature/coding/make_trial.py

Eight works read for the naturalists' list and left out of it, so that no work of the list is spent on the trial; chosen
by the session to cover the rules' hard cases, not drawn. All double-coded. Not for coders: why each was chosen
stays here. Stops if the run exists.
"""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LISTS = ROOT / "runs/nature/lists.json"
RUN = "runs/shared/run_j"
WORKS = (
    (
        "tt0044917",
        "Amazing Monsieur Fabre",
        "film",
        1951,
    ),  # a real naturalist; watches and experiments; central
    (
        "tt0046876",
        "Creature from the Black Lagoon",
        "film",
        1954,
    ),  # catches the animal it studies; it kills; central
    ("tt0052667", "Caltiki, the Immortal Monster", "film", 1959),  # nature, medical research and treating
    ("tt0067482", "A New Leaf", "film", 1971),  # a botanist in a comedy; plants; relevant
    ("tt0069005", "Night of the Lepus", "film", 1972),  # nature and genetics; experiments on animals
    ("tt0073195", "Jaws", "film", 1975),  # the expert who explains an animal that attacks people; relevant
    ("tt0112365", "Angels and Insects", "film", 1995),  # watching and collecting; heredity
    ("tt0677761", "Food Chains", "episode", 1998),  # a chimpanzee taught to sign; medical research on animals
)


def main() -> None:
    listed = {work["imdb_id"] for work in json.loads(LISTS.read_text(encoding="utf-8"))["naturalists"]}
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
    path = Path(__file__).with_name("run_j.works.json")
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
