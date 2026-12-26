"""The lists of medical practitioners and medical scientists (decisions 7 to 9), from the blind readings.

    uv run runs/medical/research/two_lists.py test       # the rules on made-up works
    uv run runs/medical/research/two_lists.py next       # prepares the next readers, prints the agents' names
    uv run runs/medical/research/two_lists.py select     # writes lists.json and lists.md once nothing is left to read

Each list has its own draw, and takes in each period the first works whose activity (treating for practitioners, research for
scientists) is central, and the first whose activity is relevant, until the numbers of LAYERS. A work whose reader was unsure, or
whose readers tie, gets another blind reader, but only if it comes before the point where the list is complete. When both lists are
complete, the works in them whose other activity or whose marks are still open get one too. The second round also gave a second
reader to CHECKS works taken at random among the settled ones, to measure how far readers agree.

The practitioners' works were first read for medicine as a whole; those answers also count as votes on treating when no reader finds
that research drives the work, because then the two questions are the same one.

A work that the local program passed over is read only if it falls in a random tenth, so its chance is READ_SHARE of the others'. The
unread ones count as not qualifying: the lists stand for the works that the local program flags."""

import argparse
import csv
import json
import math
import random
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "draw"), str(HERE.parent / "selection/scripts")]
from draw import get_period  # noqa: E402
from make_reading import BATCH, ROOT, TEXTS, ZIP, lines_of  # noqa: E402
from readings import DRIVING, LEVELS, MAX_READERS, decide, get_relevance, is_not_fiction, load_answers, load_reading, load_sample  # noqa: E402
from select_works import LAYERS  # noqa: E402

RUN = ROOT / "runs/shared/run_e"
SEED, CHECKS = 20270203, 40
ACTIVITY = {"practitioners": "treating", "scientists": "research"}
OPEN, NO_FILE, NOT_FICTION = "open", "no right dialogue file", "not fiction"  # open: one more reader is needed
READ_SHARE = 0.1  # the random tenth of make_reading.py and make_more_reading.py

type Answers = Mapping[str, Sequence[dict]]


class Kept(NamedTuple):
    works: list[str]  # in the order of the draw
    first_left_out: str


def settle(votes: Sequence[str], sure: bool) -> str:
    """The relevance the readers give, or OPEN. A single unsure reader is enough unless the value is relevant or mention, the
    border the question `sure` asks about. With MAX_READERS and still a tie, the lower value."""
    if not votes or (len(votes) == 1 and not sure and votes[0] in ("relevant", "mention")):
        return OPEN
    drives = sum(v in DRIVING for v in votes)
    if 2 * drives == len(votes) and len(votes) < MAX_READERS:
        return OPEN
    side = Counter(v for v in votes if (v in DRIVING) == (2 * drives > len(votes)))
    best = [v for v, n in side.items() if n == max(side.values())]
    if len(best) > 1 and set(best) <= DRIVING and len(votes) < MAX_READERS:
        return OPEN
    return min(best, key=LEVELS.index)


def calc_chance(rate: float, place: float, within: float, read_share: float) -> float:
    """The chance of this very film or episode: `place` is that of the first work left out of its layer (see selection/scripts/draw.py)."""
    return min(1.0, rate * place) * within * read_share


def calc_weight(chance: float, files: int) -> float:
    """For a film or series counting once, whatever its number of files."""
    return 1 / (chance * files)


def find_open(order: Sequence[str], states: Mapping[str, str], likely: Mapping[str, tuple[str, ...]], layer: str, quota: int) -> tuple[list[str], int, int]:
    """For one layer: the open works that may end in it, up to the place where it would have its number and one more if each open work
    ended as `likely` says first; that place; and how many it would have. `likely` gives, for an open work, the values its readers gave."""
    found, waiting = 0, []
    for n, work in enumerate(order, start=1):
        is_open = states[work] == OPEN
        if is_open and layer in likely[work]:
            waiting.append(work)
        found += (likely[work][:1] == (layer,)) if is_open else states[work] == layer
        if found > quota:
            return waiting, n, found
    return waiting, len(order), found


