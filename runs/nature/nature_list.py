"""The naturalists' list (runs/medical/decisions.md, 10 and 12), from the blind readings.

    uv run runs/nature/nature_list.py test
    uv run runs/nature/nature_list.py extend [--dry-run]   # once: the agents' reading of more/sample.tsv, by the rule of make_reading.py
    uv run runs/nature/nature_list.py next                 # the next readers, by the rules of two_lists.py
    uv run runs/nature/nature_list.py select               # lists.json and lists.md, once nothing is left to read

The rules are those of the two medical lists (medical/research/two_lists.py, reviewed 2026-12-25), with one difference: when the draw is read to
its end and a layer has fewer works than wanted, all of them are taken (decision 12). The chance then depends on the place of the first work
of the draw that was not looked at, and not on that of the first work left out of the layer. A layer of central works that is short also
gets a second reader for the works that a single unsure reader called relevant, which could otherwise be missed."""

import argparse
import csv
import json
import random
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "medical/research")]
import two_lists as two  # noqa: E402
from reading_rule import TENTH, find_reason  # noqa: E402
from two_lists import BATCH, DRIVING, LAYERS, LEVELS, NOT_FICTION, NO_FILE, OPEN, ROOT, TEXTS, ZIP, lines_of  # noqa: E402

RUN, SEED = ROOT / "runs/shared/run_f", 20270303
STUDY_MARKS = {  # asked only to the readers who find that the study of nature drives the story; None: the work does not say
    "experiments": lambda a: "yes" in a["nature"]["experiment"] if {"yes", "no"} & set(a["nature"]["experiment"]) else None,
    "defends_nature": lambda a: a["nature"]["defends_nature"] == "yes",
}
MARKS = {
    "medical_research_drives": lambda a: a["medical_research"]["relevance"] in DRIVING,
    "treating_drives": lambda a: a["treating"]["relevance"] in DRIVING,
    "genetic_drives": lambda a: a["genetic"] in DRIVING,
}
NOT_STATED = "not_stated"
ALLOWED = {
    "studied": {"animals", "plants", "environment", "fossils", "other_planet"},
    "experiment": {"yes", "no", NOT_STATED},
    "cost_to_animal": {"none", "disturbance", "injury_or_death", NOT_STATED, "not_applicable"},
}


def get_state(given: Sequence[dict]) -> str:
    if not given:
        return NO_FILE
    if 2 * sum(a["is_fiction"] == "no" for a in given) > len(given):
        return NOT_FICTION
    return two.settle([a["nature"]["relevance"] for a in given], all(a["sure"] == "yes" for a in given))


def find_waiting(order: Sequence[str], states: Mapping[str, str], likely: Mapping[str, tuple[str, ...]], layer: str, quota: int) -> tuple[list[str], int, int]:
    """As find_open of two_lists.py, and, when the central layer is short, also the works a single unsure reader called relevant."""
    waiting, end, found = two.find_open(order, states, likely, layer, quota)
    if layer == "central" and found <= quota:
        waiting = [i for i in order if i in waiting or (states[i] == OPEN and likely[i] == ("relevant",))]
    return waiting, end, found


def take(order: Sequence[str], states: Mapping[str, str], likely: Mapping[str, tuple[str, ...]], layer: str, quota: int) -> tuple[list[str], str]:
    """The works of a layer, and the first one left out of it, "" when all of them were taken."""
    if waiting := find_waiting(order, states, likely, layer, quota)[0]:
        raise ValueError(f"{layer}: {len(waiting)} works still need a reader")
    works = [w for w in order if states[w] == layer]
    return (works[:quota], works[quota]) if len(works) > quota else (works, "")


def read_table(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}


def find_limit(drawn: Mapping[str, Mapping[str, str]], period: str, n_looked: int, left_out: str) -> str:
    """The work whose place the chances of a layer depend on: the first left out of it or, when all were taken, the first not looked at."""
    return left_out or next(i for i, r in drawn.items() if r["period"] == period and int(r["number"]) == n_looked + 1)


def calc_chance_weight(row: Mapping[str, str], place: str, reason: str) -> tuple[float, float]:
    chance = two.calc_chance(float(row["rate"]), float(place), float(row["chance_within"]), two.READ_SHARE if reason == TENTH else 1.0)
    return chance, two.calc_weight(chance, int(row["files"]))


