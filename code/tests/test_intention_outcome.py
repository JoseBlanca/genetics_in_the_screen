"""Tests of how the work turns out by the intentions of the practitioners (code/analysis/intention_outcome.py)."""

from pathlib import Path

import pytest

import intention_outcome as O

HEAD = "cell,imdb_id,unit,title,participant,central,aims,army,intention,turns_out\n"


def _person(
    who: str = "A",
    intention: O.Intention = O.Intention.GOOD,
    aims: str = "benevolent",
    *,
    imdb_id: str = "tt1",
    unit: str = "s1",
    central: bool = True,
    cell: O.Cell = O.Cell.GENETIC_RESEARCH,
    turns_out: O.Outcome = O.Outcome.NEGATIVE,
    army: O.Army = O.Army.NOT_ARMY,
) -> O.Person:
    return O.Person(
        cell=cell, imdb_id=imdb_id, unit=unit, title=f"Film {imdb_id}", participant=who, central=central,
        aims=frozenset(O.Aim(aim) for aim in aims.split("|")), army=army, intention=intention, turns_out=turns_out,
    )  # fmt: skip


@pytest.mark.parametrize(
    ("people", "groups"),
    [
        ([_person()], {"all_mean_well", "all_mean_well_some_to_help"}),
        ([_person(), _person("B", O.Intention.MIXED)], {"somebody_selfish"}),
        ([_person(), _person("B", O.Intention.SELFISH)], {"somebody_selfish"}),
        ([_person(), _person("B", O.Intention.NOT_STATED)], {"not_stated_for_some"}),
        ([_person("A", O.Intention.NOT_STATED), _person("B", O.Intention.SELFISH)], {"somebody_selfish"}),
        (
            [_person(aims="curiosity")],
            {"all_mean_well", "all_mean_well_some_for_knowledge", "all_mean_well_only_for_knowledge"},
        ),
        (
            [_person(aims="curiosity"), _person("B", aims="ideological")],
            {"all_mean_well", "all_mean_well_some_for_knowledge", "all_mean_well_some_for_a_cause"},
        ),
        ([_person(aims="personal")], {"all_mean_well"}),
    ],
    ids=[
        "all good", "one mixed", "one selfish", "one not stated", "selfish before not stated", "only knowledge",
        "knowledge and a cause", "a loved one",
    ],
)  # fmt: skip
def test_the_group_of_a_work_comes_from_all_its_central_practitioners(
    people: list[O.Person], groups: set[str]
) -> None:
    assert {group.value for group in O.find_groups(people)} == groups


def test_a_work_counts_once_in_a_cell_with_the_people_of_all_its_storylines() -> None:
    works = O.make_works(
        [
            _person("A", unit="s1"),
            _person("B", O.Intention.SELFISH, unit="s2"),
            _person("C", O.Intention.SELFISH, imdb_id="tt2", central=False),
            _person("D", imdb_id="tt2"),
            _person("E", O.Intention.SELFISH, imdb_id="tt3", central=False),
        ]
    )
    assert [(work.imdb_id, O.Group.SOMEBODY_SELFISH in work.groups) for work in works] == [
        ("tt1", True),
        ("tt2", False),
    ]


def test_a_work_with_two_outcomes_raises() -> None:
    with pytest.raises(ValueError, match="tt1"):
        O.make_works([_person("A"), _person("B", turns_out=O.Outcome.POSITIVE)])


def _make_all_cells() -> list[O.Person]:
    """In each cell a harmful and a good work where all mean well, and a harmful one where somebody is selfish."""
    return [
        _person("A", intention, cell=cell, imdb_id=imdb_id, turns_out=turns_out)
        for cell in O.Cell
        for imdb_id, intention, turns_out in (
            ("tt1", O.Intention.GOOD, O.Outcome.NEGATIVE),
            ("tt2", O.Intention.GOOD, O.Outcome.POSITIVE),
            ("tt3", O.Intention.SELFISH, O.Outcome.NEGATIVE),
        )
    ]


def test_the_counts_give_the_works_of_each_group_by_outcome(tmp_path: Path) -> None:
    O.write_counts(tmp_path / "c.csv", O.count_bars(O.make_works(_make_all_cells())))
    lines = (tmp_path / "c.csv").read_text(encoding="utf-8").splitlines()
    assert lines[:9] == [
        "cell,group,turns_out,n_works,n_works_of_group,share",
        "nature_research,all_mean_well,positive,1,2,0.500",
        "nature_research,all_mean_well,neutral,0,2,0.000",
        "nature_research,all_mean_well,mixed,0,2,0.000",
        "nature_research,all_mean_well,negative,1,2,0.500",
        "nature_research,somebody_selfish,positive,0,1,0.000",
        "nature_research,somebody_selfish,neutral,0,1,0.000",
        "nature_research,somebody_selfish,mixed,0,1,0.000",
        "nature_research,somebody_selfish,negative,1,1,1.000",
    ]
    assert "nature_research,not_stated_for_some,positive,0,0,not_applicable" in lines
    assert len(lines) == 1 + 5 * 7 * 4


