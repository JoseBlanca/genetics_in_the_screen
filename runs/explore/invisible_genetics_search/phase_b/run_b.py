"""R011 Phase B, step by step. Reads the subtitle archive and Phase A's files; writes only in phase_b/.

uv run --locked python -I -B runs/explore/invisible_genetics_search/phase_b/run_b.py STEP

frame      every title of the frame, with its part -> scratch/frame.csv.gz, frame_parts.csv
develop    search Phase A's 24,025 titles, all of them already used -> scratch/develop.jsonl.gz
harm       the draft queries for harmful uses, on the same titles only -> scratch/harm.jsonl.gz
freeze     record the checksums of the queries and the code, before any other title is searched
archive    search the whole archive in blocks; a block already done is skipped -> scratch/archive/*.jsonl.gz
"""

import argparse
import csv
import gzip
import json
import logging
import os
import sys
import time
from collections import Counter
from collections.abc import Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import repeat
from pathlib import Path
from typing import TypedDict

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]  # python -I leaves the script's folder out of the path

import retrieval as r
import run as phase_a
import search

SCRATCH = HERE / "scratch"
BLOCKS = SCRATCH / "archive"
FRAME = SCRATCH / "frame.csv.gz"
QUERIES = "queries.toml"
HARM_QUERIES = "harm_queries_draft.toml"
FROZEN_FILES = ("queries.toml", "search.py", "../retrieval.py", "protocol.md", "id_map.csv")
WORKERS = int(os.environ.get("R011_WORKERS", "12"))
CHUNK = 100
BLOCK_SIZE = 20_000
USED, VALIDATION, HELD = "used in Phase A", "validation", "held for R012"
log = logging.getLogger("r011b")

type Row = Mapping[str, str]


class Found(TypedDict):
    """What the search found in one title."""

    imdb: str
    member: str
    n_lines: int
    original: str
    country: str
    hits: dict[str, list[int]]
    comparisons: dict[str, list[int]]
    settings: dict[str, list[int]]
    attribution: list[int]


def write_csv(path: Path, rows: Sequence[Mapping[str, object]]) -> None:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wt", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    log.info("%s: %s rows", path.name, len(rows))


def read_csv(path: Path) -> list[dict[str, str]]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def get_part(title: r.Title, used: frozenset[str]) -> str:
    """Whole series and films: none used in Phase A can be in the validation or in R012's part."""
    if title.cluster in used:
        return USED
    return HELD if title.split == "test" else VALIDATION


def run_frame() -> None:
    used = frozenset(row["cluster"] for row in phase_a.read_csv(HERE.parent / "sample_manifest.csv"))
    basics = phase_a.read_imdb("title.basics.tsv.gz")
    episodes = {i: row["parentTconst"] for i, row in phase_a.read_imdb("title.episode.tsv.gz").items()}
    best = r.select_largest(phase_a.read_members())
    with_episodes = frozenset(s for i, (m, _) in best.items() if (s := episodes.get(i) or m.series))
    made = [r.make_title(m, n, basics, episodes, with_episodes) for m, n in best.values()]
    titles = sorted((t for t in made if isinstance(t, r.Title)), key=lambda t: t.imdb)
    rows = [phase_a.format_title(t, 1.0) | {"part": get_part(t, used)} for t in titles]
    SCRATCH.mkdir(exist_ok=True)
    write_csv(FRAME, rows)
    n_titles = Counter((str(row["part"]), t.kind, t.period) for row, t in zip(rows, titles, strict=True))
    clusters = {(str(row["part"]), t.kind, t.period, t.cluster) for row, t in zip(rows, titles, strict=True)}
    n_clusters = Counter(c[:3] for c in clusters)
    write_csv(
        HERE / "frame_parts.csv",
        [{"part": c[0], "kind": c[1], "period": c[2], "titles": n_titles[c], "clusters": n_clusters[c]}
         for c in sorted(n_titles)],
    )  # fmt: skip


@cache
def read_queries(name: str) -> search.QuerySet:
    return search.parse_queries((HERE / name).read_text(encoding="utf-8"))


def scan_chunk(items: Sequence[tuple[str, str, r.Place]], name: str) -> list[str]:
    queries, archive = read_queries(name), phase_a.open_archive()
    out = []
    for imdb, member, place in items:
        xml = r.read_member(archive, place)
        lines = r.parse_lines(xml)
        result = search.search_title(queries, lines)
        origin = r.parse_origin(xml)
        out.append(
            json.dumps(
                {
                    "imdb": imdb,
                    "member": member,
                    "n_lines": len(lines),
                    "original": origin.get("original", ""),
                    "country": origin.get("country", ""),
                    "hits": result.hits,
                    "comparisons": result.comparisons,
                    "settings": result.settings,
                    "attribution": result.attribution,
                },
                ensure_ascii=False,
            )
        )
    return out


def scan_rows(rows: Sequence[Row], path: Path, name: str = QUERIES) -> None:
    """Search the titles and write the file only when all of them are done."""
    items = [(row["imdb"], row["member"], phase_a.get_place(row)) for row in rows]
    jobs = [items[i : i + CHUNK] for i in range(0, len(items), CHUNK)]
    start = time.monotonic()
    part = path.with_suffix(".part")
    with ProcessPoolExecutor(WORKERS) as pool, gzip.open(part, "wt", encoding="utf-8") as f:
        for chunk in pool.map(scan_chunk, jobs, repeat(name)):
            f.writelines(line + "\n" for line in chunk)
    part.replace(path)
    log.info(
        "%s: %s titles, %.0f s, load %.1f",
        path.name,
        len(items),
        time.monotonic() - start,
        os.getloadavg()[0],
    )


def read_scan(path: Path) -> list[Found]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def run_develop() -> None:
    scan_rows(phase_a.read_csv(HERE.parent / "sample_manifest.csv"), SCRATCH / "develop.jsonl.gz")


def run_harm() -> None:
    scan_rows(phase_a.read_csv(HERE.parent / "sample_manifest.csv"), SCRATCH / "harm.jsonl.gz", HARM_QUERIES)


def run_freeze() -> None:
    if BLOCKS.exists() and any(BLOCKS.iterdir()):
        message = "the archive has been searched already: a new freeze would not be one"
        raise ValueError(message)
    record = {
        "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "sha256": {name: phase_a.calc_checksum(HERE / name) for name in FROZEN_FILES},
    }
    (HERE / "freeze.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    log.info("%s", record)


def check_freeze() -> None:
    frozen = json.loads((HERE / "freeze.json").read_text(encoding="utf-8"))["sha256"]
    changed = [name for name in FROZEN_FILES if phase_a.calc_checksum(HERE / name) != frozen[name]]
    if changed:
        message = f"changed since the freeze: {changed}"
        raise ValueError(message)


def run_archive() -> None:
    check_freeze()
    BLOCKS.mkdir(parents=True, exist_ok=True)
    rows = read_csv(FRAME)
    for start in range(0, len(rows), BLOCK_SIZE):
        path = BLOCKS / f"block_{start // BLOCK_SIZE:02d}.jsonl.gz"
        if not path.exists():
            scan_rows(rows[start : start + BLOCK_SIZE], path)


STEPS = {
    "frame": run_frame,
    "develop": run_develop,
    "harm": run_harm,
    "freeze": run_freeze,
    "archive": run_archive,
}

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("step", choices=STEPS)
    STEPS[parser.parse_args().step]()
