"""The files that R012 receives. Reads the frozen selection and candidates; searches nothing and codes nothing.

uv run --locked python -I -B runs/explore/invisible_genetics_search/phase_b/handoff.py STEP

livestock     the additional draw, approved on 2026-12-31 -> handoff_r012/livestock_draw.csv, livestock_draw_key.csv
applications  what is left of each application for R012   -> handoff_r012/availability.csv
probabilities chance of each open series to be a candidate -> handoff_r012/series_probability.csv
queries       which words each query needs                -> handoff_r012/query_words.csv
"""

import argparse
import logging
import sys
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]  # python -I leaves the script's folder out of the path

import after
import feasibility as f
import retrieval as r
import run_b as b

OUT = HERE.parent / "handoff_r012"
N_LIVESTOCK = 10
DRAW = "additional livestock draw"
log = logging.getLogger("r011b")


@dataclass(frozen=True, slots=True, kw_only=True)
class Application:
    """One application as R012 receives it. `queries` are those that may supply its works."""

    app_id: str
    group: str  # original, addition or forensic control
    setting: str
    since: int  # R010's eligible_from
    queries: tuple[str, ...]


APPLICATIONS = (
    Application(app_id="EG-FOOD-06", group="original", setting="farm", since=2015, queries=("disease_resistant_flock",)),
    Application(app_id="EG-INDU-01", group="original", setting="brewing", since=2025, queries=("yeast_strain",)),
    Application(app_id="EG-TREA-01", group="original", setting="vaccination", since=2005, queries=("hepatitis_vaccine",)),
    Application(app_id="EG-TEST-01", group="original", setting="newborn", since=1984, queries=("newborn_blood_test",)),
    Application(app_id="EG-SURV-01", group="original", setting="outbreak", since=2010, queries=("food_germ_typed",)),
    Application(app_id="EG-IDEN-01", group="forensic control", setting="crime", since=2012, queries=("dna_police",)),
    Application(app_id="EG-IDEN-01", group="forensic control, plain words", setting="crime", since=2012, queries=("trace_compared",)),
    Application(app_id="EG-TREA-02", group="addition", setting="diabetes", since=2010, queries=("insulin",)),
    Application(app_id="EG-FOOD-04", group="addition", setting="farm", since=2017,
                queries=("choose_parents", "inseminate_animals", "breeding_stock", "cross_animals")),
    Application(app_id="EG-TREA-03", group="addition", setting="transplant", since=2013, queries=("marrow_match",)),
    Application(app_id="EG-TEST-06", group="addition", setting="pregnancy", since=2007, queries=("prenatal_cells",)),
)  # fmt: skip
# The applications whose works, or whose comparisons, come from candidates.csv.
FROM_CANDIDATES = frozenset(
    {"EG-TREA-01", "EG-TEST-01", "EG-IDEN-01", "EG-TREA-02", "EG-FOOD-04", "EG-TREA-03", "EG-TEST-06"}
)
SKIPPED = frozenset({"outside"})  # not weighted into any figure of R012
LIVESTOCK = next(a for a in APPLICATIONS if a.app_id == "EG-FOOD-04")

# What the words of a query fix in advance about R010's `genetic_terminology`.
WORDS = {
    "disease_resistant_flock": "free",
    "yeast_strain": "partly: strain in some patterns",
    "hepatitis_vaccine": "free",
    "newborn_blood_test": "partly: PKU in some patterns",
    "food_germ_typed": "free: strain only classifies here",
    "dna_police": "fixed: needs the word DNA",
    "trace_compared": "free",
    "insulin": "free",
    "choose_parents": "mostly fixed: breeding words",
    "inseminate_animals": "free",
    "breeding_stock": "fixed: breeding words",
    "cross_animals": "fixed: breeding words",
    "marrow_match": "free",
    "prenatal_cells": "free",
}


