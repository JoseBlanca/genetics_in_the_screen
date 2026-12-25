"""Count words for the study of nature in every dialogue file: nice uv run runs/nature/scan_nature.py [--chunks N] [--workers 4]

For the draw of the naturalists (runs/medical/decisions.md, 10). One pass over the OPUS zip, for the files of
cache/medical/scores.tsv.gz; one row per file with the lines that match each class, and how many of them stand within three lines
of a word for an animal, a plant or a wild place. The classes name the work of studying nature, never how it turns out or how the
naturalist is seen. Finished chunks are kept, so a stopped run goes on."""

import argparse
import csv
import gzip
import re
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

OUT = ROOT / "cache/nature"
CHUNK, NEAR = 1000, 3
PATTERNS = {
    "naturalist": r"zoolog\w*|botan(?:y|ist|ists|ical|ic)|naturalists?|ecologists?|ethologists?|ethology|primatolog\w*|ornitholog\w*|"
                  r"entomolog\w*|herpetolog\w*|ichthyolog\w*|lepidopter\w*|marine biolog\w*|wildlife biolog\w*|mammalogists?|"
                  r"arachnologists?|mycologists?|pal(?:a)?eontolog\w*|natural histor(?:y|ian|ians)|bird[- ]?watch\w*|birders?",
    "biologist": r"biologists?|biology|oceanograph\w*|conservationists?|environmentalists?|ecology|ecological",
    "study": r"stud(?:y|ies|ied|ying)|observ(?:e|es|ed|ing|ations?)|research\w*|field ?(?:work|notes?|station|trip|season)|expeditions?|"
             r"fieldwork|my notes|professor|scientists?|scientific\w*|discover(?:y|ed|ies)",
    "specimen": r"specimens?|species|genus|subspecies|taxonom\w*|linnaeus|darwin\w*|fossils?|extinct\w*|endangered|undiscovered|"
                r"unclassified|collect(?:ing|or|ors|ion)|catalogu?(?:e|ed|ing)",
    "watching": r"tagg(?:ed|ing)|tracking|radio collars?|migrat\w*|nest(?:s|ing)|mating|courtship|habitats?|ecosystems?|in the wild|"
                r"population|breeding (?:season|grounds?)|binoculars|natural (?:habitat|behaviou?r)|hydrophones?",
}
CLASSES = {name: re.compile(rf"\b(?:{pattern})\b", re.IGNORECASE) for name, pattern in PATTERNS.items()}
NATURE = re.compile(
    r"\b(?:animals?|creatures?|wildlife|birds?|insects?|butterfl(?:y|ies)|moths?|beetles?|ants?|bees?|spiders?|snakes?|reptiles?|"
    r"frogs?|fish(?:es)?|sharks?|whales?|dolphins?|seals?|penguins?|wol(?:f|ves)|bears?|gorillas?|chimps?|chimpanzees?|apes?|"
    r"monkeys?|baboons?|orangutans?|elephants?|lions?|tigers?|bats?|dinosaurs?|fossils?|plants?|flowers?|orchids?|trees?|seeds?|"
    r"jungle|rainforest|forest|reef|ocean|coral|species|nature|wilderness)\b", re.IGNORECASE)
COLUMNS = ["imdb", *(f"{kind}:{name}" for name in CLASSES for kind in ("all", "near"))]


def count_words(lines: list[str]) -> list[int]:
    nature = [i for i, line in enumerate(lines) if NATURE.search(line)]
    near = {i + d for i in nature for d in range(-NEAR, NEAR + 1)}
    counts = []
    for pattern in CLASSES.values():
        hits = [i for i, line in enumerate(lines) if pattern.search(line)]
        counts += [len(hits), sum(i in near for i in hits)]
    return counts


def scan_chunk(job: tuple[int, list[tuple[str, str]]]) -> tuple[int, int]:
    index, files = job
    errors, rows = 0, []
    with zipfile.ZipFile(ZIP) as corpus:
        for imdb_id, member in files:
            try:
                rows.append([imdb_id, *count_words(lines_of(corpus.read(member), member))])
            except (zipfile.BadZipFile, OSError, EOFError, ValueError) as err:
                errors += 1
                print(f"{imdb_id}: {err!r}", flush=True)
    part = OUT / f".nature_{index:04d}.part"
    with gzip.open(part, "wt", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows([COLUMNS, *rows])
    part.rename(OUT / f"nature_{index:04d}.tsv.gz")
    return index, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunks", type=int, default=0, help="stop after this many (a test)")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    with gzip.open(ROOT / "cache/medical/scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        files = [(row["imdb"], row["member"]) for row in csv.DictReader(f, delimiter="\t")]
    jobs = [(n, files[k : k + CHUNK]) for n, k in enumerate(range(0, len(files), CHUNK))]
    todo = [job for job in jobs if not (OUT / f"nature_{job[0]:04d}.tsv.gz").exists()][: args.chunks or None]
    print(f"{len(files):,} files, {len(jobs)} chunks, {len(todo)} to do", flush=True)
    start = time.monotonic()
    with ProcessPoolExecutor(args.workers) as pool:
        for done, (index, errors) in enumerate(pool.map(scan_chunk, todo), start=1):
            print(f"{done}/{len(todo)} chunk {index}, {errors} errors, {time.monotonic() - start:.0f} s", flush=True)


if __name__ == "__main__":
    main()