def test_works_without_a_central_practitioner_are_counted_by_cell() -> None:
    works = O.make_works([_person()])
    of_cells = {cell: frozenset({"tt1", "tt5", "tt6"}) for cell in O.Cell}
    left_out = O.count_left_out(works, of_cells)
    assert left_out[O.Cell.GENETIC_RESEARCH] == O.LeftOut(n_works=3, n_without_central=2)
    assert left_out[O.Cell.MEDICAL_PRACTICE] == O.LeftOut(n_works=3, n_without_central=3)
    with pytest.raises(ValueError, match="tt1"):
        O.count_left_out(works, {cell: frozenset({"tt5"}) for cell in O.Cell})


def test_the_works_of_a_cell_are_those_counted_in_it(tmp_path: Path) -> None:
    path = tmp_path / "cells.csv"
    path.write_text(
        "cell,imdb_id,unit,counted\ngenetic_research,tt1,s1,yes\ngenetic_research,tt1,s2,yes\n"
        "genetic_research,tt2,s1,no\nmedical_practice,tt2,s1,yes\n",
        encoding="utf-8",
    )
    works = O.read_works_of_cells(path)
    assert (works[O.Cell.GENETIC_RESEARCH], works[O.Cell.MEDICAL_PRACTICE]) == ({"tt1"}, {"tt2"})
    assert works[O.Cell.NATURE_RESEARCH] == set()


def test_the_people_are_read_with_their_types(tmp_path: Path) -> None:
    path = tmp_path / "people.csv"
    path.write_text(
        HEAD + "genetic_technology,tt1,s1,One,A,no,military|power,not_told,selfish,mixed\n", encoding="utf-8"
    )
    assert O.read_people(path) == (
        O.Person(
            cell=O.Cell.GENETIC_TECHNOLOGY, imdb_id="tt1", unit="s1", title="One", participant="A", central=False,
            aims=frozenset({O.Aim.MILITARY, O.Aim.POWER}), army=O.Army.NOT_TOLD, intention=O.Intention.SELFISH,
            turns_out=O.Outcome.MIXED,
        ),
    )  # fmt: skip


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("cell,imdb_id\n", "missing columns"),
        (HEAD + "genetics,tt1,s1,One,A,yes,power,not_told,selfish,mixed\n", "genetics"),
        (HEAD + "medical_practice,tt1,s1,One,A,yes,power,not_told,bad,mixed\n", "bad"),
        (HEAD + "medical_practice,tt1,s1,One,A,yes,power|fame,not_told,selfish,mixed\n", "fame"),
        (HEAD + "medical_practice,tt1,s1,One,A,yes,power,nottold,selfish,mixed\n", "nottold"),
        (HEAD + "medical_practice,tt1,s1,One,A,yes,power,not_told,selfish,not_rated\n", "not_rated"),
        (HEAD + "medical_practice,tt1,s1,One,A,yes,power,not_told,selfish,mixed\n" * 2, "listed twice"),
    ],
    ids=[
        "no columns",
        "an unknown cell",
        "an unknown intention",
        "an unknown aim",
        "an unknown stance",
        "an unrated work",
        "a person twice",
    ],
)
def test_a_bad_table_of_people_raises_naming_the_file(tmp_path: Path, text: str, message: str) -> None:
    path = tmp_path / "people.csv"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match=message) as error:
        O.read_people(path)
    assert "people.csv" in str(error.value)


LEFT_OUT = {cell: O.LeftOut(n_works=50 + i, n_without_central=i) for i, cell in enumerate(O.Cell, 1)}


