"""Set up the run of the assisted reproduction works that were not in the trial: runs/shared/run_w.

    uv run runs/medical/reproduction/stories/make_run.py

Films and single episodes start from the evidence of run_c, to be completed. A story over several episodes is one work
of type film, with no dossier yet: its `<id>.story.md` says which story to write and where the older evidence is.
The run has its own copy of the trial's rules. Stops if the run exists or some evidence is missing.
"""

import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUN = ROOT / "runs/shared/run_w"
RULES = ROOT / "runs/shared/run_v/rules"
OLD = ROOT / "runs/shared/run_c/dossiers"


def story_note(work: dict) -> str:
    """What the evidence agent is told of the one story of a series that it has to write."""
    imdb_id, episodes = work["imdb_id"], work["episodes"]
    where = "; ".join(work["where"]) + (f" ({', '.join(episodes)})" if episodes else "")
    older = f"`{(OLD / imdb_id).relative_to(ROOT)}.md` and `{imdb_id}.enrichment.md` beside it"
    if episodes:
        older += f"; its episodes in `{OLD.relative_to(ROOT)}/episodes/<episode id>.md`"
    return (
        f"# {work['title']} ({work['year']}): the story to write\n\n- The story: {'; '.join(work['what'])}\n"
        f"- Where, by earlier notes: {where}\n- Older evidence on the whole series: {older}.\n"
    )


def evidence(work: dict) -> list[tuple[Path, str]]:
    """The files of run_c that a film or a single episode starts from, with their names in the new run."""
    imdb_id = work["imdb_id"]
    if work["type"] == "episode" and not (OLD / f"{imdb_id}.md").exists():
        return [(OLD / "episodes" / f"{imdb_id}.md", f"{imdb_id}.md")]
    return [(OLD / name, name) for name in (f"{imdb_id}.md", f"{imdb_id}.enrichment.md")]


def main() -> None:
    trial = {work["imdb_id"] for work in json.loads((HERE / "trial.json").read_text(encoding="utf-8"))}
    listed = json.loads((HERE / "list.json").read_text(encoding="utf-8"))
    works = [work for work in listed if work["imdb_id"] not in trial]
    ids = [work["imdb_id"] for work in works]
    if len(set(ids)) != len(ids) or len(works) != len(listed) - len(trial):
        msg = f"{len(ids)} works, {len(set(ids))} different, for {len(listed)} listed and {len(trial)} in the trial"
        raise ValueError(msg)
    stories = [work for work in works if work["type"] == "story"]
    copies = [pair for work in works if work["type"] != "story" for pair in evidence(work)]
    needed = [source for source, _ in copies] + [OLD / f"{work['imdb_id']}.md" for work in stories]
    if missing := [str(source) for source in needed if not source.exists()]:
        msg = f"no evidence: {missing}"
        raise ValueError(msg)
    rows = [
        {
            **{key: work[key] for key in ("imdb_id", "title", "year")},
            "type": "film" if work["type"] == "story" else work["type"],
            "stories": "all",
            "leads": [],
            "double_coded": False,
        }
        for work in works
    ]
    path = HERE / "run_w.works.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = ["uv", "run", "runs/shared/code/codify.py", "init", "--run", str(RUN.relative_to(ROOT))]
    command += ["--works-file", str(path), "--first-stage", "enrich"]
    subprocess.run(command, cwd=ROOT, check=True, timeout=120)
    shutil.copytree(RULES, RUN / "rules")
    settings_path = RUN / "works.json"
    run = json.loads(settings_path.read_text(encoding="utf-8"))
    run["settings"] |= {name: f"runs/shared/run_w/rules/{name}" for name in ("sheets", "prompts")}
    settings_path.write_text(json.dumps(run, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    dossiers = RUN / "dossiers"
    (dossiers / "episodes").mkdir(parents=True, exist_ok=True)
    for source, name in copies:
        shutil.copy2(source, dossiers / name)
    for work in stories:
        (dossiers / f"{work['imdb_id']}.story.md").write_text(story_note(work), encoding="utf-8")
    print(
        dict(Counter(work["type"] for work in works)),
        len(copies),
        "files copied,",
        len(stories),
        "story notes",
    )


if __name__ == "__main__":
    main()
