"""After the first try: the corrected sheets, six other works for the second try (stage again) and new batches of the rest (stages read and later). private/main/plan.md, last section.
Run once: uv run runs/research_views/rebuild.py"""
import csv
import random
import shutil

import build_main as b

SHEETS = (("c1", "sheet_v2_1.md"), ("c2", "sheet_v2_2.md"))


def main():
    assert not (b.RUN / "rendered/again").exists(), "already rebuilt"
    assert not list((b.RUN / "coders").glob("read-*/tt*.json")) and not list((b.RUN / "logs").glob("read-*")), "readers already started"
    for p in [*(b.RUN / "coders").glob("read-*"), *(b.RUN / "coders").glob("later-*"), b.RUN / "rendered/read", b.RUN / "rendered/later"]:
        shutil.rmtree(p)
    with (b.HERE / "private/main/works.csv").open(encoding="utf-8") as h:
        works = {r["imdb_id"]: r for r in csv.DictReader(h)}
    title = {i: r["title"] for i, r in works.items()}
    size = {i: float(r["kb"]) for i, r in works.items()}
    chance = random.Random(20261253)
    again = chance.sample(sorted(i for i, r in works.items() if r["part"] != "later" and r["tried"] == "no"), 6)
    read = [i for i, r in works.items() if r["part"] != "later" and i not in again]
    later = [i for i, r in works.items() if r["part"] == "later"]
    assert (len(read), len(later)) == (79, 15)
    for stage, ids in (("again", again), ("read", read), ("later", later)):
        for reader, sheet in SHEETS:
            order = sorted(ids)
            chance.shuffle(order)
            print(stage, reader, "readers", b.make_agents(f"{stage}-{reader}", sheet, order, size, title), "kB", round(sum(size[i] for i in ids)))


if __name__ == "__main__":
    main()
