"""Tests of the Ngram collector (code/collect_ngram.py), without the network."""

from pathlib import Path

import pytest

import collect_ngram as C

YEARS = 123  # 1900 to 2022


def _series(ngram: str, kind: str, value: float) -> dict[str, object]:
    return {"ngram": ngram, "type": kind, "timeseries": [value] * YEARS}


def test_only_the_whole_word_is_kept_and_a_word_not_found_is_marked() -> None:
    answer = [
        _series("GMO (All)", "CASE_INSENSITIVE", 3e-6),
        _series("GMO", "EXPANSION", 2e-6),  # a capitalisation, already inside the whole
        _series("gmo", "EXPANSION", 1e-6),
        _series("test - tube baby", "NGRAM", 5e-6),
    ]
    rows = C.make_rows("T", "en-US", ["GMO", "test-tube baby", "GM salad"], answer)
    assert len(rows) == 3 * YEARS
    assert [rows[i * YEARS] for i in range(3)] == [
        ("T", "en-US", "GMO", "yes", "1900", "3.000000"),
        ("T", "en-US", "test-tube baby", "yes", "1900", "5.000000"),
        ("T", "en-US", "GM salad", "no", "1900", "0.000000"),
    ]
    assert rows[-1][4] == "2022"


def test_every_share_is_on_its_year() -> None:
    rising: dict[str, object] = {
        "ngram": "GMO",
        "type": "NGRAM",
        "timeseries": [i * 1e-6 for i in range(123)],
    }
    rows = C.make_rows("T", "en-US", ["GMO"], [rising])
    assert {row[4]: row[5] for row in rows if row[4] in {"1900", "1901", "2000", "2022"}} == {
        "1900": "0.000000",
        "1901": "1.000000",
        "2000": "100.000000",
        "2022": "122.000000",
    }


def test_the_request_asks_for_the_words_unsmoothed_in_any_capitals() -> None:
    assert C.make_params("en-fiction", ["GMO", "GM food"]) == {
        "content": "GMO,GM food",
        "year_start": 1900,
        "year_end": 2022,
        "corpus": "en-fiction",
        "smoothing": 0,
        "case_insensitive": "true",
    }


def _write(path: Path, lines: list[str]) -> Path:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_the_words_are_grouped_by_topic_and_corpus(tmp_path: Path) -> None:
    path = _write(tmp_path / "w.csv", ["topic,corpus,word", "A,en-US,x", "A,en-fiction,x", "A,en-US,y"])
    assert C.read_words(path) == {("A", "en-US"): ["x", "y"], ("A", "en-fiction"): ["x"]}


@pytest.mark.parametrize(
    ("lines", "message"),
    [
        (["topic,corpus,word", "A,en-US,GMO", "A,en-US,gmo"], "w.csv.*gmo.*twice"),
        (["topic,corpus", "A,en-US"], "w.csv.*missing columns"),
        (["topic,corpus,word", "A,en-US"], "w.csv.*empty"),
    ],
    ids=["twice in other capitals", "missing column", "short row"],
)
def test_bad_words_raise(tmp_path: Path, lines: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        C.read_words(_write(tmp_path / "w.csv", lines))


@pytest.mark.parametrize(
    "answer",
    [
        [_series("dragons", "NGRAM", 1e-6)],
        [_series("GMO", "NGRAM", 1e-6), _series("GMO (All)", "CASE_INSENSITIVE", 1e-6)],
        [{"ngram": "GMO", "type": "NGRAM", "timeseries": [1e-6]}],
    ],
    ids=["not asked for", "twice", "too short"],
)
def test_an_unexpected_series_raises(answer: list[dict[str, object]]) -> None:
    with pytest.raises(ValueError, match="unexpected series"):
        C.make_rows("T", "en-US", ["GMO"], answer)
