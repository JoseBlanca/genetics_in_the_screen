"""The 100 medical works, in two layers (decision 7): uv run runs/medical/draw/select_works.py [--dry-run]
In each period, the first central works and the first relevant ones, in the order of the draw, among those that are fiction, have
their own dialogue and are driven by medicine (readings.py says how the blind readings decide). `chance` is
that of the very film or episode, and depends on the place of the first work left out of its layer (see selection/scripts/draw.py).
`weight` is the one to use when a series counts once (the curator's decision 2): 1 / (chance x files of the film or series). It also
corrects that the draw favoured, within a series, the episodes with more medical words. Needs episodes.json (count_episodes.py).
Writes selected.json and selected.md. selected_one_layer.json is the earlier list, before decision 7."""

import json
import sys
from collections import Counter

from readings import DRAW, DRIVING, ROOT, decide, get_relevance, is_not_fiction, load_answers, load_reading, load_sample, needs_reader

LAYERS = {
    "before 1960": {"central": 2, "relevant": 1},
    "1960-1989": {"central": 17, "relevant": 10},
    "1990-2009": {"central": 21, "relevant": 14},
    "2010 on": {"central": 21, "relevant": 14},
}


def main() -> None:
    reading, answers, rows = load_reading(), load_answers(load_reading()), load_sample()
    episodes = json.loads((DRAW / "episodes.json").read_text(encoding="utf-8"))
    if waiting := [i for i, given in answers.items() if needs_reader(given)]:
        print(len(waiting), "works still need a reader")
    found: dict[tuple[str, str], list] = {(p, x): [] for p in LAYERS for x in ("central", "relevant")}
    seen: dict[str, Counter] = {p: Counter() for p in LAYERS}
    for row in rows:
        given, period = answers.get(row["imdb"]), row["period"]
        if given is None:
            if row["imdb"] in reading["why"]:
                raise ValueError(f"{row['imdb']} was to be read and has no answer")
            seen[period]["no medical act for the local program"] += 1
        elif not given:
            seen[period]["no right dialogue file"] += 1
        elif is_not_fiction(given):
            seen[period]["not fiction"] += 1
        elif (relevance := decide(given)) not in DRIVING:
            seen[period]["medicine does not drive it"] += 1
        else:
            seen[period][relevance] += 1
            found[period, relevance].append((row, given))
    short = [(p, x, len(found[p, x]), n) for p, layers in LAYERS.items() for x, n in layers.items() if len(found[p, x]) <= n]
    for period in LAYERS:
        print(period, sum(seen[period].values()), "drawn:", dict(seen[period]))
    if short:
        raise SystemExit(f"too few, one more than the number is needed (period, layer, found, number): {short}")
    selected, lines = [], ["# The 100 medical works", ""]
    for period, layers in LAYERS.items():
        lines += [f"## {period}", "", f"Drawn {sum(seen[period].values())}: {', '.join(f'{k} {n}' for k, n in seen[period].items())}.", ""]
        for relevance, quota in layers.items():
            next_row = found[period, relevance][quota][0]
            lines += [f"**{relevance.capitalize()} ({quota}).** First left out: {next_row['title']}, place {next_row['place']}.", ""]
            for row, given in found[period, relevance][:quota]:
                chance = min(1.0, float(row["rate"]) * float(next_row["place"])) * float(row["chance_within"])
                genetic = Counter(get_relevance(a, "genetic") for a in given).most_common(1)[0][0]
                selected.append({
                    "imdb_id": row["imdb"], "title": row["title"], "year": int(row["year"]), "period": period,
                    "type": "episode" if row["kind"] == "series" else "film", "series": row["series_title"] or "none",
                    "series_id": row["unit"], "medical": relevance, "genetic": genetic, "readers": len(given), "chance": f"{chance:.9g}",
                    "weight": f"{1 / (chance * episodes[row['unit']]):.9g}",
                    "coded_for_genetics": "yes" if (ROOT / "works/codings" / row["imdb"]).is_dir() else "no", "member": row["member"]})
                of = f", episode of {row['series_title']}" if row["series_title"] else ""
                also = f"; genetics {genetic}" if genetic != "none" else ""
                lines.append(f"- {row['title']} ({row['year']}{of}), {row['imdb']}{also}. {given[0]['story']}")
            lines.append("")
    if "--dry-run" not in sys.argv:
        (DRAW / "selected.json").write_text(json.dumps(selected, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (DRAW / "selected.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(selected), "works,", len({w["series_id"] for w in selected}), "units")
    for key in ("medical", "genetic", "type", "readers", "coded_for_genetics"):
        print(key, dict(Counter(w[key] for w in selected)))


if __name__ == "__main__":
    main()
