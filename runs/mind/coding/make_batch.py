"""Set up the run that codes the psychiatrists' list: runs/shared/run_r, 100 works.

    uv run runs/mind/coding/make_batch.py

Reads runs/mind/lists.json and writes run_r.works.json here. The run has a neutral name, since coders see the path, and
its works go by id. 20 works at random are double-coded, as in the other batches. Dossiers made for the genetics codings
are copied, to be completed. Stops if the run exists or if a work already has a settled coding.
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
RUN = "runs/shared/run_r"
SEED = 20270801
N_WORKS = 100
N_DOUBLE = 20


def main() -> None:
    if (ROOT / RUN).exists():
        msg = f"{RUN} exists"
        raise FileExistsError(msg)
    lists = json.loads((HERE.parent / "lists.json").read_text(encoding="utf-8"))
    works = {w["imdb_id"]: w for w in lists["psychiatrists"]}
    if len(works) != N_WORKS:
        msg = f"lists.json: {len(works)} different works, not {N_WORKS}"
        raise ValueError(msg)
    if settled := sorted(i for i in works if (SETTLED / i).exists()):
        msg = f"already settled: {settled}"
        raise ValueError(msg)
    double = set(random.Random(SEED).sample(sorted(works), N_DOUBLE))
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
        for i in sorted(works)
    ]
    path = HERE / "run_r.works.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = ["uv", "run", "runs/shared/code/codify.py", "init", "--run", RUN]
    command += ["--works-file", str(path), "--first-stage", "enrich"]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    folder = ROOT / RUN / "dossiers"
    (folder / "episodes").mkdir(parents=True)
    copied = [
        shutil.copy2(source, folder)
        for i in sorted(works)
        for source in (DOSSIERS / f"{i}.md", DOSSIERS / f"{i}.enrichment.md")
        if source.exists()
    ]
    print(f"{RUN}: {len(rows)} works, {len(double)} double-coded, {len(copied)} dossier files copied")


if __name__ == "__main__":
    main()
