"""Tests of the panel of the harm and the problems in seeking and in applying knowledge (code/analysis/harm_problems.py)."""

import re
from pathlib import Path

import pytest

import harm_problems as H

HEADER = "cell,imdb_id,unit,title,counted,by_own_acts,harm,harm_to_animals,problems,n_warnings,n_left_out\n"
NA = "not_applicable"
NATURE = (
    f"nature_research,tt1,{NA},A,yes,none,accepted|unforeseen,sought,F1:unforeseen|B8:no_kind,4,2\n"
    f"nature_research,tt2,{NA},B,yes,unclear,unclear,none,none,1,1\n"
)
RESEARCH = f"medical_research,tt3,{NA},C,yes,sought,sought|unforeseen,none,A6:accepted|B5:sought,2,0\n"
GENETICS = (
    "genetic_research,tt4,X,D,yes,accepted,accepted,none,A6:unforeseen,2,1\n"
    "genetic_research,tt4,Y,D,yes,none,none,none,A6:sought,1,0\n"
    f"genetic_research,tt5,{NA},E,no,{NA},{NA},{NA},{NA},3,3\n"
)
PRACTICE = f"medical_practice,tt3,{NA},C,yes,outside,outside|unclear,none,E2:no_kind,1,0\n"
TECHNOLOGY = (
    "genetic_technology,tt4,X,D,yes,sought,sought,none,A6:sought|B4:unforeseen,2,0\n"
    f"genetic_technology,tt5,{NA},E,yes,none,none,none,none,0,0\n"
)
TABLE = HEADER + NATURE + RESEARCH + GENETICS + PRACTICE + TECHNOLOGY


def _write(tmp_path: Path, text: str = TABLE) -> Path:
    path = tmp_path / "cells.csv"
    path.write_text(text, encoding="utf-8")
    return path


def _count_harms(tmp_path: Path, text: str = TABLE) -> dict[tuple[str, str, str], tuple[int, int]]:
    counts = H.count_harms(H.read_stories(_write(tmp_path, text)))
    return {(c.cell.value, c.column, c.answer.value): (c.n_stories_with, c.n_stories) for c in counts}


def _count_problems(tmp_path: Path, text: str = TABLE) -> dict[tuple[str, str, str], tuple[int, int]]:
    counts = H.count_problems(H.read_stories(_write(tmp_path, text)))
    return {(c.cell.value, c.problem, c.answer.value): (c.n_stories_with, c.n_stories) for c in counts}


def test_a_story_with_unforeseen_and_accepted_harm_is_one_story_of_harm_not_sought(tmp_path: Path) -> None:
    counts = _count_harms(tmp_path)
    assert counts["nature_research", "harm", "not_sought"] == (1, 2)
    assert counts["nature_research", "harm", "accepted"] == (1, 2)
    assert counts["nature_research", "harm", "unforeseen"] == (1, 2)
    assert counts["nature_research", "by_own_acts", "not_sought"] == (0, 2)
    assert counts["nature_research", "harm_to_animals", "sought"] == (1, 2)


def test_a_story_counts_under_each_kind_of_harm_it_has(tmp_path: Path) -> None:
    counts = _count_harms(tmp_path)
    assert counts["medical_research", "harm", "sought"] == (1, 1)
    assert counts["medical_research", "harm", "not_sought"] == (1, 1)
    assert counts["medical_practice", "harm", "outside"] == (1, 1)
    assert counts["medical_practice", "harm", "not_sought"] == (0, 1)
    assert counts["medical_practice", "harm", "none"] == (0, 1)
    assert counts["medical_practice", "by_own_acts", "none"] == (0, 1)  # all of it outside the work


def test_the_stories_without_harm_and_with_only_unclear_harm_are_counted(tmp_path: Path) -> None:
    counts = _count_harms(tmp_path)
    assert counts["genetic_research", "harm", "none"] == (1, 2)
    assert counts["nature_research", "harm", "none"] == (0, 2)
    assert counts["nature_research", "harm", "unclear"] == (1, 2)
    assert counts["nature_research", "harm", "only_unclear"] == (1, 2)
    assert counts["medical_practice", "harm", "unclear"] == (1, 1)
    assert counts["medical_practice", "harm", "only_unclear"] == (0, 1)


def test_storylines_without_an_act_of_the_cell_are_not_in_its_denominator(tmp_path: Path) -> None:
    counts = _count_harms(tmp_path)
    assert counts["genetic_research", "harm", "accepted"] == (1, 2)
    assert counts["genetic_technology", "harm", "sought"] == (1, 2)


