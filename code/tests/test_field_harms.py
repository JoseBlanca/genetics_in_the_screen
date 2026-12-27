"""Tests of the harms shown in genetics, in treating and in medical research (code/analysis/field_harms.py)."""

import re
from pathlib import Path

import pytest

import field_harms as F

HEADER = (
    "field,imdb_id,unit,title,portrayal,practised,research,by_own_acts,in_all,without_made_beings,by_research,"
    "without_stopped_acts,without_nobodys_acts,with_nobodys_acts,not_stated\n"
)
GENETICS = (
    "genetics,tt1,X,A,negative,yes,yes,body|life,body|liberty|life,life,body,body|life,body|liberty,body|liberty|life,none\n"
    "genetics,tt1,Y,A,negative,yes,yes,none,life,none,none,life,none,life,mind\n"
    "genetics,tt2,not_applicable,B,mixed,yes,no,mind,mind,mind,not_applicable,mind,mind,mind,none\n"
    "genetics,tt3,not_applicable,C,positive,yes,yes,none,none,none,none,none,none,none,body\n"
    "genetics,tt4,not_applicable,D,positive,no,no,not_applicable,not_applicable,not_applicable,not_applicable,"
    "not_applicable,not_applicable,not_applicable,not_applicable\n"
)
MEDICINE = (
    "treating,tt5,not_applicable,E,positive,yes,no,none,bonds,bonds,not_applicable,bonds,bonds,bonds|life,none\n"
    "treating,tt3,not_applicable,C,mixed,yes,no,none,none,none,not_applicable,none,none,life,none\n"
    "medical_research,tt5,not_applicable,E,negative,yes,yes,standing,standing|wealth,standing|wealth,standing|wealth,"
    "standing,standing|wealth,standing|wealth,none\n"
)
TABLE = HEADER + GENETICS + MEDICINE


def _write(tmp_path: Path, text: str = TABLE) -> Path:
    path = tmp_path / "harms.csv"
    path.write_text(text, encoding="utf-8")
    return path


def _count(tmp_path: Path) -> dict[tuple[str, str], tuple[int, int, int, int]]:
    bars = F.count_bars(F.read_stories(_write(tmp_path)))
    return {(b.harm.value, b.field.value): (b.n_own, b.n_all, b.n_stories, b.n_works) for b in bars}


def test_each_bar_counts_the_stories_with_the_harm_and_those_by_the_acts_themselves(tmp_path: Path) -> None:
    counts = _count(tmp_path)
    # stories with the harm by the field's own acts, with it at all, all of the field, and the works with it
    assert counts["life", "genetics"] == (1, 2, 4, 1)
    assert counts["body", "genetics"] == (1, 1, 4, 1)
    assert counts["mind", "genetics"] == (1, 1, 4, 1)
    assert counts["liberty", "genetics"] == (0, 1, 4, 1)
    assert counts["bonds", "genetics"] == (0, 0, 4, 0)
    assert counts["bonds", "treating"] == (0, 1, 2, 1)
    assert counts["standing", "medical_research"] == (1, 1, 1, 1)
    assert counts["wealth", "medical_research"] == (0, 1, 1, 1)
    assert counts["none", "genetics"] == (2, 1, 4, 1)
    assert counts["none", "treating"] == (2, 1, 2, 1)
    assert counts["none", "medical_research"] == (0, 0, 1, 0)
    assert len(counts) == 30


