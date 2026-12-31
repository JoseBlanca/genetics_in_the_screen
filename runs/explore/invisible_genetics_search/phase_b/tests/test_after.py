"""The strata, the draws and the candidate groups, on invented works."""

from pathlib import Path

import pytest

import after
import run_b as b
import search


def make_work(imdb: str, cluster: str, *lines: str) -> after.Work:
    result = search.search_title(after.read_queries(), lines)
    found: b.Found = {
        "imdb": imdb, "member": "", "n_lines": 500, "original": "", "country": "", "hits": result.hits,
        "comparisons": result.comparisons, "settings": result.settings, "attribution": result.attribution,
    }  # fmt: skip
    return after.Work(
        about={"imdb": imdb, "cluster": cluster, "kind": "film", "period": "2010 on"}, found=found
    )


def test_level_is_the_most_the_words_establish() -> None:
    assert after.get_level(make_work("a", "a", "Her insulin."), "insulin") == "product"
    assert after.get_level(make_work("a", "a", "The amnio came back."), "prenatal_test") == "application"
    assert after.get_level(make_work("a", "a", "It's GMO food."), "modified_crops") == "by a genetic word"
    assert after.get_level(make_work("a", "a", "Hello."), "insulin") == "none"


def test_cells_do_not_overlap() -> None:
    both = make_work("a", "a", "Her insulin.", "The nurse gave him morphine.")
    assert after.get_cell(both, "diabetes") == "practice"
    assert (
        after.get_cell(make_work("a", "a", "The nurse gave him morphine."), "diabetes") == "comparison only"
    )
    assert (
        after.get_cell(make_work("a", "a", "My diabetes.", "A needle and juice."), "diabetes")
        == "setting only"
    )
    assert after.get_cell(make_work("a", "a", "Hello."), "diabetes") == "outside"


def test_dna_near_police_words_is_not_a_blind_find() -> None:
    work = make_work("a", "a", "The police have his DNA.")
    assert after.get_cell(work, "crime") == "practice, only by a genetic word"


def test_draw_takes_one_title_of_each_series() -> None:
    pool = [make_work(f"t{i}", f"s{i % 3}") for i in range(30)]
    drawn, n_clusters = after.draw_one_per_cluster(pool, "test", 10)
    assert n_clusters == 3
    assert len({w.about["cluster"] for w in drawn}) == len(drawn) == 3
    assert drawn == after.draw_one_per_cluster(pool, "test", 10)[0]


def test_passage_marks_the_hit_and_stays_inside() -> None:
    assert after.format_passage(["a", "b", "c", "d"], [0], 1) == "**a / b"
    assert after.format_passage(["a", "b", "c", "d"], [3], 1) == "c / **d"


def test_dates_count_only_titles_from_the_year_on(monkeypatch: pytest.MonkeyPatch) -> None:
    works = []
    for i, year in enumerate(("1999", "2000", "2020", "undated")):
        work = make_work(f"t{i}", f"t{i}", "Her insulin.")
        works.append(after.Work(about={**work.about, "year": year}, found=work.found))
    monkeypatch.setattr(after, "read_works", lambda: tuple(works))
    rows = [{"app_id": "X", "name": "x", "from": "2000"}, {"app_id": "Y", "name": "y", "from": "not_found"}]
    links = [
        {"app_id": "X", "query": "insulin", "fit": "product"},
        {"app_id": "Y", "query": "insulin", "fit": "not_counted"},
    ]
    first, second = after.count_dates(rows, ["from"], links)
    assert (first["titles_retrieved"], first["undated_titles"], first["released_from"]) == (4, 1, 2)
    assert (second["titles_retrieved"], second["released_from"]) == (0, "no date in R010")


def test_true_cases_use_the_exact_limits() -> None:
    assert after.estimate_true_cases(1534, 9, 10) == (1381, 914, 1507)


def test_an_unknown_judgement_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "readings.csv"
    path.write_text("group,level,imdb,judgement\nyeast,product,tt1,Yes\n", encoding="utf-8")
    with pytest.raises(ValueError, match="'Yes' for tt1"):
        after.read_judgements(path)


def test_the_frozen_selection_is_not_written_again() -> None:
    with pytest.raises(FileExistsError):
        after.run_select()
