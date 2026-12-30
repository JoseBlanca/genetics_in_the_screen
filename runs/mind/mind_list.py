"""The list of psychologists (runs/medical/decisions.md, 17), from the blind readings.

    uv run runs/mind/mind_list.py test       # the rules on made-up works
    uv run runs/mind/mind_list.py next       # the next readers; says when a layer is short and more of the draw has to be looked at
    uv run runs/mind/mind_list.py select     # psychologists.json and psychologists.md, once nothing is left to read

One draw serves the psychiatrists' list and this one. The psychiatrists' was made by this program on 28 December, is in lists.json and is coded, so
it is not made again; the psychologists' of lists.json is replaced by this one, where only psychologists, psychoanalysts, counsellors and therapists
count (the curator, 2026-12-29). The rules are those of the naturalists' list (nature/nature_list.py) and of the two medical ones
(medical/research/two_lists.py): in each period the first works whose acts of a kind are central, and the first whose acts are relevant,
until the numbers of LAYERS; a second reader for the unsure works that come before the place where a list is complete, and a third for ties.
More of the draw is looked at with make_reading.py. A work can be in both lists. Two more lists hold what was found on the way, with no numbers
to reach: `therapists`, where a therapist of no stated profession treats somebody, and `others`, where the psychology is done only by
psychiatrists or by people of other professions, nearly always an experiment."""

import argparse
import json
import random
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "nature")]
from nature_list import BATCH, DRIVING, LAYERS, LEVELS, NO_FILE, NOT_FICTION, OPEN, ROOT, TEXTS, ZIP  # noqa: E402
from nature_list import calc_chance_weight, find_limit, find_other_file, find_waiting, lines_of, read_table, take, two  # noqa: E402

RUN, SEED = ROOT / "runs/shared/run_m", 20270503
KIND = "psychological"
APART = "mind_not_stated"  # the kind of the therapists whose profession is never stated
KINDS = ("psychiatric", KIND, APART)
PROFESSIONS = {"psychiatrist", "psychiatric_staff", "psychologist", "psychoanalyst", "counsellor", "therapist_only", "other_scientist", "other", "not_stated"}
DOES = {"treats", "assesses", "confines", "experiments"}
THEIRS = {"psychologist", "psychoanalyst", "counsellor", "therapist_only"}  # whose psychology counts for the list
WRONG_FILES = {"tt0865892", "tt0687760"}  # the coders found the dialogue of another title in them; what the readers of the first rounds said does not count
N_ROUNDS_WRONG = 6
OF_THE_MIND = PROFESSIONS - {"other_scientist", "other", "not_stated"}


def get_relevance(a: dict, kind: str) -> str:
    """What a reader says of a kind. Psychology done only by others than THEIRS counts as none in the psychologists' list (the curator, 2026-12-29)."""
    doing = {one["profession"] for one in a["people"] if one["kind"] == KIND}
    return "none" if kind == KIND and doing and not doing & THEIRS else a[kind]["relevance"]


def get_state(given: Sequence[dict], kind: str) -> str:
    if not given:
        return NO_FILE
    if 2 * sum(a["is_fiction"] == "no" for a in given) > len(given):
        return NOT_FICTION
    return two.settle([get_relevance(a, kind) for a in given], all(a["sure"] == "yes" for a in given))


def find_wrong_values(a: dict) -> dict[str, object]:
    """The fields of an answer with a value outside their closed set, and the kinds that drive the story with nobody listed in them."""
    wrong: dict[str, object] = {k: a[k]["relevance"] for k in KINDS if a[k]["relevance"] not in LEVELS}
    if a["genetic"] not in LEVELS:
        wrong["genetic"] = a["genetic"]
    wrong |= {k: a[k] for k in ("sure", "is_fiction") if a[k] not in ("yes", "no")}
    if a["file"] not in ("right", "partly", "wrong", "unreadable"):
        wrong["file"] = a["file"]
    for one in a["people"]:
        if one["profession"] not in PROFESSIONS or one["kind"] not in KINDS or not one["does"] or set(one["does"]) - DOES:
            wrong[f"people: {one['who']}"] = (one["profession"], one["kind"], one["does"])
    wrong |= {f"nobody in {k}": a[k]["relevance"] for k in KINDS if a[k]["relevance"] in DRIVING and all(one["kind"] != k for one in a["people"])}
    return wrong