def test_the_kinds_of_a_problem_add_up_to_the_stories_with_it(tmp_path: Path) -> None:
    counts = _count_problems(tmp_path)
    assert counts["genetic_research", "A6", "any"] == (2, 2)
    assert counts["genetic_research", "A6", "not_sought"] == (1, 2)
    assert counts["genetic_research", "A6", "sought"] == (1, 2)
    assert counts["genetic_research", "A6", "no_kind"] == (0, 2)
    assert counts["medical_research", "A6", "not_sought"] == (1, 1)  # accepted as a cost
    assert counts["medical_research", "A6", "accepted"] == (1, 1)
    assert counts["nature_research", "B8", "no_kind"] == (1, 2)
    assert counts["nature_research", "A6", "any"] == (0, 2)


def test_problems_added_after_the_genetics_works_were_coded_are_not_counted_in_genetics(
    tmp_path: Path,
) -> None:
    text = TABLE.replace("A6:sought|B4:unforeseen", "A6:sought|F2:sought")
    counts = _count_problems(tmp_path, text)
    assert ("genetic_technology", "F2", "any") not in counts
    assert ("genetic_research", "E2", "any") not in counts
    assert counts["medical_practice", "E2", "any"] == (1, 1)
    assert "1 of the genetics storylines has one of them all the same" in H.format_readme(
        H.read_stories(_write(tmp_path, text))
    )


def test_every_warning_of_the_sheet_has_a_label() -> None:
    letters = {"A": 10, "B": 10, "C": 5, "D": 3, "E": 5, "F": 2}
    assert set(H.PROBLEMS) == {f"{a}{k}" for a, n in letters.items() for k in range(1, n + 1)} | {"other"}


def _fill(n_with: int, n_stories: int) -> str:
    """A table where `n_with` of `n_stories` works of medical research show C4."""
    rows = [
        f"medical_research,tt{100 + i},{NA},Z,yes,none,none,none,{'C4:sought' if i < n_with else 'none'},1,0\n"
        for i in range(n_stories)
    ]
    return HEADER + NATURE + GENETICS + PRACTICE + TECHNOLOGY + "".join(rows)


@pytest.mark.parametrize(("n_with", "is_shown"), [(10, True), (9, False)], ids=["a tenth", "less"])
def test_a_problem_is_drawn_when_a_tenth_of_the_stories_of_some_cell_show_it(
    tmp_path: Path, n_with: int, is_shown: bool
) -> None:
    counts = H.count_problems(H.read_stories(_write(tmp_path, _fill(n_with, 100))))
    shown = [code for _, codes in H.select_problems(counts) for code in codes]
    assert ("C4" in shown) == is_shown
    assert "A6" in shown


def test_the_problems_drawn_keep_the_order_of_their_groups_and_empty_groups_go(tmp_path: Path) -> None:
    counts = H.count_problems(H.read_stories(_write(tmp_path)))
    assert [codes for _, codes in H.select_problems(counts)] == [("A6", "B5"), ("F1",), ("B4", "B8"), ("E2",)]


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("sought|unforeseen,none,A6", "saught,none,A6", "tt3.*harm.*saught"),
        ("sought|unforeseen,none,A6", "none|sought,none,A6", "tt3.*harm.*none"),
        ("A6:accepted|", "Z9:accepted|", "tt3.*problems.*Z9"),
        ("A6:accepted|", "A6:outside|", "tt3.*problems.*outside"),
        ("A6:accepted|", "B5:accepted|", "tt3.*problems.*B5.*twice"),
        ("genetic_research,tt5", "genetics,tt5", "tt5.*cell.*genetics"),
        ("E,no,", "E,maybe,", "tt5.*counted.*maybe"),
        ("E,no,", "E,yes,", "tt5"),
        ("C,yes,sought,sought", "C,no,sought,sought", "tt3"),
        ("C,yes,sought,sought|unforeseen", "C,yes,accepted,sought|unforeseen", "tt3.*by_own_acts.*accepted"),
        ("genetic_research,tt4,Y", "genetic_research,tt4,X", "twice"),
        ("harm_to_animals", "animals", "missing columns"),
        (PRACTICE, "", "medical_practice"),
        ("B5:sought,2,0", "B5:sought,two,0", "tt3.*n_warnings.*two"),
        ("B5:sought,2,0", "B5:sought,2,3", "tt3.*n_left_out.*3"),
    ],
    ids=[
        "kind", "none with another", "problem", "kind of a problem", "problem twice", "cell", "counted",
        "counted without answers", "answers of one not counted", "own harm not in all", "row twice", "missing column",
        "a cell without stories", "warnings", "more left out than there are",
    ],
)  # fmt: skip
def test_a_bad_table_raises(tmp_path: Path, old: str, new: str, message: str) -> None:
    assert old in TABLE
    with pytest.raises(ValueError, match=message):
        H.count_harms(H.read_stories(_write(tmp_path, TABLE.replace(old, new, 1))))


