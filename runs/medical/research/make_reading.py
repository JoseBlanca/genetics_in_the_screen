"""Prepare the agents' reading for the two lists: uv run runs/medical/research/make_reading.py [--dry-run]

Works read: (1) of the scientists' draw, those with a research score of 3 or more, those where the local program names an act of
medicine, of genetics or an experiment on animals, those it could not read or doubted, and a random tenth of the rest; (2) the
100 works of the practitioners' list and the next SPARE of each layer, which replace those with research only. The two
are mixed, so that a reader cannot tell which draw a work comes from. Writes the dialogues, the prompts (runs/shared/run_e) and
reading.json. Run once."""

import csv
import json
import random
import sys
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "draw"))
from make_reading import BATCH, ROOT, TEXTS, ZIP, lines_of  # noqa: E402
from readings import decide, is_not_fiction, load_answers, load_reading, load_sample  # noqa: E402
from select_works import LAYERS  # noqa: E402

RUN = ROOT / "runs/shared/run_e"
SEED, MIN_SCORE, SPARE = 20270202, 3, 4
KINDS = {"medical", "genetic", "animal_experiment"}


def main() -> None:
    if (HERE / "reading.json").exists():
        raise SystemExit("already made")
    with (HERE / "sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        drawn = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "qwen_acts.jsonl").read_text(encoding="utf-8").splitlines())}
    why = {}
    for i, row in drawn.items():
        a = local.get(i)
        if a is None:
            why[i] = "not read by the local program"
        elif float(row["research_score"]) >= MIN_SCORE:
            why[i] = "research words"
        elif KINDS & {*a["driving_kinds"], *a["background_kinds"], *a["borderline_kinds"]}:
            why[i] = "act named"
        elif not a["is_fiction"] or a["readable"] == "no" or a["file_matches_title"] == "no":
            why[i] = "file or fiction in doubt"
    rng = random.Random(SEED)
    rest = sorted(drawn.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), "random tenth of the rest")
    first = {r["imdb"]: r for r in load_sample()}
    new_files = load_reading()["new_files"]  # the works whose first file was wrong: the file read is another
    answers, layers, driven = load_answers(load_reading()), Counter(), set()
    for i, row in first.items():
        if not (given := answers.get(i)) or is_not_fiction(given):
            continue
        layer = row["period"], decide(given)
        if layers[layer] < LAYERS[layer[0]].get(layer[1], -SPARE) + SPARE:
            layers[layer] += 1
            driven.add(i)
    selected = {w["imdb_id"] for w in json.loads((HERE.parent / "draw/selected.json").read_text(encoding="utf-8"))}
    if selected - driven:
        raise ValueError(f"not among the works to read: {selected - driven}")
    rows = {i: r | {"member": new_files.get(i, r["member"])} for i, r in first.items() if i in driven}
    rows |= {i: drawn[i] for i in why if i not in rows}
    ids = sorted(rows)
    rng.shuffle(ids)
    print(Counter(why.values()), "| medical list and spares:", len(driven), "| in both:", len(driven & why.keys()), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH))
    if "--dry-run" in sys.argv:
        return
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    (RUN / "rendered/reading").mkdir(parents=True, exist_ok=True)
    agents = []
    with zipfile.ZipFile(ZIP) as corpus:
        for number, k in enumerate(range(0, len(ids), BATCH), start=1):
            name, works, listed = f"reading-a{number:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_e/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
            text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
    (RUN / "launch.md").write_text("# Launch log: run_e\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    reading = {"seed": SEED, "why": dict(sorted(why.items())), "medical_draw": sorted(driven), "rounds": [{"agents": agents}], "new_files": {}}
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
