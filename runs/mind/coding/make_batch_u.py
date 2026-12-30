"""Set up the run that codes the works of the psychologists' list with no settled coding: runs/shared/run_u.

    uv run runs/mind/coding/make_batch_u.py

Reads runs/mind/psychologists.json and writes run_u.works.json here. The run has a neutral name, since coders see the path, and
its works go by id. One work in five, at random, is double-coded, as in the other batches. Dossiers made for the genetics codings
are copied, to be completed. Stops if the run exists; prints the works left out because they are coded.
"""

import json
import random
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SETTLED = ROOT / "runs/shared/codings"
DOSSIERS = ROOT / "works/dossiers"
RUN = "runs/shared/run_u"
SEED = 20270901
DOUBLE_ONE_IN = 5


def main() -> None:
    if (ROOT / RUN).exists():
        msg = f"{RUN} exists"
        raise FileExistsError(msg)
    lists = json.loads((HERE.parent / "psychologists.json").read_text(encoding="utf-8"))
    works = {w["imdb_id"]: w for w in lists["psychologists"]}
    settled = sorted(i for i in works if (SETTLED / i).exists())
    print(f"{len(works)} works in the list; already settled, left out: {settled}")
    new = sorted(works.keys() - set(settled))
    double = set(random.Random(SEED).sample(new, len(new) // DOUBLE_ONE_IN))
    rows = [
        {
            "imdb_id": i,
            "title": works[i]["title"],
            "type": works[i]["type"],
            "year": works[i]["year"],
            "stories": "all",
            "leads": [],
            "double_coded": i in double,
        }
        for i in new
    ]
    path = HERE / "run_u.works.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = ["uv", "run", "runs/shared/code/codify.py", "init", "--run", RUN]
    command += ["--works-file", str(path), "--first-stage", "enrich"]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    folder = ROOT / RUN / "dossiers"
    (folder / "episodes").mkdir(parents=True)
    copied = [
        shutil.copy2(source, folder)
        for i in new
        for source in (DOSSIERS / f"{i}.md", DOSSIERS / f"{i}.enrichment.md")
        if source.exists()
    ]
    print(f"{RUN}: {len(rows)} works, {len(double)} double-coded, {len(copied)} dossier files copied")


if __name__ == "__main__":
    main()