def test_the_run_writes_the_counts_the_figure_and_the_readme(tmp_path: Path) -> None:
    out = tmp_path / "out"
    H.run(_write(tmp_path), out)
    harms = (out / "harm_counts.csv").read_text(encoding="utf-8").splitlines()
    assert harms[:2] == [
        "cell,harm_counted,kind,n_stories_with,n_stories,share",
        "nature_research,by_own_acts,not_sought,0,2,0.000",
    ]
    assert "genetic_research,harm,not_sought,1,2,0.500" in harms
    assert len(harms) == 1 + 5 * 3 * 8
    problems = (out / "problem_counts.csv").read_text(encoding="utf-8").splitlines()
    assert problems[0] == "problem,cell,kind,n_stories_with,n_stories,share"
    assert "A6,genetic_research,any,2,2,1.000" in problems
    # 6 answers in each cell: 29 problems asked in the five cells, 7 in the three that are not genetics
    assert len(problems) == 1 + 29 * 5 * 6 + 7 * 3 * 6
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "- genetic_research: 2 storylines in 1 work; left out: 1 without an act of the cell.\n" in readme
    assert "- nature_research: 2 works.\n" in readme
    assert (
        "- 1 storyline is in both cells of genetics and 0 of the 3 in neither; 1 work is in two cells or more"
        in readme
    )
    assert (
        "nature_research 1 of 2, medical_research 0 of 2, genetic_research 0 of 2, medical_practice 1 of 1, "
        "genetic_technology 0 of 2." in readme
    )
    assert (
        "nature_research 3 of 5, medical_research 0 of 2, genetic_research 4 of 6, medical_practice 0 of 1, "
        "genetic_technology 0 of 2." in readme
    )


def test_the_figure_draws_the_shares_and_says_what_was_not_asked(tmp_path: Path) -> None:
    svg = H.format_figure(H.read_stories(_write(tmp_path)))
    tips = re.findall(r"<title>(.*?)</title>", svg)
    assert "Naturalists: Harm not sought, 50% (1 of 2)" in tips
    assert "Medical practice: Harm sought, 0% (0 of 1)" in tips
    assert "Genetic research, Untested or flawed: they sicken or die: harm sought, 50% (1 of 2)" in tips
    assert (
        "Naturalists, Dangers hidden, those who know silenced: only feared, no harm coded, unclear or outside the work, 50% (1 of 2)"
        in tips
    )
    assert svg.count(">not asked<") == 4  # F1 and E2, in the two cells of genetics
    assert "Genes, cells or bodies taken and used" not in svg


def test_a_storyline_of_genetics_in_neither_cell_is_told(tmp_path: Path) -> None:
    lost = "".join(
        f"genetic_{cell},tt9,{NA},Z,no,{NA},{NA},{NA},{NA},1,1\n" for cell in ("research", "technology")
    )
    readme = H.format_readme(H.read_stories(_write(tmp_path, TABLE + lost)))
    assert "1 storyline is in both cells of genetics and 1 of the 4 in neither" in readme


def _find_after(svg: str, tip: str) -> str:
    """What the figure has from the mark with this tooltip on, its own rectangle first."""
    start = svg.index(f"<title>{tip}")
    return svg[svg.rindex("<rect", 0, start) :]


def test_the_shades_are_written_with_their_own_shares_over_their_columns(tmp_path: Path) -> None:
    text = TABLE.replace(
        f"nature_research,tt2,{NA},B,yes,unclear,unclear,",
        f"nature_research,tt2,{NA},B,yes,unclear,sought|unclear,",
    ).replace("A,yes,none,accepted|unforeseen", "A,yes,none,accepted|sought")
    svg = H.format_figure(H.read_stories(_write(tmp_path, text)))
    not_sought = _find_after(svg, "Naturalists: Harm not sought, 50% (1 of 2)")
    sought = _find_after(svg, "Naturalists: Harm sought, 100% (2 of 2)")
    assert not_sought.startswith("<rect x='280' y='198' width='136' height='48' fill='#")
    assert sought.startswith("<rect x='280' y='250' width='136' height='48' fill='#8c1912'>")
    assert _find_after(svg, "Medical practice: Harm sought").startswith("<rect x='768' y='250'")
    assert re.findall(r">([^<>]+)</text>", not_sought)[0] == "50%"
    assert re.findall(r">([^<>]+)</text>", sought)[0] == "100%"
    assert re.findall(r"<text x='280.0'[^>]*>([^<]+)<", svg)[:3] == [
        "Seeking knowledge (science)", "Naturalists", "2 works",
    ]  # fmt: skip


