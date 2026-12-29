"""Set up the run that codes nine works of run_p again with the rules of decision 19: runs/shared/run_t.

    uv run runs/nature_applied/make_recode.py

Poachers with no knowledge of nature named, and `one_plant` (runs/medical/decisions.md, 19). The works keep the rows and
the evidence they had in run_p, so the run starts at the scope. Writes run_t.works.json here; stops if the run exists.
"""

import json
import shutil
import subprocess

from votes import HERE, ROOT

RUN = "runs/shared/run_t"
OLD = ROOT / "runs/shared/run_p"
WORKS = frozenset(
    {
        *("tt0386651", "tt0087775", "tt0167203", "tt0302531", "tt0301339"),  # poachers
        *("tt0054033", "tt0091419", "tt0201517", "tt27576658"),  # one plant
    }
)


def main() -> None:
    old = json.loads((OLD / "works.json").read_text(encoding="utf-8"))["works"]
    rows = [work for work in old if work["imdb_id"] in WORKS]
    if len(rows) != len(WORKS):
        msg = f"{OLD}: {len(rows)} of the {len(WORKS)} works"
        raise ValueError(msg)
    path = HERE / "run_t.works.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = ["uv", "run", "runs/shared/code/codify.py", "init", "--run", RUN]
    command += ["--works-file", str(path), "--first-stage", "scope"]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    folder = ROOT / RUN / "dossiers"
    (folder / "episodes").mkdir(parents=True)
    for work in sorted(WORKS):
        for name in (f"{work}.md", f"{work}.enrichment.md"):
            shutil.copy2(OLD / "dossiers" / name, folder)
    print(f"{RUN}: {len(rows)} works, with the evidence of run_p")


if __name__ == "__main__":
    main()
