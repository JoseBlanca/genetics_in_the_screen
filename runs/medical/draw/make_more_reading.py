"""Prepare the agents' reading of the works added to the sample (decision 7). Run once per extension:
uv run runs/medical/draw/make_more_reading.py [--dry-run]
The same rules as the first round (make_reading.py): every work where the local program names a medical act, those it could
not read or did not take for the right fiction, and a random tenth of the rest. Only the works not read yet and up to
UP_TO in each period: more of the sample is read only if the central works fall short. Agents are added to reading.json."""

import csv
import json
import random
import sys
import zipfile

from make_reading import BATCH, DRAW, PROMPT, ROOT, RUN, TEXTS, ZIP, lines_of

SEED = 20270105
UP_TO = {"before 1960": 60, "1960-1989": 260, "1990-2009": 280, "2010 on": 200}


def main() -> None:
    reading = json.loads((DRAW / "reading.json").read_text(encoding="utf-8"))
    considered = {i for r in reading.get("more", []) for i in r["considered"]}
    with (DRAW / "local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        everything = list(csv.DictReader(f, delimiter="\t"))
    first_round = {r["imdb"] for r in everything[:440]}
    rows = {r["imdb"]: r for r in everything
            if r["imdb"] not in first_round | considered and int(r["number"]) <= UP_TO[r["period"]]}
    lines = (DRAW / "local/qwen_acts.jsonl").read_text(encoding="utf-8").splitlines()
    answers = {a["imdb"]: a for a in map(json.loads, lines)}
    why = {}
    for imdb_id in rows:
        answer = answers.get(imdb_id)
        if answer is None:
            why[imdb_id] = "not read by the local program"
        elif "medical" in answer["driving_kinds"] + answer["background_kinds"] + answer["borderline_kinds"]:
            why[imdb_id] = "medical act named"
        elif not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
            why[imdb_id] = "file or fiction in doubt"
    rng = random.Random(SEED + len(reading.get("more", [])))
    rest = sorted(rows.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), "random tenth of the rest")
    ids = sorted(why)
    rng.shuffle(ids)
    print(len(rows), "works considered,", len(ids), "to read,", -(-len(ids) // BATCH), "agents")
    if "--dry-run" in sys.argv:
        return
    n_before = sum(len(r["agents"]) for r in reading.get("more", []))
    agents = []
    with zipfile.ZipFile(ZIP) as corpus:
        for number, k in enumerate(range(0, len(ids), BATCH), start=n_before + 1):
            name, works, listed = f"reading-g{number:02d}-c1", ids[k : k + BATCH], []
            for imdb_id in works:
                row = rows[imdb_id]
                text = "\n".join(lines_of(corpus.read(row["member"]), row["member"]))
                (TEXTS / f"{imdb_id}.txt").write_text(text, encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {imdb_id} — {row['title']} ({row['year']}){of} — `cache/dialogues/{imdb_id}.txt`")
            out = f"runs/shared/run_d/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
            text = PROMPT.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
    reading.setdefault("more", []).append({"considered": sorted(rows), "agents": agents})
    reading["why"] |= why
    (DRAW / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
