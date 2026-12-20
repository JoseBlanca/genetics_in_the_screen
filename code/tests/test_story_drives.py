"""Tests of code/analysis/story_drives.py, on tables small enough to count by hand."""

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

import story_drives as sd

SVG = "{http://www.w3.org/2000/svg}"
WORKS = """imdb_id,type,track
tt1,film,full
tt2,series,full
tt3,episode,full
tt4,film,tags_only
tt5,film,full
"""
# tt1: welfare central and secondary (counts once, as central), A1 secondary.
# tt2: welfare secondary only. tt3: no conflict. tt4 is tags only and left out. tt5: harm by nature
# (a violation) and ways of knowing (a tension).
CONFLICTS = """imdb_id,code,centrality
tt1,MV-welfare,secondary
tt1,MV-welfare,central
tt1,MT-A1,secondary
tt2,MV-welfare,secondary
tt2,AC-H1,central
tt4,AC-H1,central
tt5,NV,central
tt5,WK,secondary
"""
PARTICIPANTS = """imdb_id,id,narrative_role
tt1,HE,protagonist
tt1,VI,antagonist
tt2,SE,"{""unit"": ""Arc A"", ""value"": ""protagonist""}|{""unit"": ""Arc B"", ""value"": ""antagonist""}"
tt2,S2,"{""unit"": ""Arc B"", ""value"": ""protagonist""}"
tt3,MO,antagonist
tt3,M2,antagonist
tt4,XX,protagonist
"""
# tt2, action 3: the disputed agents have different roles. tt3, action 3: both are antagonists.
# tt5 has only an act of no will.
ACTIONS = """imdb_id,order,unit,act,genetic,motive,agents
tt1,1,not_applicable,create,yes,love|ambition,HE
tt1,2,not_applicable,damage,no,power,VI
tt1,3,not_applicable,discover,yes,love|curiosity,HE|VI
tt2,1,Arc A,reveal,yes,obligation,SE
tt2,2,Arc B,damage,no,wealth,SE
tt2,3,Arc B,damage,no,curiosity,contested|SE|S2
tt2,4,Arc A,conceal,yes,love,not_stated
tt2,5,Arc A,argue,no,belief,the_work
tt2,6,Arc A,confine,yes,power,SE
tt3,1,not_applicable,modify,yes,not_stated,MO
tt3,2,not_applicable,transmit,yes,not_applicable,none
tt3,3,not_applicable,damage,no,jealousy,contested|MO|M2
tt4,1,not_applicable,create,yes,pleasure,XX
tt5,1,not_applicable,transmit,yes,not_applicable,none
"""


@pytest.fixture
def codings(tmp_path: Path) -> Path:
    for name, text in (
        ("works", WORKS),
        ("conflicts", CONFLICTS),
        ("participants", PARTICIPANTS),
        ("actions", ACTIONS),
    ):
        (tmp_path / f"{name}.csv").write_text(text, encoding="utf-8")
    return tmp_path


def _conflicts(folder: Path) -> dict[str, tuple[int, int, int]]:
    works = sd.read_works(folder / "works.csv")
    counts = sd.count_conflicts(sd.read_conflicts(folder / "conflicts.csv"), works)
    return {c.code: (c.n_central, c.n_any, c.n_central_not_series) for c in counts}


def _motives(folder: Path, scope: sd.Scope) -> tuple[dict[str, int], tuple[int, int, int, int, int]]:
    works = sd.read_works(folder / "works.csv")
    actions = sd.read_actions(folder / "actions.csv")
    roles = sd.read_roles(folder / "participants.csv")
    result = sd.count_motives(actions, roles, works)[scope]
    return {m: n for m, n in result.n_works.items() if n}, (
        result.n_with_acts,
        result.n_with_acts_not_series,
        result.n_never_stated,
        result.n_acts,
        result.n_acts_not_stated,
    )


def test_a_work_counts_once_per_conflict_and_is_central_if_any_entry_is(codings: Path) -> None:
    counts = _conflicts(codings)
    assert counts["MV-welfare"] == (1, 2, 1)
    assert counts["MT-A1"] == (0, 1, 0)


def test_tags_only_works_are_left_out_and_series_are_told_apart(codings: Path) -> None:
    assert _conflicts(codings)["AC-H1"] == (1, 1, 0)


def test_a_code_in_no_work_is_counted_as_zero(codings: Path) -> None:
    assert _conflicts(codings)["MT-D4"] == (0, 0, 0)


def test_families_count_each_work_once(codings: Path) -> None:
    works = sd.read_works(codings / "works.csv")
    families = sd.count_families(sd.read_conflicts(codings / "conflicts.csv"), works)
    # central, any, central without series
    assert {f: (c.n_central, c.n_any, c.n_central_not_series) for f, c in families.items()} == {
        sd.Family.VIOLATION: (2, 3, 2),
        sd.Family.TENSION: (0, 2, 0),
        sd.Family.QUESTION: (1, 1, 0),
    }


# Works with acts, of them not series, never stated; acts, of them not stated.
@pytest.mark.parametrize(
    ("scope", "motives", "totals"),
    [
        (
            sd.Scope.GENETIC,
            {"love": 2, "ambition": 1, "curiosity": 1, "obligation": 1, "power": 1},
            (3, 2, 1, 6, 1),
        ),
        # Only the create of tt1 and the modify of tt3.
        (sd.Scope.MAKING, {"love": 1, "ambition": 1}, (2, 2, 1, 2, 1)),
        # tt2's SE is the protagonist of Arc A only.
        (
            sd.Scope.PROTAGONIST,
            {"love": 1, "ambition": 1, "curiosity": 1, "obligation": 1, "power": 1},
            (2, 1, 0, 4, 0),
        ),
        # VI shares tt1's action 3; tt2's action 3 is nobody's; tt3's action 3 is an antagonist's.
        (
            sd.Scope.ANTAGONIST,
            {"power": 1, "love": 1, "curiosity": 1, "wealth": 1, "jealousy": 1},
            (3, 2, 0, 5, 1),
        ),
    ],
    ids=["genetic", "making", "protagonist", "antagonist"],
)
def test_motives_count_works_per_scope(
    codings: Path, scope: sd.Scope, motives: dict[str, int], totals: tuple[int, int, int, int, int]
) -> None:
    assert _motives(codings, scope) == (motives, totals)


