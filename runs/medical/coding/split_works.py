"""Split the works of the two medical lists at random in two halves, one per session, and set up their runs.

    uv run runs/medical/coding/split_works.py

Reads runs/medical/research/lists.json (practitioners and scientists; a work in both is coded once). Writes
halves.json here (which list each work is in: not for coders) and makes runs/shared/run_h (first session) and
run_i (second session), with neutral names since coders see the path. Decision 11: the halves are drawn from all the
works together, whatever their list; within a run the works go by id, so that nothing tells the lists apart. 20 works of
each half, at random, are double-coded, as in the genetics batches. Dossiers made for the genetics codings are copied,
to be completed. Stops if a run exists.
"""

import json
import random
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
LISTS = ROOT / "runs/medical/research/lists.json"
DOSSIERS = ROOT / "works/dossiers"
RUNS = ("run_h", "run_i")
SEED = 20270115
N_WORKS = 198
N_DOUBLE = 20


def split_works(ids: list[str], seed: int) -> dict[str, dict[str, bool]]:
    """{run: {work: whether it is double-coded}}, each half sorted by id."""
    drawn = random.Random(seed).sample(sorted(ids), len(ids))
    half = len(drawn) // 2
    halves = {}
    for run, works in zip(RUNS, (drawn[:half], drawn[half:]), strict=True):
        double = set(works[:N_DOUBLE])
        halves[run] = {i: i in double for i in sorted(works)}
    return halves


def main() -> None:
    lists = json.loads(LISTS.read_text(encoding="utf-8"))
    works = {w["imdb_id"]: w for rows in lists.values() for w in rows}
    if len(works) != N_WORKS:
        msg = f"{LISTS}: {len(works)} different works, not {N_WORKS}"
        raise ValueError(msg)
    record = {"seed": SEED, "halves": {}}
    for run, half in split_works(list(works), SEED).items():
        path = HERE / f"{run}.works.json"
        rows = [{"imdb_id": i, "title": works[i]["title"], "type": works[i]["type"], "year": works[i]["year"],
                 "stories": "all", "leads": [], "double_coded": double} for i, double in half.items()]
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        folder = ROOT / "runs/shared" / run
        subprocess.run(["uv", "run", "runs/shared/code/codify.py", "init", "--run", str(folder), "--works-file", str(path),
                        "--first-stage", "enrich"], cwd=ROOT, check=True, timeout=120)
        (folder / "dossiers/episodes").mkdir(parents=True)
        copied = 0
        for i in half:
            for source in (DOSSIERS / f"{i}.md", DOSSIERS / f"{i}.enrichment.md"):
                if source.exists():
                    shutil.copy2(source, folder / "dossiers")
                    copied += 1
        members = {name: sorted({w["imdb_id"] for w in rows_} & set(half)) for name, rows_ in lists.items()}
        record["halves"][run] = members
        print(run, len(half), "double", sum(half.values()), {n: len(m) for n, m in members.items()}, "files copied", copied)
    (HERE / "halves.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