def test_the_bars_are_stacked_in_their_colours_and_end_with_the_share_of_all(tmp_path: Path) -> None:
    svg = H.format_figure(H.read_stories(_write(tmp_path)))
    row = _find_after(svg, "Genetic research, Untested or flawed: they sicken or die: harm not sought, 50%")
    # half of the storylines is half of the 225 pixels of 100%
    assert row.startswith("<rect x='588.0' y='536' width='112.5' height='15' fill='#1f5fae'>")
    assert "<rect x='700.5' y='536' width='112.5' height='15' fill='#b3261e'>" in row
    assert re.findall(r"<text x='([0-9.]+)'[^>]*>([^<>]+)</text>", row)[0] == ("818.0", "100%")
    names = re.findall(r"text-anchor='end'>([^<>]+)</text>", svg)
    assert names[-5:] == [
        "Experiments without consent", "Dangerous living things disturbed", "Beings made as property or spare parts",
        "Dangers hidden, those who know silenced", "Care denied or sacrificed",
    ]  # fmt: skip


def test_the_legend_of_the_bars_names_their_colours(tmp_path: Path) -> None:
    svg = H.format_figure(H.read_stories(_write(tmp_path)))
    legend = re.findall(r"height='13' rx='2' fill='(#\w+)'/>\n<text [^>]*>([^<]+)<", svg)
    assert legend == [
        ("#1f5fae", "Harm not sought: unforeseen, or accepted as a cost"),
        ("#b3261e", "Harm sought"),
        ("#c4c4cc", "Only feared, no harm coded, unclear, or outside the work"),
    ]


def test_the_notes_fit_in_the_figure(tmp_path: Path) -> None:
    svg = H.format_figure(H.read_stories(_write(tmp_path)))
    width = int(re.findall(r"<svg [^>]*width='(\d+)'", svg)[0])
    texts = re.findall(r"<text x='([0-9.]+)' [^>]*font-size='(\d+)'[^>]*text-anchor='start'>([^<]+)<", svg)
    assert len(texts) > 20
    # 0.56 of the size is a wide average letter of the system's font
    assert [words for x, size, words in texts if float(x) + 0.56 * int(size) * len(words) > width] == []


@pytest.mark.parametrize(
    ("code", "label"),
    [
        ("B3", "People or beings made into weapons"),
        ("B4", "Beings made as property or spare parts"),
        ("A1", "Dangerous creatures escape and kill"),
        ("A2", "Deadly germs escape and spread"),
        ("E2", "Care denied or sacrificed"),
    ],
)
def test_the_labels_say_what_the_sheet_does(code: str, label: str) -> None:
    assert H.PROBLEMS[code] == label


def test_a_problem_accepted_as_a_cost_is_drawn_as_not_sought(tmp_path: Path) -> None:
    svg = H.format_figure(H.read_stories(_write(tmp_path)))
    assert (
        "Medical research, Untested or flawed: they sicken or die: harm not sought, 100% (1 of 1)</title>"
        in svg
    )
    assert "those in at least 10% of the stories of some column." in svg


@pytest.mark.parametrize(("n_with", "number"), [(1, "&lt;1%"), (10, "3%"), (0, "0")])
def test_a_small_share_is_not_written_as_nothing(tmp_path: Path, n_with: int, number: str) -> None:
    text = _fill(n_with, 300).replace("A6:sought|B4", "A6:sought|C4")
    svg = H.format_figure(H.read_stories(_write(tmp_path, text)))
    row = svg[svg.index(f">{H.PROBLEMS['C4']}</text>") :]
    # the name of the problem, the naturalists, then medical research
    assert re.findall(r">([^<>]+)</text>", row)[2] == number


def test_storylines_with_a_problem_that_was_not_asked_are_counted_one_by_one(tmp_path: Path) -> None:
    text = TABLE.replace("none,A6:unforeseen", "none,F2:unforeseen").replace(
        "none,none,A6:sought", "none,none,F2:sought"
    )
    readme = H.format_readme(H.read_stories(_write(tmp_path, text)))
    assert "2 of the genetics storylines have one of them all the same" in readme