def draw_by_series(rows: Iterable[Mapping[str, str]], n: int, purpose: str) -> tuple[dict[str, str], ...]:
    """Series in random order with one title of each at random; the first n are drawn. A film is a series of one."""
    pools: dict[str, list[str]] = defaultdict(list)
    about = {}
    for row in rows:
        pools[row["cluster"]].append(row["imdb"])
        about[row["imdb"]] = row
    order = r.shuffle_ids(pools, f"{purpose}: series")
    out = []
    for place, cluster in enumerate(order, start=1):
        titles = pools[cluster]
        if len(titles) != len(set(titles)):
            message = f"a title twice in {cluster}"
            raise ValueError(message)
        row = about[r.shuffle_ids(titles, f"{purpose}: title")[0]]
        chance = min(n, len(order)) / len(order)
        out.append(
            {
                "place": str(place),
                "drawn": "yes" if place <= n else "no",
                "imdb": row["imdb"],
                "cluster": cluster,
                "kind": row["kind"],
                "year": row["year"],
                "queries": row["queries"],
                "series_in_pool": str(len(order)),
                "titles_of_series_in_pool": str(len(titles)),
                "probability_of_series": f"{chance:.8f}",
                "probability_of_title": f"{chance / len(titles):.8f}",
            }
        )  # fmt: skip
    return tuple(out)


def select_pool(
    rows: Iterable[Mapping[str, str]], app: Application, kept_out: frozenset[str]
) -> list[Mapping[str, str]]:
    asked = frozenset(app.queries)
    return [x for x in rows if x["part"] == f.HELD and f.split(x["queries"]) & asked and f.is_open(x, app.since, kept_out)]  # fmt: skip


def read_candidates() -> list[dict[str, str]]:
    """The candidates of R012's half, public file and key joined, with a cluster like the selection's."""
    key = {x["candidate"]: x for x in b.read_csv(HERE.parent / "candidates_key.csv")}
    joined = []
    for x in b.read_csv(HERE.parent / "candidates.csv"):
        cluster = x["imdb"] if x["series_id"] == "not_applicable" else x["series_id"]
        joined.append(key.pop(x["candidate"]) | x | {"cluster": cluster})
    if key:
        message = f"candidates_key.csv: rows without a candidate: {sorted(key)[:5]}"
        raise ValueError(message)
    return [x for x in joined if x["half"] == "test"]


def read_applications() -> dict[str, dict[str, str]]:
    """R010's rows, once its years are seen to be those used here."""
    asked = {a["app_id"]: a for a in b.read_csv(f.R010 / "handoff.csv")}
    for app in APPLICATIONS:
        year = asked[app.app_id]["eligible_from"]
        if int(year) != app.since:
            message = f"R010 gives {year} for {app.app_id} and this file {app.since}"
            raise ValueError(message)
    return asked


def calc_series_probability(groups: Iterable[tuple[int, int, int]]) -> float:
    """Chance that a series has at least one open title among the candidates.

    Each group is (titles in the group, titles drawn from it, open titles of the series in it).
    """
    missed = 1.0
    for size, drawn, mine in groups:
        missed *= comb(size - mine, drawn) / comb(size, drawn)
    return 1 - missed


def list_open_titles(
    app: Application, kept_out: frozenset[str]
) -> dict[str, dict[tuple[str, str, str], set[str]]]:
    """The open titles of R012's half by series and group of the candidate draw. A practice counts by the application's queries."""
    found: dict[str, dict[tuple[str, str, str], set[str]]] = defaultdict(lambda: defaultdict(set))
    for work in after.read_works():
        if work.about["part"] != f.HELD or not f.is_open(work.about, app.since, kept_out):
            continue
        cell = after.get_cell(work, app.setting)
        if cell in SKIPPED or (
            cell.startswith("practice") and not set(app.queries) & set(work.found["hits"])
        ):
            continue
        found[work.about["cluster"]][cell, *work.stratum].add(work.imdb)
    return found