def read_answers(reading: dict) -> dict[str, list[dict]]:
    answers: dict[str, list[dict]] = {}
    problems = []
    for n, agent in ((n, a) for n, r in enumerate(reading["rounds"], start=1) for a in r["agents"]):
        for i in agent["works"]:
            path = RUN / "reading" / agent["name"] / f"{i}.mind.json"
            a = json.loads(path.read_text(encoding="utf-8"))
            if a["imdb_id"] != i:
                problems.append(f"{path}: the answer is about {a['imdb_id']}")
            elif wrong := find_wrong_values(a):
                problems.append(f"{path}: wrong values: {wrong}")
            else:
                answers.setdefault(i, [])
                if a["file"] in ("right", "partly") and not (i in WRONG_FILES and n <= N_ROUNDS_WRONG):
                    answers[i].append(a)
    if problems:
        raise ValueError("\n".join(problems))
    return answers


def load() -> tuple[dict, dict, dict, dict, dict, dict]:
    """reading.json, the works looked at, their answers, their order in each period, and for each kind the state of each work and the values
    its readers gave."""
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    rows = {i: r for i, r in read_table(HERE / "sample.tsv").items() if int(r["number"]) <= reading["looked"][r["period"]]}
    answers = read_answers(reading)
    if missing := set(reading["why"]) - answers.keys():
        raise ValueError(f"to be read and without an answer: {missing}")
    orders: dict[str, list[str]] = {}
    for i, row in rows.items():
        orders.setdefault(row["period"], []).append(i)
    for period, order in orders.items():
        if [int(rows[i]["number"]) for i in order] != list(range(1, len(order) + 1)):
            raise ValueError(f"{period}: the works are not the first ones of the draw, in order")
    # a work where the local program saw no act on a mind counts as none, unless it fell in the random tenth
    states = {k: {i: get_state(answers[i], k) if i in answers else "none" for i in rows} for k in KINDS}
    likely = {k: {i: two.get_likely([get_relevance(a, k) for a in given], len(given)) for i, given in answers.items()} for k in KINDS}
    return reading, rows, answers, orders, states, likely


def write_round(reading: dict, rows: Mapping[str, Mapping[str, str]], ids: Sequence[str]) -> None:
    """Prompts and folders of a new round, which is added to reading.json; prints the agents' names."""
    prompt, number, agents = (HERE / "prompt_reading.md").read_text(encoding="utf-8"), len(reading["rounds"]) + 1, []
    if missing := [i for i in ids if not (TEXTS / f"{i}.txt").exists()]:
        raise FileNotFoundError(f"no dialogue of {missing}")
    for n, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works, listed = f"reading-r{number}{n:02d}-c1", ids[k : k + BATCH], []
        for i in works:
            row = rows[i]
            of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
            listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
        out = f"runs/shared/run_m/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True)
        text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
        (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
        agents.append({"name": name, "works": list(works)})
        print(name)
    reading["rounds"].append({"agents": agents})
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def find_replaceable(reading: dict, rows: dict, answers: dict, names: Sequence[str]) -> dict[str, str]:
    """The works whose only file was wrong and that have another one nobody read yet."""
    wrong = [i for i, given in answers.items() if not given and i not in reading["new_files"]]
    return {i: other for i in wrong if (other := find_other_file(names, rows[i]["member"]))}


def prepare() -> None:
    reading, rows, answers, orders, states, likely = load()
    ids = set()
    for period, order in orders.items():
        for layer, quota in LAYERS[period].items():
            waiting, end, found = find_waiting(order, states[KIND], likely[KIND], layer, quota)
            ids |= set(waiting)
            short = " SHORT" if found <= quota else ""
            print(f"{period}, {layer}: {found} of {quota + 1} at place {end} of {len(order)}, {len(waiting)} to read{short}", file=sys.stderr)
    with zipfile.ZipFile(ZIP) as corpus:
        others = find_replaceable(reading, rows, answers, corpus.namelist())
        for i, other in others.items():
            reading["new_files"][i] = other
            (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(other), other)), encoding="utf-8")
    works = sorted(ids | others.keys())
    print(f"{len(others)} works with a wrong file have another; {len(works)} works to read, {-(-len(works) // BATCH)} agents", file=sys.stderr)
    if works:
        random.Random(SEED + len(reading["rounds"])).shuffle(works)
        write_round(reading, rows, works)


def is_done_by_others(given: Sequence[dict]) -> bool:
    """Whether most readers find psychology that drives the story and none of THEIRS doing it."""
    return 2 * sum(a[KIND]["relevance"] in DRIVING and get_relevance(a, KIND) == "none" for a in given) > len(given)


