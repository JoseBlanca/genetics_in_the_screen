"""Tests of creating life by who the scientists work for (code/analysis/scientist_creation.py)."""

import itertools
import re
from pathlib import Path

import pytest

import framing_bars as B
import scientist_creation as S
import scientist_deeds
import scientist_institutions
from framing_bars import Framing
from scientist_deeds import Aim, Cost, Deed
from scientist_institutions import Affiliation

NA = "not_applicable"
V, A, N, H = "villain", "ambivalent", "neutral", "hero"


def _case(
    imdb_id: str,
    deed: Deed,
    framing: str,
    *,
    affiliation: Affiliation = Affiliation.ACADEMIA,
    cost: Cost = Cost.NOTHING,
    aim: Aim = Aim.HEALTH,
    purposes: tuple[str, ...] = ("heal",),
    participant: str = "DR",
) -> S.Case:
    return S.Case(
        imdb_id=imdb_id,
        unit=NA,
        participant=participant,
        name="Dr",
        affiliation=affiliation,
        deed=deed,
        cost=cost,
        aim=aim,
        purposes=purposes,
        framing=framing,
    )


def test_every_affiliation_has_its_employer() -> None:
    assert {value: S.find_employer(value) for value in Affiliation} == {
        "academia": "university_or_hospital",
        "medical": "university_or_hospital",
        "independent": "independent",
        "corporation": "powerful",
        "military": "powerful",
        "government": "powerful",
        "criminal": "other",
        "religious": "other",
        "other": "other",
        "unknown": "other",
        "not_stated": "other",
    }


# ---- the bars ----


def test_the_bars_count_each_case_by_its_employer_and_deed() -> None:
    cases = [
        _case("tt1", Deed.CREATE, V, affiliation=Affiliation.MEDICAL),
        _case("tt2", Deed.CREATE, H),
        _case("tt3", Deed.OBSERVE, H, affiliation=Affiliation.CRIMINAL),
        _case("tt4", Deed.USE, V, affiliation=Affiliation.MILITARY),
    ]
    counted = {bar.row: bar.tally.n_cases for bar in S.count_bars(cases) if bar.part == S.BY_EMPLOYER}
    assert len(counted) == 20
    assert {row: n for row, n in counted.items() if n} == {
        "university_or_hospital/create": 2,
        "other/observe": 1,
        "powerful/use": 1,
    }


def test_the_companies_healers_are_split_by_cost_and_the_army_is_not_a_company() -> None:
    company = Affiliation.CORPORATION
    cases = [
        _case("tt1", Deed.CREATE, V, affiliation=company),
        _case("tt2", Deed.ALTER, V, affiliation=company, cost=Cost.INJURY),
        _case("tt3", Deed.USE, V, affiliation=company, cost=Cost.INJURY),
        _case("tt4", Deed.ALTER, V, affiliation=company, cost=Cost.DISTRESS),
        _case("tt5", Deed.ALTER, V, affiliation=company, aim=Aim.TOOL),
        _case("tt6", Deed.ALTER, V, affiliation=company, aim=Aim.CHILD, cost=Cost.INJURY),
        _case("tt7", Deed.ALTER, V, affiliation=Affiliation.MILITARY),
    ]
    assert [(bar.row, bar.tally.n_cases) for bar in S.count_bars(cases) if bar.part == S.IN_COMPANIES] == [
        ("heal_or_protect", 4),
        ("heal_or_protect/nothing", 1),
        ("heal_or_protect/distress_or_captivity", 1),
        ("heal_or_protect/injury_or_death", 2),
        ("any_other_aim", 2),
    ]


def test_the_table_has_the_shares_of_each_aim_and_deed() -> None:
    cases = [
        _case("tt1", Deed.CREATE, V),
        _case("tt2", Deed.CREATE, H, aim=Aim.TOOL),
        _case("tt3", Deed.CREATE, H, aim=Aim.TOOL),
        _case("tt4", Deed.ALTER, H, aim=Aim.CHILD),
    ]
    counted = {bar.row: bar.tally.n_cases for bar in S.count_bars(cases) if bar.part == S.BY_AIM}
    assert len(counted) == 20
    assert {row: n for row, n in counted.items() if n} == {
        "heal_or_protect/create": 1,
        "tool/create": 2,
        "child_or_copy/alter": 1,
    }


