"""Tests of how scientists are shown by who they work for and where they stand
(code/analysis/scientist_institutions.py)."""

import re
from pathlib import Path

import pytest

import framing_bars as B
import scientist_institutions as S

NA = "not_applicable"


@pytest.mark.parametrize(
    ("stance", "changes", "expected"),
    [
        ("coerced", "none", "forced"),
        ("coerced", "organisation:against", "forced"),  # only those who serve it are split
        ("against", "none", "against"),
        ("independent", "none", "own_aims"),
        ("aligned", "none", "serves"),
        ("aligned", "organisation:coerced", "serves"),
        ("aligned", "works_with:against", "serves"),  # another trait
        ("aligned", "organisation:coerced|organisation:against", "serves_then_against"),
        ("aligned", "organisation:against|works_with:alone", "serves_then_against"),
        ("heads", "organisation:against", "heads"),
        ("not_shown", "none", "not_shown"),
        (NA, "none", NA),
    ],
)
def test_the_position_is_the_one_at_the_start_and_those_who_serve_may_turn(
    stance: str, changes: str, expected: str
) -> None:
    assert S.find_position(stance, S.parse_new_stances(changes, "here")) == expected


# ---- the bars ----


def _case(imdb_id: str, affiliation: S.Affiliation, position: S.Position) -> S.Case:
    return S.Case(
        imdb_id=imdb_id,
        unit=NA,
        participant="A",
        name="A",
        affiliation=affiliation,
        position=position,
        framing="villain",
        framing_end="hero",
        affiliation_in_facts="any",
    )


def test_every_case_is_in_the_bars_of_its_affiliation_and_only_the_powerful_in_those_of_position() -> None:
    # tt0 to tt10: one scientist of each affiliation, all of whom serve; tt20 on: one institution of each
    scientists = [_case(f"tt{i}", value, S.Position.SERVES) for i, value in enumerate(S.Affiliation)]
    institutions = [
        _case(f"tt{20 + i}", value, S.Position.NOT_APPLICABLE) for i, value in enumerate(S.Affiliation)
    ]
    bars = S.count_bars((*S.ROWS, *S.NOT_DRAWN), scientists, institutions)
    n_cases = {(bar.row.block, bar.row.key): bar.tally.n_cases for bar in bars}
    assert len(n_cases) == len(bars)  # no row twice
    assert {key: n for (block, key), n in n_cases.items() if block == S.EMPLOYER} == {
        "university_or_hospital": 2,
        "academia": 1,
        "medical": 1,
        "independent": 1,
        "powerful": 3,
        "corporation": 1,
        "military": 1,
        "government": 1,
        "criminal": 1,
        "religious": 1,
        "other": 1,
        "unknown": 1,
        "not_stated": 1,
    }
    assert {key: n for (block, key), n in n_cases.items() if block == S.POSITION} == {
        "forced": 0,
        "against": 0,
        "serves_then_against": 0,
        "serves_then_against_last_verdict": 0,
        "own_aims": 0,
        "serves": 3,
        "heads": 0,
        "not_shown": 0,
        NA: 0,
    }
    assert [n for (block, _), n in n_cases.items() if block == S.INSTITUTION] == [1] * 11


def test_each_position_has_its_own_bar() -> None:
    scientists = [
        _case(f"tt{10 * i + j}", S.Affiliation.MILITARY, position)
        for i, position in enumerate(S.Position)
        for j in range(i + 1)
    ]
    bars = S.count_bars((*S.ROWS, *S.NOT_DRAWN), scientists, [])
    n_cases = [bar.tally.n_cases for bar in bars if bar.row.block == S.POSITION]
    assert n_cases == [1, 2, 3, 3, 4, 5, 6, 7, 8]  # those who turn, by both verdicts


def test_only_the_second_bar_of_those_who_turn_counts_the_last_verdict() -> None:
    cases = [_case("tt1", S.Affiliation.MILITARY, position) for position in S.Position]
    bars = S.count_bars(S.ROWS, cases, cases)
    heroes = [bar.row.key for bar in bars if bar.tally.n_judged and bar.tally.shares[B.Framing.HERO] == 1]
    assert heroes == ["serves_then_against_last_verdict"]