def get_people(given: Sequence[dict], kind: str) -> dict[str, object]:
    """Who does the acts of this kind and what, as said by the readers who find that the kind drives the story."""
    people = [one for a in given if get_relevance(a, kind) in DRIVING for one in a["people"] if one["kind"] == kind]
    professions = {one["profession"] for one in people}
    return {
        "professions": sorted(professions),
        "does": sorted({x for one in people for x in one["does"]}),
        "counsellor": "yes" if "counsellor" in professions else "no",
        "somebody_of_the_profession": "yes" if professions & OF_THE_MIND else "no",  # no: only somebody else who experiments on minds
    }


def describe_work(i: str, row: Mapping[str, str], reading: dict, given: Sequence[dict], kind: str, layer: str) -> dict[str, object]:
    return {
        "imdb_id": i, "title": row["title"], "year": int(row["year"]), "period": row["period"], "type": "episode" if row["kind"] == "series" else "film",
        "series": row["series_title"] or "none", "series_id": row["unit"], "layer": layer, **get_people(given, kind),
        "genetic_drives": "yes" if 2 * sum(a["genetic"] in DRIVING for a in given) >= len(given) else "no",
        "readers": len(given), "number": int(row["number"]), "member": reading["new_files"].get(i, row["member"])}


def format_line(row: Mapping[str, str], i: str, content: str) -> str:
    of = f", episode of {row['series_title']}" if row["series_title"] else ""
    return f"- {row['title']} ({row['year']}{of}), {i}. {content}"


def get_content(given: Sequence[dict], kind: str, layer: str) -> str:
    return next(a[kind]["content"] for a in given if get_relevance(a, kind) == layer)


