"""Print saved pages or subtitles: whole up to N characters, or only the lines matching a pattern.

show.py [-g PATTERN] [-c CONTEXT] [-n CHARS] NAME...   (NAME: a page such as 02_1, or an IMDb id)
"""

import argparse
import gzip
import re
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
PAGES = ROOT / "runs/shared_checks/qualify/early/pages"

parser = argparse.ArgumentParser()
parser.add_argument("names", nargs="+")
parser.add_argument("-g", default="")
parser.add_argument("-c", type=int, default=1)
parser.add_argument("-n", type=int, default=4500)
args = parser.parse_args()

for name in args.names:
    if name.startswith("tt"):
        with gzip.open(ROOT / f"cache/opus/texts/{name}.txt.gz", "rt") as handle:
            text = handle.read()
    else:
        text = (PAGES / f"{name}.txt").read_text()
    print(f"\n######## {name} ({len(text)} chars)")
    if args.g:
        lines = text.splitlines()
        keep = set()
        for i, line in enumerate(lines):
            if re.search(args.g, line, re.IGNORECASE):
                keep.update(range(max(0, i - args.c), min(len(lines), i + args.c + 1)))
        text = "\n".join(f"{i}: {lines[i][:900]}" for i in sorted(keep))
    print(text[: args.n])
