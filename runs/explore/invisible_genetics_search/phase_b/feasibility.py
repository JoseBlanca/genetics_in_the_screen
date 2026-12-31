"""Counts for three reports. They use existing codings and the frozen selection; nothing is searched, drawn or coded.

uv run --locked python -I -B runs/explore/invisible_genetics_search/phase_b/feasibility.py STEP

works      works with approved and condemned uses of one technique -> tables/within_work.csv, tables/harm_and_judgement.csv
r012       works left for each application in R012's half          -> tables/r012_availability.csv
distance   titles by category of relation to the genetic step      -> tables/distance.csv
"""

import argparse
import gzip
import json
import logging
import re
import sys
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]  # python -I leaves the script's folder out of the path

import run_b as b

ROOT = HERE.parents[3]
CODINGS = ROOT / "results" / "codings"
R010 = ROOT / "runs" / "explore" / "everyday_genetics"
TECHNIQUES = frozenset({
    "engineering", "cloning", "selection", "molecular_test", "biologic", "mutagenesis", "assisted_reproduction", "contagion", "inference",
})  # fmt: skip
# Acts that apply the technology to somebody or something. Stopping, telling, hiding, holding and refusing do not.
APPLIES = frozenset({
    "create", "modify", "use", "care", "discover", "raise", "damage", "free", "substitute", "prevent", "transmit",
})  # fmt: skip
APPROVED, CONDEMNED = "endorsed", "condemned"
HELD = "held for R012"
ANY_YEAR = 0
DISTANCE = {
    "1 product used": ("insulin", "hepatitis_vaccine", "yeast_any", "bovine_hormone", "typed_tumour_drug"),
    "2 genetic information used as a means": (
        "organ_match", "organ_blood_group", "marrow_match", "tissue_typed", "dna_police", "trace_compared", "sample_taken",
        "blood_group_crime", "paternity", "dna_kinship", "dna_of_the_dead", "dna_exoneration", "horse_parentage", "germ_typed",
        "food_germ_typed", "hiv_resistance", "tumour_marker", "treatment_fitted",
    ),
    "3a inherited characteristics selected or transformed": (
        "choose_parents", "cross_animals", "breeding_stock", "bred_grain", "crop_variety", "disease_resistant_flock", "animal_dna_test",
        "yeast_strain", "insulin_source", "crop_mutation", "green_revolution", "hybrid_maize",
    ),
    "3b inherited characteristics investigated": (
        "carrier", "cancer_risk", "prenatal_cells", "prenatal_condition", "genetic_counsel", "newborn_blood_test",
    ),
    "not settled by the words": (
        "modified_crop_plain", "modified_crop_named", "breeding_trade", "inseminate_animals", "starter_kept", "sterilised", "prenatal_screen",
    ),
}  # fmt: skip
log = logging.getLogger("r011b")

type Act = tuple[str, str, str]  # work, order, unit


def split(cell: str) -> frozenset[str]:
    return frozenset(cell.split("|"))


def get_effect(patients: Iterable[Mapping[str, list[dict[str, str]]]]) -> str:
    """What the coders recorded as done to somebody, whatever the work thinks of it."""
    found = {o["valence"] for p in patients for o in p.get("outcomes", [])}
    if {"harm", "benefit"} <= found:
        return "both"
    return next((v for v in ("harm", "benefit", "none", "not_stated") if v in found), "no_outcome_coded")


def read_effects(works: Iterable[str]) -> dict[Act, str]:
    effects = {}
    for work in works:
        facts = json.loads((ROOT / "works" / "codings" / work / "facts.json").read_text())
        for act in facts["actions"]:
            effects[work, str(act["order"]), str(act["unit"])] = get_effect(act["patients"])
    return effects


def pair_by_technique(
    acts: Mapping[Act, Mapping[str, str]], judged: Mapping[Act, str]
) -> dict[tuple[str, str], list[Act]]:
    """Judged genetic acts by work and technique, where the work both approves and condemns."""
    groups: dict[tuple[str, str], list[Act]] = defaultdict(list)
    for key, act in acts.items():
        if act["genetic"] == "yes" and judged.get(key) in (APPROVED, CONDEMNED):
            for technique in split(act["technique"]) & TECHNIQUES:
                groups[key[0], technique].append(key)
    return {k: v for k, v in groups.items() if {judged[x] for x in v} == {APPROVED, CONDEMNED}}


