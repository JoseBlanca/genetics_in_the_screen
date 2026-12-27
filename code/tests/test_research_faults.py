"""Tests of how research is portrayed by its faults (code/analysis/research_faults.py)."""

import re
from pathlib import Path

import pytest

import research_faults as F

HEADER = (
    "field,imdb_id,unit,title,portrayal,counted,misused,hurt,made_hurt,wants_to_help,benefit,"
    "misused_in_research,consent_not_stated,aims_not_stated\n"
)
MEDICAL = (
    "medical_research,tt1,not_applicable,A,negative,yes,yes,yes,no,no,no,yes,no,no\n"
    "medical_research,tt2,not_applicable,B,negative,yes,no,yes,no,yes,yes,no,yes,no\n"
    "medical_research,tt3,not_applicable,C,positive,yes,no,no,no,yes,yes,no,no,no\n"
)
GENETICS = (
    "genetics,tt5,X,D,negative,yes,yes,yes,yes,no,yes,no,no,no\n"
    "genetics,tt5,Y,D,negative,yes,no,no,yes,yes,no,no,yes,no\n"
    "genetics,tt6,not_applicable,E,mixed,yes,no,no,no,yes,no,no,no,no\n"
    "genetics,tt3,not_applicable,C,mixed,yes,yes,no,no,yes,no,yes,no,no\n"
    "genetics,tt7,not_applicable,F,neutral,yes,no,no,no,no,no,no,no,yes\n"
    "genetics,tt8,not_applicable,G,positive,no_practice,not_applicable,not_applicable,not_applicable,no,not_applicable,not_applicable,not_applicable,no\n"
    "genetics,tt9,not_applicable,H,positive,no_research,no,no,no,yes,no,no,no,no\n"
)


