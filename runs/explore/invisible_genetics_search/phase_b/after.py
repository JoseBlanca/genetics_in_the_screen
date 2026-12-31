"""R011 Phase B, after the archive search. Reads the frozen search; writes only in phase_b/ and candidates*.csv.

uv run --locked python -I -B runs/explore/invisible_genetics_search/phase_b/after.py STEP

select       every retrieved title, with its checksum -> selection.csv, selection.json
packets      passages for this session to read (validation part) -> scratch/read_*.md, reading_draw.csv
blind        82 other passages for blind readers -> scratch/blind/, blind/key.csv
first        what the first search did with the selected titles -> tables/first_search.csv
candidates   works for R012, with the key apart -> ../candidates.csv, ../candidates_key.csv
report       counts, precision, levels, dates and coverage -> tables/*.csv
"""

import argparse
import csv
import gzip
import json
import logging
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]  # python -I leaves the script's folder out of the path

import retrieval as r
import run as phase_a
import run_b as b
import search

TABLES = HERE / "tables"
BLIND = HERE / "blind"
READ_PER_STRATUM = 10
READ_PER_SETTING = 12
BLIND_PER_STRATUM = {"application": 4, "comparison": 2, "setting": 1, "outside": 10}
BLIND_LINES = 25
BLIND_BATCH = 25
MAX_CHARS = 120
CELL_CAP = 40
SETTING_VALID = 0.70
LONG_SERIES = 50  # episodes in the archive
PAIRED = {
    "farm": ("livestock_breeding", "crop_breeding", "modified_crops"),
    "brewing": ("yeast",),
    "diabetes": ("insulin",),
    "cancer": ("tumour_typing",),
    "pregnancy": ("prenatal_test",),
    "transplant": ("donor_match",),
    "vaccination": ("hepatitis_b_vaccine",),
    "newborn": ("newborn_screening",),
    "outbreak": ("germ_typing",),
    "crime": ("police_identification",),
    "kinship": ("kinship",),
}
log = logging.getLogger("r011b")


@dataclass(frozen=True, slots=True, kw_only=True)
class Work:
    """One title with enough dialogue: its row of the frame and what the search found."""

    about: Mapping[str, str]
    found: b.Found

    @property
    def imdb(self) -> str:
        return self.about["imdb"]

    @property
    def stratum(self) -> tuple[str, str]:
        return (self.about["kind"], self.about["period"])


@cache
def read_queries() -> search.QuerySet:
    return b.read_queries(b.QUERIES)


def iterate_works() -> Iterator[Work]:
    frame = b.read_csv(b.FRAME)
    found = (row for path in sorted(b.BLOCKS.glob("block_*.jsonl.gz")) for row in b.read_scan(path))
    for about, row in zip(frame, found, strict=True):
        if about["imdb"] != row["imdb"]:
            message = f"frame and search differ at {about['imdb']}"
            raise ValueError(message)
        yield Work(about=about, found=row)


@cache
def read_works() -> tuple[Work, ...]:
    return tuple(w for w in iterate_works() if w.found["n_lines"] >= r.MIN_LINES)


def get_level(work: Work, application: str) -> str:
    """The reading stratum: the most its words establish, or that only a genetic word found it."""
    hits = work.found["hits"]
    rated = search.rate_visibility(read_queries(), application, hits, work.found["attribution"])
    if rated.application:
        return "application"
    if rated.product:
        return "product"
    return "by a genetic word" if rated.by_genetic_word else "none"


def get_lines(work: Work, application: str, level: str) -> list[int]:
    chosen = [q for q in read_queries().queries if q.group == application]
    if level == "by a genetic word":
        chosen = [q for q in chosen if q.genetic_word]
    else:
        chosen = [q for q in chosen if not q.genetic_word and q.level == level]
    return sorted({line for q in chosen for line in work.found["hits"].get(q.id, [])})


# ---------------------------------------------------------------- selection