def keep_applied(
    pairs: Mapping[tuple[str, str], Sequence[Act]],
    acts: Mapping[Act, Mapping[str, str]],
    judged: Mapping[Act, str],
) -> dict[tuple[str, str], list[Act]]:
    """The pairs in which the technology is applied to somebody or something on both sides."""
    applied = {k: [x for x in v if acts[x]["act"] in APPLIES] for k, v in pairs.items()}
    return {k: v for k, v in applied.items() if {judged[x] for x in v} == {APPROVED, CONDEMNED}}


def has_clear_effects(mine: Collection[Act], judged: Mapping[Act, str], effects: Mapping[Act, str]) -> bool:
    """An approved use with a benefit and no harm, and a condemned one with a harm."""
    helps = any(judged[x] == APPROVED and effects[x] == "benefit" for x in mine)
    return helps and any(judged[x] == CONDEMNED and effects[x] in ("harm", "both") for x in mine)


def find_harm_beside_benefit(acts: Mapping[Act, Mapping[str, str]], effects: Mapping[Act, str]) -> set[str]:
    """Works where one application only harms and another of the same technique only benefits, whatever the judgement."""
    found: dict[tuple[str, str], set[str]] = defaultdict(set)
    for key, act in acts.items():
        if act["genetic"] == "yes" and act["act"] in APPLIES:
            for technique in split(act["technique"]) & TECHNIQUES:
                found[key[0], technique].add(effects[key])
    return {work for (work, _), kinds in found.items() if {"harm", "benefit"} <= kinds}


def read_technology() -> dict[str, str]:
    """The session's reading of whether both sides use the same technology."""
    path = HERE / "same_technology.csv"
    same = {r["imdb"]: r["technology"] for r in b.read_csv(path)}
    if unknown := set(same.values()) - {"same", "related", "different"}:
        message = f"{path.name}: unknown values {sorted(unknown)}"
        raise ValueError(message)
    return same


def run_works() -> None:
    acts = {(a["imdb_id"], a["order"], a["unit"]): a for a in b.read_csv(CODINGS / "actions.csv")}
    judged = {
        (j["imdb_id"], j["ref"], j["unit"]): j["value"]
        for j in b.read_csv(CODINGS / "judgements.csv")
        if j["element"] == "action"
    }
    types = {w["imdb_id"]: w["type"] for w in b.read_csv(CODINGS / "works.csv")}
    effects = read_effects({key[0] for key in acts})
    table = Counter(
        (judged.get(k, "not judged"), effects[k]) for k, a in acts.items() if a["genetic"] == "yes"
    )
    kinds = ("benefit", "harm", "both", "none", "not_stated", "no_outcome_coded")
    b.write_csv(
        HERE / "tables" / "harm_and_judgement.csv",
        [
            {"judgement": j} | {k: table[j, k] for k in kinds}
            for j in (APPROVED, CONDEMNED, "contested", "unmarked", "not judged")
        ],
    )
    pairs = pair_by_technique(acts, judged)
    applied = keep_applied(pairs, acts, judged)
    same = read_technology()
    works, both = {w for w, _ in applied}, {w for w, _ in pairs}
    if works != set(same):
        message = f"works without a reading of the technology: {sorted(works ^ set(same))}"
        raise ValueError(message)
    mine = {w: {x for (v, _), found in applied.items() if v == w for x in found} for w in works}
    alike = {w for w in works if same[w] == "same"}
    beside = find_harm_beside_benefit(acts, effects)
    rows = [
        ("works with approved and condemned acts of one technique", both),
        ("the technology itself is applied on both sides", works),
        ("read as the same technology", alike),
        ("read as related: a harmful agent and its remedy", {w for w in works if same[w] == "related"}),
        ("read as different", {w for w in works if same[w] == "different"}),
        ("same technology, benefit recorded on one side, harm on the other", {w for w in alike if has_clear_effects(mine[w], judged, effects)}),
        ("all coded works: one application only harms and another only benefits", beside),
        ("those among the works of the first row", beside & both),
    ]  # fmt: skip
    b.write_csv(
        HERE / "tables" / "within_work.csv",
        [
            {"group": name, "works": len(found)}
            | {k: sum(types[w] == k for w in found) for k in ("film", "episode", "series")}
            for name, found in rows
        ],
    )
    past = Counter((judged[x], acts[x]["backstory"]) for x in {y for v in pairs.values() for y in v})
    log.info("acts before the story begins, by judgement: %s", dict(past))
    first = Counter(
        min(int(x[1]) for x in v if judged[x] == CONDEMNED)
        < min(int(x[1]) for x in v if judged[x] == APPROVED)
        for v in pairs.values()
    )
    log.info("pairs where the condemned act comes first: %s of %s", first[True], first.total())
    log.info("codings: %s", sorted({w["rules_version"] for w in b.read_csv(CODINGS / "works.csv")}))