# ---- the comparisons ----


def test_those_who_alter_get_the_creators_mix() -> None:
    # Creators: 3 works that injure and 1 that costs nothing. Those who alter: injure, both villains (2 works);
    # nothing, one villain and three heroes (4 works). As they are: 3 of 6 villains. With the creators' mix:
    # 3/4 of 1 + 1/4 of 1/4 = 0.8125 villains, 1/4 of 3/4 = 0.1875 heroes (by hand).
    cases = [
        *(_case(f"tt{i}", Deed.CREATE, V, cost=Cost.INJURY) for i in range(3)),
        _case("tt3", Deed.CREATE, H),
        *(_case(f"tt1{i}", Deed.ALTER, V, cost=Cost.INJURY) for i in range(2)),
        _case("tt20", Deed.ALTER, V),
        *(_case(f"tt3{i}", Deed.ALTER, H) for i in range(3)),
        _case("tt40", Deed.ALTER, NA),  # not judged
        _case("tt41", Deed.OBSERVE, H),  # neither
    ]
    as_they_are = S.make_comparison("raw", cases, lambda _: "all")
    assert as_they_are.creator_shares == pytest.approx({V: 0.75, A: 0, N: 0, H: 0.25})
    assert as_they_are.alterer_shares == pytest.approx({V: 0.5, A: 0, N: 0, H: 0.5})
    assert (as_they_are.creators.n_works, as_they_are.alterers.n_works) == (4, 6)
    same_cost = S.make_comparison("cost", cases, lambda case: case.cost)
    assert same_cost.creator_shares == pytest.approx({V: 0.75, A: 0, N: 0, H: 0.25})
    assert same_cost.alterer_shares == pytest.approx({V: 0.8125, A: 0, N: 0, H: 0.1875})


def test_a_work_has_one_vote_among_those_who_create_and_one_among_those_who_alter() -> None:
    # tt1 has three who alter (two villains injuring, one hero at no cost) and tt2 one hero at no cost.
    # Strata of those who alter: injury 2/3 of a vote, all villains; nothing 1/3 + 1, all heroes.
    # The creators: tt1's two share a vote, one in each stratum; tt3's one is in injury: 3/4 injury, 1/4 nothing.
    cases = [
        _case("tt1", Deed.ALTER, V, cost=Cost.INJURY, participant="A"),
        _case("tt1", Deed.ALTER, V, cost=Cost.INJURY, participant="B"),
        _case("tt1", Deed.ALTER, H, participant="C"),
        _case("tt2", Deed.ALTER, H),
        _case("tt1", Deed.CREATE, V, cost=Cost.INJURY, participant="D"),
        _case("tt1", Deed.CREATE, H, participant="E"),
        _case("tt3", Deed.CREATE, V, cost=Cost.INJURY),
    ]
    raw = S.make_comparison("raw", cases, lambda _: "all")
    assert raw.alterer_shares == pytest.approx({V: 1 / 3, A: 0, N: 0, H: 2 / 3})
    same = S.make_comparison("cost", cases, lambda case: case.cost)
    assert same.alterer_shares == pytest.approx({V: 0.75, A: 0, N: 0, H: 0.25})


def test_creators_with_no_one_to_compare_with_are_an_error() -> None:
    cases = [_case("tt1", Deed.CREATE, V, aim=Aim.CHILD), _case("tt2", Deed.ALTER, V)]
    with pytest.raises(ValueError, match=r"aims: no one who alters.*'child_or_copy', 'tt1'"):
        S.make_comparison("aims", cases, lambda case: case.aim)
    with pytest.raises(ValueError, match="aims: no creator is judged"):
        S.make_comparison("aims", cases[1:], lambda case: case.aim)


