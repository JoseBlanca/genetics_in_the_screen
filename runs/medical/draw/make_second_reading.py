"""Prepare the second reading. Run once: uv run runs/medical/draw/make_second_reading.py
A second blind reader for every work whose first reader was not sure and that had only one, and a first reading from the
next subtitle file of the same work where the file was wrong. Adds the agents to reading.json (`second`, `new_files`)."""

import csv
import json
import random
import zipfile

from make_reading import BATCH, DRAW, PROMPT, ROOT, RUN, TEXTS, ZIP, lines_of

SEED = 20270103


def main() -> None:
    reading = json.loads((DRAW / "reading.json").read_text(encoding="utf-8"))
    if "second" in reading:
        raise SystemExit("already made")
    with (DRAW / "local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        rows = {row["imdb"]: row for row in csv.DictReader(f, delimiter="\t")}
    with (DRAW / "results.tsv").open(encoding="utf-8", newline="") as f:
        results = list(csv.DictReader(f, delimiter="\t"))
    unsure = [r["imdb"] for r in results if r["sure"] == "no" and r["fiction"] == "yes" and r["file"] in ("right", "partly")
              and r["imdb"] not in reading["twice"]]
    new_files = {}
    with zipfile.ZipFile(ZIP) as corpus:
        names = corpus.namelist()
        for r in results:
            if r["file"] not in ("wrong", "unreadable"):
                continue
            member = rows[r["imdb"]]["member"]
            others = sorted(n for n in names if n.startswith(member.rsplit("/", 1)[0] + "/") and n != member and n.endswith(".xml"))
            print(r["period"], r["number"], r["title"], "other files:", len(others))
            if others:
                new_files[r["imdb"]] = others[0]
                text = "\n".join(lines_of(corpus.read(others[0]), others[0]))
                (TEXTS / f"{r['imdb']}.txt").write_text(text, encoding="utf-8")
    ids = sorted({*unsure, *new_files})
    random.Random(SEED).shuffle(ids)
    agents = []
    for number, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works = f"reading-e{number:02d}-c2", ids[k : k + BATCH]
        lines = []
        for imdb_id in works:
            row = rows[imdb_id]
            of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
            lines.append(f"- {imdb_id} — {row['title']} ({row['year']}){of} — `cache/dialogues/{imdb_id}.txt`")
        out = f"runs/shared/run_d/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
        text = PROMPT.format(name=name, root=ROOT, n=len(works), works="\n".join(lines), out=out)
        (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
        agents.append({"name": name, "works": works})
    reading |= {"second": agents, "new_files": new_files}
    (DRAW / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(unsure), "unsure,", len(new_files), "new files,", len(agents), "agents")


if __name__ == "__main__":
    main()