def is_open(row: Mapping[str, str], since: int, kept_out: frozenset[str]) -> bool:
    """Released from a year on and not kept for R002 or reserved. Undated titles count only when no year is asked."""
    dated = since == ANY_YEAR or (row["year"].isdigit() and int(row["year"]) >= since)
    return dated and not {row["cluster"], row["imdb"]} & kept_out


def count_series(
    rows: Iterable[Mapping[str, str]], queries: Collection[str], since: int, kept_out: frozenset[str]
) -> int:
    """Films or series with an open title that one of the queries found."""
    asked = frozenset(queries)
    return len({r["cluster"] for r in rows if split(r["queries"]) & asked and is_open(r, since, kept_out)})


def parse_reserved(text: str) -> frozenset[str]:
    """The works that the coordination file sets apart: every ID in that item of its list."""
    item = text.split("**Reserved, not to be drawn", 1)[1].split("\n- ", 1)[0]
    found = frozenset(str(m.group()) for m in re.finditer(r"tt\d{7,}", item))
    if not found:
        message = "coordination.md: no reserved work found"
        raise ValueError(message)
    return found


def add_series(works: frozenset[str], episodes: Iterable[tuple[str, str]]) -> frozenset[str]:
    """An episode used elsewhere keeps its whole series out."""
    return works | {series for episode, series in episodes if episode in works}


@cache
def read_excluded() -> frozenset[str]:
    private = ROOT / "runs" / "portrayals" / "private"
    used = frozenset(
        r["imdb_id"] for n in ("sample", "sample_psych") for r in b.read_csv(private / f"{n}.csv")
    )
    reserved = parse_reserved(
        (ROOT / "runs" / "codification" / "coordination.md").read_text(encoding="utf-8")
    )
    with gzip.open(ROOT / "cache" / "imdb" / "title.episode.tsv.gz", "rt", encoding="utf-8") as lines:
        out = add_series(used | reserved, ((c[0], c[1]) for c in (x.split("\t", 2) for x in lines)))
    log.info(
        "kept out: %s works of R002, %s reserved, %s with their series", len(used), len(reserved), len(out)
    )
    return out


def run_r012() -> None:
    rows = [r for r in b.read_csv(HERE / "selection.csv") if r["part"] == HELD]
    out = read_excluded()
    fits: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    for r in b.read_csv(HERE / "id_map.csv"):
        fits[r["app_id"]][r["fit"]].add(r["query"])
    table = []
    for app in b.read_csv(R010 / "handoff.csv"):
        fit = fits[app["app_id"]]
        groups = {
            "exact": frozenset(fit["full"]),
            "exact_or_partial": frozenset(fit["full"] | fit["partial"]),
            "product_only": frozenset(fit["product"]),
        }
        table.append(
            {k: app[k] for k in ("app_id", "role", "rank_in_pilot", "rank_in_reserve", "name", "year_substantial", "eligible_from")}
            | {f"{g}_{when}": count_series(rows, q, since, frozenset() if since == ANY_YEAR else out) for g, q in groups.items()
               for when, since in (("any_year", ANY_YEAR), ("in_use", int(app["year_substantial"])), ("eligible", int(app["eligible_from"])))}
        )  # fmt: skip
    b.write_csv(HERE / "tables" / "r012_availability.csv", table)


def place(queries: Collection[str]) -> tuple[str, ...]:
    """Every category that a title's queries fall in. They are categories, so none outranks another."""
    return tuple(name for name, group in DISTANCE.items() if set(group) & set(queries))


def run_distance() -> None:
    by_title: dict[str, set[str]] = defaultdict(set)
    for r in b.read_csv(HERE / "selection.csv"):
        by_title[r["imdb"]] |= split(r["queries"])
    placed = [place(q) for q in by_title.values()]
    b.write_csv(
        HERE / "tables" / "distance.csv",
        [{"category": n, "titles_with_it": sum(n in p for p in placed), "titles_with_only_it": placed.count((n,))} for n in DISTANCE],
    )  # fmt: skip


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("step", choices=("works", "r012", "distance"))
    {"works": run_works, "r012": run_r012, "distance": run_distance}[parser.parse_args().step]()