def test_each_comparison_holds_its_own_variable() -> None:
    # One creator: a university's, injuring, to use the being. One who alters shares only the employer (university),
    # one only the group (hospital), one only the cost, one only the aim; the healers are apart.
    injury, tool = Cost.INJURY, Aim.TOOL
    other = Aim.OTHER
    cases = [
        _case("tt1", Deed.CREATE, V, cost=injury, aim=tool),
        _case("tt2", Deed.ALTER, V, aim=other),
        _case("tt3", Deed.ALTER, H, affiliation=Affiliation.MEDICAL, aim=other),
        _case("tt4", Deed.ALTER, A, affiliation=Affiliation.MILITARY, cost=injury, aim=other),
        _case("tt5", Deed.ALTER, N, affiliation=Affiliation.MILITARY, aim=tool),
    ]
    healers = [
        _case("tt6", Deed.CREATE, H, affiliation=Affiliation.CRIMINAL, cost=Cost.DISTRESS),
        _case("tt7", Deed.ALTER, H, affiliation=Affiliation.CRIMINAL, cost=Cost.DISTRESS),
    ]
    # Half of the creators' vote is the healer's, whose comparison is a hero in every row.
    found = {
        comparison.key: {str(f): round(share, 3) for f, share in comparison.alterer_shares.items() if share}
        for comparison in S.make_comparisons([*cases, *healers])
    }
    assert found == {
        "as_they_are": {V: 0.2, A: 0.2, N: 0.2, H: 0.4},
        "same_employers": {V: 0.25, H: 0.75},
        "same_costs": {A: 0.5, H: 0.5},
        "same_aims": {N: 0.5, H: 0.5},
        "only_heal_or_protect": {H: 1.0},
    }


# ---- the whole run, on tables ----

TABLES = {
    "works.csv": ["imdb_id", "tt1", "tt2", "tt3"],
    "practitioners.csv": [
        "imdb_id,unit,participant,framing,framing_end,affiliation",
        f"tt1,{NA},CR,villain,hero,corporation",
        f"tt1,{NA},AL,hero,hero,corporation",
        "tt2,Arc A,DR,ambivalent,ambivalent,corporation",
        "tt2,Arc B,DR,hero,hero,corporation",
        f"tt3,{NA},ID,hero,hero,academia",  # does nothing to a being
        f"tt3,{NA},US,{NA},{NA},independent",  # not judged
    ],
    "scientists.csv": [
        "imdb_id,participant,unit,expertise",
        f"tt1,CR,{NA},scientist",
        f"tt1,AL,{NA},clinician",
        "tt2,DR,Arc A,scientist",
        "tt2,DR,Arc B,scientist",
        f"tt3,ID,{NA},scientist",
        f"tt3,US,{NA},scientist",
    ],
    "participants.csv": [
        "imdb_id,id,name,kind,collectivity,affiliation",
        "tt1,CR,Dr Creator,human,single,corporation",
        "tt1,AL,Dr Alterer,human,single,corporation",
        "tt1,CL,Clone,human,single,not_applicable",
        "tt2,DR,Dr Two,human,single,corporation",
        "tt2,PA,Patient,human,single,not_applicable",
        "tt3,ID,Dr Idle,human,single,academia",
        "tt3,US,Dr User,human,single,independent",
        "tt3,RA,Rat,animal,single,not_applicable",
    ],
    "traits.csv": [
        "imdb_id,unit,participant,organisation,changes",
        f"tt1,{NA},CR,aligned,none",
        f"tt1,{NA},AL,aligned,none",
        "tt2,Arc A,DR,aligned,none",
        "tt2,Arc B,DR,aligned,none",
        f"tt3,{NA},ID,aligned,none",
        f"tt3,{NA},US,independent,none",
    ],
    "actions.csv": [
        "imdb_id,order,unit,act,genetic,success,purpose,agents,patients",
        f"tt1,1,{NA},create,yes,achieved,heal,CR,CL",
        f"tt1,2,{NA},modify,yes,achieved,heal,AL,CL",
        "tt2,1,Arc A,modify,yes,achieved,heal,DR,PA",
        "tt2,2,Arc B,create,yes,achieved,heal,DR,PA",
        f"tt3,1,{NA},use,yes,achieved,know|evade,US,RA",
    ],
    "patients.csv": [
        "imdb_id,order,patient,role,consent,outcomes",
        f"tt1,1,CL,product,{NA},none",
        f"tt1,2,CL,affected,{NA},none",
        "tt2,1,PA,affected,agreed,none",
        f"tt2,2,PA,product,{NA},none",
        "tt3,1,RA,affected,no_one,life:harm",
    ],
    "parts.csv": ["imdb_id,order,being,part", "tt1,2,CL,changed", "tt2,1,PA,changed"],
    "care.csv": ["imdb_id,order,kind,reason"],
}


