"""Tests of how stories portray naturalists, doctors, medical researchers and geneticists (code/analysis/field_portrayal.py)."""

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
NATURE = (
    "activity,imdb_id,title,portrayal,other_activity,run,rules_version,genetics\n"
    "nature,tt1,A,positive,yes,r,v,negative\n"
    "nature,tt12,L,positive,no,r,v,positive\n"
    "nature,tt5,E,mixed,yes,r,v,negative\n"
    "nature,tt10,J,positive,yes,r,v,not_driving\n"
    "nature,tt11,K,not_driving,yes,r,v,negative\n"
)


def _write_inputs(tmp_path: Path, medicine: str = MEDICINE, nature: str = NATURE) -> tuple[Path, Path, Path]:
    codings = tmp_path / "codings"
    codings.mkdir()
    (codings / "works.csv").write_text(WORKS, encoding="utf-8")
    (codings / "units.csv").write_text(UNITS, encoding="utf-8")
    path = tmp_path / "medicine.csv"
    path.write_text(medicine, encoding="utf-8")
    nature_path = tmp_path / "nature.csv"
    nature_path.write_text(nature, encoding="utf-8")
    return codings, path, nature_path


def test_genetics_counts_storylines_and_the_other_fields_works(tmp_path: Path) -> None:
    nature, treating, research, genetics = F.count_fields(*_write_inputs(tmp_path))
    # worst to best: negative, mixed, neutral, positive
    assert (nature.field, nature.counts) == ("nature", (0, 1, 0, 3))
    assert nature.left_out == (("not_driving", 1), ("not_coded", 0), ("not_rated", 0))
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
    # counted works that show another: tt1, tt5 and tt10 in nature, tt5 and tt7 in treating, tt7 in research
    assert [count.n_other_activity for count in fields] == [3, 2, 1, 0]
    # nature: tt1 and tt5 are in the medical bars too, tt1 in genetics
    assert F.count_overlaps(fields) == F.Overlaps(
        both_bars=1,
        both_activities=2,
        also_genetics=1,
        nature_shows_medicine=3,
        nature_in_medical_bars=2,
        nature_also_genetics=1,
    )


def test_the_stories_of_nature_that_genetics_drives_too_are_counted(tmp_path: Path) -> None:
    *_, nature = _write_inputs(tmp_path)
    # tt1, tt5 and tt12; tt11 is not counted for nature. Only tt1 is positive for nature, negative for genetics
    assert F.count_shared_stories(nature) == F.SharedStories(works=3, nature_positive_genetics_negative=1)


@pytest.mark.parametrize(
    ("nature", "message"),
    [
        (NATURE.replace(",genetics", ",genes"), "missing columns"),
        (NATURE.replace("v,positive", "v,good"), "tt12.*good"),
    ],
    ids=["missing column", "unknown portrayal of genetics"],
)
def test_a_bad_genetics_column_raises(tmp_path: Path, nature: str, message: str) -> None:
    *_, path = _write_inputs(tmp_path, nature=nature)
    with pytest.raises(ValueError, match=message):
        F.count_shared_stories(path)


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
    with pytest.raises(ValueError, match=message):
        F.count_fields(*_write_inputs(tmp_path, medicine))


def test_a_medical_work_in_the_table_of_nature_raises(tmp_path: Path) -> None:
    nature = NATURE.replace("nature,tt12", "treating,tt12")
    with pytest.raises(ValueError, match="tt12.*treating"):
        F.count_fields(*_write_inputs(tmp_path, nature=nature))


def test_the_run_writes_the_counts_the_figure_and_the_readme(tmp_path: Path) -> None:
    out = tmp_path / "out"
    F.run(*_write_inputs(tmp_path), out)
    assert (out / "field_counts.csv").read_text(encoding="utf-8") == (
        "field,unit,value,count,share\n"
        "nature,work,negative,0,0.000\n"
        "nature,work,mixed,1,0.250\n"
        "nature,work,neutral,0,0.000\n"
        "nature,work,positive,3,0.750\n"
        "nature,work,not_driving,1,not_applicable\n"
        "nature,work,not_coded,0,not_applicable\n"
        "nature,work,not_rated,0,not_applicable\n"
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
    assert "Naturalists: Positive 75% (3 of 4)" in svg
    assert "Medical researchers: Negative 100% (2 of 2)" in svg
    assert "Geneticists: Negative 75% (3 of 4)" in svg
    assert "Mixed 0%" not in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "- nature: 4 works; left out: 1 not driving.\n" in readme
    assert "- treating: 3 works; left out: 1 not coded.\n" in readme
    assert "- research: 2 works; left out: 1 not driving.\n" in readme
    assert "- genetics: 4 storylines in 3 works; left out: 1 not rated.\n" in readme
    assert (
        "Medical works in both medical bars: 1. Counted in one bar only, though they show both: 1." in readme
    )
    assert "Medical works that also count in genetics: 1." in readme
    assert "genetics drives too: 3; positive for nature and negative for genetics: 1.\n" in readme
    assert "medical research: 3; counted in a medical bar too: 2; in the genetics bar too: 1.\n" in readme


def test_the_bars_print_their_shares_side_by_side_under_the_legend(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_fields(*_write_inputs(tmp_path)))
    bars = re.findall(r"<rect x='([\d.]+)' y='(\d+)' width='([\d.]+)' height='40'", svg)
    # of 560 less a gap of 2: nature mixed 1/4, positive 3/4; treating neutral 1/3, positive 2/3; research negative; genetics 3/4, 1/4
    assert bars == [
        ("230.0", "128", "138.0"),
        ("370.0", "128", "418.0"),
        ("230.0", "210", "184.7"),
        ("416.7", "210", "371.3"),
        ("230.0", "292", "558.0"),
        ("230.0", "374", "418.0"),
        ("650.0", "374", "138.0"),
    ]
    assert re.findall(r">(\d+%)</text>", svg) == ["25%", "75%", "33%", "67%", "100%", "75%", "25%"]
    legend = re.findall(r">(Negative|Mixed|Neutral|Positive)</text>", svg)
    assert legend == ["Negative", "Mixed", "Neutral", "Positive"]


def test_a_narrow_segment_has_no_number_but_its_tooltip() -> None:
    count = F.FieldCount(
        field=F.Field.RESEARCH,
        counts=(97, 0, 3, 0),
        left_out=(),
        works=frozenset({"tt1"}),
        n_other_activity=0,
    )
    svg = F.format_figure((count,))
    assert ">3%</text>" not in svg
    assert "Neutral 3% (3 of 100)" in svg
