"""R011 Phase A, step by step. Reads the subtitle archive; writes only in this folder.

    uv run --locked python -I runs/explore/invisible_genetics_search/run.py STEP

Steps, in order:
    frame               list the archive, join it with IMDb, draw the sample -> frame_counts.csv, sample_manifest.csv
    scan development    search the development half -> scratch/scan_development.jsonl.gz
    freeze              record the SHA-256 of the queries and the code before the test half is searched
    scan test           search the test half once (stops if the queries changed since the freeze)
    select              the test half's retrieved titles, and their checksum -> selection_test.csv
    packets SPLIT       passages to read, with their selection probability -> scratch/packets_SPLIT_*.md
    versions            search every version of a few titles -> versions.csv
    origins             original language and country, from any file of each title -> origins.csv
    compare             only after select: the first search on the same titles -> first_search.csv
    report              estimates from the scans and the readings -> tables/*.csv

Excerpts of dialogue stay in scratch/, which git ignores.
"""

import argparse
import csv
import gzip
import hashlib
import json
import logging
import os
import sys
import time
import zipfile
from collections import Counter
from collections.abc import Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, fields
from functools import cache
from pathlib import Path
from typing import BinaryIO, TypedDict, cast

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # python -I leaves the script's folder out of the path

import estimates
import retrieval as r

ROOT = HERE.parents[2]
ARCHIVE = ROOT / "cache" / "opus" / "opensubtitles_v2024_raw_en.zip"
IMDB = ROOT / "cache" / "imdb"
SCRATCH = HERE / "scratch"
TABLES = HERE / "tables"
QUERIES = HERE / "queries.toml"
FROZEN_FILES = ("queries.toml", "retrieval.py")
WORKERS = 10  # of 18 cores: other sessions are using the machine
CHUNK = 100  # titles per job
N_VERSION_TITLES = 400
BOOTSTRAP_SEED = 20261231
FIRST_SEARCH = (
    "scored",
    "excluded by rule (police DNA)",
    "true miss: words worth nothing",
    "true miss: no word",
)
MAX_CHARS = 150  # of a line, in the passages to read
READING_SIZE = {
    "development": {"application": 12, "opportunity_only": 6, "outside": 6, "benchmark": 6, "kinship": 6},
    "test": {"application": 20, "opportunity_only": 15, "outside": 15, "benchmark": 20, "kinship": 12},
}
PASSAGES = {  # stratum: passages per title, lines before and after the hit
    "application": (2, 4),
    "opportunity_only": (2, 4),
    "outside": (3, 1),
    "benchmark": (2, 3),
    "kinship": (2, 3),
}
log = logging.getLogger("r011")


class Found(TypedDict):
    """What the search found in one title."""

    imdb: str
    member: str
    n_lines: int
    n_words: int
    origin: dict[str, str]
    hits: dict[str, dict[str, list[int]]]
    attribution: list[int]


class NetLine(TypedDict):
    i: int
    text: str


class Net(TypedDict):
    """One title of the first search: the lines its net kept."""

    imdb: str
    member: str
    lines: int
    hits: list[NetLine]


# ---------------------------------------------------------------- files