def take(order: Sequence[str], states: Mapping[str, str], likely: Mapping[str, tuple[str, ...]], layer: str, quota: int) -> Kept:
    waiting, _, _ = find_open(order, states, likely, layer, quota)
    works = [w for w in order if states[w] == layer]
    if len(works) <= quota or waiting:
        raise ValueError(f"{layer}: {len(works)} works, {quota + 1} needed; {len(waiting)} still need a reader")
    return Kept(works[:quota], works[quota])


def read_answers(reading: dict) -> dict[str, list[dict]]:
    """Every activity answer from the work's own dialogue; an empty list when all its files were wrong."""
    answers: dict[str, list[dict]] = {}
    for agent in (a for r in reading["rounds"] for a in r["agents"]):
        for i in agent["works"]:
            path = RUN / "reading" / agent["name"] / f"{i}.activity.json"
            a = json.loads(path.read_text(encoding="utf-8"))
            values = {a["treating"]["relevance"], a["research"]["relevance"], a["genetic"]}
            if a["imdb_id"] != i or values - set(LEVELS) or a["sure"] not in ("yes", "no") or a["is_fiction"] not in ("yes", "no"):
                raise ValueError(f"{path}: wrong value")
            answers.setdefault(i, [])
            if a["file"] in ("right", "partly"):
                answers[i].append(a)
            elif a["file"] not in ("wrong", "unreadable"):
                raise ValueError(f"{path}: file {a['file']}")
    return answers


def get_votes(work: str, activity: str, answers: Answers, earlier: Answers) -> list[str]:
    votes = [a[activity]["relevance"] for a in answers.get(work, ())]
    if activity == "treating" and votes and not any(a["research"]["relevance"] in DRIVING for a in answers[work]):
        votes += [get_relevance(a, "medical") for a in earlier.get(work, ())]
    return votes


def get_likely(votes: Sequence[str], n_new: int) -> tuple[str, ...]:
    """The values an open work may end with, the likeliest first: those of the medical reading, which come after the `n_new` answers on
    the two activities, then those answers; and `relevant` too after a single unsure mention, which is what a second reader may change."""
    values = (*votes[n_new:], *votes[:n_new])
    return (*values, "relevant") if values == ("mention",) else values


def get_state(work: str, activity: str, answers: Answers, earlier: Answers) -> str:
    given = answers[work]
    if not given:
        return NO_FILE
    if 2 * sum(a["is_fiction"] == "no" for a in given) > len(given):
        return NOT_FICTION
    return settle(get_votes(work, activity, answers, earlier), all(a["sure"] == "yes" for a in given))


