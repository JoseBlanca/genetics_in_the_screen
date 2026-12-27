"""Set up the run that codes the naturalists' list: runs/shared/run_k, 100 works.

    uv run runs/nature/coding/make_batch.py

Reads runs/nature/lists.json and writes run_k.works.json here. The run has a neutral name, since coders see the path, and
its works go by id. 20 works at random are double-coded, as in the genetics and medical batches. Dossiers made for
other codings are copied, to be completed. Two titles the list calls episodes hold one whole story, and are set up as films. Stops if the run exists.
"""

import json
import random
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LISTS = ROOT / "runs/nature/lists.json"
DOSSIERS = ROOT / "works/dossiers"
RUN = "runs/shared/run_k"
SEED = 20270127
N_WORKS = 100
N_DOUBLE = 20
# IMDb: a two-part miniseries, and a daily serial whose dialogue file has only its second half (found on 2026-12-27)
WHOLE_STORIES = frozenset({"tt0302739", "tt21351740"})


def main() -> None:
    works = {w["imdb_id"]: w for w in json.loads(LISTS.read_text(encoding="utf-8"))["naturalists"]}
    if len(works) != N_WORKS:
        msg = f"{LISTS}: {len(works)} different works, not {N_WORKS}"
        raise ValueError(msg)
    double = set(random.Random(SEED).sample(sorted(works), N_DOUBLE))
    rows = [
        {key: works[i][key] for key in ("imdb_id", "title", "type", "year")}
        | ({"type": "film"} if i in WHOLE_STORIES else {})
        | {"stories": "all", "leads": [], "double_coded": i in double}
        for i in sorted(works)
    ]
    path = Path(__file__).with_name("run_k.works.json")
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
        for source in (DOSSIERS / f"{i}.md", DOSSIERS / f"{i}.enrichment.md")
        if source.exists()
    ]
    print(f"{RUN}: {len(rows)} works, {len(double)} double-coded, {len(copied)} dossier files copied")


if __name__ == "__main__":
    main()