def run_select() -> None:
    if (HERE / "selection.csv").exists():
        message = "selection.csv is frozen and is not written again"
        raise FileExistsError(message)
    queries, rows = read_queries(), []
    for work in read_works():
        for application in queries.applications:
            mine = [q.id for q in queries.queries if q.group == application and q.id in work.found["hits"]]
            if not mine:
                continue
            rated = search.rate_visibility(
                queries, application, work.found["hits"], work.found["attribution"]
            )
            rows.append({"imdb": work.imdb, "cluster": work.about["cluster"], "kind": work.about["kind"], "period": work.about["period"],
                         "year": work.about["year"], "part": work.about["part"], "application": application, "queries": "|".join(mine),
                         "product": yes(rated.product), "application_level": yes(rated.application), "genetic_word_near": yes(rated.named),
                         "by_genetic_word": yes(rated.by_genetic_word)})  # fmt: skip
    path = HERE / "selection.csv"
    b.write_csv(path, rows)
    record = {"selected_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "sha256": phase_a.calc_checksum(path)}
    (HERE / "selection.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")


def yes(value: object) -> str:
    return "yes" if value else "no"


# ---------------------------------------------------------------- passages


def read_dialogue(work: Work) -> tuple[str, ...]:
    return r.parse_lines(r.read_member(phase_a.open_archive(), phase_a.get_place(work.about)))


def draw_one_per_cluster(pool: Sequence[Work], purpose: str, n: int) -> tuple[list[Work], int]:
    """Films and series at random, then one title of each: also the number of films and series in the pool."""
    by_cluster: defaultdict[str, list[Work]] = defaultdict(list)
    for work in pool:
        by_cluster[work.about["cluster"]].append(work)
    chosen = r.shuffle_ids(by_cluster, purpose)[:n]
    drawn = []
    for cluster in chosen:
        titles = {w.imdb: w for w in by_cluster[cluster]}
        drawn.append(titles[r.shuffle_ids(titles, purpose)[0]])
    return drawn, len(by_cluster)


def list_validation_strata() -> dict[tuple[str, str], list[Work]]:
    """(application, level) or (setting, "firm setting"): the titles of the validation part."""
    strata: defaultdict[tuple[str, str], list[Work]] = defaultdict(list)
    for work in read_works():
        if work.about["part"] != b.VALIDATION:
            continue
        for application in read_queries().applications:
            if (level := get_level(work, application)) != "none":
                strata[application, level].append(work)
        for setting, lines in work.found["settings"].items():
            if len(lines) >= search.SETTING_FIRM:
                strata[setting, "firm setting"].append(work)
    return dict(strata)


def format_passage(lines: Sequence[str], where: Sequence[int], around: int) -> str:
    first, last = max(0, where[0] - around), min(len(lines) - 1, where[0] + around)
    return " / ".join(
        ("**" if i in set(where) else "") + lines[i][:MAX_CHARS] for i in range(first, last + 1)
    )


def run_packets() -> None:
    items = []
    texts: defaultdict[str, list[str]] = defaultdict(list)
    for (group, level), pool in sorted(list_validation_strata().items()):
        n = READ_PER_SETTING if level == "firm setting" else READ_PER_STRATUM
        drawn, n_clusters = draw_one_per_cluster(pool, f"phase b|{group}|{level}", n)
        kind = "settings" if level == "firm setting" else "applications"
        texts[kind].append(
            f"\n## {group}, {level}: {len(drawn)} of {len(pool)} titles, {n_clusters} films and series"
        )
        for work in drawn:
            lines = read_dialogue(work)
            if level == "firm setting":
                where = work.found["settings"][group]
                passages = [format_passage(lines, where[i:], 1) for i in (0, len(where) // 2, len(where) - 1)]
            else:
                where = get_lines(work, group, level)
                passages = [format_passage(lines, where, 4)]
                if where[-1] > where[0] + 8:
                    passages.append(format_passage(lines, where[-1:], 2))
            items.append({"group": group, "level": level, "imdb": work.imdb, "cluster": work.about["cluster"], "titles_in_stratum": len(pool),
                          "clusters_in_stratum": n_clusters})  # fmt: skip
            name = " ".join(
                x for x in (work.about["series_name"], work.about["name"], work.about["year"]) if x
            )
            texts[kind].append(f"- {work.imdb} {name} :: " + "\n    … ".join(passages))
    for kind, text in texts.items():
        (b.SCRATCH / f"read_{kind}.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    b.write_csv(HERE / "reading_draw.csv", items)


def list_blind_strata() -> list[tuple[str, str, list[tuple[Work, int]]]]:
    """Kind of stratum, its name, and its titles with the line around which the passage is cut."""
    read = {row["cluster"] for row in b.read_csv(HERE / "reading_draw.csv")}
    strata: defaultdict[tuple[str, str], list[tuple[Work, int]]] = defaultdict(list)
    for work in read_works():
        if work.about["part"] != b.VALIDATION or work.about["cluster"] in read:
            continue
        found = work.found
        for application in read_queries().applications:
            if (level := get_level(work, application)) != "none":
                strata["application", application].append((work, get_lines(work, application, level)[0]))
        if not found["hits"]:
            for query in read_queries().comparisons:
                if query.id in found["comparisons"]:
                    strata["comparison", query.id].append((work, found["comparisons"][query.id][0]))
            if not found["comparisons"]:
                for setting, lines in found["settings"].items():
                    strata["setting", setting].append((work, lines[0]))
                if not found["settings"]:
                    strata["outside", "outside"].append((work, found["n_lines"] // 2))
    return [(kind, name, pool) for (kind, name), pool in sorted(strata.items())]


def run_blind() -> None:
    taken: set[str] = set()
    chosen: list[tuple[str, dict[str, object]]] = []
    for kind, name, pool in list_blind_strata():
        lines_of = {work.imdb: line for work, line in pool}
        free = [work for work, _ in pool if work.about["cluster"] not in taken]
        drawn, n_clusters = draw_one_per_cluster(free, f"blind|{kind}|{name}", BLIND_PER_STRATUM[kind])
        for work in drawn:
            taken.add(work.about["cluster"])
            line = lines_of[work.imdb]
            shift = int(r.shuffle_ids(map(str, range(4, BLIND_LINES - 4)), f"shift|{work.imdb}")[0])
            dialogue = read_dialogue(work)
            first = max(0, min(line - shift, len(dialogue) - BLIND_LINES))
            text = "\n".join(f"{i}. {t}" for i, t in enumerate(dialogue[first : first + BLIND_LINES], 1))
            chosen.append((text, {"stratum": kind, "name": name, "imdb": work.imdb, "cluster": work.about["cluster"],
                                  "line_of_the_hit": line - first + 1, "titles_in_stratum": len(pool),
                                  "clusters_in_stratum": n_clusters, "drawn_in_stratum": len(drawn)}))  # fmt: skip
    by_imdb = {str(key["imdb"]): (text, key) for text, key in chosen}
    BLIND.mkdir(exist_ok=True)
    (b.SCRATCH / "blind").mkdir(exist_ok=True)
    keys = []
    packets: defaultdict[int, list[str]] = defaultdict(list)
    for i, imdb in enumerate(r.shuffle_ids(by_imdb, "blind order")):
        text, key = by_imdb[imdb]
        code = f"P{i + 1:03d}"
        packets[i // BLIND_BATCH].append(f"## {code}\n{text}\n")
        keys.append({"code": code, "packet": i // BLIND_BATCH + 1} | key)
    for n, parts in packets.items():
        (b.SCRATCH / "blind" / f"packet_{n + 1}.md").write_text("\n".join(parts), encoding="utf-8")
    b.write_csv(BLIND / "key.csv", keys)


# ---------------------------------------------------------------- the first search


def run_first() -> None:
    record = json.loads((HERE / "selection.json").read_text(encoding="utf-8"))
    if phase_a.calc_checksum(HERE / "selection.csv") != record["sha256"]:
        message = "selection.csv changed after its checksum was written"
        raise ValueError(message)
    selection = b.read_csv(HERE / "selection.csv")
    wanted = {row["imdb"] for row in selection}
    scores: dict[str, dict[str, str]] = {}
    with (phase_a.ROOT / "runs" / "subtitle_discovery" / "scores.tsv").open(
        encoding="utf-8", newline=""
    ) as f:
        scores = {row["imdb"]: row for row in csv.DictReader(f, delimiter="\t") if row["imdb"] in wanted}
    in_net: set[str] = set()
    for path in sorted((phase_a.ROOT / "cache" / "opus" / "hits").glob("hits_*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                if (imdb := line[10 : line.index('"', 10)]) in wanted and '"hits": []' not in line[:400]:
                    in_net.add(imdb)
    catalogue = {path.stem for path in (phase_a.ROOT / "works" / "entries").glob("*.json")}
    counts: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    for row in selection:
        level = (
            "by a genetic word"
            if row["product"] == "no"
            else "application"
            if row["application_level"] == "yes"
            else "product"
        )
        score = scores.get(row["imdb"])
        if score is not None and float(score["score"]) > 0:
            status = "scored"
        elif score is not None and int(score["dna_forensic"]) > 0:
            status = "left out by its rule: only police DNA"
        else:
            status = "word seen, no score" if row["imdb"] in in_net else "nothing seen"
        cell = counts[row["application"], level]
        cell["titles"] += 1
        cell[status] += 1
        cell["in_catalogue"] += row["imdb"] in catalogue or row["cluster"] in catalogue
    names = (
        "titles",
        "scored",
        "left out by its rule: only police DNA",
        "word seen, no score",
        "nothing seen",
        "in_catalogue",
    )
    b.write_csv(TABLES / "first_search.csv",
                [{"application": a, "level": level} | {n: c[n] for n in names} for (a, level), c in sorted(counts.items())])  # fmt: skip


# ---------------------------------------------------------------- candidates


def get_cell(work: Work, setting: str) -> str:
    levels = {get_level(work, application) for application in PAIRED[setting]}
    if levels & {"application", "product"}:
        return "practice"
    if "by a genetic word" in levels:
        return "practice, only by a genetic word"
    if setting == "kinship":
        return "outside"
    if any(q.group == setting and q.id in work.found["comparisons"] for q in read_queries().comparisons):
        return "comparison only"
    return "setting only" if setting in work.found["settings"] else "outside"


def run_candidates() -> None:
    halves = {b.VALIDATION: "development", b.HELD: "test"}
    read = {row["imdb"] for row in b.read_csv(HERE / "reading_draw.csv")} | {
        row["imdb"] for row in b.read_csv(BLIND / "key.csv")
    }
    cells: defaultdict[tuple[str, str, str, str, str], list[Work]] = defaultdict(list)
    for work in read_works():
        if (half := halves.get(work.about["part"])) is not None:
            for setting in PAIRED:
                cells[setting, half, get_cell(work, setting), *work.stratum].append(work)
    rows = []
    for (setting, half, cell, kind, period), pool in sorted(cells.items()):
        by_id = {work.imdb: work for work in pool}
        drawn = r.shuffle_ids(by_id, f"candidates|{setting}|{cell}")[:CELL_CAP]
        for imdb in drawn:
            work = by_id[imdb]
            mine = [a for a in PAIRED[setting] if get_level(work, a) != "none"]
            hits = [q.id for q in read_queries().queries if q.group in mine and q.id in work.found["hits"]]
            compared = [
                q.id
                for q in read_queries().comparisons
                if q.group == setting and q.id in work.found["comparisons"]
            ]
            rows.append({"setting": setting, "imdb": imdb, "series_id": work.about["cluster"] if kind == "episode" else "not_applicable",
                         "kind": kind, "year": work.about["year"], "half": half, "cell": cell, "period": period,
                         "titles_in_group": len(pool), "clusters_in_group": len({w.about["cluster"] for w in pool}),
                         "taken_from_group": len(drawn), "probability": f"{len(drawn) / len(pool):.8f}",
                         "level": "|".join(sorted({get_level(work, a) for a in mine})) or "none",
                         "queries": "|".join(hits) or "none", "comparisons": "|".join(compared) or "none",
                         "setting_lines": len(work.found["settings"].get(setting, [])),
                         "passages_seen_by_r011": yes(imdb in read)})  # fmt: skip
    order = r.shuffle_ids([f"{row['setting']}|{row['imdb']}" for row in rows], "candidate order")
    codes = {pair: f"C{i + 1:05d}" for i, pair in enumerate(order)}
    coded = sorted(
        ({"candidate": codes[f"{row['setting']}|{row['imdb']}"]} | row for row in rows),
        key=lambda x: str(x["candidate"]),
    )
    public = ("candidate", "setting", "imdb", "series_id", "kind", "year", "half")
    b.write_csv(HERE.parent / "candidates.csv", [{name: row[name] for name in public} for row in coded])
    b.write_csv(
        HERE.parent / "candidates_key.csv",
        [{k: v for k, v in row.items() if k not in ("series_id", "kind", "year")} for row in coded],
    )


# ---------------------------------------------------------------- report


def write_counts() -> None:
    works, queries = read_works(), read_queries()
    totals = Counter(work.about["kind"] for work in works)
    rows = []
    per_query: defaultdict[str, Counter[str]] = defaultdict(Counter)
    for application in queries.applications.values():
        found: defaultdict[tuple[str, str], set[str]] = defaultdict(set)
        clusters: defaultdict[tuple[str, str], set[str]] = defaultdict(set)
        for work in works:
            mine = [q for q in queries.queries if q.group == application.id and q.id in work.found["hits"]]
            if not mine:
                continue
            for q in mine:
                per_query[q.id][work.about["kind"]] += 1
            rated = search.rate_visibility(
                queries, application.id, work.found["hits"], work.found["attribution"]
            )
            for name in ("product", "application", "named", "by_genetic_word"):
                if getattr(rated, name) and not (name == "by_genetic_word" and rated.product):
                    found[work.about["kind"], name].add(work.imdb)
                    clusters[work.about["kind"], name].add(work.about["cluster"])
        for kind in ("film", "episode"):
            n = {
                name: len(found[kind, name])
                for name in ("product", "application", "named", "by_genetic_word")
            }
            rows.append({"family": application.family, "application": application.id, "kind": kind, "titles_searched": totals[kind],
                         "retrieved": n["product"], "of_them_application_level": n["application"], "of_them_genetic_word_near": n["named"],
                         "only_by_a_genetic_word": n["by_genetic_word"], "films_or_series": len(clusters[kind, "product"]),
                         "retrieved_per_10000": f"{1e4 * n['product'] / totals[kind]:.2f}"})  # fmt: skip
    b.write_csv(TABLES / "counts.csv", rows)
    b.write_csv(TABLES / "counts_by_query.csv", [{"query": q.id, "application": q.group, "level": q.level, "genetic_word_needed": yes(q.genetic_word),
                 "films": per_query[q.id]["film"], "episodes": per_query[q.id]["episode"]} for q in queries.queries])  # fmt: skip


def write_periods() -> None:
    works = read_works()
    totals = Counter(work.stratum for work in works)
    found: Counter[tuple[str, tuple[str, str]]] = Counter()
    countries: Counter[tuple[str, str]] = Counter()
    for work in works:
        for application in read_queries().applications:
            if get_level(work, application) in ("application", "product"):
                found[application, work.stratum] += 1
                countries[application, work.found["country"] or "unknown"] += 1
        countries["all titles searched", work.found["country"] or "unknown"] += 1
    rows = [{"application": a, "kind": s[0], "period": s[1], "retrieved": found[a, s], "titles_searched": totals[s],
             "per_10000": f"{1e4 * found[a, s] / totals[s]:.2f}"} for a in read_queries().applications for s in sorted(totals)]  # fmt: skip
    b.write_csv(TABLES / "by_period.csv", rows)
    b.write_csv(TABLES / "by_country.csv", [{"application": a, "country": c, "titles": n} for (a, c), n in sorted(countries.items(), key=lambda x: (x[0][0], -x[1]))])  # fmt: skip


def count_dates(
    rows: Sequence[Mapping[str, str]], columns: Sequence[str], mapped: Sequence[Mapping[str, str]]
) -> list[dict[str, object]]:
    """Titles released from each date on. `Possible by date`, never a level of visibility."""
    queries_of: defaultdict[str, set[str]] = defaultdict(set)
    for link in mapped:
        if link["fit"] != "not_counted":
            queries_of[link["app_id"]].add(link["query"])
    years: defaultdict[str, list[str]] = defaultdict(list)
    for work in read_works():
        for app_id, queries in queries_of.items():
            if not queries.isdisjoint(work.found["hits"]):
                years[app_id].append(work.about["year"])
    out = []
    for row in rows:
        known = [int(y) for y in years[row["app_id"]] if y.isdigit()]
        counts: dict[str, object] = {
            column: sum(y >= int(row[column]) for y in known) if row[column].isdigit() else "no date in R010"
            for column in columns
        }
        out.append({"app_id": row["app_id"], "name": row["name"], "titles_retrieved": len(years[row["app_id"]]),
                    "undated_titles": len(years[row["app_id"]]) - len(known)} | {f"released_{c}": n for c, n in counts.items()})  # fmt: skip
    return out


def write_dates() -> None:
    """One file for each specification of R010, never merged."""
    folder = HERE.parents[1] / "everyday_genetics"
    original, extra = b.read_csv(HERE / "id_map.csv"), b.read_csv(HERE / "id_map_addendum.csv")
    frozen = phase_a.read_csv(folder / "handoff.csv")
    columns = ("eligible_from", "eligible_from_lag5", "eligible_from_lag20", "eligible_from_first_use")
    roles = {row["app_id"]: row["role"] for row in frozen}
    rows = [row | {"role": roles[str(row["app_id"])]} for row in count_dates(frozen, columns, original)]
    b.write_csv(TABLES / "dates_original_specification.csv", rows)
    addendum = phase_a.read_csv(folder / "addendum_01" / "handoff_addendum.csv")
    lags = [f"eligible_from_lag{n}" for n in (0, 5, 10, 20)]
    replaced = {(row["app_id"], row["query"]) for row in extra}
    links = [row for row in original if (row["app_id"], row["query"]) not in replaced] + extra
    rows = [
        row | {"role": source["addendum_role"], "date_basis": source["date_basis"]}
        for row, source in zip(count_dates(addendum, lags, links), addendum, strict=True)
    ]
    b.write_csv(TABLES / "dates_addendum_specification.csv", rows)


def write_matching() -> None:
    """What kind of match the words give, as the addendum asks: a title can be in several rows."""
    kinds = {"tissue type or HLA named": "tissue_typed", "marrow, kind of match not said": "marrow_match",
             "organ, kind of match not said": "organ_match", "blood group named": "organ_blood_group"}  # fmt: skip
    hits = [(w.about["kind"], w.found["hits"]) for w in read_works()]
    rows = []
    for name, query in kinds.items():
        mine = [(kind, h) for kind, h in hits if query in h]
        rows.append({"kind_of_match": name, "films": sum(k == "film" for k, _ in mine), "episodes": sum(k == "episode" for k, _ in mine),
                     "of_them_tissue_type_also_named": sum("tissue_typed" in h for _, h in mine)})  # fmt: skip
    b.write_csv(TABLES / "matching.csv", rows)


def read_judgements(path: Path) -> dict[tuple[str, str, str], str]:
    readings = {}
    for x in b.read_csv(path):
        if x["judgement"] not in ("yes", "unclear", "no"):
            message = f"{path.name}: unknown judgement {x['judgement']!r} for {x['imdb']}"
            raise ValueError(message)
        readings[x["group"], x["level"], x["imdb"]] = x["judgement"]
    return readings


def estimate_true_cases(retrieved: int, right: int, read: int) -> tuple[int, int, int]:
    """Titles found times the share right, with the 95% interval of that share."""
    low, high = r.calc_wilson(right, read)
    return round(retrieved * right / read), round(retrieved * low), round(retrieved * high)


def write_true_cases() -> None:
    retrieved: Counter[tuple[str, str]] = Counter()
    for x in b.read_csv(HERE / "selection.csv"):
        plain = "application" if x["application_level"] == "yes" else "product"
        retrieved[x["application"], plain if x["product"] == "yes" else "by a genetic word"] += 1
    rows = []
    for x in b.read_csv(TABLES / "precision.csv"):
        if x["level"] == "firm setting":
            continue
        n = retrieved[x["group"], x["level"]]
        cases, low, high = estimate_true_cases(n, int(x["yes"]), int(x["read"]))
        rows.append({"application": x["group"], "level": x["level"], "retrieved": n, "read": x["read"], "right": x["yes"],
                     "true_cases": cases, "low": low, "high": high})  # fmt: skip
    b.write_csv(TABLES / "true_cases.csv", rows)


def write_precision() -> None:
    draw = b.read_csv(HERE / "reading_draw.csv")
    readings = read_judgements(HERE / "readings.csv")
    keys = {(d["group"], d["level"], d["imdb"]) for d in draw}
    if keys != set(readings):
        message = f"readings and draw differ: {sorted(set(readings) ^ keys)[:5]}"
        raise ValueError(message)
    pools = {(d["group"], d["level"]): d for d in draw}
    rows = []
    for group, level in sorted(pools):
        answers = Counter(v for k, v in readings.items() if k[:2] == (group, level))
        n = answers.total()
        low, high = r.calc_wilson(answers["yes"], n)
        validated = yes(low >= SETTING_VALID) if level == "firm setting" else "not_applicable"
        rows.append({"group": group, "level": level, "titles_in_stratum": pools[group, level]["titles_in_stratum"],
                     "clusters_in_stratum": pools[group, level]["clusters_in_stratum"], "read": n, "yes": answers["yes"], "unclear": answers["unclear"],
                     "no": answers["no"], "share_yes": f"{answers['yes'] / n:.2f}", "low": f"{low:.2f}", "high": f"{high:.2f}",
                     "share_yes_or_unclear": f"{(answers['yes'] + answers['unclear']) / n:.2f}", "setting_validated": validated})  # fmt: skip
    b.write_csv(TABLES / "precision.csv", rows)


def get_size_group(n_episodes: int) -> str:
    return next(
        name
        for limit, name in ((5, "1-5"), (20, "6-20"), (LONG_SERIES, "21-50"), (10**9, "over 50"))
        if n_episodes <= limit
    )


def write_representation() -> None:
    """How the validation part differs from the whole archive, and whether the search finds more in what it lacks."""
    works = read_works()
    sizes = Counter(work.about["cluster"] for work in works)
    main = [a.id for a in read_queries().applications.values() if a.family == "main"]
    titles: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    found: defaultdict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    clusters: defaultdict[tuple[str, str], set[str]] = defaultdict(set)
    for work in works:
        kind, part = work.about["kind"], work.about["part"]
        groups = [(kind, work.about["period"])]
        if kind == "episode":
            groups.append(
                (
                    "episode, by episodes of its series in the archive",
                    get_size_group(sizes[work.about["cluster"]]),
                )
            )
        hit = any(get_level(work, a) in ("application", "product") for a in main)
        for group in groups:
            titles[group][part] += 1
            found[group][part] += hit
            if part == b.VALIDATION:
                clusters[group].add(work.about["cluster"])
    rows = []
    for group in sorted(titles):
        n, hits = titles[group], found[group]
        rows.append({"what": group[0], "group": group[1], "titles_in_archive": n.total(), "in_validation_part": n[b.VALIDATION],
                     "films_or_series_in_validation_part": len(clusters[group]), "share_in_validation": f"{n[b.VALIDATION] / n.total():.3f}",
                     "with_a_main_application": hits.total(), "of_them_in_validation": hits[b.VALIDATION],
                     "per_10000_in_archive": f"{1e4 * hits.total() / n.total():.1f}",
                     "per_10000_in_validation": f"{1e4 * hits[b.VALIDATION] / n[b.VALIDATION]:.1f}" if n[b.VALIDATION] else "no titles"})  # fmt: skip
    b.write_csv(TABLES / "representation.csv", rows)
    rows = []
    for application in read_queries().applications:
        mine = [w for w in works if get_level(w, application) in ("application", "product")]
        rows.append({"application": application, "retrieved": len(mine), "in_validation_part": sum(w.about["part"] == b.VALIDATION for w in mine),
                     "episodes": sum(w.about["kind"] == "episode" for w in mine),
                     "episodes_of_series_over_50": sum(w.about["kind"] == "episode" and sizes[w.about["cluster"]] > LONG_SERIES for w in mine),
                     "episodes_before_1990": sum(w.about["kind"] == "episode" and w.about["period"] in ("before 1960", "1960-1989") for w in mine),
                     "most_from_one_series": max(Counter(w.about["cluster"] for w in mine).values(), default=0)})  # fmt: skip
    b.write_csv(TABLES / "representation_by_application.csv", rows)


def run_report() -> None:
    write_counts()
    write_periods()
    write_dates()
    write_matching()
    write_representation()
    write_precision()
    write_true_cases()


STEPS = {
    "select": run_select,
    "packets": run_packets,
    "blind": run_blind,
    "first": run_first,
    "candidates": run_candidates,
    "report": run_report,
}

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("steps", nargs="+", choices=STEPS)
    for step in parser.parse_args().steps:
        STEPS[step]()