def run_probabilities() -> None:
    kept_out = f.read_excluded()
    candidates = read_candidates()
    rows = []
    for app in APPLICATIONS:
        if app.app_id not in FROM_CANDIDATES or app.group.endswith("plain words"):
            continue
        titles = list_open_titles(app, kept_out)
        mine = {x["imdb"]: x for x in candidates if x["setting"] == app.setting}
        sizes = {
            (x["cell"], x["kind"], x["period"]): (int(x["titles_in_group"]), int(x["taken_from_group"]))
            for x in mine.values()
        }
        for cluster, groups in sorted(titles.items()):
            for side in ("practice", "comparison only", "setting only"):
                here = {g: t for g, t in groups.items() if g[0].startswith(side)}
                taken = sorted(i for t in here.values() for i in t if i in mine)
                if not taken or (side == "practice" and app == LIVESTOCK):
                    continue
                chance = calc_series_probability((*sizes[g], len(t)) for g, t in here.items())
                rows.append(
                    {
                        "app_id": app.app_id,
                        "group": app.group,
                        "setting": app.setting,
                        "side": side,
                        "cluster": cluster,
                        "open_titles_of_series": sum(len(t) for t in here.values()),
                        "candidates": "|".join(mine[i]["candidate"] for i in taken),
                        "probability_of_series": f"{chance:.8f}",
                    }
                )
    b.write_csv(OUT / "series_probability.csv", rows)  # fmt: skip


def run_livestock() -> None:
    read_applications()
    kept_out = f.read_excluded()
    rows = [x for x in b.read_csv(HERE / "selection.csv") if x["application"] == "livestock_breeding"]
    pool = select_pool(rows, LIVESTOCK, kept_out)
    codes = {x["imdb"]: x["candidate"] for x in read_candidates() if x["setting"] == LIVESTOCK.setting}
    drawn = [
        {"code": f"L{int(x['place']):03d}"} | x | {"also_candidate": codes.get(x["imdb"], "none")}
        for x in draw_by_series(pool, N_LIVESTOCK, DRAW)
    ]
    b.write_csv(OUT / "livestock_draw_key.csv", drawn)
    public = ("code", "imdb", "cluster", "kind", "year")
    b.write_csv(OUT / "livestock_draw.csv", [{k: x[k] for k in public} for x in drawn if x["drawn"] == "yes"])


def run_applications() -> None:
    kept_out = f.read_excluded()
    held = [x for x in b.read_csv(HERE / "selection.csv") if x["part"] == f.HELD]
    candidates = read_candidates()
    asked = read_applications()
    rows = []
    for app in APPLICATIONS:
        mine = [x for x in candidates if x["setting"] == app.setting]
        control = [x for x in mine if x["cell"] == "comparison only" and f.is_open(x, app.since, kept_out)]
        rows.append(
            {
                "app_id": app.app_id,
                "group": app.group,
                "name": asked[app.app_id]["name"],
                "setting": app.setting,
                "eligible_from": app.since,
                "queries": "|".join(app.queries),
                "series_found": f.count_series(held, app.queries, f.ANY_YEAR, frozenset()),
                "series_open": f.count_series(held, app.queries, app.since, kept_out),
                "series_open_in_candidates": f.count_series(mine, app.queries, app.since, kept_out),
                "comparison_series_open_in_candidates": len({x["cluster"] for x in control}),
            }
        )  # fmt: skip
    b.write_csv(OUT / "availability.csv", rows)


def run_queries() -> None:
    known = {q.id: q for q in b.read_queries(b.QUERIES).queries}
    used = [(app, name) for app in APPLICATIONS for name in app.queries]
    if odd := {name for _, name in used} ^ set(WORDS):
        message = f"queries without a note on their words, or the reverse: {sorted(odd)}"
        raise ValueError(message)
    b.write_csv(
        OUT / "query_words.csv",
        [{"app_id": app.app_id, "group": app.group, "query": name, "genetic_word_required": "yes" if known[name].genetic_word else "no",
          "effect_on_terminology": WORDS[name]} for app, name in used],
    )  # fmt: skip


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("step", choices=("livestock", "applications", "probabilities", "queries"))
    steps = {
        "livestock": run_livestock,
        "applications": run_applications,
        "probabilities": run_probabilities,
        "queries": run_queries,
    }
    steps[parser.parse_args().step]()