def load() -> tuple[dict, dict, dict, dict, dict]:
    """reading.json, the rows of both draws, the order of each list and period, the state of each work in each list, and the values
    its readers gave, those of the medical reading first."""
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    first = load_reading()
    earlier, answers = load_answers(first), read_answers(reading)
    with (HERE / "sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        rows = {"scientists": {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}}
    rows["practitioners"] = {r["imdb"]: r | {"member": first["new_files"].get(r["imdb"], r["member"])} for r in load_sample()}
    with (HERE / "more/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        added = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    rows["practitioners"] |= added  # after the others: the order of the draw goes on
    if missing := set(reading.get("more", ())) - answers.keys():
        raise ValueError(f"to be read and without an answer: {missing}")
    orders, states, likely = {}, {}, {}
    for name, activity in ACTIVITY.items():
        for i, row in rows[name].items():
            orders.setdefault((name, row["period"]), []).append(i)
            if i in answers:
                states[name, i] = get_state(i, activity, answers, earlier)
                likely[name, i] = get_likely(get_votes(i, activity, answers, earlier), len(answers[i]))
            elif name == "scientists" or i in added:
                # the local program saw no act; of the random tenth read by agents, 0 of 7 scientists' works and 1 of 6 added
                # practitioners' works (number 219, far past the cut of its layer) had one that drives the story
                states[name, i] = "none"
            else:  # not among the works driven by medicine, or driven and not yet asked about research
                given = earlier.get(i, ())
                if i in earlier and not given:
                    states[name, i] = NO_FILE
                elif is_not_fiction(given):
                    states[name, i] = NOT_FICTION
                else:
                    decision = decide(given) if given else "none"
                    states[name, i] = OPEN if decision in DRIVING else "none"
                    # treating may turn out more or less important than medicine as a whole did: 4 of 59 went from relevant to central
                    likely[name, i] = (decision, "central", "relevant")
    return reading, rows, orders, states, likely


def prepare(reading: dict, rows: dict, orders: dict, states: dict, likely: dict) -> None:
    ids, settled = set(), set()
    for (name, period), order in orders.items():
        mine = {i: states[name, i] for i in order}
        guess = {i: likely.get((name, i), ()) for i in order}
        for layer, quota in LAYERS[period].items():
            waiting, end, found = find_open(order, mine, guess, layer, quota)
            ids |= set(waiting)
            settled |= {i for i in order[:end] if mine[i] in DRIVING or mine[i] == "mention"}
            print(f"{name}, {period}, {layer}: {found} of {quota + 1} at place {end} of {len(order)}, {len(waiting)} to read", file=sys.stderr)
    if not ids:
        ids = find_unsettled(rows, orders, states, likely)
        print(f"both lists complete; {len(ids)} of their works have the other activity or a mark open", file=sys.stderr)
    number = len(reading["rounds"]) + 1
    rng = random.Random(SEED + number)
    # a work whose only file was wrong: another file of the same work, once
    everything = {i: row for name in rows for i, row in rows[name].items()}
    new_files, checks = {}, []
    if number == 2:  # noqa: PLR2004
        checks = rng.sample(sorted(settled - ids), CHECKS)
    wrong = [i for i, given in read_answers(reading).items() if not given and i not in reading["new_files"]]
    with zipfile.ZipFile(ZIP) as corpus:
        names = corpus.namelist()
        for i in wrong:
            member = everything[i]["member"]
            others = sorted(n for n in names if n.startswith(member.rsplit("/", 1)[0] + "/") and n != member and n.endswith(".xml"))
            if others:
                new_files[i] = others[0]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(others[0]), others[0])), encoding="utf-8")
    print(f"{len(wrong)} works with a wrong file not replaced yet, {len(new_files)} have another", file=sys.stderr)
    work_ids = sorted(ids | set(checks) | set(new_files))
    if not work_ids:
        print("nothing left to read", file=sys.stderr)
        return
    rng.shuffle(work_ids)
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    agents = []
    for n, k in enumerate(range(0, len(work_ids), BATCH), start=1):
        agent, works = f"reading-h{number}{n:02d}-c1", work_ids[k : k + BATCH]
        listed = []
        for i in works:
            row = everything[i]
            of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
            if not (TEXTS / f"{i}.txt").exists():
                raise FileNotFoundError(f"no dialogue of {i}")
            listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
        out = f"runs/shared/run_e/reading/{agent}"
        (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
        text = prompt.format(name=agent, root=ROOT, n=len(works), works="\n".join(listed), out=out)
        (RUN / "rendered/reading" / f"{agent}.md").write_text(text, encoding="utf-8")
        agents.append({"name": agent, "works": works})
        print(agent)
    reading["rounds"].append({"agents": agents, "checks": sorted(checks)})
    reading["new_files"] |= new_files
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(work_ids), "works,", len(checks), "of them a check,", len(agents), "agents", file=sys.stderr)


def settle_mark(votes: Sequence[bool]) -> str:
    """What most readers say; a tie is open until MAX_READERS, then no."""
    if votes and 2 * sum(votes) == len(votes) and len(votes) < MAX_READERS:
        return OPEN
    return "yes" if 2 * sum(votes) > len(votes) else "no"


def get_marks(work: str, answers: Answers, earlier: Answers) -> dict[str, str]:
    """Both activities, and the marks. Those on research come from the readers who find that it drives the story."""
    given = answers[work]
    research = [a["research"] for a in given if a["research"]["relevance"] in DRIVING]
    return {activity: get_state(work, activity, answers, earlier) for activity in ACTIVITY.values()} | {
        "genetic_drives": settle_mark([a["genetic"] in DRIVING for a in given]),
        "changes_healthy_people": settle_mark(["change_healthy_people" in x["aim"] for x in research]),
        "on_people_or_oneself": settle_mark([bool({"people", "oneself"} & {*x["on"]}) for x in research])}


