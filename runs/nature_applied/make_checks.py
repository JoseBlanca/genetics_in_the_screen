"""Prepare the second and third readers: uv run runs/nature_applied/make_checks.py second|third [--dry-run] [--part last]

second: the works of the second round whose reader was not sure and answered central, relevant or mention (as make_second.py did for the first).
third: every work whose two readers gave different answers, if at least one of them kept it. The readers are not told of the others."""

import json
import random
import sys
from collections import Counter

from votes import ALIENS, HERE, ROOT, RUN, get_level, is_usable, read_answers, read_sample

BATCH = 8


def main() -> None:
    step = sys.argv[1]
    rows, answers = read_sample(), read_answers()
    last = "--part" in sys.argv
    if step == "second":
        chosen = [i for i, a in answers.items() if len(a) == 1 and a[0]["reader"].startswith("reading-r3" if last else "reading-r2") and is_usable(a[0]) and a[0]["sure"] == "no" and get_level(a[0]) > 0]
        prefix, reader, seed = "reading-s3" if last else "reading-s2", "c2", 20270704
    elif step == "third":
        chosen = [i for i, a in answers.items() if len(a) == 2 and rows[i]["title"] not in ALIENS and all(map(is_usable, a)) and get_level(a[0]) != get_level(a[1])
                  and max(map(get_level, a)) > 1]
        prefix, reader, seed = "reading-t3" if last else "reading-t1", "c3", 20270705
    else:
        raise SystemExit(__doc__)
    ids = sorted(chosen)
    random.Random(seed).shuffle(ids)
    print(step, dict(Counter("/".join(x["practice"]["relevance"] for x in answers[i]) for i in ids)), "| agents:", -(-len(ids) // BATCH))
    if "--dry-run" in sys.argv:
        return
    if list((RUN / "rendered/reading").glob(f"{prefix}*")):
        raise SystemExit("already prepared")
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    for n, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works = f"{prefix}{n:02d}-{reader}", ids[k : k + BATCH]
        listed = [f"- {i} — {rows[i]['title']} ({rows[i]['year']})"
                  + (f", episode {rows[i]['season']}.{rows[i]['episode']} of {rows[i]['series_title']}" if rows[i]["series_title"] else "")
                  + f" — `cache/dialogues/{i}.txt`" for i in works]
        out = f"runs/shared/run_n/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True)
        (RUN / "rendered/reading" / f"{name}.md").write_text(prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out), encoding="utf-8")


if __name__ == "__main__":
    main()
