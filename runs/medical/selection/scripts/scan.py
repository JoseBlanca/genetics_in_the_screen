"""One pass over the OPUS zip, saving the hit lines of the nets (nets.py), each apart.

    nice uv run runs/medical/selection/scripts/scan.py [--first unread] [--workers 6]

Reads the largest subtitle file of each IMDb id (the choice of code/subtitle_corpus.py). Writes to
cache/medical/scan/: titles_NNNN.jsonl.gz (id, file, dialogue lines, words, or the error), and
<net>_NNNN for each net (one row per hit line: id, line number, the lines before
and after). A second run reads each chunk only for the nets it lacks.
"""

import argparse
import gzip
import json
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of, members_by_imdb  # noqa: E402

from nets import ANY  # noqa: E402

CHUNK = 1000


def scan_chunk(job: tuple[int, list[tuple[str, str]], Path, tuple[str, ...], bool]) -> dict:
    """Read one chunk for the nets it still lacks. Files are renamed when whole, so a stopped run leaves none half done."""
    index, items, out_dir, nets, with_titles = job
    counts = dict.fromkeys(nets, 0)
    titles, errors = [], 0
    files = {net: gzip.open(out_dir / f".{net}_{index:04d}.part", "wt", encoding="utf-8", compresslevel=4)
             for net in nets}
    with zipfile.ZipFile(ZIP) as zf:
        for imdb, name in items:
            try:
                lines = lines_of(zf.read(name), name)
            except (zipfile.BadZipFile, OSError, EOFError, ValueError) as err:
                titles.append({"imdb": imdb, "member": name, "error": repr(err)})
                errors += 1
                continue
            titles.append({"imdb": imdb, "member": name, "lines": len(lines),
                           "words": sum(len(t.split()) for t in lines)})
            for net in nets:
                pattern = ANY[net]
                for i, text in enumerate(lines):
                    if pattern.search(text):
                        counts[net] += 1
                        files[net].write(json.dumps(
                            {"imdb": imdb, "i": i, "text": text, "before": lines[i - 1] if i else "",
                             "after": lines[i + 1] if i + 1 < len(lines) else ""}, ensure_ascii=False) + "\n")
    for net, f in files.items():
        f.close()
        (out_dir / f".{net}_{index:04d}.part").rename(out_dir / f"{net}_{index:04d}.jsonl.gz")
    if with_titles:
        with gzip.open(out_dir / f"titles_{index:04d}.jsonl.gz", "wt", encoding="utf-8") as f:
            for row in titles:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"index": index, "n_titles": len(items), "errors": errors, **counts}


def find_missing_nets(out_dir: Path, index: int) -> tuple[str, ...]:
    """The nets a chunk lacks. Without its titles file, the hits of the first three nets may be cut short."""
    if not (out_dir / f"titles_{index:04d}.jsonl.gz").exists():
        return tuple(ANY)
    return tuple(net for net in ANY if not (out_dir / f"{net}_{index:04d}.jsonl.gz").exists())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--first", choices=("unread", "read", "all"), default="all",
                        help="unread: only the chunks no net has read yet; read: only the others")
    parser.add_argument("--out", type=Path, default=ROOT / "cache" / "medical" / "scan")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP) as zf:
        items = sorted((k, v.filename) for k, v in members_by_imdb(zf).items())
    jobs = []
    for index, start in enumerate(range(0, len(items), CHUNK)):
        unread = not (args.out / f"titles_{index:04d}.jsonl.gz").exists()
        nets = find_missing_nets(args.out, index)
        if nets and args.first in ("all", "unread" if unread else "read"):
            jobs.append((index, items[start:start + CHUNK], args.out, nets, unread))
    print(f"{len(items):,} ids in the corpus, {len(jobs)} chunks to read", flush=True)
    begin = time.monotonic()
    with ProcessPoolExecutor(args.workers) as pool:
        for done, result in enumerate(pool.map(scan_chunk, jobs), 1):
            print(f"{done}/{len(jobs)} {time.monotonic() - begin:.0f} s {json.dumps(result)}", flush=True)


if __name__ == "__main__":
    main()