def test_run_joins_the_deeds_with_the_employers_and_counts_the_rest(tmp_path: Path) -> None:
    for name, lines in TABLES.items():
        (tmp_path / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = tmp_path / "out"
    S.run(codings=tmp_path, parts=tmp_path / "parts.csv", care=tmp_path / "care.csv", out=out)
    company = "corporation,powerful"
    assert (out / "creation_cases.csv").read_text(encoding="utf-8").splitlines() == [
        "imdb_id,unit,participant,name,affiliation,employer,deed,cost,aim,purposes,framing",
        f"tt1,{NA},AL,Dr Alterer,{company},alter,nothing,heal_or_protect,heal,hero",
        f"tt1,{NA},CR,Dr Creator,{company},create,nothing,heal_or_protect,heal,villain",
        f"tt2,Arc A,DR,Dr Two,{company},alter,nothing,heal_or_protect,heal,ambivalent",
        f"tt2,Arc B,DR,Dr Two,{company},create,nothing,heal_or_protect,heal,hero",
        f"tt3,{NA},US,Dr User,independent,independent,use,injury_or_death,other,evade|know,{NA}",
    ]
    shares = (out / "creation_shares.csv").read_text(encoding="utf-8").splitlines()
    assert shares[0] == "part,row,n_cases,n_judged,n_people,n_works,villain,ambivalent,neutral,hero"
    assert "employer_and_deed,powerful/create,2,2,2,2,0.500,0.000,0.000,0.500" in shares
    assert f"employer_and_deed,independent/use,1,0,0,0,{NA},{NA},{NA},{NA}" in shares
    assert "company_aim,heal_or_protect,4,4,3,2,0.250,0.250,0.000,0.500" in shares
    gaps = (out / "creation_comparisons.csv").read_text(encoding="utf-8").splitlines()
    assert gaps[0] == (
        "comparison,create_n_judged,create_n_works,create_villain,create_ambivalent,create_neutral,create_hero,"
        "alter_n_judged,alter_n_works,alter_villain,alter_ambivalent,alter_neutral,alter_hero"
    )
    assert gaps[1] == "as_they_are,2,2,0.500,0.000,0.000,0.500,2,2,0.000,0.500,0.000,0.500"
    assert len(gaps) == 6
    assert "too few (4 cases, 2 works)" in (out / "creation_panel.svg").read_text(encoding="utf-8")
    assert "- The cases are the 5 of `../deeds/`, in 3 works" in (out / "README.md").read_text(
        encoding="utf-8"
    )


def test_a_case_takes_the_affiliation_of_its_own_storyline_and_none_is_an_error() -> None:
    def make_scientist(unit: str, affiliation: Affiliation) -> scientist_institutions.Case:
        return scientist_institutions.Case(
            imdb_id="tt1",
            unit=unit,
            participant="DR",
            name="Dr",
            affiliation=affiliation,
            position=scientist_institutions.Position.SERVES,
            framing=V,
            framing_end=V,
            affiliation_in_facts=affiliation,
        )

    profile = scientist_deeds.Profile(
        deed=Deed.ALTER,
        cost=Cost.NOTHING,
        aim=Aim.HEALTH,
        purposes=("heal",),
        harm_on_deed_being=NA,
        harmed_by_news="no",
        cares=(),
        third_party_loss="no",
    )
    deeds = [
        scientist_deeds.Case(
            imdb_id="tt1", unit=unit, participant="DR", name="Dr", profile=profile, framing=V
        )
        for unit in ("A", "B")
    ]
    scientists = [make_scientist("A", Affiliation.ACADEMIA), make_scientist("B", Affiliation.MILITARY)]
    assert [case.affiliation for case in S.make_cases(deeds, scientists)] == ["academia", "military"]
    with pytest.raises(KeyError, match="'B'"):
        S.make_cases(deeds, scientists[:1])


def test_the_readme_counts_the_judged_cases_of_companies_healers_tools_and_children() -> None:
    company, both = Affiliation.CORPORATION, ("heal", "weapon")
    cases = [
        *(_case(f"tt1{i}", Deed.CREATE, V, affiliation=company) for i in range(2)),
        *(_case(f"tt2{i}", Deed.ALTER, H, affiliation=Affiliation.MILITARY) for i in range(3)),
        *(_case(f"tt3{i}", Deed.CREATE, V, aim=Aim.CHILD) for i in range(4)),
        *(_case(f"tt4{i}", Deed.ALTER, V, aim=Aim.CHILD) for i in range(5)),
        _case("tt44", Deed.ALTER, V, aim=Aim.CHILD, participant="B"),
        *(_case(f"tt6{i}", Deed.CREATE, V, aim=Aim.TOOL, purposes=both) for i in range(7)),
        _case("tt70", Deed.ALTER, V, aim=Aim.TOOL, purposes=both),
        _case("tt71", Deed.CREATE, V, aim=Aim.TOOL, purposes=("weapon",)),
        _case("tt50", Deed.CREATE, NA, affiliation=company),
        _case("tt50", Deed.CREATE, NA, affiliation=company, participant="B"),
        _case("tt51", Deed.ALTER, NA, aim=Aim.CHILD),
        _case("tt52", Deed.CREATE, NA, aim=Aim.TOOL, purposes=both),
        _case("tt53", Deed.OBSERVE, H),
        _case("tt54", Deed.TREAT, NA),
    ]
    readme = S.format_readme(cases, S.make_comparisons(cases), 40)
    for words in (
        "The cases are the 30 of `../deeds/`, in 28 works",
        "other 10 of the 40 cases",
        "- 5 cases are not judged",
        "They are 0 of the 1 who observe, 1 of the 1 who treat,\n  0 of the 0 who use, 1 of the 11 who alter, 3 of the 17 who create.",
        "7 of those who create and 1 of those who alter. Someone who heals",
        "Part 2 has the 2 cases judged",
        "- As they are, 100% of the creators against 67% of those who alter are villains; heroes, 0% of the creators against 33%.",
        # the creators' votes: 2 healers, 4 children, 8 tools; the healers who alter are the only heroes: 2/14
        "With the same aims: villains, 100% of the creators against 86%; heroes, 0% of the creators against 14%.",
        "heal or protect: villains, 100% of the creators against 0%; heroes,\n  0% of the creators against 100%.",
        "in one place: 6 of those who alter, in 5 works,",
        "stand against 4 creators. The last row has 2 creators.",
        "fewer than 5 works are not drawn, and those of fewer than 15 are pale",
    ):
        assert words in readme


# ---- the panel ----


def _shares(villain: float) -> frozendict[Framing, float]:
    """Heroes half the villains, no neutral."""
    return frozendict(zip(Framing, (villain, 1 - 1.5 * villain, 0.0, villain / 2), strict=True))


def _tally(villain: float, n_works: int, n_judged: int = 30) -> B.Tally:
    return B.Tally(n_cases=40, n_judged=n_judged, n_people=20, n_works=n_works, shares=_shares(villain))


ROWS = [(bar.part, bar.row) for bar in S.count_bars([])]
KEYS = [
    "as_they_are",
    "same_employers",
    "same_costs",
    "same_aims",
    "only_heal_or_protect",
]


def _comparison(key: str, create: float, alter: float, n_works: int = 21) -> S.Comparison:
    return S.Comparison(
        key=key,
        creators=_tally(create, n_works),
        alterers=_tally(alter, 22),
        creator_shares=_shares(create),
        alterer_shares=_shares(alter),
    )


def _read_texts(svg: str) -> set[tuple[float, float, str]]:
    found = re.findall(r"<text x='([\d.]+)' y='([\d.]+)'[^>]*>([^<]*)</text>", svg)
    return {(float(x), float(y), words) for x, y, words in found}


def test_each_bar_is_beside_its_label_and_under_its_heading() -> None:
    # A villain share of its own for each row: 2%, 4%... in the order of the table.
    percent = {row: 2 * (i + 1) for i, row in enumerate(ROWS)}
    bars = [S.Bar(part=part, row=row, tally=_tally(percent[part, row] / 100, 20)) for part, row in ROWS]
    svg = S.format_panel_svg(bars, [_comparison(key, 0.6, 0.5) for key in KEYS])
    texts = _read_texts(svg)
    line_of = {words: y for x, y, words in texts if x in {20, 38}}
    column_of = {words: x for x, _, words in texts if words in {"Observes", "Alters", "Creates"}}
    assert column_of == {"Observes": 248, "Alters": 484, "Creates": 720}
    for label, employer in (
        ("University or hospital", "university_or_hospital"),
        ("On their own", "independent"),
        ("Company, army or government", "powerful"),
    ):
        for column, deed in (("Observes", "observe"), ("Alters", "alter"), ("Creates", "create")):
            villains = percent["employer_and_deed", f"{employer}/{deed}"]
            x, y = column_of[column], line_of[label]
            assert (x, y + 20, f"{villains}%") in texts
            assert (x + 212, y + 20, f"{villains // 2}%") in texts
            assert (x + 106, y + 20, "30 cases, 20 works") in texts
            assert f"<rect x='{x:.1f}' y='{y - 15:.0f}'" in svg
            assert f"{label}, {column.lower()}: Villain {villains}%" in svg
    for label, row in (
        ("To heal or protect", "heal_or_protect"),
        ("costing the being nothing", "heal_or_protect/nothing"),
        ("with injury or death", "heal_or_protect/injury_or_death"),
        ("For any other aim", "any_other_aim"),
    ):
        assert (248, line_of[label] + 20, f"{percent['company_aim', row]}%") in texts
        assert (932, line_of[label] + 20, f"{percent['company_aim', row] // 2}%") in texts


def test_the_dots_are_at_their_shares_with_the_creators_full() -> None:
    # 80% is 300 wide: 60% is at 225, 40% at 150; heroes 30% at 112.5 and 20% at 75.
    pairs = [(0.6, 0.4), (0.4, 0.6), (0.2, 0.2), (0.6, 0.6), (0.4, 0.2)]
    comparisons = [_comparison(key, *pair) for key, pair in zip(KEYS, pairs, strict=True)]
    svg = S.format_panel_svg([S.Bar(part=p, row=r, tally=_tally(0.2, 20)) for p, r in ROWS], comparisons)
    texts = _read_texts(svg)
    line_of = {words: y for x, y, words in texts if x == 20}
    labels = [
        "As they are",
        "If they had the same employers",
        "If it cost the being the same",
        "If it were for the same aims",
        "Only those who heal or protect",
    ]
    for label, (create, alter) in zip(labels, pairs, strict=True):
        y = line_of[label]
        for left, half, colour in ((248, 1, "#e34948"), (618, 2, "#008300")):
            x_create, x_alter = (left + share / half / 0.8 * 300 for share in (create, alter))
            assert f"<circle cx='{x_create:.1f}' cy='{y - 4:.0f}' r='6.5' fill='{colour}'/>" in svg
            assert (
                f"<circle cx='{x_alter:.1f}' cy='{y - 4:.0f}' r='5.5' fill='#ffffff' stroke='{colour}'" in svg
            )
            side = 11 if create >= alter else -11
            assert (x_create + side, y, f"{create / half:.0%}") in texts
            assert (x_alter - side, y, f"{alter / half:.0%}") in texts


def test_a_comparison_of_few_works_is_pale() -> None:
    def count_pale(n_works: int) -> int:
        comparisons = [_comparison(key, 0.6, 0.4, n_works if key == "same_aims" else 21) for key in KEYS]
        bars = [S.Bar(part=p, row=r, tally=_tally(0.2, 20)) for p, r in ROWS]
        return S.format_panel_svg(bars, comparisons).count("<g opacity='0.45'>")

    assert (count_pale(15), count_pale(14)) == (0, 2)  # villains and heroes


def test_the_note_counts_what_is_not_drawn_and_the_works_of_the_healers() -> None:
    n_judged = {
        ("employer_and_deed", f"other/{deed}"): n
        for deed, n in (("observe", 1), ("alter", 20), ("create", 300))
    }
    n_judged["company_aim", "heal_or_protect/distress_or_captivity"] = 7
    employers = ("university_or_hospital", "independent", "powerful", "other")
    n_judged |= {
        ("employer_and_deed", f"{employer}/use"): n
        for employer, n in zip(employers, (2, 40, 500, 1000), strict=True)
    }
    n_judged |= {("employer_and_deed", f"{employer}/treat"): 0 for employer in employers}
    n_judged["employer_and_deed", "independent/treat"] = 30000
    bars = [S.Bar(part=p, row=r, tally=_tally(0.2, 20, n_judged.get((p, r), 9000))) for p, r in ROWS]
    comparisons = [_comparison(key, 0.6, 0.4, 18 if key == "only_heal_or_protect" else 21) for key in KEYS]
    svg = S.format_panel_svg(bars, comparisons)
    assert "in parts 1 and 3, 31542 cases whose strongest act is to use or treat" in svg
    assert "in part 1, 321 with other employers" in svg
    assert "in part 2, 7 healing with distress" in svg
    assert "Rows 1 to 4: 21 works with creators, 22 with those who alter;" in svg
    assert "Last row: 18 works with creators, 22 with those who alter." in svg


def _cut(create: float, alter: float, n_create: int, n_alter: int) -> S.Comparison:
    """Every count is another, and the alterers' shares as they are (10%) are not the reweighted ones."""
    return S.Comparison(
        key="same_aims",
        creators=B.Tally(n_cases=40, n_judged=31, n_people=25, n_works=n_create, shares=_shares(create)),
        alterers=B.Tally(n_cases=50, n_judged=42, n_people=36, n_works=n_alter, shares=_shares(0.1)),
        creator_shares=_shares(create),
        alterer_shares=_shares(alter),
    )


def test_a_row_of_the_comparisons_has_each_sides_counts_and_the_reweighted_shares() -> None:
    row = S.format_comparisons([_cut(0.6, 0.4, 21, 32)]).splitlines()[1]
    assert row == "same_aims,31,21,0.600,0.100,0.000,0.300,42,32,0.400,0.400,0.000,0.200"


def test_the_headings_and_the_legend_of_part_3_are_in_their_places() -> None:
    bars = [S.Bar(part=p, row=r, tally=_tally(0.2, 20)) for p, r in ROWS]
    svg = S.format_panel_svg(bars, [_comparison(key, 0.6, 0.4) for key in KEYS])
    place = {words: (x, y) for x, y, words in _read_texts(svg)}
    assert (place["Villains"][0], place["Heroes"][0]) == (248, 618)
    line = place["Villains"][1]
    assert (place["create"], place["alter"], place["Heroes"][1]) == ((38, line), (104, line), line)
    assert f"<circle cx='26' cy='{line - 4:.0f}' r='6' fill='#5c5e63'/>" in svg
    assert f"<circle cx='92' cy='{line - 4:.0f}' r='5.5' fill='#ffffff' stroke='#5c5e63'" in svg
    order = [
        "1. Who do they work for?",
        "University or hospital",
        "Company, army or government",
        "2. Company scientists: does healing or protecting save them?",
        "To heal or protect",
        "For any other aim",
        "3. What explains the difference between those who create and those who alter?",
        "Villains",
        "As they are",
        "Only those who heal or protect",
    ]
    lines = [place[words][1] for words in order]
    assert all(below - above >= 26 for above, below in itertools.pairwise(lines))
    assert re.search(r"text-anchor='end'>40%", svg)
    assert re.search(r"text-anchor='start'>60%", svg)


def test_a_bar_is_drawn_from_five_works_and_a_comparison_is_pale_by_its_smaller_side() -> None:
    def draw(n_works: int, comparison: S.Comparison) -> str:
        bars = [S.Bar(part=p, row=r, tally=_tally(0.2, n_works)) for p, r in ROWS]
        others = [_comparison(key, 0.6, 0.4) for key in KEYS if key != "same_aims"]
        return S.format_panel_svg(bars, [*others, comparison])

    enough = _cut(0.6, 0.4, 21, 15)
    assert (draw(4, enough).count("too few (30 cases, 4 works)"), draw(5, enough).count("too few")) == (13, 0)
    assert draw(20, enough).count("<g opacity='0.45'>") == 0
    assert draw(20, _cut(0.6, 0.4, 21, 14)).count("<g opacity='0.45'>") == 2
