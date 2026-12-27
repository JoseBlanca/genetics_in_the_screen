"""Tests of how stories portray doctors, medical researchers and geneticists (code/analysis/field_portrayal.py)."""

import re
from pathlib import Path

import pytest

import field_portrayal as F

WORKS = "imdb_id,track,overall_portrayal\ntt1,full,negative\ntt2,full,mixed\ntt3,tags_only,not_rated\ntt4,full,positive\n"
UNITS = "imdb_id,unit,overall_portrayal\ntt2,A,negative\ntt2,B,negative\n"
MEDICINE = (
    "activity,imdb_id,title,portrayal,other_activity,run,rules_version\n"
    "research,tt1,A,negative,no,r,v\n"
    "research,tt7,G,negative,yes,r,v\n"
    "research,tt8,H,not_driving,yes,r,v\n"
    "treating,tt5,E,positive,yes,r,v\n"
    "treating,tt6,F,positive,no,r,v\n"
    "treating,tt7,G,neutral,yes,r,v\n"
    "treating,tt9,I,not_coded,not_applicable,not_applicable,not_applicable\n"
)


def _write_inputs(tmp_path: Path, medicine: str = MEDICINE) -> tuple[Path, Path]:
    codings = tmp_path / "codings"
    codings.mkdir()
    (codings / "works.csv").write_text(WORKS, encoding="utf-8")
    (codings / "units.csv").write_text(UNITS, encoding="utf-8")
    path = tmp_path / "medicine.csv"
    path.write_text(medicine, encoding="utf-8")
    return codings, path


def test_genetics_counts_storylines_and_medicine_works(tmp_path: Path) -> None:
    treating, research, genetics = F.count_fields(*_write_inputs(tmp_path))
    # worst to best: negative, mixed, neutral, positive
    assert (treating.field, treating.counts) == ("treating", (0, 0, 1, 2))
    assert treating.left_out == (("not_driving", 0), ("not_coded", 1), ("not_rated", 0))
    assert (research.field, research.counts) == ("research", (2, 0, 0, 0))
    assert research.left_out == (("not_driving", 1), ("not_coded", 0), ("not_rated", 0))
    # tt1 and the two units of tt2 negative, tt4 positive; the whole value of tt2 (mixed) is not counted
    assert (genetics.field, genetics.counts) == ("genetics", (3, 0, 0, 1))
    assert genetics.works == {"tt1", "tt2", "tt4"}
    assert genetics.left_out == (("not_driving", 0), ("not_coded", 0), ("not_rated", 1))


def test_the_works_shown_in_both_activities_are_told_from_those_in_both_bars(tmp_path: Path) -> None:
    fields = F.count_fields(*_write_inputs(tmp_path))
    # counted works that show both: tt5 and tt7 in treating, tt7 in research (tt8 is not counted)
    assert [count.n_both_activities for count in fields] == [2, 1, 0]
    assert F.count_overlaps(fields) == F.Overlaps(both_bars=1, both_activities=2, also_genetics=1)


@pytest.mark.parametrize(
    ("medicine", "message"),
    [
        (MEDICINE.replace("tt5,E,positive", "tt5,E,good"), "good"),
        (MEDICINE.replace("tt5,E,positive", "tt5,E,not_rated"), "not_rated"),
        (MEDICINE.replace("tt5,E,positive,yes", "tt5,E,positive,maybe"), "maybe"),
        (MEDICINE.replace("treating,tt5", "nursing,tt5"), "nursing"),
        (MEDICINE.replace("treating,tt5", "treating,tt6"), "tt6"),
        (MEDICINE.replace(",portrayal", ",view"), "missing columns"),
        ("activity,imdb_id,portrayal,other_activity\nresearch,tt7,negative,no\n", "treating"),
    ],
    ids=[
        "unknown portrayal",
        "a reason of genetics",
        "unknown other activity",
        "unknown activity",
        "work twice in an activity",
        "missing column",
        "empty field",
    ],
)
def test_a_bad_table_raises(tmp_path: Path, medicine: str, message: str) -> None:
    codings, path = _write_inputs(tmp_path, medicine)
    with pytest.raises(ValueError, match=message):
        F.count_fields(codings, path)


def test_the_run_writes_the_counts_the_figure_and_the_readme(tmp_path: Path) -> None:
    codings, medicine = _write_inputs(tmp_path)
    out = tmp_path / "out"
    F.run(codings, medicine, out)
    assert (out / "field_counts.csv").read_text(encoding="utf-8") == (
        "field,unit,value,count,share\n"
        "treating,work,negative,0,0.000\n"
        "treating,work,mixed,0,0.000\n"
        "treating,work,neutral,1,0.333\n"
        "treating,work,positive,2,0.667\n"
        "treating,work,not_driving,0,not_applicable\n"
        "treating,work,not_coded,1,not_applicable\n"
        "treating,work,not_rated,0,not_applicable\n"
        "research,work,negative,2,1.000\n"
        "research,work,mixed,0,0.000\n"
        "research,work,neutral,0,0.000\n"
        "research,work,positive,0,0.000\n"
        "research,work,not_driving,1,not_applicable\n"
        "research,work,not_coded,0,not_applicable\n"
        "research,work,not_rated,0,not_applicable\n"
        "genetics,storyline,negative,3,0.750\n"
        "genetics,storyline,mixed,0,0.000\n"
        "genetics,storyline,neutral,0,0.000\n"
        "genetics,storyline,positive,1,0.250\n"
        "genetics,storyline,not_driving,0,not_applicable\n"
        "genetics,storyline,not_coded,0,not_applicable\n"
        "genetics,storyline,not_rated,1,not_applicable\n"
    )
    svg = (out / "field_portrayal.svg").read_text(encoding="utf-8")
    assert "4 storylines in 3 works" in svg
    assert "Practising doctors: Positive 67% (2 of 3)" in svg
    assert "Mixed 0%" not in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "- treating: 3 works; left out: 1 not coded.\n" in readme
    assert "- research: 2 works; left out: 1 not driving.\n" in readme
    assert "- genetics: 4 storylines in 3 works; left out: 1 not rated.\n" in readme
    assert (
        "Medical works in both medical bars: 1. Counted in one bar only, though they show both: 1." in readme
    )
    assert "Medical works that also count in genetics: 1." in readme


def test_the_bars_print_their_shares_side_by_side_under_the_legend(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_fields(*_write_inputs(tmp_path)))
    bars = re.findall(r"<rect x='([\d.]+)' y='(\d+)' width='([\d.]+)' height='40'", svg)
    # of 560 less a gap of 2: treating neutral 1/3, positive 2/3; research negative; genetics 3/4, 1/4
    assert bars == [
        ("230.0", "128", "184.7"),
        ("416.7", "128", "371.3"),
        ("230.0", "210", "558.0"),
        ("230.0", "292", "418.0"),
        ("650.0", "292", "138.0"),
    ]
    assert re.findall(r">(\d+%)</text>", svg) == ["33%", "67%", "100%", "75%", "25%"]
    legend = re.findall(r">(Negative|Mixed|Neutral|Positive)</text>", svg)
    assert legend == ["Negative", "Mixed", "Neutral", "Positive"]


def test_a_narrow_segment_has_no_number_but_its_tooltip() -> None:
    count = F.FieldCount(
        field=F.Field.RESEARCH,
        counts=(97, 0, 3, 0),
        left_out=(),
        works=frozenset({"tt1"}),
        n_both_activities=0,
    )
    svg = F.format_figure((count,))
    assert ">3%</text>" not in svg
    assert "Neutral 3% (3 of 100)" in svg