def write_csv(path: Path, rows: Sequence[Mapping[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    log.info("%s: %s rows", path.relative_to(HERE), len(rows))


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_imdb(name: str) -> dict[str, dict[str, str]]:
    with gzip.open(IMDB / name, "rt", encoding="utf-8") as f:
        return {row["tconst"]: row for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}


def read_members() -> list[r.Member]:
    with zipfile.ZipFile(ARCHIVE) as archive:
        parsed = (
            r.parse_member(i.filename, i.file_size, r.Place(i.header_offset, i.compress_size, i.CRC))
            for i in archive.infolist()
        )
        return [member for member in parsed if member]


def format_title(title: r.Title, probability: float) -> dict[str, object]:
    row = {field.name: getattr(title, field.name) for field in fields(title) if field.name != "place"}
    return {**row} | asdict(title.place) | {"probability": f"{probability:.8f}"}


def get_place(row: Mapping[str, str]) -> r.Place:
    return r.Place(int(row["offset"]), int(row["compressed_size"]), int(row["crc"]))


def read_scan(split: str) -> list[Found]:
    with gzip.open(SCRATCH / f"scan_{split}.jsonl.gz", "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def calc_checksum(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ---------------------------------------------------------------- steps


def run_frame() -> None:
    members = read_members()
    basics = read_imdb("title.basics.tsv.gz")
    episodes = {i: row["parentTconst"] for i, row in read_imdb("title.episode.tsv.gz").items()}
    best = r.select_largest(members)
    series_with_episodes = frozenset(
        series for i, (m, _) in best.items() if (series := episodes.get(i) or m.series)
    )
    made = [r.make_title(m, n, basics, episodes, series_with_episodes) for m, n in best.values()]
    titles = [t for t in made if isinstance(t, r.Title)]
    reasons = Counter(t for t in made if isinstance(t, str))
    rows = [
        {"what": "subtitle files in the archive", "n": len(members)},
        {"what": "IMDb IDs", "n": len(best)},
    ]
    rows += [{"what": f"left out: {reason}", "n": n} for reason, n in reasons.most_common()]
    rows += [
        {"what": "kept", "n": len(titles)},
        {"what": "clusters kept", "n": len({t.cluster for t in titles})},
    ]
    differ = sum(
        t.folder_year.isdigit() and t.year.isdigit() and abs(int(t.folder_year) - int(t.year)) > 1
        for t in titles
    )
    rows += [
        {"what": "kept, archive year differs from IMDb's by over 1", "n": differ},
        {"what": "kept, no year in the archive path", "n": sum(not t.folder_year.isdigit() for t in titles)},
    ]
    write_csv(HERE / "frame_counts.csv", rows)
    drawn = r.select_sample(titles)
    cells, taken = Counter(t.cell for t in titles), Counter(t.cell for t, _ in drawn)
    clusters = Counter(cell for cell, _ in {(t.cell, t.cluster) for t, _ in drawn})
    write_csv(
        HERE / "sample_cells.csv",
        [
            {
                "split": c[0],
                "kind": c[1],
                "period": c[2],
                "n_frame": cells[c],
                "n_sampled": taken[c],
                "n_clusters_sampled": clusters[c],
            }
            for c in sorted(cells)
        ],
    )
    write_csv(HERE / "sample_manifest.csv", [format_title(t, p) for t, p in drawn])


@cache
def open_archive() -> BinaryIO:
    """The archive as a plain file: reading the list of its 1.7 million entries takes 6 seconds."""
    return ARCHIVE.open("rb")


@cache
def read_queries() -> r.QuerySet:
    return r.parse_queries(QUERIES.read_text(encoding="utf-8"))


def scan_chunk(items: Sequence[tuple[str, str, r.Place]]) -> list[Found]:
    queries, archive = read_queries(), open_archive()
    found: list[Found] = []
    for imdb, member, place in items:
        xml = r.read_member(archive, place)
        lines = r.parse_lines(xml)
        found.append(
            {
                "imdb": imdb,
                "member": member,
                "n_lines": len(lines),
                "n_words": sum(len(line.split()) for line in lines),
                "origin": r.parse_origin(xml),
                "hits": r.search_title(queries, lines),
                "attribution": list(r.find_attribution(queries, lines)),
            }
        )
    return found


def scan_items(items: Sequence[tuple[str, str, r.Place]]) -> list[Found]:
    jobs = [items[i : i + CHUNK] for i in range(0, len(items), CHUNK)]
    with ProcessPoolExecutor(WORKERS) as pool:
        return [row for chunk in pool.map(scan_chunk, jobs) for row in chunk]


def run_scan(split: str) -> None:
    if split == "test":
        frozen = json.loads((HERE / "freeze.json").read_text(encoding="utf-8"))["sha256"]
        changed = [name for name in FROZEN_FILES if calc_checksum(HERE / name) != frozen[name]]
        if changed:
            message = f"changed since the freeze: {changed}"
            raise ValueError(message)
    items = [
        (row["imdb"], row["member"], get_place(row))
        for row in read_csv(HERE / "sample_manifest.csv")
        if row["split"] == split
    ]
    start = time.monotonic()
    found = scan_items(items)
    seconds = time.monotonic() - start
    SCRATCH.mkdir(exist_ok=True)
    with gzip.open(SCRATCH / f"scan_{split}.jsonl.gz", "wt", encoding="utf-8") as f:
        f.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in found)
    load = os.getloadavg()[0]
    timing = {
        "n_titles": len(items),
        "seconds": round(seconds, 1),
        "workers": WORKERS,
        "load_at_end": round(load, 1),
    }
    (HERE / f"timing_{split}.json").write_text(json.dumps(timing, indent=1) + "\n", encoding="utf-8")
    log.info("%s", timing)


def get_strata(hits: Mapping[str, Sequence[int]]) -> dict[str, tuple[int, ...]]:
    """The reading strata a title belongs to in one domain, each with the lines that put it there."""
    application = r.get_lines_of_role(hits, "application")
    strata = {
        f"{role}": lines for role in ("benchmark", "kinship") if (lines := r.get_lines_of_role(hits, role))
    }
    if application:
        return strata | {"application": application}
    if "opportunity" in hits:
        return strata | {"opportunity_only": tuple(hits["opportunity"])}
    return strata | {"outside": ()}


def format_passages(lines: Sequence[str], where: Sequence[int], n_passages: int, around: int) -> str:
    """The first passage and others spread over the hits, each with the lines around it."""
    step = max(1, len(where) // n_passages)
    passages: list[str] = []
    last = -1
    for line in where[::step][:n_passages]:
        first = max(last + 1, line - around)
        if line <= last:
            continue
        last = min(len(lines) - 1, line + around)
        marked = set(where)
        passages.append(
            " / ".join(("**" if i in marked else "") + lines[i][:MAX_CHARS] for i in range(first, last + 1))
        )
    return "\n   … ".join(passages)


def run_packets(split: str) -> None:
    manifest = {row["imdb"]: row for row in read_csv(HERE / "sample_manifest.csv")}
    scanned = {row["imdb"]: row for row in read_scan(split) if row["n_lines"] >= r.MIN_LINES}
    archive, items = open_archive(), []
    for domain in read_queries().domains:
        strata: dict[str, list[str]] = {}
        for imdb, row in scanned.items():
            for stratum in get_strata(row["hits"].get(domain.id, {})):
                strata.setdefault(stratum, []).append(imdb)
        text = []
        for stratum in sorted(strata):
            pool = strata[stratum]
            taken = r.shuffle_ids(pool, f"read|{domain.id}|{stratum}")[: READING_SIZE[split][stratum]]
            text.append(f"\n## {stratum}: {len(taken)} of {len(pool)}")
            for imdb in taken:
                hits = scanned[imdb]["hits"].get(domain.id, {})
                where = get_strata(hits)[stratum]
                about = manifest[imdb]
                items.append({"split": split, "domain": domain.id, "stratum": stratum, "imdb": imdb,
                              "probability_of_reading": f"{len(taken) / len(pool):.6f}"})  # fmt: skip
                fired = (
                    ",".join(n.split(":")[1] for n in hits if n.startswith("application"))
                    if stratum == "application"
                    else ""
                )
                name = f"{about['series_name']}: {about['name']}" if about["series_name"] else about["name"]
                dialogue = r.parse_lines(r.read_member(archive, get_place(about)))
                if stratum == "outside":
                    where = r.find_lines(domain.loose, r.make_search_dialogue(dialogue))
                n_passages, around = PASSAGES[stratum]
                text.append(
                    f"- {imdb} {name} ({about['year']}) [{fired}] {format_passages(dialogue, where, n_passages, around)}"
                )
        (SCRATCH / f"packets_{split}_{domain.id}.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    write_csv(HERE / f"reading_draw_{split}.csv", items)


def run_freeze() -> None:
    if (SCRATCH / "scan_test.jsonl.gz").exists():
        message = "the test half has been searched already: a new freeze would not be one"
        raise ValueError(message)
    record = {
        "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "sha256": {name: calc_checksum(HERE / name) for name in FROZEN_FILES},
    }
    (HERE / "freeze.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    log.info("%s", record)


def read_eligible(split: str) -> list[tuple[dict[str, str], Found]]:
    """Each sampled title with enough dialogue: its row of the manifest and its search result."""
    found = {row["imdb"]: row for row in read_scan(split)}
    manifest = [row for row in read_csv(HERE / "sample_manifest.csv") if row["split"] == split]
    if {row["imdb"] for row in manifest} != set(found):
        message = f"the scan of {split} and the manifest have different titles"
        raise ValueError(message)
    return [(row, found[row["imdb"]]) for row in manifest if found[row["imdb"]]["n_lines"] >= r.MIN_LINES]


def run_select() -> None:
    rows = []
    for title, found in read_eligible("test"):
        for domain, hits in found["hits"].items():
            queries = sorted(
                name for name in hits if name.split(":")[0] in ("application", "benchmark", "kinship")
            )
            if queries:
                rows.append({"imdb": title["imdb"], "cluster": title["cluster"], "kind": title["kind"], "period": title["period"],
                             "domain": domain, "queries": "|".join(queries), "opportunity": "yes" if "opportunity" in hits else "no",
                             "probability": title["probability"]})  # fmt: skip
    path = HERE / "selection_test.csv"
    write_csv(path, rows)
    record = {"selected_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "sha256": calc_checksum(path)}
    (HERE / "selection_test.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")


def is_retrieved(found: Found, domain: str) -> bool:
    return bool(r.get_lines_of_role(found["hits"].get(domain, {}), "application"))


def run_versions() -> None:
    """Whether another file of the same title would have changed the answer (development half only)."""
    eligible = [
        (title, found) for title, found in read_eligible("development") if int(title["n_versions"]) > 1
    ]
    domains = [d.id for d in read_queries().domains]
    hit = [t["imdb"] for t, f in eligible if any(is_retrieved(f, d) for d in domains)]
    none = [t["imdb"] for t, f in eligible if not any(is_retrieved(f, d) for d in domains)]
    group = dict.fromkeys(hit, "found in the largest file") | dict.fromkeys(
        r.shuffle_ids(none, "versions")[:N_VERSION_TITLES], "not found in the largest file"
    )
    largest = {t["imdb"]: t["member"] for t, _ in eligible}
    members = [m for m in read_members() if m.imdb in group]
    scanned = scan_items([(m.imdb, m.name, m.place) for m in members])
    rows = []
    for name in sorted(set(group.values())):
        for domain in domains:
            first = {
                s["imdb"]
                for s in scanned
                if largest[s["imdb"]] == s["member"] and is_retrieved(s, domain) and group[s["imdb"]] == name
            }
            others = [
                s
                for s in scanned
                if largest[s["imdb"]] != s["member"]
                and group[s["imdb"]] == name
                and s["n_lines"] >= r.MIN_LINES
            ]
            agree = [is_retrieved(s, domain) for s in others if s["imdb"] in first]
            gained = {s["imdb"] for s in others if is_retrieved(s, domain)} - first
            rows.append({"group": name, "domain": domain, "titles_in_group": sum(g == name for g in group.values()),
                         "titles_found_in_largest": len(first), "other_files_of_those": len(agree),
                         "other_files_that_agree": sum(agree), "titles_found_only_in_another_file": len(gained)})  # fmt: skip
    write_csv(TABLES / "versions.csv", rows)


def read_origins(items: Sequence[tuple[str, r.Place]]) -> list[tuple[str, str, str]]:
    archive = open_archive()
    rows: list[tuple[str, str, str]] = []
    for imdb, place in items:
        origin = r.parse_origin(r.read_member(archive, place))
        rows.append((imdb, origin.get("original", ""), origin.get("country", "")))
    return rows


def run_origins() -> None:
    """Original language and country of the sampled titles, from any of their files that has them."""
    wanted = {row["imdb"] for row in read_csv(HERE / "sample_manifest.csv")}
    items = [(m.imdb, m.place) for m in read_members() if m.imdb in wanted]
    jobs = [items[i : i + CHUNK * 10] for i in range(0, len(items), CHUNK * 10)]
    languages, countries = {imdb: "" for imdb in wanted}, {imdb: "" for imdb in wanted}
    with ProcessPoolExecutor(WORKERS) as pool:
        for rows in pool.map(read_origins, jobs):
            for imdb, language, country in rows:
                languages[imdb] = languages[imdb] or language
                countries[imdb] = countries[imdb] or country
    write_csv(
        HERE / "origins.csv",
        [
            {"imdb": i, "original_language": languages[i] or "unknown", "country": countries[i] or "unknown"}
            for i in sorted(wanted)
        ],
    )


def read_first_search(wanted: frozenset[str]) -> tuple[dict[str, Net], dict[str, dict[str, str]], set[str]]:
    """The first search on the same titles: its net's lines, its scores, and the catalogue's IDs."""
    nets: dict[str, Net] = {}
    for path in sorted((ROOT / "cache" / "opus" / "hits").glob("hits_*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                if line[10 : line.index('"', 10)] in wanted:
                    row = cast("Net", json.loads(line))  # written by code/subtitle_corpus.py scan
                    nets[row["imdb"]] = row
    with (ROOT / "runs" / "subtitle_discovery" / "scores.tsv").open(encoding="utf-8", newline="") as f:
        scores: dict[str, dict[str, str]] = {
            row["imdb"]: row for row in csv.DictReader(f, delimiter="\t") if row["imdb"] in wanted
        }
    return nets, scores, {path.stem for path in (ROOT / "works" / "entries").glob("*.json")}


def run_compare() -> None:
    record = json.loads((HERE / "selection_test.json").read_text(encoding="utf-8"))
    if calc_checksum(HERE / "selection_test.csv") != record["sha256"]:
        message = "selection_test.csv changed after its checksum was written"
        raise ValueError(message)
    selection = read_csv(HERE / "selection_test.csv")
    scanned = {row["imdb"]: row for row in read_scan("test")}
    nets, scores, catalogue = read_first_search(frozenset(row["imdb"] for row in selection))
    rows = []
    for row in selection:
        imdb = row["imdb"]
        net, score = nets[imdb], scores.get(imdb)
        same_file = net["member"] == scanned[imdb]["member"] and net["lines"] == scanned[imdb]["n_lines"]
        if score is not None and float(score["score"]) > 0:
            status = FIRST_SEARCH[0]
        elif score is not None:
            status = FIRST_SEARCH[1]
        else:
            status = FIRST_SEARCH[2] if net["hits"] else FIRST_SEARCH[3]
        net_lines = sorted(hit["i"] for hit in net["hits"])
        lines = r.get_lines_of_role(scanned[imdb]["hits"][row["domain"]], "application")
        near = any(r.is_near(line, net_lines, r.ATTRIBUTION_MAIN) for line in lines)
        rows.append({"imdb": imdb, "domain": row["domain"], "queries": row["queries"], "first_search": status,
                     "score": score["score"] if score is not None else "0",
                     "net_word_near_the_application": "not_applicable" if not lines else "other file" if not same_file else "yes" if near else "no",
                     "in_catalogue": "title" if imdb in catalogue else "series" if row["cluster"] in catalogue else "no"})  # fmt: skip
    write_csv(HERE / "first_search.csv", rows)
    write_csv(
        TABLES / "first_search_summary.csv",
        summarise_first_search(rows, read_csv(HERE / "readings_test.csv")),
    )


def summarise_first_search(
    rows: Sequence[Mapping[str, str]], readings: Sequence[Mapping[str, str]]
) -> list[dict[str, object]]:
    """Titles per domain and role by what the first search did with them, for all retrieved and for those confirmed by reading."""
    confirmed = {(x["domain"], x["stratum"], x["imdb"]) for x in readings if x["judgement"] == "yes"}
    summary: list[dict[str, object]] = []
    for domain, role in sorted(
        {(row["domain"], q.split(":")[0]) for row in rows for q in row["queries"].split("|")}
    ):
        part = [
            row
            for row in rows
            if row["domain"] == domain and any(q.startswith(f"{role}:") for q in row["queries"].split("|"))
        ]
        for which, chosen in (
            ("retrieved", part),
            ("read and confirmed", [row for row in part if (domain, role, row["imdb"]) in confirmed]),
        ):
            status, near = (
                Counter(row["first_search"] for row in chosen),
                Counter(row["net_word_near_the_application"] for row in chosen),
            )
            catalogue = Counter(row["in_catalogue"] for row in chosen)
            summary.append({"domain": domain, "role": role, "which": which, "titles": len(chosen)} | {x: status[x] for x in FIRST_SEARCH}
                           | {"passage_seen_by_its_net": near["yes"], "passage_not_seen": near["no"], "read_another_file": near["other file"],
                              "title_in_catalogue": catalogue["title"], "series_in_catalogue": catalogue["series"]})  # fmt: skip
    return summary


# ---------------------------------------------------------------- report


def make_observations(
    eligible: Sequence[tuple[dict[str, str], Found]], domain: str, above: str, below: str
) -> list[r.Observation]:
    """Titles counted by role; `below` is "title" for every eligible title or "opportunity"."""

    def has(found: Found, role: str) -> bool:
        hits = found["hits"].get(domain, {})
        return role == "title" or (
            role in hits if role == "opportunity" else bool(r.get_lines_of_role(hits, role))
        )

    return [
        r.Observation(
            t["cluster"], 1 / float(t["probability"]), numerator=has(f, above), denominator=has(f, below)
        )
        for t, f in eligible
    ]


def format_rate(rows: Sequence[r.Observation], per: int) -> dict[str, object]:
    below = [row for row in rows if row.denominator]
    n_above = sum(row.numerator for row in below)
    if not below:
        return {
            "n_above": 0,
            "n_below": 0,
            "clusters_above": 0,
            "rate": "not_applicable",
            "low": "not_applicable",
            "high": "not_applicable",
        }
    clusters = len({row.cluster for row in below if row.numerator})
    if n_above == 0:  # no resampling can show what was not seen: the rule of three over clusters
        low, high = 0.0, min(1.0, 3 / len({row.cluster for row in below}))
    else:
        low, high = estimates.calc_cluster_interval(rows, seed=BOOTSTRAP_SEED)
    return {"n_above": n_above, "n_below": len(below), "clusters_above": clusters, "rate": f"{per * r.calc_ratio(rows):.2f}",
            "low": f"{per * low:.2f}", "high": f"{per * high:.2f}"}  # fmt: skip


def write_rates(eligible: Sequence[tuple[dict[str, str], Found]]) -> None:
    rows = []
    roles = {"forensic": ("opportunity", "application", "comparison", "benchmark", "kinship")}
    for domain in (d.id for d in read_queries().domains):
        for kind in ("film", "episode"):
            for period in ("all periods", *(label for _, label in reversed(r.PERIOD_STARTS))):
                part = [
                    (t, f)
                    for t, f in eligible
                    if t["kind"] == kind and period in ("all periods", t["period"])
                ]
                for role in roles.get(domain, ("opportunity", "application", "comparison")):
                    rate = format_rate(make_observations(part, domain, role, "title"), 10_000)
                    rows.append(
                        {
                            "domain": domain,
                            "kind": kind,
                            "period": period,
                            "what": role,
                            "per": "10,000 titles",
                        }
                        | rate
                    )
                    if role in ("application", "comparison"):
                        rate = format_rate(make_observations(part, domain, role, "opportunity"), 100)
                        rows.append(
                            {
                                "domain": domain,
                                "kind": kind,
                                "period": period,
                                "what": role,
                                "per": "100 opportunity titles",
                            }
                            | rate
                        )
    write_csv(TABLES / "rates_test.csv", rows)


def write_attribution(eligible: Sequence[tuple[dict[str, str], Found]]) -> None:
    rows = []
    for domain in (d.id for d in read_queries().domains):
        found = [
            (r.get_lines_of_role(f["hits"].get(domain, {}), "application"), f["attribution"])
            for _, f in eligible
        ]
        found = [(lines, genetic) for lines, genetic in found if lines]
        near = {
            w: sum(any(r.is_near(line, g, w) for line in lines) for lines, g in found)
            for w in r.ATTRIBUTION_WINDOWS
        }
        rows.append({"domain": domain, "titles_with_application": len(found)} | {f"genetic_word_within_{w}": n for w, n in near.items()}
                    | {"genetic_word_only_further_away": sum(bool(g) for _, g in found) - near[max(near)],
                       "no_genetic_word": sum(not g for _, g in found)})  # fmt: skip
    write_csv(TABLES / "attribution_test.csv", rows)


def write_benchmark(eligible: Sequence[tuple[dict[str, str], Found]]) -> None:
    rows = []
    for kind in ("film", "episode"):
        part = [(t, f) for t, f in eligible if t["kind"] == kind]
        rate = format_rate(make_observations(part, "forensic", "application", "benchmark"), 100)
        rows.append(
            {
                "kind": kind,
                "of_titles_with": "police DNA named",
                "share_found_without_the_word": "application",
            }
            | rate
        )
        rate = format_rate(make_observations(part, "forensic", "opportunity", "benchmark"), 100)
        rows.append(
            {
                "kind": kind,
                "of_titles_with": "police DNA named",
                "share_found_without_the_word": "opportunity",
            }
            | rate
        )
    write_csv(TABLES / "benchmark_test.csv", rows)


def write_coverage() -> None:
    rows = []
    origins = {row["imdb"]: row for row in read_csv(HERE / "origins.csv")}
    for split in r.SPLITS:
        found = {row["imdb"]: row for row in read_scan(split)}
        manifest = [row for row in read_csv(HERE / "sample_manifest.csv") if row["split"] == split]
        for cell in sorted({(t["kind"], t["period"]) for t in manifest}):
            part = [found[t["imdb"]] for t in manifest if (t["kind"], t["period"]) == cell]
            languages = [origins[f["imdb"]]["original_language"] for f in part]
            rows.append({"split": split, "kind": cell[0], "period": cell[1], "titles": len(part),
                         "under_100_lines": sum(f["n_lines"] < r.MIN_LINES for f in part),
                         "original_language_unknown": languages.count("unknown"),
                         "original_in_english": sum("English" in x for x in languages),
                         "translated": sum(x != "unknown" and "English" not in x for x in languages),
                         "country_known": sum(origins[f["imdb"]]["country"] != "unknown" for f in part)})  # fmt: skip
    write_csv(TABLES / "coverage.csv", rows)


def write_precision() -> None:
    """Shares of the readings, raw and weighted by the probabilities of the title and of its reading."""
    probability = {row["imdb"]: row for row in read_csv(HERE / "sample_manifest.csv")}
    drawn = {(d["domain"], d["stratum"], d["imdb"]): d for d in read_csv(HERE / "reading_draw_test.csv")}
    readings = {(x["domain"], x["stratum"], x["imdb"]): x for x in read_csv(HERE / "readings_test.csv")}
    if len(readings) != len(drawn) or set(readings) != set(drawn):
        message = f"readings and draw differ: {sorted(set(readings) ^ set(drawn))[:5]}"
        raise ValueError(message)
    rows = []
    for domain, stratum in sorted({key[:2] for key in readings}):
        part = {key: x for key, x in readings.items() if key[:2] == (domain, stratum)}
        for question in ("judgement", "missed"):
            answers = Counter(x[question] for x in part.values())
            if answers["not_applicable"] == len(part):
                continue
            seen = [
                r.Observation(
                    probability[key[2]]["cluster"],
                    1
                    / float(probability[key[2]]["probability"])
                    / float(drawn[key]["probability_of_reading"]),
                    numerator=x[question] == "yes",
                    denominator=True,
                )
                for key, x in part.items()
            ]
            low, high = r.calc_wilson(answers["yes"], len(part))
            rows.append({"domain": domain, "stratum": stratum, "question": question, "read": len(part), "yes": answers["yes"],
                         "unclear": answers["unclear"], "no": answers["no"], "share_yes": f"{answers['yes'] / len(part):.3f}",
                         "wilson_low": f"{low:.3f}", "wilson_high": f"{high:.3f}",
                         "share_yes_or_unclear": f"{(answers['yes'] + answers['unclear']) / len(part):.3f}",
                         "weighted_share_yes": f"{r.calc_ratio(seen):.3f}"})  # fmt: skip
    write_csv(TABLES / "precision_test.csv", rows)


def run_report() -> None:
    eligible = read_eligible("test")
    write_coverage()
    write_rates(eligible)
    write_attribution(eligible)
    write_benchmark(eligible)
    write_precision()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    steps = parser.add_subparsers(dest="step", required=True)
    steps.add_parser("frame")
    steps.add_parser("scan").add_argument("split", choices=r.SPLITS)
    steps.add_parser("freeze")
    steps.add_parser("packets").add_argument("split", choices=r.SPLITS)
    for step in ("select", "versions", "origins", "compare", "report"):
        steps.add_parser(step)
    arguments = parser.parse_args()
    match arguments.step:
        case "frame":
            run_frame()
        case "scan":
            run_scan(arguments.split)
        case "packets":
            run_packets(arguments.split)
        case "freeze":
            run_freeze()
        case "select":
            run_select()
        case "versions":
            run_versions()
        case "origins":
            run_origins()
        case "compare":
            run_compare()
        case "report":
            run_report()
        case step:
            message = f"no such step: {step}"
            raise ValueError(message)


if __name__ == "__main__":
    main()
