"""Count research words in every dialogue file: nice uv run runs/medical/research/scan_research.py [--chunks N] [--workers 6]

For the draw of the medical scientists (runs/medical/decisions.md, 8). One pass over the OPUS zip, for the files of
cache/medical/scores.tsv.gz; one row per file with the lines that match each class, and how many of them stand within three lines
of a medical word. The classes name the work of research, never how it turns out or how the scientist is seen (no "mad", no
"victim", no "ethical"). Finished chunks are kept, so a stopped run goes on."""

import argparse
import csv
import gzip
import re
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

OUT = ROOT / "cache/medical/research"
CHUNK, NEAR = 1000, 3
PATTERNS = {
    "research": r"research\w*",
    "scientist": r"scientists?|virologists?|epidemiologists?|biochemists?|immunologists?|bacteriologists?|microbiologists?|pharmacologists?",
    "laboratory": r"laborator(?:y|ies)|labs?|test tubes?|microscopes?|petri dish(?:es)?|centrifuge",
    "experiment": r"experiment\w*|test subjects?|guinea pigs?|human subjects?|control group|placebo\w*|double-blind",
    "trial": r"(?:clinical|human|drug|medical) trials?|phase (?:one|two|three|1|2|3|i|ii|iii)|trial (?:drug|participants?|results)|untested|"
             r"never been (?:tried|tested|done)|tested on (?:humans?|people|animals?|patients?|mice|rats)|side[- ]effects?",
    "cure_sought": r"(?:find|finding|found|discover\w*|develop\w*|look\w* for|search\w* for|work\w* on|creat\w*|invent\w*) (?:\w+ ){0,3}"
                   r"(?:cure|vaccine|serum|antidote|treatment|drug|remedy)|cure for|(?:new|experimental) (?:drug|treatment|cure|vaccine|serum|"
                   r"procedure|therapy|medicine|technique|method|operation)",
    "finding": r"breakthroughs?|hypothes[ie]s|scientific\w*|my (?:theory|findings|thesis)|medical (?:science|journal|history|discovery)|"
               r"nobel|published|test results|data",
    "agent": r"vaccin\w*|serums?|virus(?:es)?|bacteri\w*|antibod(?:y|ies)|strains?|pathogens?|cultures?|specimens?|samples?|formula",
}
CLASSES = {name: re.compile(rf"\b(?:{pattern})\b", re.IGNORECASE) for name, pattern in PATTERNS.items()}
MEDICAL = re.compile(
    r"\b(?:doctors?|dr|physicians?|hospitals?|clinics?|patients?|medical|medicines?|diseases?|illness\w*|cures?|cured|vaccin\w*|drugs?|"
    r"treatments?|surgeons?|surgery|cancer|epidemic|infect\w*|brain|blood|heart)\b", re.IGNORECASE)
COLUMNS = ["imdb", *(f"{kind}:{name}" for name in CLASSES for kind in ("all", "near"))]


def count_words(lines: list[str]) -> list[int]:
    medical = [i for i, line in enumerate(lines) if MEDICAL.search(line)]
    near = {i + d for i in medical for d in range(-NEAR, NEAR + 1)}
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
    part = OUT / f".research_{index:04d}.part"
    with gzip.open(part, "wt", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows([COLUMNS, *rows])
    part.rename(OUT / f"research_{index:04d}.tsv.gz")
    return index, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunks", type=int, default=0, help="stop after this many (a test)")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    with gzip.open(ROOT / "cache/medical/scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        files = [(row["imdb"], row["member"]) for row in csv.DictReader(f, delimiter="\t")]
    jobs = [(n, files[k : k + CHUNK]) for n, k in enumerate(range(0, len(files), CHUNK))]
    todo = [job for job in jobs if not (OUT / f"research_{job[0]:04d}.tsv.gz").exists()][: args.chunks or None]
    print(f"{len(files):,} files, {len(jobs)} chunks, {len(todo)} to do", flush=True)
    start = time.monotonic()
    with ProcessPoolExecutor(args.workers) as pool:
        for done, (index, errors) in enumerate(pool.map(scan_chunk, todo), start=1):
            print(f"{done}/{len(todo)} chunk {index}, {errors} errors, {time.monotonic() - start:.0f} s", flush=True)


if __name__ == "__main__":
    main()
