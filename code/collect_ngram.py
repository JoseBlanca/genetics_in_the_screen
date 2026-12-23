"""Collect the yearly share of the topics' words in Google Books (Ngram), for the analysis of the topics
in books and in films.

Reads `source_data/ngram/words.csv` (topic, corpus, word: the words that stand for each topic in each
corpus). Writes `source_data/ngram/shares.csv`: one row per topic, corpus, word and year, with the word's
occurrences per million words, any capitals, no smoothing; `found` is `no`, and the share 0, for a word
Google has no series for. Downloads through `code/webget.py`, so a run gives the same
file while its cache is kept; without it, Google serves the edition it then has.

Run: uv run code/collect_ngram.py
"""

import argparse
import csv
import json
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import cast

from webget import get

FOLDER = Path(__file__).resolve().parent.parent / "source_data" / "ngram"
URL = "https://books.google.com/ngrams/json"
FIRST_YEAR, LAST_YEAR = 1900, 2022  # the corpora end in 2022
WORD_COLUMNS = ("topic", "corpus", "word")
COLUMNS = ("topic", "corpus", "word", "found", "year", "per_million_words")
# The sum over a word's capitalisations, and a word with only one; the rest are the capitalisations.
WHOLE_TYPES = frozenset({"CASE_INSENSITIVE", "NGRAM"})
PER_MILLION = 1_000_000


def parse_word(ngram: str) -> str:
    """The word asked for, from the name Google gives its series: "test - tube baby (All)"."""
    return ngram.removesuffix(" (All)").replace(" - ", "-").lower()


def make_rows(
    topic: str, corpus: str, words: Sequence[str], answer: Iterable[Mapping[str, object]]
) -> tuple[tuple[str, ...], ...]:
    """The rows of one topic in one corpus: every word asked for, every year. A series that no word
    asked for, or of another length than the years, is an error."""
    n_years = LAST_YEAR - FIRST_YEAR + 1
    series: dict[str, list[float]] = {}
    for item in answer:
        if item["type"] not in WHOLE_TYPES:
            continue
        word = parse_word(str(item["ngram"]))
        shares = cast("list[float]", item["timeseries"])  # Google's JSON: a list of numbers
        if word not in {asked.lower() for asked in words} or word in series or len(shares) != n_years:
            msg = f"{topic}, {corpus}: unexpected series {item['ngram']!r} of {len(shares)} years"
            raise ValueError(msg)
        series[word] = shares
    return tuple(
        (
            topic,
            corpus,
            word,
            "yes" if word.lower() in series else "no",
            str(FIRST_YEAR + i),
            f"{series.get(word.lower(), [0.0] * n_years)[i] * PER_MILLION:.6f}",
        )
        for word in words
        for i in range(n_years)
    )


def make_params(corpus: str, words: Sequence[str]) -> dict[str, str | int]:
    """The request for the yearly shares of the words in a corpus."""
    return {
        "content": ",".join(words),
        "year_start": FIRST_YEAR,
        "year_end": LAST_YEAR,
        "corpus": corpus,
        "smoothing": 0,
        "case_insensitive": "true",
    }


def read_words(path: Path) -> dict[tuple[str, str], list[str]]:
    """The words of each topic and corpus. A word given twice, in the same or other capitals, is an error:
    the shares are of any capitals, so it would count twice."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in WORD_COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        records = list(reader)
    words: defaultdict[tuple[str, str], list[str]] = defaultdict(list)
    for record in records:
        if any(not record[column] for column in WORD_COLUMNS):  # a short row has None
            msg = f"{path}: {record}: empty cells"
            raise ValueError(msg)
        given = words[record["topic"], record["corpus"]]
        if record["word"].lower() in {word.lower() for word in given}:
            msg = f"{path}: {record['topic']}, {record['corpus']}: {record['word']!r} given twice"
            raise ValueError(msg)
        given.append(record["word"])
    return dict(words)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.parse_args()
    rows: list[tuple[str, ...]] = []
    for (topic, corpus), words in read_words(FOLDER / "words.csv").items():
        answer = json.loads(get(URL, make_params(corpus, words)))
        found = make_rows(topic, corpus, words, answer)
        absent = sorted({row[2] for row in found if row[3] == "no"})
        print(f"{topic}, {corpus}: {len(words)} words" + (f"; not found: {absent}" if absent else ""))
        rows += found
    with (FOLDER / "shares.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
