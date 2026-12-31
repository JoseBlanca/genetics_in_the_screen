"""The Phase B search on invented dialogue."""

import csv
import re
from pathlib import Path

import pytest

import search

HERE = Path(__file__).resolve().parents[1]
QUERIES = search.parse_queries((HERE / "queries.toml").read_text(encoding="utf-8"))
FILLER = ["Hello."] * 15


def find(*lines: str) -> set[str]:
    return set(search.search_title(QUERIES, lines).hits)


@pytest.mark.parametrize(
    ("line", "query"),
    [
        ("We only breed from the best bull.", "choose_parents"),
        ("I'll buy prime breeding stock in Denver.", "breeding_stock"),
        ("These rams are resistant to scrapie.", "disease_resistant_flock"),
        ("The hybrid corn went in on Monday.", "hybrid_maize"),
        ("They stole our yeast from the brewery.", "yeast_strain"),
        ("The nurse did the heel-prick on the baby.", "newborn_blood_test"),
        ("Same strain of salmonella in both kitchens.", "food_germ_typed"),
        ("Her breast cancer is HER2 positive.", "tumour_marker"),
        ("My brother is a bone marrow match.", "marrow_match"),
        ("The amnio came back.", "prenatal_cells"),
        ("She needs her insulin.", "insulin"),
        ("They had her sterilised without her consent.", "sterilised"),
        ("Take a paternity test.", "paternity"),
    ],
)
def test_query_finds_its_example(line: str, query: str) -> None:
    assert query in find(*FILLER, line, *FILLER)


@pytest.mark.parametrize(
    ("line", "query"),
    [
        ("Her body can't produce insulin.", "insulin"),
        ("What do you get when you cross a ghost with a chicken?", "cross_animals"),
        ("We must cross the river with a herd of cattle.", "cross_animals"),
        ("Two stoves to sterilize syringes for the Nazis.", "sterilised"),
        ("A yeast infection, she said, over a beer.", "yeast_any"),
        ("It's my turn on the PKU reading game.", "newborn_blood_test"),
        ("I can't afford a paternity suit.", "paternity"),
        ("A double mastectomy, for the breast cancer.", "cancer_risk"),
        ("The guns match. He is an organ donor.", "organ_match"),
    ],
)
def test_query_leaves_out_known_errors(line: str, query: str) -> None:
    assert query not in find(*FILLER, line, *FILLER)


def test_context_must_be_near() -> None:
    assert "yeast_any" in find("More yeast.", *["Hello."] * 9, "Good bread.")
    assert "yeast_any" not in find("More yeast.", *["Hello."] * 10, "Good bread.")


def test_exclusion_drops_the_line_and_not_the_title() -> None:
    found = search.search_title(QUERIES, ["Her insulin levels are odd.", "Hello.", "Give her insulin."])
    assert found.hits["insulin"] == [2]


def test_levels_can_be_true_together() -> None:
    lines = ["The amnio is back.", *FILLER, "Prenatal testing is next.", "It shows the chromosomes."]
    result = search.search_title(QUERIES, lines)
    rated = search.rate_visibility(QUERIES, "prenatal_test", result.hits, result.attribution)
    assert rated == search.Visibility(product=True, application=True, named=True, by_genetic_word=False)


def test_product_alone_is_not_an_application() -> None:
    result = search.search_title(QUERIES, ["She needs her insulin.", *FILLER, "It is in his genes."])
    rated = search.rate_visibility(QUERIES, "insulin", result.hits, result.attribution)
    assert rated == search.Visibility(product=True, application=False, named=False, by_genetic_word=False)


def test_genetic_word_query_never_counts_as_named() -> None:
    result = search.search_title(QUERIES, ["This is genetically modified corn."])
    rated = search.rate_visibility(QUERIES, "modified_crops", result.hits, result.attribution)
    assert rated == search.Visibility(product=False, application=False, named=False, by_genetic_word=True)


def test_setting_needs_two_other_terms() -> None:
    assert "farm" in search.search_title(QUERIES, ["The harvest is late.", "Milking the cows."]).settings
    assert "farm" not in search.search_title(QUERIES, ["The harvest is late.", "Milking."]).settings


@pytest.mark.parametrize(
    ("pattern", "literals"),
    [
        (r"\binsulin\b", ("insulin",)),
        (r"\b(?:yeast|hops)\b", ("hops", "yeast")),
        (r"\bnew\s+(?:strain|variety)\b", ("strain", "variety")),
        (r"\b(?:yeast|\w+)\b", ()),
        (r"(?:yeast)?", ()),
    ],
)
def test_literals_are_required_by_any_match(pattern: str, literals: tuple[str, ...]) -> None:
    assert search.get_literals(pattern) == literals


def test_quick_test_lets_every_match_through() -> None:
    assert search.may_match(re.compile(r"\bcolou?r\b"), "a color")


def test_unknown_level_is_refused() -> None:
    text = (HERE / "queries.toml").read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="insulin"):
        search.parse_queries(
            text.replace('level = "product"\npattern = \'\\binsulin', 'level = "x"\npattern = \'\\binsulin')
        )


def test_map_covers_every_query_and_every_r010_id() -> None:
    with (HERE / "id_map.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with (HERE.parents[1] / "everyday_genetics" / "handoff.csv").open(encoding="utf-8", newline="") as f:
        frozen = {row["app_id"] for row in csv.DictReader(f)}
    assert {row["query"] for row in rows} == {q.id for q in QUERIES.queries}
    assert {row["app_id"] for row in rows} == frozen
    groups = {q.id: QUERIES.applications[q.group].eg_ids for q in QUERIES.queries}
    assert [row for row in rows if row["app_id"] not in groups[row["query"]]] == []


def test_words_of_another_application_do_not_count() -> None:
    result = search.search_title(QUERIES, ["Her insulin."])
    assert not search.rate_visibility(QUERIES, "yeast", result.hits, result.attribution).product


@pytest.mark.parametrize(("between", "near"), [(5, True), (6, False)])
def test_a_genetic_word_is_near_within_six_lines(between: int, near: bool) -> None:
    result = search.search_title(QUERIES, ["Her insulin.", *["Hello."] * between, "It is genetic."])
    assert search.rate_visibility(QUERIES, "insulin", result.hits, result.attribution).named is near