# ---- the whole run, on tables ----

TABLES = {
    "practitioners.csv": [
        "imdb_id,unit,participant,framing,framing_end,affiliation",
        f"tt1,{NA},DR,hero,hero,academia",
        f"tt1,{NA},CO,villain,villain,corporation",
        f"tt1,{NA},CA,{NA},{NA},corporation",
        f"tt1,{NA},MUM,hero,hero,independent",  # not a scientist
        "tt2,Arc B,DR,ambivalent,ambivalent,military",
        "tt2,Arc A,DR,villain,hero,military",
        "tt2,Arc A,AN,hero,hero,independent",
        "tt2,Arc A,ST,villain,villain,military",  # a group
        f"tt3,{NA},DR,{NA},{NA},military",  # not judged
    ],
    "scientists.csv": [
        "imdb_id,participant,unit,expertise",
        f"tt1,DR,{NA},clinician",
        f"tt1,CO,{NA},authority",
        f"tt1,CA,{NA},scientist",
        f"tt1,MUM,{NA},lay",
        "tt2,DR,Arc A,scientist",
        "tt2,DR,Arc B,scientist",
        "tt2,ST,Arc A,scientist",
        "tt2,AN,Arc A,scientist",
        f"tt3,DR,{NA},scientist",
    ],
    "participants.csv": [
        "imdb_id,id,name,collectivity,affiliation",
        "tt1,DR,Dr One,single,academia",
        "tt1,CO,Company,organisation,corporation",
        "tt1,CA,Lab Company,organisation,corporation",
        "tt1,MUM,Mum,single,independent",
        "tt2,DR,Dr Two,single,military",
        "tt2,ST,Staff,group,military",
        f"tt2,AN,Dr One,single,{NA}",
        "tt3,DR,Dr Three,single,military",
    ],
    "works.csv": ["imdb_id", "tt1", "tt2", "tt3", "tt4"],
    "traits.csv": [
        "imdb_id,unit,participant,organisation,changes",
        f"tt1,{NA},DR,aligned,none",
        f"tt1,{NA},MUM,independent,none",
        "tt2,Arc A,DR,aligned,remorse:regrets|organisation:against",
        "tt2,Arc B,DR,heads,none",
        "tt2,Arc A,AN,coerced,none",
        f"tt3,{NA},DR,not_shown,none",
    ],
}


