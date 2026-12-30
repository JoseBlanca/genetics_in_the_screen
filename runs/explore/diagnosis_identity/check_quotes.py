"""Checks that every quote of evidence.csv is in the dialogue lines it cites (R008). Fails on the first run that finds one missing.
Run: uv run runs/explore/diagnosis_identity/check_quotes.py"""

import csv
import re
import sys
from collections import Counter
from pathlib import Path

from screen_dialogue import read_dialogue

HERE = Path(__file__).resolve().parent


def flatten(text):
    """Letters and digits only, so that line breaks, dashes and speaker marks do not matter."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def main():
    with (HERE / "evidence.csv").open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    missing, checked = [], 0
    for row in rows:
        lines = read_dialogue(row["imdb_id"])[1]
        for quote, span in zip(row["quotes"].split(" || "), row["lines"].split("|"), strict=True):
            first, last = map(int, span.split("-"))
            checked += 1
            if flatten(quote) not in flatten(" ".join(lines[first - 1 : last])):
                missing.append(f"{row['imdb_id']} {span}: {quote}")
    print(len(rows), "rows,", checked, "quotes checked,", len(missing), "not found", *missing, sep="\n")
    print(Counter(row["reading"] for row in rows))
    sys.exit(bool(missing))


if __name__ == "__main__":
    main()