def select() -> None:
    reading, rows, answers, orders, states, likely = load()
    with zipfile.ZipFile(ZIP) as corpus:
        if untried := find_replaceable(reading, rows, answers, corpus.namelist()):
            raise ValueError(f"wrong files with another one that nobody read: {sorted(untried)}; run `next`")
    drawn, works = read_table(HERE / "order.tsv"), []
    lines = ["# The list of psychologists", "", "By runs/mind/mind_list.py; do not edit. Not for coders.", ""]
    psychiatrists = {w["imdb_id"] for w in json.loads((HERE / "lists.json").read_text(encoding="utf-8"))["psychiatrists"]}
    for period, order in orders.items():
        for layer, quota in LAYERS[period].items():
            kept, left_out = take(order, states[KIND], likely[KIND], layer, quota)
            limit = find_limit(drawn, period, len(order), left_out)
            place = drawn[limit]["place"]
            what = "First left out" if left_out else "All those found were taken. First work not looked at"
            lines += [f"## {period}, {layer} ({len(kept)} of {quota})", "", f"{what}: {drawn[limit]['title']} ({limit}), number {drawn[limit]['number']}, place {place}.", ""]
            for i in kept:
                row = rows[i]
                chance, weight = calc_chance_weight(row, place, reading["why"][i])
                works.append(describe_work(i, row, reading, answers[i], KIND, layer) | {
                    "rate": row["rate"], "chance_within": row["chance_within"], "place_limit": place, "limit_is": "first left out" if left_out else "first not looked at",
                    "files": int(row["files"]), "chance": f"{chance:.9g}", "weight": f"{weight:.9g}", "in_both": "yes" if i in psychiatrists else "no"})
                lines.append(format_line(row, i, get_content(answers[i], KIND, layer)))
            lines.append("")
    therapists = []
    lines += ["## Therapists of no stated profession, in the works looked at", ""]
    for i in rows:
        if states[APART][i] in DRIVING or (states[APART][i] == OPEN and any(a[APART]["relevance"] in DRIVING for a in answers[i])):
            layer = states[APART][i]
            shown = layer if layer != OPEN else next(a[APART]["relevance"] for a in answers[i] if a[APART]["relevance"] in DRIVING)
            therapists.append(describe_work(i, rows[i], reading, answers[i], APART, shown) | {"settled": "no" if layer == OPEN else "yes"})
            lines.append(format_line(rows[i], i, get_content(answers[i], APART, shown)))
    others = []
    lines += ["", "## Psychology done only by others, in the works looked at", ""]
    for i in rows:
        if i in answers and states[KIND][i] not in (*DRIVING, OPEN, NOT_FICTION) and is_done_by_others(answers[i]):
            said = next(a[KIND] for a in answers[i] if a[KIND]["relevance"] in DRIVING)
            others.append({"imdb_id": i, "title": rows[i]["title"], "year": int(rows[i]["year"]), "period": rows[i]["period"], "relevance": said["relevance"], "content": said["content"]})
            lines.append(format_line(rows[i], i, said["content"]))
    lists = {"psychologists": works, "therapists": therapists, "others": others}
    (HERE / "psychologists.json").write_text(json.dumps(lists, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "psychologists.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print({name: len(found) for name, found in lists.items()}, "| in the psychiatrists' list too:", sum(w["in_both"] == "yes" for w in works))
    print(dict(Counter((w["period"], w["layer"]) for w in works)))
    for key in ("type", "counsellor", "genetic_drives", "readers"):
        print("  ", key, dict(Counter(w[key] for w in works)))
    print("   professions", dict(Counter(p for w in works for p in w["professions"])))


def make_answer(psychological: str, *, profession: str = "psychologist", sure: str = "yes", fiction: str = "yes") -> dict:
    kinds = {k: {"relevance": "none", "content": "none"} for k in KINDS} | {"psychological": {"relevance": psychological, "content": "x"}}
    people = [{"who": "A", "profession": profession, "words": "x", "kind": "psychological", "does": ["treats"]}]
    return {"imdb_id": "a", "is_fiction": fiction, "file": "right", "sure": sure, "genetic": "none", "people": people, **kinds}


def test() -> None:
    central, unsure = make_answer("central"), make_answer("mention", sure="no")
    for given, state in (([], NO_FILE), ([central], "central"), ([make_answer("central", fiction="no")], NOT_FICTION), ([unsure], OPEN), ([unsure, unsure], "mention"), ([unsure, central], OPEN)):
        assert get_state(given, "psychological") == state, (state, get_state(given, "psychological"))
    assert get_state([central], "psychiatric") == "none"
    assert find_wrong_values(central) == {}
    psychiatrist, both = make_answer("central", profession="psychiatrist"), make_answer("central", profession="other_scientist")
    both["people"].append(central["people"][0])
    nobody = make_answer("mention") | {"people": []}
    treated = central["people"][0] | {"kind": "mind_not_stated"}  # a psychologist whose own acts are of another kind
    elsewhere = make_answer("central", profession="other") | {"people": [make_answer("central", profession="other")["people"][0], treated]}
    for a, relevance in ((central, "central"), (psychiatrist, "none"), (both, "central"), (nobody, "mention"), (elsewhere, "none"), (make_answer("relevant", profession="counsellor"), "relevant")):
        assert get_relevance(a, "psychological") == relevance, (relevance, a["people"])
    assert get_relevance({"psychiatric": {"relevance": "central"}, "people": []}, "psychiatric") == "central"  # the other kinds as the reader says
    assert get_state([psychiatrist], "psychological") == "none"
    assert [is_done_by_others(given) for given in ([psychiatrist], [central], [nobody], [psychiatrist, central], [psychiatrist, psychiatrist, central])] == [True, False, False, False, True]
    assert get_state([psychiatrist, central], "psychological") == OPEN
    assert find_wrong_values(central | {"people": []}) == {"nobody in psychological": "central"}
    assert find_wrong_values(make_answer("centre", profession="shrink")) == {"psychological": "centre", "people: A": ("shrink", "psychological", ["treats"])}
    people = get_people([central, make_answer("relevant", profession="counsellor"), make_answer("mention", profession="other")], "psychological")
    assert people == {"professions": ["counsellor", "psychologist"], "does": ["treats"], "counsellor": "yes", "somebody_of_the_profession": "yes"}
    assert get_people([make_answer("central", profession="other_scientist")], "psychological")["professions"] == []  # does not count for this list
    rows, answers = {"a": {"member": "x/1/b.xml"}, "b": {"member": "x/2/b.xml"}}, {"a": [], "b": [central]}
    assert find_replaceable({"new_files": {}}, rows, answers, ["x/1/a.xml", "x/1/b.xml", "x/2/a.xml"]) == {"a": "x/1/a.xml"}
    assert find_replaceable({"new_files": {"a": "x/1/a.xml"}}, rows, answers, ["x/1/a.xml", "x/1/b.xml"]) == {}
    assert {p: sum(q.values()) for p, q in LAYERS.items()} == {"before 1960": 3, "1960-1989": 27, "1990-2009": 35, "2010 on": 35}
    print("all tests pass")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("test", "next", "select"))
    {"test": test, "next": prepare, "select": select}[parser.parse_args().command]()


if __name__ == "__main__":
    main()