@pytest.mark.parametrize(
    ("table", "old", "new", "message"),
    [
        ("conflicts", "MT-A1", "MT-Z9", "MT-Z9"),
        ("conflicts", "tt2,AC-H1,central", "tt2,AC-H1,maybe", "maybe"),
        ("conflicts", "centrality", "weight", "missing columns"),
        ("works", "tt2,series", "tt1,series", "twice"),
        ("works", "tags_only", "half", "half"),
        ("actions", "wealth", "greed", "greed"),
        ("actions", "argue", "shout", "shout"),
        ("actions", ",yes,", ",maybe,", "maybe"),
        ("actions", "love|ambition", "love|not_stated", "love.not_stated"),
        ("actions", ",HE\n", ",ZZ\n", "ZZ"),
        ("actions", "Arc B", "Arc C", "Arc C"),
        ("actions", "tt3,", "tt9,", "actions.csv.*tt9"),
        ("conflicts", "tt4,", "tt9,", "conflicts.csv.*tt9"),
        ("participants", "tt3,MO,antagonist", "tt3,MO,villain", "villain"),
        ("participants", "tt1,VI", "tt1,HE", "twice"),
    ],
)
def test_bad_tables_raise_naming_the_value(
    codings: Path, table: str, old: str, new: str, message: str
) -> None:
    path = codings / f"{table}.csv"
    path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        sd.run(codings, codings / "out")


@pytest.mark.parametrize("table", ["works", "conflicts", "actions", "participants"])
def test_an_empty_table_raises_naming_the_file(codings: Path, table: str) -> None:
    path = codings / f"{table}.csv"
    path.write_text(path.read_text(encoding="utf-8").splitlines()[0] + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match=rf"{table}\.csv: no rows"):
        sd.run(codings, codings / "out")


def _read_chart(path: Path) -> tuple[list[str], dict[tuple[str, str], float]]:
    """The texts of a chart, in order, and the width of each bar."""
    root = ET.parse(path).getroot()
    texts = [node.text or "" for node in root.iter(f"{SVG}text")]
    bars = {
        (bar.attrib["data-row"], bar.attrib["data-part"]): float(bar.attrib["width"])
        for bar in root.iter(f"{SVG}rect")
        if "data-row" in bar.attrib
    }
    return texts, bars


def test_the_conflicts_chart_shows_the_counts(codings: Path) -> None:
    sd.run(codings, codings / "out")
    texts, bars = _read_chart(codings / "out" / "conflicts.svg")
    assert bars["MV-welfare", "any"] == pytest.approx(2 * bars["MV-welfare", "central"])
    assert "Works with each conflict, of 4 coded in full; a work can have several" in texts
    # Label, central, in all; A1 is drawn although it is only secondary.
    start = texts.index("Harm to life or welfare")
    assert texts[start : start + 3] == ["Harm to life or welfare", "1", "2"]
    start = texts.index("The received order / making or changing life")
    assert texts[start + 1 : start + 3] == ["0", "1"]


def test_the_motives_chart_shows_the_counts_and_shares(codings: Path) -> None:
    sd.run(codings, codings / "out")
    texts, bars = _read_chart(codings / "out" / "motives.svg")
    # Love: 2 of 3 works with genetic acts, 1 of 2 with a making.
    assert bars["love", "making_or_altering"] == pytest.approx(0.75 * bars["love", "genetic_acts"], rel=1e-3)
    start = texts.index("All genetic acts")
    # The panel's number of works, then its motives: love first, then by name.
    assert texts[start + 1] == "by anyone; 3 works"
    assert texts[start + 2 : start + 8] == ["2", "1", "1", "1", "1", "0"]
    assert "not stated: 17% of acts" in texts
    start = texts.index("Antagonists")
    assert texts[start + 1] == "all their acts; 3 works"


def test_the_tables_hold_the_counts_in_order(codings: Path) -> None:
    sd.run(codings, codings / "out")
    tables = {
        name: (codings / "out" / f"{name}.csv").read_text(encoding="utf-8").splitlines()
        for name in ("conflict_counts", "family_counts", "motive_counts")
    }
    assert tables["conflict_counts"][:3] == [
        "family,code,label,n_central,share_central,n_any,share_any,n_central_not_series,n_works,n_works_not_series",
        "violation,MV-welfare,Harm to life or welfare,1,0.250,2,0.500,1,4,3",
        'violation,NV,"Harm by nature (disease, heredity, death)",1,0.250,1,0.250,1,4,3',
    ]
    assert tables["family_counts"] == [
        "family,n_central,n_any,n_central_not_series,n_works,n_works_not_series",
        "violation,2,3,2,4,3",
        "tension,0,2,0,4,3",
        "question,1,1,0,4,3",
    ]
    assert tables["motive_counts"][:3] == [
        (
            "acts,motive,n_works,n_works_not_series,n_works_with_acts,n_works_with_acts_not_series,"
            "n_works_never_stated,n_acts,n_acts_not_stated"
        ),
        "genetic_acts,love,2,1,3,2,1,6,1",
        "genetic_acts,ambition,1,1,3,2,1,6,1",
    ]
