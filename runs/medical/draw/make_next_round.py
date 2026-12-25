"""Prepare the next blind reader for the works that need one: uv run runs/medical/draw/make_next_round.py
Run after each round until it says that nothing is left. A work needs another reader when readings.needs_reader says so, or when
its file was wrong or unreadable and the corpus has another file of the same work (tried once). Prints the new agents' names."""

import json
import random
import sys
import zipfile

from make_reading import BATCH, DRAW, PROMPT, ROOT, RUN, TEXTS, ZIP, lines_of
from readings import load_answers, load_reading, load_sample, needs_reader

SEED = 20270106


def main() -> None:
    reading = load_reading()
    rows = {r["imdb"]: r for r in load_sample()}
    rounds = reading.setdefault("rounds", [])
    ids, new_files = [], {}
    with zipfile.ZipFile(ZIP) as corpus:
        names = corpus.namelist()
        for imdb_id, given in sorted(load_answers(reading).items()):
            if needs_reader(given):
                ids.append(imdb_id)
            elif not given and imdb_id not in reading["new_files"]:
                member = rows[imdb_id]["member"]
                folder = member.rsplit("/", 1)[0] + "/"
                others = sorted(n for n in names if n.startswith(folder) and n != member and n.endswith(".xml"))
                if others:
                    new_files[imdb_id] = others[0]
                    text = "\n".join(lines_of(corpus.read(others[0]), others[0]))
                    (TEXTS / f"{imdb_id}.txt").write_text(text, encoding="utf-8")
                    ids.append(imdb_id)
    if not ids:
        print("nothing left to read", file=sys.stderr)
        return
    number = len(rounds) + 1
    random.Random(SEED + number).shuffle(ids)
    agents = []
    for n, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works, listed = f"reading-h{number}{n:02d}-c1", ids[k : k + BATCH], []
        for imdb_id in works:
            row = rows[imdb_id]
            of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
            listed.append(f"- {imdb_id} — {row['title']} ({row['year']}){of} — `cache/dialogues/{imdb_id}.txt`")
        out = f"runs/shared/run_d/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
        text = PROMPT.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
        (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
        agents.append({"name": name, "works": works})
        print(name)
    rounds.append({"agents": agents})
    reading["new_files"] |= new_files
    (DRAW / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(ids), "works,", len(new_files), "with a new file,", len(agents), "agents", file=sys.stderr)


if __name__ == "__main__":
    main()