def find_wrong_values(a: dict) -> dict[str, object]:
    """The fields of an answer with a value outside their closed set."""
    nature = a["nature"]
    levels = {"nature": nature["relevance"], "medical_research": a["medical_research"]["relevance"], "treating": a["treating"]["relevance"], "genetic": a["genetic"]}
    wrong: dict[str, object] = {k: v for k, v in levels.items() if v not in LEVELS}
    wrong |= {k: v for k, v in (("sure", a["sure"]), ("is_fiction", a["is_fiction"]), ("defends_nature", nature["defends_nature"])) if v not in ("yes", "no")}
    wrong |= {k: nature[k] for k, allowed in ALLOWED.items() if set(nature[k]) - allowed}
    if a["file"] not in ("right", "partly", "wrong", "unreadable"):
        wrong["file"] = a["file"]
    if nature["relevance"] in DRIVING and not nature["experiment"]:
        wrong["experiment"] = []
    return wrong


def read_answers(reading: dict) -> dict[str, list[dict]]:
    answers: dict[str, list[dict]] = {}
    for agent in (a for r in reading["rounds"] for a in r["agents"]):
        for i in agent["works"]:
            path = RUN / "reading" / agent["name"] / f"{i}.nature.json"
            a = json.loads(path.read_text(encoding="utf-8"))
            if a["imdb_id"] != i:
                raise ValueError(f"{path}: the answer is about {a['imdb_id']}")
            if wrong := find_wrong_values(a):
                raise ValueError(f"{path}: wrong values: {wrong}")
            answers.setdefault(i, [])
            if a["file"] in ("right", "partly"):
                answers[i].append(a)
    return answers


def load() -> tuple[dict, dict, dict, dict, dict, dict]:
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    rows = read_table(HERE / "sample.tsv") | (read_table(HERE / "more/sample.tsv") if "extended" in reading else {})
    answers = read_answers(reading)
    if missing := set(reading["why"]) - answers.keys():
        raise ValueError(f"to be read and without an answer: {missing}")
    orders: dict[str, list[str]] = {}
    for i, row in rows.items():
        orders.setdefault(row["period"], []).append(i)
    for period, order in orders.items():
        if [int(rows[i]["number"]) for i in order] != list(range(1, len(order) + 1)):
            raise ValueError(f"{period}: the works are not the first ones of the draw, in order")
    # a work where the local program saw nobody study nature counts as none, unless it fell in the random tenth
    states = {i: get_state(answers[i]) if i in answers else "none" for i in rows}
    likely = {i: two.get_likely([a["nature"]["relevance"] for a in given], len(given)) for i, given in answers.items()}
    return reading, rows, answers, orders, states, likely


def write_round(reading: dict, rows: dict, ids: Sequence[str]) -> None:
    """Prompts and folders of a new round, which is added to reading.json; prints the agents' names."""
    prompt, number, agents = (HERE / "prompt_reading.md").read_text(encoding="utf-8"), len(reading["rounds"]) + 1, []
    if missing := [i for i in ids if not (TEXTS / f"{i}.txt").exists()]:
        raise FileNotFoundError(f"no dialogue of {missing}")
    for n, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works, listed = f"reading-h{number}{n:02d}-c1", ids[k : k + BATCH], []
        for i in works:
            row = rows[i]
            of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
            listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
        out = f"runs/shared/run_f/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
        text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
        (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
        agents.append({"name": name, "works": list(works)})
        print(name)
    reading["rounds"].append({"agents": agents})
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def extend(*, dry_run: bool) -> None:
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    if "extended" in reading:
        raise SystemExit("already made")
    rows = read_table(HERE / "more/sample.tsv")
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "more/qwen_nature.jsonl").read_text(encoding="utf-8").splitlines())}
    why = {i: reason for i in rows if (reason := find_reason(local.get(i)))}
    rng = random.Random(SEED)
    rest = sorted(rows.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), TENTH)
    ids = sorted(why)
    rng.shuffle(ids)
    print(dict(Counter(why.values())), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH), file=sys.stderr)
    if dry_run:
        return
    with zipfile.ZipFile(ZIP) as corpus:
        for i in ids:
            (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(rows[i]["member"]), rows[i]["member"])), encoding="utf-8")
    reading["why"] |= why
    reading["extended"] = "2026-12-25"
    write_round(reading, rows, ids)


def find_other_file(names: Sequence[str], member: str) -> str:
    """Another dialogue file of the same work, "" when there is none."""
    return min((n for n in names if n.startswith(member.rsplit("/", 1)[0] + "/") and n != member and n.endswith(".xml")), default="")


def replace_wrong_files(reading: dict, rows: dict, answers: dict) -> set[str]:
    """A work whose only file was wrong gets another file of the same work, once."""
    wrong, found = [i for i, given in answers.items() if not given and i not in reading["new_files"]], set()
    with zipfile.ZipFile(ZIP) as corpus:
        names = corpus.namelist()
        for i in wrong:
            if other := find_other_file(names, rows[i]["member"]):
                reading["new_files"][i] = other
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(other), other)), encoding="utf-8")
                found.add(i)
    print(f"{len(wrong)} works with a wrong file not replaced yet, {len(found)} have another", file=sys.stderr)
    return found