def _write(tmp_path: Path, text: str = HEADER + MEDICAL + GENETICS) -> Path:
    path = tmp_path / "storylines.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_each_bar_counts_the_storylines_with_its_answer(tmp_path: Path) -> None:
    bars = F.count_bars(F.read_storylines(_write(tmp_path)))
    # negative, mixed, neutral, positive
    assert [(b.question, b.answer, b.field.value, b.counts) for b in bars] == [
        ("all", "all", "medical_research", (2, 0, 0, 1)),
        ("all", "all", "genetics", (2, 2, 1, 0)),
        ("misused", "yes", "medical_research", (1, 0, 0, 0)),
        ("misused", "yes", "genetics", (1, 1, 0, 0)),
        ("misused", "no", "medical_research", (1, 0, 0, 1)),
        ("misused", "no", "genetics", (1, 1, 1, 0)),
        ("hurt", "yes", "medical_research", (2, 0, 0, 0)),
        ("hurt", "yes", "genetics", (1, 0, 0, 0)),
        ("hurt", "no", "medical_research", (0, 0, 0, 1)),
        ("hurt", "no", "genetics", (1, 2, 1, 0)),
        ("wants_to_help", "no", "medical_research", (1, 0, 0, 0)),
        ("wants_to_help", "no", "genetics", (1, 0, 1, 0)),
        ("wants_to_help", "yes", "medical_research", (1, 0, 0, 1)),
        ("wants_to_help", "yes", "genetics", (1, 2, 0, 0)),
        ("benefit", "no", "medical_research", (1, 0, 0, 0)),
        ("benefit", "no", "genetics", (1, 2, 1, 0)),
        ("benefit", "yes", "medical_research", (1, 0, 0, 1)),
        ("benefit", "yes", "genetics", (1, 0, 0, 0)),
        ("no_problem", "yes", "medical_research", (0, 0, 0, 1)),
        ("no_problem", "yes", "genetics", (1, 1, 0, 0)),
    ]


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (HEADER + MEDICAL.replace("A,negative", "A,bad") + GENETICS, "bad"),
        (HEADER + MEDICAL.replace("yes,yes,yes,no,no,no", "yes,perhaps,yes,no,no,no") + GENETICS, "perhaps"),
        (HEADER + MEDICAL.replace("medical_research,tt1", "surgery,tt1") + GENETICS, "surgery"),
        (HEADER + MEDICAL.replace("A,negative,yes", "A,negative,maybe") + GENETICS, "maybe"),
        (HEADER + MEDICAL + MEDICAL + GENETICS, "twice"),
        (HEADER.replace("made_hurt", "made") + MEDICAL + GENETICS, "missing columns"),
        (HEADER + MEDICAL, "genetics"),
        (
            HEADER + MEDICAL.replace("yes,yes,yes,no,no,no", "yes,not_applicable,yes,no,no,no") + GENETICS,
            "tt1",
        ),
    ],
    ids=[
        "portrayal",
        "answer",
        "field",
        "counted",
        "row twice",
        "missing column",
        "no genetics",
        "counted without an answer",
    ],
)
def test_a_bad_table_raises(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        F.count_bars(F.read_storylines(_write(tmp_path, text)))


def test_the_run_writes_the_counts_the_figure_and_the_readme(tmp_path: Path) -> None:
    out = tmp_path / "out"
    F.run(_write(tmp_path), out)
    lines = (out / "fault_counts.csv").read_text(encoding="utf-8").splitlines()
    assert lines[0] == (
        "question,answer,field,unit,n,n_works,negative,mixed,neutral,positive,"
        "share_negative,share_mixed,share_neutral,share_positive"
    )
    assert lines[1] == "all,all,medical_research,work,3,3,2,0,0,1,0.667,0.000,0.000,0.333"
    assert lines[2] == "all,all,genetics,storyline,5,4,2,2,1,0,0.400,0.400,0.200,0.000"
    assert len(lines) == 21
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "- medical_research: 3 works.\n" in readme
    assert (
        "- genetics: 5 storylines in 4 works; left out: 1 where no practitioner does a genetic act, "
        "1 where nobody trained does research.\n"
    ) in readme
    assert "- 1 work is counted in both fields.\n" in readme
    # counting the made being of tt5 Y as hurt leaves tt6, tt3 and tt7, none negative
    assert "| genetics | nobody hurt | 4 | 25% | 3 | 0% |" in readme
    assert "| genetics | none of the three problems | 2 | 50% | 1 | 0% |" in readme
    assert "| medical_research | nobody hurt | 1 | 0% | 1 | 0% |" in readme
    # misused, of them in an act of research; none recorded, of them not stated; no wish to help, of them not stated
    assert "| genetics | 2 | 1 | 3 | 1 | 2 | 1 |" in readme
    assert "| medical_research | 1 | 1 | 2 | 1 | 1 | 0 |" in readme


def test_the_figure_prints_each_bar_with_its_shares_and_its_size(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_bars(F.read_storylines(_write(tmp_path))))
    bars = re.findall(r"<rect x='([\d.]+)' y='(\d+)' width='([\d.]+)' height='22'", svg)
    # the first two bars, of 480 less a gap of 2: 2/3 and 1/3; 2/5, 2/5 and 1/5
    assert bars[:5] == [
        ("400.0", "108", "318.0"),
        ("720.0", "108", "158.0"),
        ("400.0", "133", "190.0"),
        ("592.0", "133", "190.0"),
        ("784.0", "133", "94.0"),
    ]
    assert len({y for _, y, _ in bars}) == 20
    assert re.findall(r">(\d+%)</text>", svg)[:5] == ["67%", "33%", "40%", "40%", "20%"]
    assert ">1 work</text>" in svg
    assert ">5 storylines</text>" in svg
    assert svg.count(">Does anyone benefit?</text>") == 1
    assert "All, Genetics: Mixed 40% (2 of 5)" in svg


@pytest.mark.parametrize(("n", "opacity"), [(14, "0.45"), (15, "1")])
def test_a_bar_of_fewer_than_fifteen_is_pale(n: int, opacity: str) -> None:
    bar = F.Bar(question="all", answer="all", field=F.Field.GENETICS, n_works=n, counts=(n, 0, 0, 0))
    assert f"<g opacity='{opacity}'>" in F.format_figure((bar,))


def test_each_answer_is_named_as_it_is_counted(tmp_path: Path) -> None:
    svg = F.format_figure(F.count_bars(F.read_storylines(_write(tmp_path))))
    # the last segment of each bar of genetics
    tips = dict(re.findall(r"<title>([^<]*), Genetics: ([^<]*)</title>", svg))
    assert tips == {
        "All": "Neutral 20% (1 of 5)",
        "Were people used without consent? Yes: forced, deceived or not told": "Mixed 50% (1 of 2)",
        "Were people used without consent? None recorded": "Neutral 33% (1 of 3)",
        "Was anyone hurt? Yes, in body or mind": "Negative 100% (1 of 1)",
        "Was anyone hurt? No": "Neutral 25% (1 of 4)",
        "Does anyone behind the research want to help? No": "Neutral 50% (1 of 2)",
        "Does anyone behind the research want to help? Yes": "Mixed 67% (2 of 3)",
        "Does anyone benefit? No": "Neutral 25% (1 of 4)",
        "Does anyone benefit? Yes, in body or mind": "Negative 100% (1 of 1)",
        "None of the first three problems No misuse or harm, and a wish to help": "Mixed 50% (1 of 2)",
    }


def test_the_segments_and_the_legend_have_the_colour_of_their_portrayal() -> None:
    bar = F.Bar(question="all", answer="all", field=F.Field.GENETICS, n_works=20, counts=(5, 5, 5, 5))
    colours = re.findall(r"height='(13|22)'[^>]*fill='(#\w+)'", F.format_figure((bar,)))
    expected = ["#e34948", "#eda100", "#8a8984", "#008300"]
    assert [colour for height, colour in colours if height == "13"] == expected
    assert [colour for height, colour in colours if height == "22"] == expected


def test_a_segment_too_narrow_for_its_number_has_none() -> None:
    bar = F.Bar(question="all", answer="all", field=F.Field.GENETICS, n_works=100, counts=(89, 6, 5, 0))
    assert re.findall(r">(\d+%)</text>", F.format_figure((bar,))) == ["89%", "6%"]
