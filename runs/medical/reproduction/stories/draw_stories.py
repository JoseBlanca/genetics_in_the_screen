"""Settle the two readings of the series' stories and draw one story of each series.

    uv run runs/medical/reproduction/stories/draw_stories.py

Reads `stories.json` and the four `verdicts.json`; writes `drawn.json` and `drawn.md`. A story is a group of rows, and every
qualifying story of a series has the same chance, however many episodes it has. Where the readers differ the session's
decision below holds; a difference with no decision stops the program.
"""

import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 20261229
# Rows where the readers differ (the session, 2026-12-29, by the rules of brief.md).
VERDICTS = {
    "tt0166453-02": ("no", "the contest for the class stands without the insemination"),
    "tt0166453-03": ("no", "a closing touch to another plot"),
    "tt19389564-06": ("yes", "part of the arc of the stolen sperm"),
    "tt19389564-07": ("no", "passing cases with no plot of their own"),
    "tt0972412-21": ("no", "the sources name no technique"),
    "tt0098844-05": ("no", "the sources tell of no technique"),
    "tt1595859-02": ("no", "failed IVF is only the background of a sale of babies"),
    "tt13715982-07": ("no", "passing cases with no plot of their own"),
    "tt0440987-03": ("no", "only one source calls the container an artificial womb; the rest is supernatural"),
}
# Series whose rows are joined into stories by the session, since the readers grouped them differently: the threads have
# the same people and one causes the other.
GROUPS = {
    "tt3376556": {"01": "A", "02": "A", "03": "A"},
    "tt19389564": {"01": "A", "02": "A", "06": "A", "08": "A", "03": "B", "04": "C", "05": "D"},
    "tt31511583": {"01": "A", "02": "A"},
}


def read_verdicts(reader: str) -> dict[str, dict]:
    rows = [
        row
        for part in ("1", "2")
        for row in json.loads((HERE / f"reader_{part}{reader}/verdicts.json").read_text(encoding="utf-8"))
    ]
    return {row["story"]: row for row in rows}


def settle_verdict(story: str, first: dict, second: dict) -> str:
    if first["qualifies"] == second["qualifies"] != "unsure":
        return first["qualifies"]
    return VERDICTS[story][0]


def group_rows(imdb_id: str, rows: list[str], first: dict, second: dict) -> dict[str, list[str]]:
    """The qualifying rows of a series by story; the readers must agree on which go together."""
    if imdb_id in GROUPS:
        letters = {row: GROUPS[imdb_id][row[-2:]] for row in rows}
    else:
        letters = {row: first[row]["story_group"] for row in rows}
        for a in rows:
            for b in rows:
                other = second[a]["story_group"] == second[b]["story_group"]
                if (letters[a] == letters[b]) != other:
                    msg = f"{a}, {b}: the readers group them differently"
                    raise ValueError(msg)
    groups: dict[str, list[str]] = {}
    for row in rows:
        groups.setdefault(letters[row], []).append(row)
    return groups


def main() -> None:
    stories = {s["story"]: s for s in json.loads((HERE / "stories.json").read_text(encoding="utf-8"))}
    first, second = read_verdicts("a"), read_verdicts("b")
    run = HERE.parents[3] / "runs/shared/run_c"
    works = json.loads((run / "works.json").read_text(encoding="utf-8"))["works"]
    rng = random.Random(SEED)
    drawn, without = [], []
    for work in sorted((w for w in works if w["type"] == "series"), key=lambda w: w["imdb_id"]):
        i = work["imdb_id"]
        rows = [
            s
            for s in stories
            if stories[s]["imdb_id"] == i and settle_verdict(s, first[s], second[s]) == "yes"
        ]
        if not rows:
            without.append({"imdb_id": i, "title": work["title"]})
            continue
        groups = group_rows(i, rows, first, second)
        letter = rng.choice(sorted(groups))
        chosen = groups[letter]
        episodes = {e for s in chosen for r in (first, second) for e in r[s]["episodes"]} - {"not_stated"}
        drawn.append(
            {
                "imdb_id": i,
                "title": work["title"],
                "year": work["year"],
                "n_stories": len(groups),
                "rows": chosen,
                "what": [stories[s]["what"] for s in chosen],
                "kind": [stories[s]["kind"] for s in chosen],
                "where": [stories[s]["episodes"] for s in chosen],
                "episodes": sorted(episodes),
                "with_dossier": sorted(e for e in episodes if (run / f"dossiers/episodes/{e}.md").exists()),
            }
        )
    (HERE / "drawn.json").write_text(
        json.dumps({"seed": SEED, "drawn": drawn, "without": without}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    lines = [
        "# The story drawn of each series",
        "",
        f"Seed {SEED}; {len(drawn)} series; none qualifies in {len(without)}: "
        + ", ".join(f"*{w['title']}* ({w['imdb_id']})" for w in without),
        "",
        "| Series | Year | Stories it could be | The story drawn | Episodes |",
        "|---|---|---|---|---|",
    ]
    lines += [
        f"| {d['title']} ({d['imdb_id']}) | {d['year']} | {d['n_stories']} | "
        f"{' / '.join(d['what'])} | {' / '.join(d['where'])} |"
        for d in drawn
    ]
    (HERE / "drawn.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(drawn), "drawn;", len(without), "without:", without)
    print("only one story:", sum(d["n_stories"] == 1 for d in drawn))
    print("stories in all:", sum(d["n_stories"] for d in drawn))
    print("no episode dossier:", [(d["title"], d["where"]) for d in drawn if not d["with_dossier"]])
    print("all rows mentions:", [d["title"] for d in drawn if all("mention" in k for k in d["kind"])])


if __name__ == "__main__":
    main()