def get_marks(given: Sequence[dict]) -> dict[str, str]:
    marks = {}
    for name, is_so in STUDY_MARKS.items():
        votes = [v for a in given if a["nature"]["relevance"] in DRIVING and (v := is_so(a)) is not None]
        marks[name] = two.settle_mark(votes) if votes else NOT_STATED
    return marks | {name: two.settle_mark([is_so(a) for a in given]) for name, is_so in MARKS.items()}


def prepare() -> None:
    reading, rows, answers, orders, states, likely = load()
    ids = set()
    for period, order in orders.items():
        for layer, quota in LAYERS[period].items():
            waiting, end, found = find_waiting(order, states, likely, layer, quota)
            ids |= set(waiting)
            print(f"{period}, {layer}: {found} of {quota + 1} at place {end} of {len(order)}, {len(waiting)} to read", file=sys.stderr)
    ids |= replace_wrong_files(reading, rows, answers)
    if not ids:
        kept = {i for period, order in orders.items() for layer, quota in LAYERS[period].items() for i in take(order, states, likely, layer, quota)[0]}
        ids = {i for i in kept if OPEN in get_marks(answers[i]).values()}
        print(f"the list is complete; {len(ids)} of its works have a mark open", file=sys.stderr)
    if not ids:
        print("nothing left to read", file=sys.stderr)
        return
    works = sorted(ids)
    random.Random(SEED + len(reading["rounds"])).shuffle(works)
    print(len(works), "works,", -(-len(works) // BATCH), "agents", file=sys.stderr)
    write_round(reading, rows, works)


def select() -> None:
    reading, rows, answers, orders, states, likely = load()
    with zipfile.ZipFile(ZIP) as corpus:
        names = corpus.namelist()
    if untried := [i for i, given in answers.items() if not given and i not in reading["new_files"] and find_other_file(names, rows[i]["member"])]:
        raise ValueError(f"wrong files with another one that nobody read: {untried}; run `next`")
    works, lines, drawn = [], ["# The naturalists' list", ""], read_table(HERE / "order.tsv")
    for period, order in orders.items():
        for layer, quota in LAYERS[period].items():
            kept, left_out = take(order, states, likely, layer, quota)
            limit = find_limit(drawn, period, len(order), left_out)
            place, before = drawn[limit]["place"], Counter(states[i] for i in (order[: order.index(left_out)] if left_out else order))
            what = "First left out" if left_out else "All those found were taken. First work not looked at"
            lines += [f"## {period}, {layer} ({len(kept)} of {quota})", "", f"{what}: {drawn[limit]['title']} ({limit}), number {drawn[limit]['number']}, place {place}. "
                      f"Drawn before it: {', '.join(f'{k} {n}' for k, n in sorted(before.items()))}.", ""]
            for i in kept:
                row, marks = rows[i], get_marks(answers[i])
                if OPEN in marks.values():
                    raise ValueError(f"{i}: a mark is open: {marks}; run `next`")
                chance, weight = calc_chance_weight(row, place, reading["why"][i])
                agreeing = [a for a in answers[i] if a["nature"]["relevance"] == layer]
                works.append({
                    "imdb_id": i, "title": row["title"], "year": int(row["year"]), "period": period, "type": "episode" if row["kind"] == "series" else "film",
                    "series": row["series_title"] or "none", "series_id": row["unit"], "layer": layer, **marks,
                    "studied": sorted({x for a in agreeing for x in a["nature"]["studied"]}), "readers": len(answers[i]), "number": int(row["number"]),
                    "rate": row["rate"], "chance_within": row["chance_within"], "place_limit": place, "limit_is": "first left out" if left_out else "first not looked at",
                    "files": int(row["files"]), "chance": f"{chance:.9g}", "weight": f"{weight:.9g}",
                    "coded_for_genetics": "yes" if (ROOT / "works/codings" / i).is_dir() else "no", "member": reading["new_files"].get(i, row["member"])})
                of = f", episode of {row['series_title']}" if row["series_title"] else ""
                lines.append(f"- {row['title']} ({row['year']}{of}), {i}. {agreeing[0]['nature']['content']}")
            lines.append("")
    (HERE / "lists.json").write_text(json.dumps({"naturalists": works}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "lists.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(works), "works,", len({w["series_id"] for w in works}), "films and series;", dict(Counter((w["period"], w["layer"]) for w in works)))
    for key in ("layer", "type", *STUDY_MARKS, *MARKS, "coded_for_genetics"):
        print("  ", key, dict(Counter(w[key] for w in works)))


LOCAL = {"relevance": "none", "is_fiction": True, "readable": "yes", "file_matches_title": "yes"}


def test_chances() -> None:
    drawn = {"a": {"period": "p", "number": "2"}, "b": {"period": "q", "number": "2"}, "c": {"period": "q", "number": "3"}}
    assert find_limit(drawn, "q", 1, "") == "b"
    assert find_limit(drawn, "q", 1, "c") == "c"
    row = {"rate": "2", "chance_within": "0.25", "files": "4"}
    for reason, chance, weight in (("study of nature seen", 0.05, 5.0), (TENTH, 0.005, 50.0)):  # 2 x 0.1 x 0.25; 1 / (0.05 x 4)
        got = calc_chance_weight(row, "0.1", reason)
        assert abs(got[0] - chance) < 1e-12 and abs(got[1] - weight) < 1e-9, got


def test_marks() -> None:
    def answer(relevance: str, experiment: list[str], defends: str = "no", research: str = "none") -> dict:
        return {"file": "right", "is_fiction": "yes", "sure": "yes", "genetic": "none", "treating": {"relevance": "none"}, "medical_research": {"relevance": research},
                "nature": {"relevance": relevance, "studied": [], "cost_to_animal": [], "experiment": experiment, "defends_nature": defends}}

    marks = get_marks([answer("central", ["no", "yes"], "yes", "relevant")])
    assert marks == {"experiments": "yes", "defends_nature": "yes", "medical_research_drives": "yes", "treating_drives": "no", "genetic_drives": "no"}
    for given, value in (([answer("central", ["no"])], "no"), ([answer("central", ["not_stated"])], NOT_STATED),
                         ([answer("central", ["not_stated"]), answer("central", ["yes"])], "yes"), ([answer("mention", ["no"]), answer("central", ["yes"])], "yes"),
                         ([answer("central", ["no"]), answer("central", ["yes"])], OPEN)):
        assert get_marks(given)["experiments"] == value, (value, given)
    assert find_wrong_values(answer("central", ["yes"])) == {}
    assert find_wrong_values(answer("central", ["Yes"], "maybe")) == {"experiment": ["Yes"], "defends_nature": "maybe"}


def test() -> None:
    two.test()
    a = {"is_fiction": "yes", "sure": "yes", "nature": {"relevance": "central"}}
    unsure = a | {"sure": "no", "nature": {"relevance": "mention"}}
    for given, state in (([], NO_FILE), ([a], "central"), ([a | {"is_fiction": "no"}], NOT_FICTION), ([unsure], OPEN), ([unsure, a], OPEN), ([unsure, unsure], "mention"), ([a, a | {"is_fiction": "no"}], "central")):
        assert get_state(given) == state, (state, get_state(given))
    states = {"a": "central", "b": "relevant", "c": "central", "d": "none"}
    assert take("abcd", states, {}, "central", 1) == (["a"], "c")
    assert take("abcd", states, {}, "central", 2) == (["a", "c"], "")
    assert take("abcde", dict(zip("abcde", ("central", "central", "relevant", "central", "central"), strict=True)), {}, "central", 2) == (["a", "b"], "d")
    # b, called relevant by one unsure reader, waits for a second one only when the central layer is short
    lone = states | {"b": OPEN, "d": "relevant"}
    assert find_waiting("abcd", lone, {"b": ("relevant",)}, "central", 1)[0] == []
    assert find_waiting("abcd", lone, {"b": ("relevant",)}, "central", 2)[0] == ["b"]
    assert find_waiting("abcd", lone, {"b": ("mention", "relevant")}, "central", 2)[0] == []
    assert find_other_file(["x/1/b.xml", "x/1/a.xml", "x/12/0.xml", "x/1/0.txt"], "x/1/b.xml") == "x/1/a.xml"
    assert find_other_file(["x/1/b.xml", "x/12/0.xml"], "x/1/b.xml") == ""
    test_chances()
    test_marks()
    for answer, reason in ((None, "not read by the local program"), (LOCAL, ""), (LOCAL | {"relevance": "mention"}, "study of nature seen"),
                           (LOCAL | {"is_fiction": False}, "file or fiction in doubt"), (LOCAL | {"readable": "no"}, "file or fiction in doubt"),
                           (LOCAL | {"file_matches_title": "no"}, "file or fiction in doubt")):
        assert find_reason(answer) == reason
    try:
        take("abcd", states | {"b": OPEN}, {"b": ("mention", "relevant")}, "relevant", 1)
    except ValueError:
        print("all tests pass")
    else:
        raise AssertionError("a work that waits for a reader was passed over")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("test", "extend", "next", "select"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run and args.command != "extend":
        parser.error("--dry-run is only for extend")
    if args.command == "extend":
        extend(dry_run=args.dry_run)
    else:
        {"test": test, "next": prepare, "select": select}[args.command]()


if __name__ == "__main__":
    main()