def _write(folder: Path, changes: dict[str, list[str]] | None = None) -> Path:
    for name, lines in {**TABLES, **(changes or {})}.items():
        (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return folder


def test_run_writes_the_scientists_the_institutions_and_what_is_left_out(tmp_path: Path) -> None:
    out = tmp_path / "out"
    S.run(codings=_write(tmp_path), out=out)
    header = "imdb_id,unit,participant,name,affiliation,position,framing,framing_end,affiliation_in_facts"
    assert (out / "scientist_cases.csv").read_text(encoding="utf-8").splitlines() == [
        header,
        f"tt1,{NA},DR,Dr One,academia,serves,hero,hero,academia",
        f"tt2,Arc A,AN,Dr One,independent,forced,hero,hero,{NA}",
        "tt2,Arc A,DR,Dr Two,military,serves_then_against,villain,hero,military",
        "tt2,Arc B,DR,Dr Two,military,heads,ambivalent,ambivalent,military",
        f"tt3,{NA},DR,Dr Three,military,not_shown,{NA},{NA},military",
    ]
    assert (out / "institution_cases.csv").read_text(encoding="utf-8").splitlines() == [
        header,
        f"tt1,{NA},CA,Lab Company,corporation,{NA},{NA},{NA},corporation",
        f"tt1,{NA},CO,Company,corporation,{NA},villain,villain,corporation",
    ]
    shares = (out / "institution_shares.csv").read_text(encoding="utf-8").splitlines()
    assert shares[0] == "block,row,drawn,n_cases,n_judged,n_people,n_works,villain,ambivalent,neutral,hero"
    assert "works_for,powerful,yes,3,2,1,1,0.500,0.500,0.000,0.000" in shares  # one person, one work
    assert f"position_in_powerful,not_shown,no,1,0,0,0,{NA},{NA},{NA},{NA}" in shares
    assert "institution,corporation,yes,2,1,1,1,1.000,0.000,0.000,0.000" in shares
    assert "position_in_powerful,serves_then_against,yes,1,1,1,1,1.000,0.000,0.000,0.000" in shares
    assert (
        "position_in_powerful,serves_then_against_last_verdict,yes,1,1,1,1,0.000,0.000,0.000,1.000" in shares
    )
    panel = (out / "institutions_panel.svg").read_text(encoding="utf-8")
    assert "too few (2 cases, 1 work)" in panel
    assert "Not drawn: 0 who work for" in panel
    readme = (out / "README.md").read_text(encoding="utf-8")
    for words in (
        "genetic work. 5 cases, 4 people.",
        "  - 4: coded;\n  - 3: with a practitioner;",
        "  - 3: with a case;\n  - 2: with a case judged in the coding;",
        "- Of the 9 rows of the practitioners table, 2 are not scientists or clinicians and\n  2 are groups",
        "- 1 cases are not judged in the coding",
        "it changes later in 1 cases",
        "government: 3 cases, the ones of the second part",
        "- On their own: 1 cases with no institution. 1 of them",
        "act for none): 0% villains, 100% heroes; the other 0: none judged.\n  1 of the 1 serve",
        "among the practitioners: 2 cases, 1 works\n  (1 not judged)",
        "fewer than 5 works are not drawn, and those of fewer than 15 are pale",
    ):
        assert words in readme


@pytest.mark.parametrize(
    ("table", "line", "changed", "message"),
    [
        ("practitioners.csv", 1, f"tt1,{NA},DR,hero,hero,army", "practitioners.csv: tt1.*affiliation.*army"),
        ("practitioners.csv", 1, f"tt1,{NA},DR,hero,good,academia", "framing_end.*good"),
        ("traits.csv", 1, f"tt1,{NA},DR,aligned,organisation:opposed", "tt1.*changes.*opposed"),
        ("traits.csv", 1, f"tt1,{NA},DR,aligned,against", "trait:new value"),
        ("traits.csv", 1, f"tt1,{NA},DR,serves,none", "tt1.*organisation.*serves"),
        ("traits.csv", 1, f"tt9,{NA},DR,aligned,none", "traits.csv: no record of these scientists"),
        ("traits.csv", 0, "imdb_id,unit,participant,organisation,change", "missing columns"),
        ("traits.csv", 2, f"tt1,{NA},DR,aligned,none", "listed twice"),
    ],
    ids=["affiliation", "last verdict", "new stance", "no colon", "stance", "no traits", "column", "twice"],
)
def test_bad_tables_are_errors(tmp_path: Path, table: str, line: int, changed: str, message: str) -> None:
    lines = [changed if i == line else text for i, text in enumerate(TABLES[table])]
    with pytest.raises(ValueError, match=message):
        S.run(codings=_write(tmp_path, {table: lines}), out=tmp_path / "out")


@pytest.mark.parametrize(
    ("collectivity", "message"), [("single", "0 institutions"), ("organisation", "0 scientists")]
)
def test_tables_with_only_one_side_are_an_error(tmp_path: Path, collectivity: str, message: str) -> None:
    header, *people = TABLES["participants.csv"]
    changed = [re.sub("single|group|organisation", collectivity, line, count=1) for line in people]
    traits = [*TABLES["traits.csv"], f"tt1,{NA},CA,heads,none", "tt2,Arc A,ST,heads,none"]
    with pytest.raises(ValueError, match=message):
        S.run(
            codings=_write(tmp_path, {"participants.csv": [header, *changed], "traits.csv": traits}),
            out=tmp_path / "o",
        )


# ---- the panel ----


def _bar(row: S.Row, villain: float, n_works: int) -> S.Bar:
    """A bar of 20 cases judged with 10% neutral and heroes three times the villains."""
    values = (villain, 0.9 - 4 * villain, 0.1, 3 * villain)
    shares = frozendict(zip(B.Framing, values, strict=True))
    tally = B.Tally(n_cases=30, n_judged=20, n_people=17, n_works=n_works, shares=shares)
    return S.Bar(row=row, tally=tally)


def test_every_bar_is_beside_its_label_and_under_its_heading() -> None:
    # A villain share of its own for each row: 1% to 18%, in this order.
    labels = [
        "Who do they work for?",
        "University or hospital",
        "University",
        "Hospital or clinic",
        "On their own",
        "Company, army or government",
        "Company",
        "Army",
        "Government",
        "Those of a company, army or government: where do they stand?",
        "Forced to do the work",
        "Against it from the start",
        "Serves it, then turns against it",
        "The same, by the story&#x27;s last verdict",
        "On their own account, not for its goals",
        "Serves it, never against it",
        "Heads it",
        "And the institution itself, when it takes part in the genetic work?",
        "Government",
        "Army",
        "Company",
    ]
    keys = [
        "university_or_hospital",
        "academia",
        "medical",
        "independent",
        "powerful",
        "corporation",
        "military",
        "government",
        "forced",
        "against",
        "serves_then_against",
        "serves_then_against_last_verdict",
        "own_aims",
        "serves",
        "heads",
        "government",
        "military",
        "corporation",
    ]
    assert [row.key for row in S.ROWS] == keys
    svg = S.format_panel_svg([_bar(row, (i + 1) / 100, 19) for i, row in enumerate(S.ROWS)], [])
    texts = re.findall(r"<text x='([\d.]+)' y='([\d.]+)'[^>]*>([^<]*)</text>", svg)
    left = [(float(y), words) for x, y, words in texts if float(x) in {20, 38} and float(y) > 100]
    assert [words for _, words in left][: len(labels)] == labels
    line_of = [y for y, words in left[: len(labels)] if not words.endswith("?")]
    places = {(float(x), float(y), words) for x, y, words in texts}
    bar_tops = [float(y) for y in re.findall(r"<rect x='330.0' y='(\d+)'", svg)]
    assert bar_tops == [y - 15 for y in line_of]
    for i, y in enumerate(line_of):
        assert (320, y, f"{i + 1}%") in places  # villains, left of the bar
        assert (738, y, f"{3 * (i + 1)}%") in places  # heroes, right of it
        assert (936, y, "20 cases, 19 works") in places
    indented = [words for x, _, words in texts if x == "38.0"]
    assert indented == ["University", "Hospital or clinic", "Company", "Army", "Government", labels[13]]
    assert "Left of each bar: villains; right: heroes." in svg


def test_a_bar_of_five_works_is_drawn_with_its_tooltip() -> None:
    company = next(row for row in S.ROWS if row.key == "corporation")
    svg = S.format_panel_svg([_bar(company, 0.2, 5)], [])
    # 20% of 400, less the gap of 2
    assert (
        "<rect x='330.0' y='144' width='78.0' height='20' fill='#e34948'><title>Company: Villain 20% (20 cases, 5 works)"
        in svg
    )


def test_bars_of_too_few_works_are_not_drawn_and_the_note_counts_what_is_left_out() -> None:
    bars = [_bar(row, 0.2, 4) for row in S.ROWS]
    svg = S.format_panel_svg(bars, [_bar(row, 0.2, 19) for row in S.NOT_DRAWN])
    assert "<title>" not in svg
    assert svg.count("too few (20 cases, 4 works)") == 18
    # 20 judged in each: 5 affiliations, 2 positions, 8 kinds of institution
    assert "Not drawn: 100 who work for" in svg
    assert "; 40 whose position is not shown" in svg
    assert "; 160 institutions" in svg
