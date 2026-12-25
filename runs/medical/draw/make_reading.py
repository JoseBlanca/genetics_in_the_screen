"""Prepare the agents' reading of the drawn works. Run once: uv run runs/medical/draw/make_reading.py

Read: every work where the local program names a medical act (driving, background or borderline), those it could not
read or did not take for the right fiction, and a random tenth of the rest; 40 of them by two readers. The order is
shuffled and the readers are not told the local program's answer, the score group or the sample. Writes the dialogues to
cache/dialogues/, the prompts to runs/shared/run_d/ and the list, with why each is read, to reading.json."""

import csv
import json
import random
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

DRAW, RUN = ROOT / "runs/medical/draw", ROOT / "runs/shared/run_d"
TEXTS = ROOT / "cache/dialogues"
BATCH, N_TWICE, SEED = 8, 40, 20270102
PROMPT = """You are reader {name} in a project on fiction films and TV (project root: {root}). For each work below you decide,
from its dialogue, which fields its story has and how relevant each is to the plot.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §2 (the fields), §3 (how relevant each is) and §4.1 (what counts as genetic). The rest of the
   sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title, but the dialogue is the evidence.

**How to judge:** most works have no field at all, and doctors, wounds and hospitals are in almost every drama. Ask what §3 asks: what
happens to the plot without the field's acts? Judge an episode by itself, not by its series.

**Your works ({n}):**
{works}

**Write**, in `{out}/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}}

Helper files only in `{out}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
"""


def main() -> None:
    with (DRAW / "local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        rows = {row["imdb"]: row for row in csv.DictReader(f, delimiter="\t")}
    answers = {}
    for line in (DRAW / "local/qwen_acts.jsonl").read_text(encoding="utf-8").splitlines():
        answer = json.loads(line)
        answers[answer["imdb"]] = answer
    why = {}
    for imdb_id in rows:
        answer = answers.get(imdb_id)
        if answer is None:
            why[imdb_id] = "not read by the local program"
        elif "medical" in answer["driving_kinds"] + answer["background_kinds"] + answer["borderline_kinds"]:
            why[imdb_id] = "medical act named"
        elif not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
            why[imdb_id] = "file or fiction in doubt"
    rng = random.Random(SEED)
    rest = sorted(rows.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), "random tenth of the rest")
    ids = sorted(why)
    rng.shuffle(ids)
    twice = rng.sample(ids, N_TWICE)
    TEXTS.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP) as corpus:
        for imdb_id in ids:
            member = rows[imdb_id]["member"]
            (TEXTS / f"{imdb_id}.txt").write_text(
                "\n".join(lines_of(corpus.read(member), member)), encoding="utf-8"
            )
    batches = [("c1", ids[k : k + BATCH]) for k in range(0, len(ids), BATCH)]
    batches += [("c2", twice[k : k + BATCH]) for k in range(0, len(twice), BATCH)]
    agents = []
    for number, (reader, works) in enumerate(batches, start=1):
        name = f"reading-b{number:02d}-{reader}"
        lines = []
        for imdb_id in works:
            row = rows[imdb_id]
            of = (
                f", episode {row['season']}.{row['episode']} of {row['series_title']}"
                if row["series_title"]
                else ""
            )
            lines.append(
                f"- {imdb_id} — {row['title']} ({row['year']}){of} — `cache/dialogues/{imdb_id}.txt`"
            )
        out = f"runs/shared/run_d/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
        text = PROMPT.format(name=name, root=ROOT, n=len(works), works="\n".join(lines), out=out)
        (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
        agents.append({"name": name, "works": works})
    reading = {"seed": SEED, "why": dict(sorted(why.items())), "twice": sorted(twice), "agents": agents}
    (DRAW / "reading.json").write_text(
        json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    (RUN / "launch.md").write_text(
        "# Launch log: run_d\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|\n"
    )
    words = sum(int(rows[i]["words"]) for i in [*ids, *twice])
    print(f"{len(ids)} works, {len(agents)} agents, {words:,} words")


if __name__ == "__main__":
    main()