def test_the_bars_have_the_height_the_place_and_the_colour_of_their_shares() -> None:
    figure = O.format_figure(O.count_bars(O.make_works(_make_all_cells())), LEFT_OUT)
    # Naturalists, half harmful and half good: 150 of the 300 pixels each, up from the base at 490; the other bar beside.
    for rect in (
        "<rect x='60' y='340.0' width='68' height='148.0' fill='#e34948'><title>Naturalists, all mean well: turns out harmful, 50% (1 of 2 works)",
        "<rect x='60' y='190.0' width='68' height='148.0' fill='#008300'><title>Naturalists, all mean well: turns out well, 50% (1 of 2 works)",
        "<rect x='142' y='190.0' width='68' height='298.0' fill='#e34948'><title>Naturalists, somebody is selfish: turns out harmful, 100% (1 of 1 work)",
    ):
        assert rect in figure
    assert figure.count(">50%</text>") == 11  # ten segments and the axis
    assert figure.count(">100%</text>") == 6


def test_the_figure_says_what_it_leaves_out() -> None:
    people = [*_make_all_cells(), _person("Z", O.Intention.NOT_STATED, imdb_id="tt9")]
    figure = O.format_figure(O.count_bars(O.make_works(people)), LEFT_OUT)
    assert (
        "naturalists 1 of 51, medical research 2 of 52, genetic research 3 of 53, medical practice 4 of 54, "
        "genetic technology 5 of 55."
    ) in figure
    assert (
        "naturalists 0, medical research 0, genetic research 1, medical practice 0, genetic technology 0."
        in figure
    )
    with pytest.raises(ValueError, match="nature_research all_mean_well"):
        O.format_figure(O.count_bars([]), LEFT_OUT)


def test_the_readme_gives_the_counts_and_the_works_in_several_cells() -> None:
    people = [
        _person(imdb_id="tt1"),
        _person(imdb_id="tt1", cell=O.Cell.GENETIC_TECHNOLOGY),
        _person(imdb_id="tt2"),
        _person(imdb_id="tt3"),
        _person(imdb_id="tt3", cell=O.Cell.MEDICAL_RESEARCH),
        _person(imdb_id="tt4", cell=O.Cell.MEDICAL_PRACTICE, turns_out=O.Outcome.POSITIVE),
    ]
    works = O.make_works(people)
    readme = O.format_readme(people, works, O.count_bars(works), LEFT_OUT)
    assert "| genetic_research | all_mean_well | 3 | 0% (0) | 0% (0) | 0% (0) | 100% (3) |" in readme
    assert "| medical_practice | all_mean_well | 1 | 100% (1) | 0% (0) | 0% (0) | 0% (0) |" in readme
    assert "1 are in both cells of genetics, and 1 in cells of different fields." in readme
    assert "nature_research 1 of 51, medical_research 2 of 52" in readme


def test_the_readme_names_the_works_an_army_leaves_open() -> None:
    army = O.Army.NOT_TOLD
    people = [
        _person("A", imdb_id="tt1", army=army),  # open: all mean well, unless A invades
        _person("A", imdb_id="tt1", army=army, cell=O.Cell.GENETIC_TECHNOLOGY),
        _person("A", O.Intention.NOT_STATED, imdb_id="tt2", army=army),  # open
        _person("A", imdb_id="tt3", army=army),  # not open: B is selfish anyway
        _person("B", O.Intention.SELFISH, imdb_id="tt3"),
        _person("C", imdb_id="tt4", army=army, central=False),
        _person("D", imdb_id="tt4"),
        _person("E", imdb_id="tt5", army=O.Army.DEFENDS),
    ]
    works = O.make_works(people)
    readme = O.format_readme(people, works, O.count_bars(works), LEFT_OUT)
    assert "- 3 central people have a military aim" in readme
    assert "  2 works the group would change if they invaded: Film tt1, Film tt2." in readme


def test_a_run_counts_the_works_left_out_from_the_table_of_the_cells(tmp_path: Path) -> None:
    people, cells = tmp_path / "people.csv", tmp_path / "cells.csv"
    people.write_text(
        HEAD
        + "".join(
            f"{cell},{imdb_id},s1,One,A,yes,benevolent,not_applicable,{intention},negative\n"
            for cell in O.Cell
            for imdb_id, intention in (("tt1", "good"), ("tt2", "selfish"))
        ),
        encoding="utf-8",
    )
    cells.write_text(
        "cell,imdb_id,unit,counted\n"
        + "".join(f"{cell},{imdb_id},s1,yes\n" for cell in O.Cell for imdb_id in ("tt1", "tt2", "tt3")),
        encoding="utf-8",
    )
    O.run(people, cells, tmp_path / "out")
    assert "nature_research 1 of 3" in (tmp_path / "out" / "README.md").read_text(encoding="utf-8")
    assert sorted(path.name for path in (tmp_path / "out").iterdir()) == [
        "README.md",
        "intention_outcome.svg",
        "outcome_counts.csv",
    ]