def take_all(orders: dict, states: dict, likely: dict) -> dict[tuple[str, str, str], Kept]:
    kept = {}
    for (name, period), order in orders.items():
        mine, guess = {i: states[name, i] for i in order}, {i: likely.get((name, i), ()) for i in order}
        for layer, quota in LAYERS[period].items():
            kept[name, period, layer] = take(order, mine, guess, layer, quota)
    return kept


def find_unsettled(rows: dict, orders: dict, states: dict, likely: dict) -> set[str]:
    answers, earlier = read_answers(json.loads((HERE / "reading.json").read_text(encoding="utf-8"))), load_answers(load_reading())
    works = {i for kept in take_all(orders, states, likely).values() for i in kept.works}
    return {i for i in works if OPEN in get_marks(i, answers, earlier).values()}


def select(reading: dict, rows: dict, orders: dict, states: dict, likely: dict) -> None:
    answers, earlier = read_answers(reading), load_answers(load_reading())
    episodes = json.loads((HERE.parent / "draw/episodes.json").read_text(encoding="utf-8"))
    episodes |= json.loads((HERE / "more/episodes.json").read_text(encoding="utf-8"))
    why = {"scientists": reading["why"], "practitioners": load_reading()["why"] | reading["more"]}
    lists, lines = {name: [] for name in ACTIVITY}, ["# The lists of medical practitioners and medical scientists", ""]
    for (name, period, layer), kept in take_all(orders, states, likely).items():
        out, order = rows[name][kept.first_left_out], orders[name, period]
        before = Counter(states[name, i] for i in order[: order.index(kept.first_left_out)])
        lines += [f"## {name.capitalize()}, {period}, {ACTIVITY[name]} {layer} ({len(kept.works)})", "",
                  f"First left out: {out['title']} ({out['imdb']}), number {out['number']}, place {out['place']}. Drawn before it: "
                  f"{', '.join(f'{k} {n}' for k, n in sorted(before.items()))}.", ""]
        for i in kept.works:
            row, marks = rows[name][i], get_marks(i, answers, earlier)
            share = READ_SHARE if "tenth" in why[name].get(i, "") else 1.0
            chance = calc_chance(float(row["rate"]), float(out["place"]), float(row["chance_within"]), share)
            files = int(row["files"]) if "files" in row else episodes[row["unit"]]
            lists[name].append({
                "imdb_id": i, "title": row["title"], "year": int(row["year"]), "period": period,
                "type": "episode" if row["kind"] == "series" else "film", "series": row["series_title"] or "none",
                "series_id": row["unit"], "layer": layer, **marks, "readers": len(answers[i]),
                "number": int(row["number"]), "rate": row["rate"], "chance_within": row["chance_within"], "place_left_out": out["place"], "files": files,
                "chance": f"{chance:.9g}", "weight": f"{calc_weight(chance, files):.9g}",
                "coded_for_genetics": "yes" if (ROOT / "works/codings" / i).is_dir() else "no",
                "member": reading["new_files"].get(i, row["member"])})
            of = f", episode of {row['series_title']}" if row["series_title"] else ""
            lines.append(f"- {row['title']} ({row['year']}{of}), {i}; treating {marks['treating']}, research {marks['research']}. {answers[i][0]['story']}")
        lines.append("")
    (HERE / "lists.json").write_text(json.dumps(lists, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "lists.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for name, works in lists.items():
        print(name, len(works), "works,", len({w["series_id"] for w in works}), "films and series")
        for key in ("layer", "type", "treating", "research", "genetic_drives", "changes_healthy_people", "on_people_or_oneself", "coded_for_genetics"):
            print("  ", key, dict(Counter(w[key] for w in works)))
    print("in both lists:", [w["title"] for w in lists["scientists"] if w["imdb_id"] in {x["imdb_id"] for x in lists["practitioners"]}])


def test() -> None:
    assert settle(["central"], sure=False) == "central"
    assert settle(["relevant"], sure=False) == settle(["mention"], sure=False) == settle([], sure=True) == OPEN
    assert settle(["relevant"], sure=True) == "relevant"
    assert settle(["relevant", "mention"], sure=True) == settle(["central", "relevant"], sure=True) == OPEN
    assert settle(["relevant", "mention", "mention"], sure=False) == "mention"
    assert settle(["none", "mention"], sure=True) == "none"
    assert settle(["central", "relevant", "central", "none"], sure=True) == "central"
    assert settle(["central", "central", "relevant", "relevant", "none"], sure=True) == "relevant"  # MAX_READERS: the lower one
    states = {"a": "central", "b": OPEN, "c": "relevant", "d": "none", "e": "central", "f": "relevant", "g": OPEN}
    likely = {"b": ("central", "relevant"), "g": ("mention", "relevant")}
    assert find_open("abcdefg", states, likely, "central", 1) == (["b"], 2, 2)
    assert find_open("abcdefg", states, likely, "relevant", 1) == (["b"], 6, 2)
    assert find_open("abcdefg", states, likely, "relevant", 2) == (["b", "g"], 7, 2)
    assert find_open("abcdefg", states, likely | {"b": ("mention", "relevant")}, "central", 1) == ([], 5, 2)
    for waits_or_short in (("central", 1), ("relevant", 2)):  # b waits; f is the second and last relevant work
        try:
            take("abcdefg", states, likely, *waits_or_short)
        except ValueError:
            continue
        raise AssertionError(waits_or_short)
    # a lone unsure mention before the cut waits for a reader of the relevant layer
    assert get_likely(["mention"], 1) == ("mention", "relevant")
    assert find_open("abc", {"a": OPEN, "b": "relevant", "c": "relevant"}, {"a": get_likely(["mention"], 1)}, "relevant", 1) == (["a"], 3, 2)
    assert get_likely(["relevant", "central"], 1) == ("central", "relevant")
    states["b"] = "mention"
    assert take("abcdefg", states, likely, "central", 1) == Kept(["a"], "e")
    treat = {"treating": {"relevance": "relevant"}, "research": {"relevance": "none"}, "sure": "yes", "is_fiction": "yes"}
    old = {"fields": [{"field": "medical", "relevance": "central"}]}
    assert get_votes("w", "treating", {"w": [treat]}, {"w": [old]}) == ["relevant", "central"]
    treat = treat | {"research": {"relevance": "central"}}
    assert get_votes("w", "treating", {"w": [treat]}, {"w": [old]}) == ["relevant"]
    assert get_votes("w", "research", {"w": [treat]}, {"w": [old]}) == ["central"]
    # majorities within a side, five votes, six votes
    assert settle(["central", "relevant", "mention"], sure=True) == OPEN
    assert settle(["central", "relevant", "relevant", "none", "none"], sure=True) == "relevant"
    assert settle(["central", "central", "none", "none"], sure=True) == OPEN
    assert settle(["central", "central", "relevant", "none", "none", "none"], sure=True) == "none"
    # the state of a work
    unsure = treat | {"research": {"relevance": "relevant"}, "sure": "no"}
    not_fiction = treat | {"is_fiction": "no"}
    for given, state in (([], NO_FILE), ([not_fiction], NOT_FICTION), ([not_fiction, treat], "central"), ([not_fiction, not_fiction, treat], NOT_FICTION),
                         ([treat], "central"), ([unsure], OPEN), ([unsure, unsure], "relevant")):
        assert get_state("w", "research", {"w": given}, {}) == state, (state, get_state("w", "research", {"w": given}, {}))
    assert [settle_mark(v) for v in ([], [True], [True, False], [True, False, False], [True, True, False])] == ["no", "yes", OPEN, "no", "yes"]
    assert math.isclose(calc_chance(0.5, 0.4, 0.25, 1.0), 0.05)
    assert math.isclose(calc_weight(0.05, 8), 2.5)
    assert calc_chance(1.0, 3.0, 1.0, 1.0) == 1
    assert math.isclose(calc_chance(1.0, 0.5, 1.0, 0.1), 0.05)
    assert [sum(q[layer] for q in LAYERS.values()) for layer in ("central", "relevant")] == [61, 39]
    assert [sum(q.values()) for q in LAYERS.values()] == [3, 27, 35, 35]
    assert [get_period(y) for y in ("1959", "1960", "1989", "1990", "2009", "2010")] == [
        "before 1960", "1960-1989", "1960-1989", "1990-2009", "1990-2009", "2010 on"]
    print("all tests pass")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("test", "next", "select"))
    command = parser.parse_args().command
    if command == "test":
        test()
    elif command == "next":
        prepare(*load())
    else:
        select(*load())


if __name__ == "__main__":
    main()