def test_the_bars_are_in_the_order_of_the_figure(tmp_path: Path) -> None:
    bars = F.count_bars(F.read_stories(_write(tmp_path)))
    assert [b.field.value for b in bars[:3]] == ["genetics", "treating", "medical_research"]
    assert [b.harm.value for b in bars[::3]] == [
        "life", "body", "mind", "liberty", "bonds", "standing", "wealth", "genome", "reproduction", "none",
    ]  # fmt: skip


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (TABLE.replace("A,negative,yes,yes,body|life", "A,bad,yes,yes,body|life"), "tt1.*portrayal.*bad"),
        (TABLE.replace("mind,mind,mind,", "mind,mnd,mind,"), "tt2.*in_all.*mnd"),
        (TABLE.replace("treating,tt5", "healing,tt5"), "tt5.*field.*healing"),
        (TABLE.replace("mind,mind,mind,", "none|mind,mind,mind,"), "tt2.*by_own_acts.*none"),
        (TABLE.replace("mind,mind,mind,", "life,mind,mind,"), "tt2.*by_own_acts"),
        (TABLE.replace("mind,mind,mind,", "not_applicable,mind,mind,"), "tt2.*by_own_acts"),
        (TABLE.replace("D,positive,no,", "D,positive,maybe,"), "tt4.*practised.*maybe"),
        (TABLE.replace("mind,mind,mind,not", "mind,mind,life,not"), "tt2.*without_made_beings.*life"),
        (TABLE.replace("life,body,body|life,", "life,genome,body|life,"), "tt1.*by_research.*genome"),
        (TABLE.replace("mind,mind,mind,none\n", "wealth,mind,mind,none\n"), "tt2.*without_stopped_acts.*wealth"),
        (TABLE.replace("mind,mind,mind,none\n", "mind,mind,mind,mind\n"), "tt2.*not_stated.*mind"),
        (TABLE.replace("mind,mind,mind,none\n", "mind,mind,life,none\n"), "tt2.*with_nobodys_acts"),
        (TABLE.replace("B,mixed,yes,no,", "B,mixed,yes,yes,"), "tt2.*by_research"),
        (TABLE + MEDICINE.replace("mixed", "neutral"), "twice"),
        (TABLE.replace("in_all", "all_of_them"), "missing columns"),
        (HEADER + GENETICS, "treating"),
    ],
    ids=[
        "portrayal", "harm", "field", "none with another", "own harm not in all", "practised without an answer",
        "practised", "harm without made beings not in all", "harm by research not in all",
        "harm without stopped acts not in all", "both shown and not stated", "harm lost with nobodys acts", "research without an answer", "row twice", "missing column", "a field without stories",
    ],
)  # fmt: skip
def test_a_bad_table_raises(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        F.count_bars(F.read_stories(_write(tmp_path, text)))


def test_the_run_writes_the_counts_the_figure_and_the_readme(tmp_path: Path) -> None:
    out = tmp_path / "out"
    F.run(_write(tmp_path), out)
    lines = (out / "harm_counts.csv").read_text(encoding="utf-8").splitlines()
    assert lines[:3] == [
        "harm,field,unit,n_stories,n_with_harm,n_by_own_acts,n_works_with_harm,share_with_harm,share_by_own_acts",
        "life,genetics,storyline,4,2,1,1,0.500,0.250",
        "life,treating,work,2,0,0,0,0.000,0.000",
    ]
    assert "none,genetics,storyline,4,1,2,1,0.250,0.500" in lines
    assert "liberty,genetics,storyline,4,1,0,1,0.250,0.000" in lines
    assert len(lines) == 31
    assert (out / "harms.svg").read_text(encoding="utf-8").startswith("<svg")
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert (
        "- genetics: 4 storylines in 3 works; left out: 1 where no practitioner does a genetic act.\n"
        in readme
    )
    assert "- treating: 2 works.\n" in readme
    assert "- medical_research: 1 work.\n" in readme
    # tt3 in genetics and treating, tt5 in treating and research
    assert (
        "- 1 work is in both genetics and treating, 0 works are in both genetics and medical_research, "
        "1 work is in both treating and medical_research.\n" in readme
    )


def test_the_readme_shows_what_other_choices_would_give(tmp_path: Path) -> None:
    readme = F.format_readme(F.read_stories(_write(tmp_path)))
    header = "| choice | field | stories | life | body | mind | liberty | bonds | standing | wealth | genome | reproduction | none |"
    assert header in readme
    rows = [
        "as in the figure | genetics | 4 | 50% | 25% | 25% | 25% | 0% | 0% | 0% | 0% | 0% | 25%",
        "as in the figure | treating | 2 | 0% | 0% | 0% | 0% | 50% | 0% | 0% | 0% | 0% | 50%",
        "as in the figure | medical_research | 1 | 0% | 0% | 0% | 0% | 0% | 100% | 100% | 0% | 0% | 0%",
        "without the acts that were stopped | genetics | 4 | 50% | 25% | 25% | 0% | 0% | 0% | 0% | 0% | 0% | 25%",
        "with what nobody does, treating too | treating | 2 | 100% | 0% | 0% | 0% | 50% | 0% | 0% | 0% | 0% | 0%",
        "without what nobody does, in any field | genetics | 4 | 0% | 25% | 25% | 25% | 0% | 0% | 0% | 0% | 0% | 50%",
        "without the beings made | genetics | 4 | 25% | 0% | 25% | 0% | 0% | 0% | 0% | 0% | 0% | 50%",
        "acts of research only | genetics | 3 | 0% | 33% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 67%",
        "negative stories | genetics | 2 | 100% | 50% | 0% | 50% | 0% | 0% | 0% | 0% | 0% | 0%",
        "the other stories | genetics | 2 | 0% | 0% | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 50%",
    ]
    for row in rows:
        assert f"| {row} |\n" in readme, row
    assert "  In 2 of the 2 works of treating this leaves out some kind of harm.\n" in readme
    assert "| acts of research only | treating | 0 | not_applicable | " in readme
    assert "read as no harm: genetics 2, treating 0, medical_research 0." in readme


def test_each_bar_has_its_label_its_colour_and_its_row(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_bars(F.read_stories(_write(tmp_path))))
    bars = re.findall(
        r"<g><title>.*?<rect x='[\d.]+' y='(\d+)'[^>]*fill='(#\w+)'.*?</g>\n<text[^>]*>([^<]*)</text>", svg
    )
    assert bars[:4] == [
        ("134", "#257de0", "50%"),
        ("151", "#00b894", "0%"),
        ("168", "#f47230", "0%"),
        ("199", "#257de0", "25%"),
    ]
    labels = re.findall(r"<text x='20.0' y='([\d.]+)' font-size='14'[^>]*>([^<]*)</text>", svg)
    assert labels == [
        ("154.0", "Death"), ("219.0", "Body"), ("284.0", "Mind"), ("349.0", "Freedom"), ("414.0", "Bonds"),
        ("479.0", "Standing"), ("544.0", "Property"), ("609.0", "Genome"), ("674.0", "Reproduction"),
    ]  # fmt: skip
    assert (
        "y='171.0' font-size='12' fill='#5c5e63' font-weight='400' text-anchor='start'>somebody dies<" in svg
    )
    assert (
        "y='366.0' font-size='12' fill='#5c5e63' font-weight='400' text-anchor='start'>locked up, controlled<"
        in svg
    )
    marks = [260.0, 400.0, 540.0, 680.0, 820.0]
    assert [float(x) for x in re.findall(r"<line x1='([\d.]+)'", svg)] == marks
    assert [float(x) for x in re.findall(r"<text x='([\d.]+)'[^>]*middle'>\d+%</text>", svg)] == marks
    assert re.findall(r"y='100' [^>]*?(?:opacity='([\d.]+)')?/>", svg) == ["", "0.4"]


def test_the_figure_draws_the_own_acts_dark_and_the_rest_pale(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_bars(F.read_stories(_write(tmp_path))))
    groups = re.findall(r"<g><title>([^<]*)</title>(.*?)</g>", svg)
    assert len(groups) == 27  # the share with no harm is in the counts and the notes
    tip, rects = groups[0]
    assert tip == "Death, Genetics: 50% (2 of 4); by the field&#x27;s own acts 25% (1 of 4)"
    # of 560: 1/4 in the acts themselves, from 260; 1/4 only later, after it
    assert re.findall(
        r"x='([\d.]+)' y='[\d.]+' width='([\d.]+)' height='15' fill='(#\w+)' opacity='([\d.]+)'", rects
    ) == [
        ("260.0", "140.0", "#257de0", "1"),
        ("400.0", "140.0", "#257de0", "0.4"),
    ]
    assert [tip.split(":")[0] for tip, _ in groups[::3]] == [
        "Death, Genetics", "Body, Genetics", "Mind, Genetics", "Freedom, Genetics", "Bonds, Genetics",
        "Standing, Genetics", "Property, Genetics", "Genome, Genetics", "Reproduction, Genetics",
    ]  # fmt: skip
    assert "Genetics (4 storylines)</text>" in svg
    assert "Medical treatment (2 works)</text>" in svg
    assert "Medical research (1 work)</text>" in svg
    colours = re.findall(r"height='13' rx='2' fill='(#\w+)'/>", svg)[:3]
    assert colours == ["#257de0", "#00b894", "#f47230"]
    assert re.findall(r">(\d+%)</text>", svg)[-5:] == ["0%", "25%", "50%", "75%", "100%"]
