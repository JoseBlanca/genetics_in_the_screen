"""Count words for applied knowledge of nature in every dialogue file: nice uv run runs/nature_applied/scan_applied.py [--chunks N] [--workers 4]

For a possible list of works on applied knowledge of nature (rules_draft.md). One pass over the OPUS zip, for the files of
cache/medical/scores.tsv.gz; one row per file with the lines that match each class. The classes name the work, never how it turns
out. One class for each kind of work, so that conservation does not hide the rest. Finished chunks are kept, so a stopped run goes on."""

import argparse
import csv
import gzip
import re
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

OUT = ROOT / "cache/nature_applied"
CHUNK = 1000
PATTERNS = {
    "pests": r"pesticides?|insecticides?|herbicides?|weed ?killers?|ddt|crop[- ]?dust\w*|exterminators?|exterminat(?:e|ing) the (?:rats?|bugs?|insects?|ants?|"
             r"roach\w*|rabbits?)|fumigat\w*|pest control|infestations?|infested|locusts?|vermin|(?:rat|ant|rabbit|insect) poison|spray(?:ed|ing)? the "
             r"(?:crops?|fields?|trees?|orchards?|swamps?)",
    "growing": r"crops?|harvests?|fertili[sz]ers?|irrigat\w*|agricultur\w*|agronom\w*|farming|greenhouses?|hydroponic\w*|topsoil|the soil|seedlings?|orchards?|"
               r"vineyards?|blight|drought|crop rotation|compost|forestry|foresters?|reforest\w*|replant\w*|plant(?:ed|ing)? (?:the )?trees|beekeep\w*|"
               r"terraform\w*|biospheres?",
    "releasing": r"reintroduc\w*|re-?wild\w*|(?:back|return\w*|releas\w*|set \w+ free) (?:in)?to the wild|invasive|non-?native|natural predators?|release them into|"
                 r"overpopulat\w*|introduced species",
    "managing": r"park rangers?|game wardens?|gamekeepers?|forest rangers?|fish and (?:game|wildlife)|wildlife (?:service|department|officers?|management)|"
                r"national parks?|nature reserves?|game reserves?|wildlife reserves?|cull(?:s|ed|ing)?|the herds?|ecosystems?|fish stocks|"
                r"overfish\w*|controlled burn\w*|wetlands?|hatcher(?:y|ies)",
    "conserving": r"conservation\w*|endangered|extinct(?:ion)?|poach(?:er|ers|ing|ed)|(?:wildlife|animal|bird|marine) (?:sanctuar(?:y|ies)|refuges?|rescue)|"
                  r"environmentalists?|rainforests?|deforest\w*|ecolog\w*|protected species|save the (?:whales?|forests?|trees?|planet|turtles?|dolphins?|"
                  r"wetlands?|wolves|birds?|animals?|elephants?)",
}
CLASSES = {name: re.compile(rf"\b(?:{pattern})\b", re.IGNORECASE) for name, pattern in PATTERNS.items()}
COLUMNS = ["imdb", *CLASSES]


def count_words(lines: list[str]) -> list[int]:
    return [sum(1 for line in lines if pattern.search(line)) for pattern in CLASSES.values()]


@cache
def open_corpus() -> zipfile.ZipFile:
    """One open zip per worker process: reading its index takes about 7 s, more than a chunk's words."""
    return zipfile.ZipFile(ZIP)


def scan_chunk(job: tuple[int, list[tuple[str, str]]]) -> tuple[int, int]:
    index, files = job
    errors, rows = 0, []
    corpus = open_corpus()
    for imdb_id, member in files:
        try:
            rows.append([imdb_id, *count_words(lines_of(corpus.read(member), member))])
        except (zipfile.BadZipFile, OSError, EOFError, ValueError) as err:
            errors += 1
            print(f"{imdb_id}: {err!r}", flush=True)
    part = OUT / f".applied_{index:04d}.part"
    with gzip.open(part, "wt", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows([COLUMNS, *rows])
    part.rename(OUT / f"applied_{index:04d}.tsv.gz")
    return index, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunks", type=int, default=0, help="stop after this many (a test)")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with gzip.open(ROOT / "cache/medical/scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        files = [(row["imdb"], row["member"]) for row in csv.DictReader(f, delimiter="\t")]
    jobs = [(n, files[k : k + CHUNK]) for n, k in enumerate(range(0, len(files), CHUNK))]
    todo = [job for job in jobs if not (OUT / f"applied_{job[0]:04d}.tsv.gz").exists()][: args.chunks or None]
    print(f"{len(files):,} files, {len(jobs)} chunks, {len(todo)} to do", flush=True)
    start = time.monotonic()
    with ProcessPoolExecutor(args.workers) as pool:
        for done, (index, errors) in enumerate(pool.map(scan_chunk, todo), start=1):
            print(f"{done}/{len(todo)} chunk {index}, {errors} errors, {time.monotonic() - start:.0f} s", flush=True)


if __name__ == "__main__":
    main()
