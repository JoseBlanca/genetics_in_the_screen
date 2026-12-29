"""The proposed list, from the readers' votes: uv run runs/nature_applied/applied_list.py [--write]

A work's level is its readers' middle vote (votes.py). Within each period and layer the first works in the order of the draw are taken, as for the
other lists: 61 central and 39 relevant. Nothing is chosen for how it turns out. --write writes lists.json and lists.md."""

import json
import sys
from collections import Counter

from votes import ALIENS, HERE, LEVELS, ROOT, calc_middle, get_level, is_usable, read_answers, read_sample

WANTED = {"before 1960": (2, 1), "1960-1989": (17, 10), "1990-2009": (21, 14), "2010 on": (21, 14)}  # decision 7 of runs/medical/decisions.md
GROWS = {"farming_forestry", "pest_control", "making_habitable", "species_introduction"}


def main() -> None:
    rows, answers = read_sample(), read_answers()
    kept, open_works, votes = [], [], Counter()
    for i, given in answers.items():
        usable = [a for a in given if is_usable(a)]
        if rows[i]["title"] in ALIENS or len(usable) * 2 <= len(given):
            continue
        levels = [get_level(a) for a in usable]
        if len(levels) == 2 and levels[0] != levels[1] and max(levels) > 1:
            open_works.append(rows[i]["title"])
        level = LEVELS[calc_middle(levels)]
        votes[len(levels), level] += 1
        if level in ("central", "relevant"):
            agreeing = [a for a in usable if a["practice"]["relevance"] == level]
            a = agreeing[-1]  # with an odd number of ordered votes, or two that agree, somebody gave the middle one
            kept.append({"imdb_id": i, "title": rows[i]["title"], "year": int(rows[i]["year"]), "series": rows[i]["series_title"] or "none", "period": rows[i]["period"],
                         "number": int(rows[i]["number"]), "place": rows[i]["place"], "rate": rows[i]["rate"], "chance_within": rows[i]["chance_within"], "layer": level,
                         "main_kind": Counter(x["practice"]["main_kind"] for x in usable if x["practice"]["main_kind"] != "none").most_common(1)[0][0],
                         "study": a["study"]["relevance"], "genetic": a["genetic"], "readers": len(usable), "votes": [LEVELS[n] for n in levels], "content": a["practice"]["content"]})
    kept.sort(key=lambda w: (list(WANTED).index(w["period"]), w["layer"], w["number"]))
    print("votes:", dict(votes), "| still open:", open_works)
    chosen = []
    for period, wanted in WANTED.items():
        for layer, n in zip(("central", "relevant"), wanted, strict=True):
            found = [w for w in kept if w["period"] == period and w["layer"] == layer]
            chosen += found[:n]
            print(f"{period}, {layer}: found {len(found)}, wanted {n}" + ("  SHORT" if len(found) < n else ""))
    for name, works in (("all found", kept), ("list", chosen)):
        kinds = Counter(w["main_kind"] for w in works)
        print(f"{name}: {len(works)}; {dict(kinds.most_common())}; grows, controls or changes {sum(kinds[k] for k in GROWS)}; "
              f"central by kind {dict(Counter(w['main_kind'] for w in works if w['layer'] == 'central').most_common())}")
        print("   study drives:", sum(w["study"] in ("central", "relevant") for w in works), "genetics drives:", sum(w["genetic"] in ("central", "relevant") for w in works))
    ids = {w["imdb_id"] for w in chosen}
    nature = {w["imdb_id"] for w in json.loads((ROOT / "runs/nature/lists.json").read_text(encoding="utf-8"))["naturalists"]}
    coded = {p.name for p in (ROOT / "runs/shared/codings").iterdir()}
    entries = {p.stem for p in (ROOT / "works/entries").glob("tt*.json")}
    print("list: also in the naturalists' list", len(ids & nature), "| already coded with the shared rules", len(ids & coded), "| entries of the site", len(ids & entries))
    if "--write" in sys.argv:
        (HERE / "lists.json").write_text(json.dumps({"applied": chosen}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        lines = ["# Applied knowledge of nature: the proposed list", "", "The curator left the choice to the session (2026-12-28). Made by `applied_list.py`; within each group, in the order of the draw.", ""]
        for period in WANTED:
            for layer in ("central", "relevant"):
                works = [w for w in chosen if w["period"] == period and w["layer"] == layer]
                lines += [f"## {period}, {layer} ({len(works)})", ""]
                lines += [f"- {w['title']} ({w['year']}{'' if w['series'] == 'none' else ', episode of ' + w['series']}), {w['imdb_id']}, `{w['main_kind']}`. {w['content']}" for w in works] + [""]
        (HERE / "lists.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
