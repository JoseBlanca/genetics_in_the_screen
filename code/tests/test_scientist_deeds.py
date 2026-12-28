"""Tests of how scientists are shown by what they do to a being, its cost and its aim
(code/analysis/scientist_deeds.py)."""

import re
from pathlib import Path

import pytest

import framing_bars as B
import scientist_deeds as S

NA = "not_applicable"


def _action(
    act: str,
    *patients: S.Patient,
    genetic: str = "yes",
    purposes: str = "know",
    success: str = "achieved",
    care: S.Care | None = None,
) -> S.Action:
    return S.Action(
        unit=NA,
        act=act,
        genetic=genetic,
        success=success,
        purposes=frozenset(purposes.split("|")),
        agents=frozenset({"DR"}),
        patients=patients,
        care=care or (S.Care.BODY if act == "care" else S.Care.NOT_CARE),
    )


def _patient(participant: str, role: str = "affected", *outcomes: tuple[str, str]) -> S.Patient:
    return S.Patient(participant=participant, role=role, outcomes=tuple(S.Outcome(*o) for o in outcomes))


BEINGS = frozenset({"DR", "APE", "KID"})


def _summarise(profile: S.Profile | S.LeftOut) -> tuple[S.Deed, S.Cost, S.Aim]:
    assert isinstance(profile, S.Profile)
    return profile.deed, profile.cost, profile.aim


@pytest.mark.parametrize(
    ("actions", "expected"),
    [
        ([_action("discover", _patient("APE", "source"))], S.Deed.OBSERVE),
        ([_action("discover", _patient("APE")), _action("use", _patient("APE"))], S.Deed.USE),
        (
            [_action("use", _patient("APE")), _action("care", _patient("APE"), care=S.Care.GENOME)],
            S.Deed.ALTER,
        ),
        ([_action("create", _patient("KID", "product")), _action("modify", _patient("APE"))], S.Deed.CREATE),
        # making a germ and studying an ape: only the ape is a being
        (
            [_action("create", _patient("GERM", "product")), _action("discover", _patient("APE"))],
            S.Deed.OBSERVE,
        ),
        # altering oneself and studying an ape
        ([_action("modify", _patient("DR")), _action("discover", _patient("APE"))], S.Deed.OBSERVE),
        # a germ made from the blood of an ape that is also studied: the ape is not created
        (
            [
                _action("create", _patient("GERM", "product"), _patient("APE", "source")),
                _action("discover", _patient("APE", "source")),
            ],
            S.Deed.OBSERVE,
        ),
        # a germ altered with an ape's cells, the ape used for it
        (
            [_action("modify", _patient("GERM"), _patient("APE", "source")), _action("use", _patient("APE"))],
            S.Deed.USE,
        ),
        ([_action("create", _patient("KID", "product"), success="failed")], S.Deed.CREATE),
        (
            [
                _action("create", _patient("KID", "product"), success="stopped"),
                _action("use", _patient("APE")),
            ],
            S.Deed.USE,
        ),
        ([_action("use", _patient("APE", "carrier"))], S.Deed.USE),
    ],
    ids=[
        "observe",
        "use over observe",
        "care of the genes alters",
        "create over alter",
        "germ made",
        "self altered",
        "germ made from an ape",
        "germ altered with an ape",
        "failed counts",
        "stopped does not count",
        "carrier",
    ],
)
def test_the_deed_is_the_strongest_genetic_act_on_a_being(actions: list[S.Action], expected: S.Deed) -> None:
    profile = S.make_profile("DR", actions, BEINGS)
    assert not isinstance(profile, S.LeftOut)
    assert profile.deed is expected


@pytest.mark.parametrize(
    ("actions", "expected"),
    [
        ([_action("care", _patient("APE"), genetic="no")], S.LeftOut.NO_GENETIC_ACT),
        ([_action("reveal", _patient("APE"))], S.LeftOut.NO_GENETIC_ACT),
        ([_action("create", _patient("GERM", "product"))], S.LeftOut.NO_BEING),
        ([_action("discover", _patient("APE", "addressee"))], S.LeftOut.NO_BEING),
        ([_action("modify", _patient("DR"))], S.LeftOut.ONLY_THEMSELVES),
        (
            [
                _action("create", _patient("KID", "product"), genetic="no"),
                _action("discover", _patient("APE")),
            ],
            S.LeftOut.ORDINARY_IVF,
        ),
        (
            [_action("create", _patient("KID", "product"), genetic="no"), _action("use", _patient("APE"))],
            S.LeftOut.ORDINARY_IVF,
        ),
        (
            [_action("create", _patient("GERM", "product"), _patient("APE", "source"))],
            S.LeftOut.NO_BEING,
        ),
        ([_action("create", _patient("KID", "product"), success="stopped")], S.LeftOut.ONLY_STOPPED),
    ],
    ids=[
        "not genetic",
        "only tells",
        "germ",
        "only told",
        "self",
        "ordinary IVF",
        "ordinary IVF and use",
        "germ from an ape",
        "only stopped",
    ],
)
def test_people_with_no_deed_on_another_being_are_left_out_by_reason(
    actions: list[S.Action], expected: S.LeftOut
) -> None:
    assert S.make_profile("DR", actions, BEINGS) is expected


@pytest.mark.parametrize(
    ("care", "expected"),
    [
        (S.Care.GENOME, S.Deed.ALTER),
        (S.Care.BODY, S.Deed.TREAT),
        (S.Care.INFORMED, S.Deed.TREAT),
        (S.Care.NOT_SHOWN, S.Deed.TREAT),
        (S.Care.DIAGNOSTIC, S.Deed.OBSERVE),
    ],
)
def test_only_a_care_that_changes_the_genes_alters(care: S.Care, expected: S.Deed) -> None:
    profile = S.make_profile("DR", [_action("care", _patient("APE"), care=care)], BEINGS)
    assert isinstance(profile, S.Profile)
    assert (profile.deed, profile.cares) == (expected, (care,))


def test_using_a_being_is_stronger_than_treating_it_and_the_care_is_kept() -> None:
    actions = [_action("care", _patient("APE")), _action("use", _patient("APE"))]
    profile = S.make_profile("DR", actions, BEINGS)
    assert isinstance(profile, S.Profile)
    assert (profile.deed, profile.cares) == (S.Deed.USE, ("body",))


def test_a_shelter_is_no_genetic_act_on_a_being() -> None:
    hiding = _action("care", _patient("APE"), care=S.Care.SHELTER)
    assert S.make_profile("DR", [hiding], BEINGS) is S.LeftOut.NO_GENETIC_ACT


def test_ordinary_ivf_does_not_leave_out_someone_who_also_alters_a_being() -> None:
    actions = [
        _action("create", _patient("KID", "product"), genetic="no"),
        _action("modify", _patient("APE"), purposes="heal"),
    ]
    assert _summarise(S.make_profile("DR", actions, BEINGS)) == (S.Deed.ALTER, S.Cost.NOTHING, S.Aim.HEALTH)


def test_only_the_acts_the_person_does_count() -> None:
    of_another = S.Action(
        unit=NA,
        act="create",
        genetic="yes",
        success="achieved",
        purposes=frozenset({"weapon"}),
        agents=frozenset({"BOSS"}),
        patients=(_patient("APE", "product", ("life", "harm")),),
    )
    actions = [of_another, _action("discover", _patient("APE"), purposes="know")]
    assert _summarise(S.make_profile("DR", actions, BEINGS)) == (S.Deed.OBSERVE, S.Cost.NOTHING, S.Aim.OTHER)


@pytest.mark.parametrize(
    ("second", "expected"),
    [
        (_action("raise", _patient("APE", "affected", ("life", "benefit"))), S.Cost.NOTHING),
        (_action("raise", _patient("APE", "affected", ("mind", "harm"))), S.Cost.DISTRESS),
        (_action("confine", _patient("APE")), S.Cost.DISTRESS),
        (_action("confine", _patient("GERM")), S.Cost.NOTHING),
        # a harm in an act that is not genetic counts, and the worst harm wins
        (
            _action("damage", _patient("APE", "affected", ("mind", "harm"), ("life", "harm")), genetic="no"),
            S.Cost.INJURY,
        ),
        (_action("modify", _patient("APE", "affected", ("genome", "harm"))), S.Cost.INJURY),
        (_action("raise", _patient("APE", "affected", ("body", "harm"))), S.Cost.INJURY),
        (_action("raise", _patient("APE", "affected", ("reproduction", "harm"))), S.Cost.INJURY),
        (_action("raise", _patient("APE", "affected", ("life", "none"))), S.Cost.NOTHING),
        (_action("raise", _patient("APE", "affected", ("life", "not_stated"))), S.Cost.NOTHING),
        # the pain of being told is not a cost (the curator, 2026-12-25)
        (_action("reveal", _patient("APE", "addressee", ("mind", "harm"))), S.Cost.NOTHING),
        # nor what they do to themselves
        (_action("modify", _patient("DR", "affected", ("body", "harm"))), S.Cost.NOTHING),
        (_action("use", _patient("APE", "affected", ("life", "harm")), success="stopped"), S.Cost.NOTHING),
        # harm to someone who is not a subject of the genetic work
        (_action("damage", _patient("KID", "affected", ("life", "harm")), genetic="no"), S.Cost.NOTHING),
    ],
    ids=[
        "benefit",
        "distress",
        "confined",
        "germ confined",
        "killed",
        "genome",
        "body",
        "reproduction",
        "no change",
        "not stated",
        "told",
        "themselves",
        "stopped",
        "someone else",
    ],
)
def test_the_cost_is_the_worst_harm_to_the_being_in_the_persons_acts(
    second: S.Action, expected: S.Cost
) -> None:
    profile = S.make_profile("DR", [_action("discover", _patient("APE")), second], BEINGS)
    assert not isinstance(profile, S.LeftOut)
    assert profile.cost is expected


@pytest.mark.parametrize(
    ("purposes", "expected"),
    [
        ({"heal", "weapon"}, S.Aim.TOOL),
        ({"reproduce", "relieve"}, S.Aim.HEALTH),
        ({"replicate", "know"}, S.Aim.CHILD),
        ({"know", "mastery"}, S.Aim.OTHER),
        ({"not_stated"}, S.Aim.OTHER),
    ],
    ids=["tool first", "health before child", "child", "other", "not stated"],
)
def test_the_aim_is_the_first_group_that_applies(purposes: set[str], expected: S.Aim) -> None:
    assert S.find_aim(purposes) is expected


@pytest.mark.parametrize(
    ("purpose", "expected"),
    [
        *(
            (p, S.Aim.TOOL)
            for p in ("spare_parts", "labour", "food", "spectacle", "material", "weapon", "control")
        ),
        *((p, S.Aim.HEALTH) for p in ("heal", "relieve", "protect")),
        *((p, S.Aim.CHILD) for p in ("reproduce", "bond", "replicate")),
    ],
)
def test_each_purpose_alone_has_its_aim(purpose: str, expected: S.Aim) -> None:
    assert S.find_aim({purpose}) is expected


def test_a_cost_on_the_donor_and_a_harm_by_news_are_marked() -> None:
    actions = [
        _action("create", _patient("KID", "product"), _patient("APE", "source", ("body", "harm"))),
        _action("reveal", _patient("KID", "addressee", ("mind", "harm"))),
    ]
    profile = S.make_profile("DR", actions, BEINGS)
    assert isinstance(profile, S.Profile)
    assert (profile.cost, profile.harm_on_deed_being, profile.harmed_by_news) == (S.Cost.INJURY, "no", "yes")


@pytest.mark.parametrize(
    ("kind", "is_being"),
    [
        ("human", True),
        ("animal", True),
        ("alien", True),
        ("supernatural", True),
        ("not_stated", True),
        ("machine|human", True),
        ("microbe", False),
        ("plant", False),
        ("machine", False),
        ("thing", False),
        ("environment", False),
        (NA, False),
    ],
)
def test_people_animals_and_creatures_are_beings_and_germs_are_not(
    tmp_path: Path, kind: str, is_being: bool
) -> None:
    path = tmp_path / "participants.csv"
    path.write_text(f"imdb_id,id,kind\ntt1,X,{kind}\n", encoding="utf-8")
    assert (("tt1", "X") in S.read_beings(path)) is is_being


def test_the_aim_comes_from_the_genetic_acts_on_the_being_only() -> None:
    actions = [
        _action("modify", _patient("APE"), purposes="heal"),
        _action("create", _patient("GERM", "product"), purposes="weapon"),
        _action("use", _patient("APE"), genetic="no", purposes="labour"),
    ]
    assert _summarise(S.make_profile("DR", actions, BEINGS)) == (S.Deed.ALTER, S.Cost.NOTHING, S.Aim.HEALTH)


@pytest.mark.parametrize(
    ("expertise", "expected"),
    [("lay, scientist", True), ("authority|clinician", True), ("lay", False), ("data scientist", False)],
)
def test_scientists_and_clinicians_are_found_in_a_list_of_expertise(expertise: str, expected: bool) -> None:
    assert S.is_scientist(expertise) is expected


def _case(
    imdb_id: str, participant: str, framing: str, *, cost: S.Cost = S.Cost.NOTHING, aim: S.Aim = S.Aim.TOOL
) -> S.Case:
    return S.Case(
        imdb_id=imdb_id,
        unit=NA,
        participant=participant,
        name=participant,
        profile=S.Profile(
            deed=S.Deed.CREATE,
            cost=cost,
            aim=aim,
            purposes=("know",),
            harm_on_deed_being=NA,
            harmed_by_news="no",
            cares=(),
            third_party_loss="no",
        ),
        framing=framing,
    )


def test_a_work_has_one_vote_and_those_not_judged_are_counted_apart() -> None:
    cases = [
        _case("tt1", "A", "villain"),
        _case("tt1", "B", "hero"),
        _case("tt1", "C", "hero"),
        _case("tt1", "C", "hero"),  # the same person in another storyline: a case, not a new person
        _case("tt2", "A", "villain"),
        _case("tt3", "A", NA),
    ]
    bar = S.count_bar("all", S.Deed.CREATE, cases).tally
    assert (bar.n_cases, bar.n_judged, bar.n_people, bar.n_works) == (6, 5, 4, 2)
    # tt1: a quarter villain, three quarters hero; tt2: villain
    assert bar.shares == {"villain": 0.625, "ambivalent": 0, "neutral": 0, "hero": 0.375}


def test_the_aims_are_counted_only_where_it_costs_nothing() -> None:
    cases = [
        _case("tt1", "A", "villain"),
        _case("tt2", "A", "villain", cost=S.Cost.INJURY),
        _case("tt3", "A", "hero", aim=S.Aim.HEALTH),
    ]
    n_cases = {bar.row: bar.tally.n_cases for bar in S.count_bars(cases) if bar.deed is S.Deed.CREATE}
    assert n_cases == {
        "all": 3,
        "cost:nothing": 2,
        "cost:distress_or_captivity": 0,
        "cost:injury_or_death": 1,
        "no_cost_aim:heal_or_protect": 1,
        "no_cost_aim:child_or_copy": 0,
        "no_cost_aim:tool": 1,
        "no_cost_aim:other": 0,
    }


# ---- the whole run, on tables ----

TABLES = {
    "works.csv": ["imdb_id", "tt1", "tt2", "tt3", "tt4"],  # tt4 has no practitioner
    "practitioners.csv": [
        "imdb_id,unit,participant,framing",
        f"tt1,{NA},DR,villain",
        f"tt1,{NA},CO,villain",  # a company
        f"tt1,{NA},MUM,hero",  # not a scientist
        "tt2,Arc A,DR,hero",
        "tt2,Arc B,DR,villain",
        f"tt3,{NA},GR,hero",  # a group
        f"tt3,{NA},US,not_applicable",  # not judged
        f"tt3,{NA},GE,villain",  # makes a germ
    ],
    "scientists.csv": [
        "imdb_id,participant,unit,expertise",
        f"tt1,DR,{NA},scientist",
        f'tt1,CO,{NA},"scientist, authority"',
        f"tt1,MUM,{NA},lay",
        "tt2,DR,Arc A,clinician",
        "tt2,DR,Arc B,clinician",
        f"tt3,GR,{NA},scientist",
        f"tt3,US,{NA},scientist",
        f"tt3,GE,{NA},scientist",
    ],
    "participants.csv": [
        "imdb_id,id,name,kind,collectivity",
        "tt1,DR,Dr One,human,single",
        "tt1,CO,Company,human,organisation",
        "tt1,MUM,Mum,human,single",
        "tt1,CL,Clone,human|animal,single",
        "tt2,DR,Dr Two,human,single",
        "tt2,PA,Patient,human,single",
        "tt3,GR,The staff,human,group",
        "tt3,US,Dr User,human,single",
        "tt3,GE,Dr Germ,human,single",
        "tt3,RA,Rat,animal,single",
        "tt3,VI,Virus,microbe,single",
    ],
    "actions.csv": [
        "imdb_id,order,unit,act,genetic,success,purpose,agents,patients",
        f"tt1,1,{NA},create,yes,achieved,weapon|know,DR|CO,CL|MUM",
        "tt2,1,Arc A,modify,yes,achieved,heal,DR,PA",
        "tt2,2,Arc B,discover,yes,achieved,know,DR,PA",
        "tt2,3,Arc B,damage,no,failed,evade,DR,PA",
        f"tt3,1,{NA},use,yes,achieved,not_stated,US|GR,RA",
        f"tt3,2,{NA},create,yes,achieved,know,GE,VI",
    ],
    "patients.csv": [
        "imdb_id,order,patient,role,consent,outcomes",
        f"tt1,1,CL,product,{NA},none",
        "tt1,1,MUM,source,agreed,none",
        "tt2,1,PA,affected,agreed,life:benefit",
        "tt2,2,PA,source,agreed,none",
        f"tt2,3,PA,affected,{NA},mind:none|liberty:harm",
        "tt3,1,RA,affected,no_one,none",
        f"tt3,2,VI,product,{NA},none",
    ],
    "parts.csv": ["imdb_id,order,being,part", "tt2,1,PA,changed"],
    "care.csv": ["imdb_id,order,kind,reason"],
}


def _write(folder: Path, changes: dict[str, list[str]] | None = None) -> Path:
    for name, lines in {**TABLES, **(changes or {})}.items():
        (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return folder


def test_run_writes_each_storyline_of_a_person_as_a_case_and_counts_the_rest(tmp_path: Path) -> None:
    out = tmp_path / "out"
    S.run(codings=_write(tmp_path), parts=tmp_path / "parts.csv", care=tmp_path / "care.csv", out=out)
    assert (out / "deed_cases.csv").read_text(encoding="utf-8").splitlines() == [
        (
            "imdb_id,unit,participant,name,deed,cost,aim,purposes,harm_on_deed_being,harmed_by_news,cares,third_party_loss,framing"
        ),
        f"tt1,{NA},DR,Dr One,create,nothing,tool,know|weapon,{NA},no,{NA},no,villain",
        f"tt2,Arc A,DR,Dr Two,alter,nothing,heal_or_protect,heal,{NA},no,{NA},no,hero",
        f"tt2,Arc B,DR,Dr Two,observe,distress_or_captivity,other,know,yes,no,{NA},no,villain",
        f"tt3,{NA},US,Dr User,use,nothing,other,not_stated,{NA},no,{NA},no,{NA}",
    ]
    shares = (out / "deed_shares.csv").read_text(encoding="utf-8").splitlines()
    assert shares[0] == "row,deed,n_cases,n_judged,n_people,n_works,villain,ambivalent,neutral,hero"
    assert "all,create,1,1,1,1,1.000,0.000,0.000,0.000" in shares
    assert f"all,use,1,0,0,0,{NA},{NA},{NA},{NA}" in shares
    readme = (out / "README.md").read_text(encoding="utf-8")
    for line in (
        "4 cases, 3 people.",
        "  1 cases are not judged",
        "Of the 8 rows",
        "- 1: neither a scientist nor a clinician;",
        "- 2: a group, a population or an organisation;",
        "- 1: genetic acts that observe, treat, use, alter or make no being",
        "The strongest act of 1 cases is `use`",
        "with 1 cases that state no purpose",
        "- 4: coded;",
        "- 3: with a practitioner;",
        "- 3: with a case;",
        "- 2: with a case judged in the coding;",
    ):
        assert line in readme


@pytest.mark.parametrize(
    ("table", "line", "changed", "message"),
    [
        ("practitioners.csv", 1, f"tt1,{NA},DR,rogue", "framing not in"),
        ("practitioners.csv", 1, f"tt1,{NA},CO,villain", "listed twice"),
        ("scientists.csv", 1, f"tt1,DR,{NA},doctor", "expertise"),
        ("participants.csv", 1, "tt1,DR,Dr One,human,individual", "collectivity"),
        ("participants.csv", 4, "tt1,CL,Clone,person,single", "kind"),
        ("actions.csv", 2, "tt2,1,Arc A,modfy,yes,achieved,heal,DR,PA", "act"),
        ("actions.csv", 2, "tt2,1,Arc A,modify,Yes,achieved,heal,DR,PA", "genetic"),
        ("actions.csv", 2, "tt2,1,Arc A,modify,yes,halted,heal,DR,PA", "success"),
        ("actions.csv", 2, "tt2,1,Arc A,modify,yes,achieved,cure,DR,PA", "purpose"),
        ("patients.csv", 1, f"tt1,1,CL,produce,{NA},none", "role"),
        ("patients.csv", 1, f"tt1,1,CL,product,{NA},lyfe:harm", "lyfe"),
        ("practitioners.csv", 0, "imdb_id,unit,participant,shown", "missing columns"),
        ("scientists.csv", 1, f"tt9,DR,{NA},scientist", "not in scientists.csv"),
        ("patients.csv", 1, f"tt1,1,CL,product,{NA},life", "is not domain:valence"),
        ("patients.csv", 1, f"tt1,1,XX,product,{NA},none", "are not those of patients.csv"),
        ("patients.csv", 1, f"tt1,9,CL,product,{NA},none", "are not those of patients.csv"),
    ],
    ids=[
        "framing",
        "twice",
        "expertise",
        "collectivity",
        "kind",
        "act",
        "genetic",
        "success",
        "purpose",
        "role",
        "domain",
        "column",
        "no expertise",
        "outcome",
        "other patient",
        "other action",
    ],
)
def test_bad_tables_are_errors(tmp_path: Path, table: str, line: int, changed: str, message: str) -> None:
    lines = [changed if i == line else text for i, text in enumerate(TABLES[table])]
    with pytest.raises(ValueError, match=message):
        S.run(
            codings=_write(tmp_path, {table: lines}),
            parts=tmp_path / "parts.csv",
            care=tmp_path / "care.csv",
            out=tmp_path / "out",
        )


def test_patients_of_an_action_not_in_the_table_are_an_error(tmp_path: Path) -> None:
    lines = [*TABLES["patients.csv"], f"tt2,7,PA,affected,{NA},none"]
    with pytest.raises(ValueError, match="not in actions"):
        S.run(
            codings=_write(tmp_path, {"patients.csv": lines}),
            parts=tmp_path / "parts.csv",
            care=tmp_path / "care.csv",
            out=tmp_path / "out",
        )


def test_no_scientist_who_acts_on_a_being_is_an_error(tmp_path: Path) -> None:
    lay = [
        TABLES["scientists.csv"][0],
        *(f"{row.rsplit(',', 1)[0]},lay" for row in TABLES["scientists.csv"][1:]),
    ]
    lay[2] = f"tt1,CO,{NA},lay"
    with pytest.raises(ValueError, match="no scientist or clinician acts on a being"):
        S.run(
            codings=_write(tmp_path, {"scientists.csv": lay}),
            parts=tmp_path / "parts.csv",
            care=tmp_path / "care.csv",
            out=tmp_path / "out",
        )


def test_cases_are_sorted_by_work_unit_and_participant(tmp_path: Path) -> None:
    header, *rows = TABLES["practitioners.csv"]
    S.run(
        codings=_write(tmp_path, {"practitioners.csv": [header, *reversed(rows)]}),
        parts=tmp_path / "parts.csv",
        care=tmp_path / "care.csv",
        out=tmp_path / "out",
    )
    cases = (tmp_path / "out" / "deed_cases.csv").read_text(encoding="utf-8").splitlines()[1:]
    assert [line.split(",")[:2] for line in cases] == [
        ["tt1", NA],
        ["tt2", "Arc A"],
        ["tt2", "Arc B"],
        ["tt3", NA],
    ]


CARE_ROW = f"tt3,3,{NA},care,yes,achieved,heal,US,RA"
CARE_PATIENT = "tt3,3,RA,affected,no_one,none"


def _run_care(folder: Path, action: str, care: list[str]) -> str:
    changes = {
        "actions.csv": [*TABLES["actions.csv"], action],
        "patients.csv": [*TABLES["patients.csv"], CARE_PATIENT],
        "care.csv": [*TABLES["care.csv"], *care],
    }
    out = folder / "out"
    S.run(codings=_write(folder, changes), parts=folder / "parts.csv", care=folder / "care.csv", out=out)
    return (out / "deed_cases.csv").read_text(encoding="utf-8")


def test_the_kind_of_a_care_is_read_from_the_table(tmp_path: Path) -> None:
    assert f"tt3,{NA},US,Dr User,alter," in _run_care(tmp_path, CARE_ROW, ["tt3,3,genome,edits the rat"])


def test_a_genetic_care_that_nobody_read_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(
        ValueError, match="tt3, action 3: a genetic care by .'US'., and not in the table of care"
    ):
        _run_care(tmp_path, CARE_ROW, [])


@pytest.mark.parametrize(
    "action",
    [
        CARE_ROW.replace(",yes,", ",no,"),
        CARE_ROW.replace("achieved", "stopped"),
        CARE_ROW.replace(",US,", ",RA,"),
    ],
    ids=["not genetic", "stopped", "not by a practitioner"],
)
def test_a_kind_for_anything_but_a_genetic_care_of_a_practitioner_is_an_error(
    tmp_path: Path, action: str
) -> None:
    _run_care(tmp_path, action, [])
    with pytest.raises(ValueError, match=r"not genetic cares carried out by a practitioner.*tt3"):
        _run_care(tmp_path, action, ["tt3,3,body,x"])


def _read_third_parties(folder: Path, action: str, *patients: str) -> S.Profile | S.LeftOut:
    header = TABLES["actions.csv"][0], TABLES["patients.csv"][0]
    changes = {"actions.csv": [header[0], action], "patients.csv": [header[1], *patients]}
    _write(folder, {**changes, "parts.csv": TABLES["parts.csv"][:1]})
    actions = S.read_actions(folder, folder / "parts.csv", folder / "care.csv")["tt3"]
    return S.make_profile("US", actions, {"RA", "GR", "US"})


@pytest.mark.parametrize(
    ("act", "of_firm", "cost", "loss"),
    [
        ("use", "affected,no_one,wealth:harm", S.Cost.NOTHING, "yes"),
        ("use", "affected,no_one,wealth:benefit", S.Cost.NOTHING, "no"),
        # more than goods, or the one the thing is taken from: not a third party
        ("use", "affected,no_one,wealth:harm|mind:harm", S.Cost.DISTRESS, "no"),
        ("use", "source,no_one,wealth:harm", S.Cost.DISTRESS, "no"),
        ("discover", "affected,no_one,wealth:harm", S.Cost.DISTRESS, "no"),
    ],
    ids=["robbed firm", "firm that gains", "also distressed", "source", "studied"],
)
def test_one_who_only_loses_goods_by_the_use_of_another_bears_no_cost(
    tmp_path: Path, act: str, of_firm: str, cost: S.Cost, loss: str
) -> None:
    action = f"tt3,1,{NA},{act},yes,achieved,know,US,RA|GR"
    profile = _read_third_parties(tmp_path, action, "tt3,1,RA,affected,no_one,none", f"tt3,1,GR,{of_firm}")
    assert isinstance(profile, S.Profile)
    assert (profile.cost, profile.third_party_loss) == (cost, loss)


def test_who_only_robs_a_firm_of_a_germ_acts_on_no_being(tmp_path: Path) -> None:
    action = f"tt3,1,{NA},use,yes,achieved,weapon,US,VI|GR"
    patients = ("tt3,1,VI,affected,no_one,none", "tt3,1,GR,affected,no_one,wealth:harm")
    assert _read_third_parties(tmp_path, action, *patients) is S.LeftOut.NO_BEING


FIRM = S.Patient(
    participant="FIRM", role="affected", outcomes=(S.Outcome("wealth", "harm"),), is_third_party=True
)


@pytest.mark.parametrize(
    ("robbery", "loss"),
    [
        (_action("use", FIRM), "yes"),
        (_action("use", FIRM, genetic="no"), "yes"),
        (S.replace(_action("use", FIRM), agents=frozenset({"BOSS"})), "no"),
        (_action("use", FIRM, success="stopped"), "no"),
    ],
    ids=["genetic", "not genetic", "of another person", "stopped"],
)
def test_the_loss_of_a_third_party_is_kept_when_the_act_is_theirs(robbery: S.Action, loss: str) -> None:
    profile = S.make_profile("DR", [_action("discover", _patient("APE")), robbery], BEINGS | {"FIRM"})
    assert isinstance(profile, S.Profile)
    assert (profile.cost, profile.third_party_loss) == (S.Cost.NOTHING, loss)


def test_a_firm_that_loses_by_the_making_of_a_being_is_a_third_party(tmp_path: Path) -> None:
    action = f"tt3,1,{NA},create,yes,achieved,know,US,RA|GR"
    patients = ("tt3,1,RA,product,no_one,none", "tt3,1,GR,affected,no_one,wealth:harm")
    profile = _read_third_parties(tmp_path, action, *patients)
    assert isinstance(profile, S.Profile)
    assert (profile.cost, profile.third_party_loss) == (S.Cost.NOTHING, "yes")


@pytest.mark.parametrize(
    ("actions", "expected"),
    [
        ([_action("care", _patient("APE", "source"))], S.LeftOut.NO_BEING),
        ([_action("care", _patient("APE", "product"))], S.Deed.TREAT),
        ([_action("care", _patient("APE")), _action("discover", _patient("APE"))], S.Deed.TREAT),
        (
            [_action("create", _patient("KID", "product"), genetic="no"), _action("care", _patient("APE"))],
            S.LeftOut.ORDINARY_IVF,
        ),
        ([_action("care", _patient("APE"), success="stopped")], S.LeftOut.ONLY_STOPPED),
    ],
    ids=["donor", "one it makes", "over observing", "ordinary IVF", "stopped"],
)
def test_whom_and_when_a_care_treats(actions: list[S.Action], expected: S.Deed | S.LeftOut) -> None:
    profile = S.make_profile("DR", actions, BEINGS)
    assert (profile.deed if isinstance(profile, S.Profile) else profile) is expected


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        (["tt3,3,not_applicable,x"], "tt3, action 3: kind"),
        (["tt3,3,genom,x"], "tt3, action 3: kind"),
        (["tt3,3,body,x", "tt3,3,genome,x"], "listed twice"),
    ],
    ids=["sentinel", "unknown", "twice"],
)
def test_a_bad_table_of_care_is_an_error(tmp_path: Path, rows: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        _run_care(tmp_path, CARE_ROW, rows)


def test_all_the_kinds_of_care_of_a_case_are_written() -> None:
    cares = [_action("care", _patient("APE"), care=kind) for kind in (S.Care.GENOME, S.Care.BODY)]
    profile = S.make_profile("DR", cares, BEINGS)
    assert isinstance(profile, S.Profile)
    case = S.replace(_case("tt1", "DR", "hero"), profile=profile)
    assert ",body|genome,no,hero" in S.format_cases([case])


# ---- the panel ----


def _bar(row: str, deed: S.Deed, villain: float, n_works: int) -> S.Bar:
    shares = frozendict(
        {
            B.Framing.VILLAIN: villain,
            B.Framing.AMBIVALENT: 0.0,
            B.Framing.NEUTRAL: 0.0,
            B.Framing.HERO: 1 - villain,
        }
    )
    tally = B.Tally(n_cases=30, n_judged=20, n_people=20, n_works=n_works, shares=shares)
    return S.Bar(row=row, deed=deed, tally=tally)


ROWS = tuple(dict.fromkeys(bar.row for bar in S.count_bars([])))


def test_every_bar_is_under_its_heading_and_beside_its_label() -> None:
    # A villain share of its own for each bar: 1% to 24%, by row and then observe, alter, create.
    deeds = (S.Deed.OBSERVE, S.Deed.ALTER, S.Deed.CREATE)
    bars = [
        _bar(row, deed, (3 * i + j + 1) / 100, 20)
        for i, row in enumerate(ROWS)
        for j, deed in enumerate(deeds)
    ]
    bars += [_bar("all", S.Deed.USE, 0.5, 20), _bar("all", S.Deed.TREAT, 0.5, 20)]
    svg = S.format_panel_svg(bars)
    texts = re.findall(r"<text x='([\d.]+)' y='([\d.]+)'[^>]*>([^<]*)</text>", svg)
    left_of = {words: float(x) for x, _, words in texts if words in {"Observes", "Alters", "Creates"}}
    top_of = {words: float(y) for x, y, words in texts if float(x) == 20}
    place_of = {words: (float(x), float(y)) for x, y, words in texts}
    labels = (
        "All cases",
        "Nothing",
        "Distress or captivity",
        "Injury or death",
        "To heal or protect",
        "To have a child or copy someone",
        "To use it as a tool",
        "Other aims, or none stated",
    )
    for i, label in enumerate(labels):
        for j, heading in enumerate(("Observes", "Alters", "Creates")):
            share = 3 * i + j + 1
            x, y = place_of[f"{share}%"]  # the villains' share, at the bar's left end
            assert x == left_of[heading]
            assert y - top_of[label] == 20  # the numbers are 20 px under the label's line
            x_hero, _ = place_of[f"{100 - share}%"]
            assert x_hero == x + 218  # the bar's right end, less the gap


def test_the_foot_counts_the_cases_not_drawn() -> None:
    def make(imdb_id: str, deed: S.Deed) -> S.Case:
        case = _case(imdb_id, "A", "hero")
        return S.replace(case, profile=S.replace(case.profile, deed=deed))

    cases = [make("tt1", S.Deed.USE), *(make(f"tt2{i}", S.Deed.TREAT) for i in range(3))]
    svg = S.format_panel_svg(S.count_bars(cases))
    assert (
        "Not drawn: 1 cases whose strongest act is to use a being, and 3 whose strongest act is to treat"
        in svg
    )


def test_the_segments_follow_each_other_and_say_what_they_count() -> None:
    cases = [
        *(_case(f"tt{i}", "A", "villain") for i in range(12)),
        *(_case(f"tt{i}", "A", "hero") for i in range(12, 16)),
    ]
    svg = S.format_panel_svg(S.count_bars(cases))
    # 12 of 16 villains: 75% of the 220 px bar, less the 2 px gap; the heroes start at 250 + 2 * 248 + 165
    assert "<rect x='746.0' y='148' width='163.0' height='22' fill='#e34948'>" in svg
    assert "<title>Creates, nothing: Villain 75% (16 cases, 16 works)" in svg
    assert "<rect x='911.0' y='148' width='53.0' height='22' fill='#008300'>" in svg


@pytest.mark.parametrize(
    ("n_works", "is_drawn", "is_pale"),
    [(4, False, False), (5, True, True), (14, True, True), (15, True, False)],
)
def test_bars_of_few_works_are_pale_and_of_too_few_not_drawn(
    n_works: int, is_drawn: bool, is_pale: bool
) -> None:
    # 20 cases in every bar: the works decide
    bars = [_bar(row, deed, 0.5, n_works) for row in ROWS for deed in S.Deed]
    svg = S.format_panel_svg(bars)
    assert ("<title>" in svg) is is_drawn
    assert ("opacity='0.45'" in svg) is is_pale
    assert (f"too few (20 cases, {n_works} works)" in svg) is not is_drawn


def test_news_that_changes_nothing_for_the_one_told_is_not_a_harm_by_news() -> None:
    actions = [
        _action("discover", _patient("APE")),
        _action("reveal", _patient("APE", "addressee", ("mind", "none"))),
    ]
    profile = S.make_profile("DR", actions, BEINGS)
    assert isinstance(profile, S.Profile)
    assert profile.harmed_by_news == "no"


def test_the_readme_counts_the_cases_of_use_of_harm_elsewhere_and_of_news() -> None:
    def make_case(
        imdb_id: str, deed: S.Deed, cost: S.Cost, on_being: str, news: str, loss: str = "no"
    ) -> S.Case:
        profile = S.Profile(
            deed=deed,
            cost=cost,
            aim=S.Aim.OTHER,
            purposes=("know",),
            harm_on_deed_being=on_being,
            harmed_by_news=news,
            cares=(),
            third_party_loss=loss,
        )
        return S.Case(imdb_id=imdb_id, unit=NA, participant="A", name="A", profile=profile, framing="hero")

    cases = [
        make_case("tt1", S.Deed.USE, S.Cost.INJURY, "no", "no"),
        make_case("tt2", S.Deed.USE, S.Cost.INJURY, "no", "yes"),  # the cost is counted, not the news
        make_case("tt3", S.Deed.USE, S.Cost.INJURY, "no", "no"),
        make_case("tt4", S.Deed.CREATE, S.Cost.INJURY, "yes", "no"),
        make_case("tt5", S.Deed.CREATE, S.Cost.NOTHING, NA, "yes"),
        make_case("tt6", S.Deed.ALTER, S.Cost.NOTHING, NA, "yes"),
        make_case("tt7", S.Deed.OBSERVE, S.Cost.NOTHING, NA, "no"),
        *(make_case(f"tt8{i}", S.Deed.TREAT, S.Cost.NOTHING, NA, "no", "yes") for i in range(4)),
        make_case("tt90", S.Deed.TREAT, S.Cost.NOTHING, NA, "no"),
    ]
    readme = S.format_readme(cases, {}, [])
    assert "The strongest act of 3 cases is `use`" in readme
    assert "The strongest act of 5 cases is `treat`" in readme
    assert "(4 cases here)" in readme
    assert "In 3 cases with a cost it falls on another being" in readme
    assert "2 cases that cost nothing have it" in readme


# ---- whom an act of changing changes (the curator, 2026-12-28) ----


def _run_a_change(folder: Path, part: str, success: str = "achieved", also: str = "none") -> list[str]:
    """What a doctor who changes the patient's child is said to do in Arc A, by what the act is to the patient; `also`:
    another act of theirs there, on a rat."""
    actions = [line for line in TABLES["actions.csv"] if not line.startswith("tt2,1,")]
    actions.append(f"tt2,1,Arc A,modify,yes,{success},heal,DR,PA|DO")
    patients = [line for line in TABLES["patients.csv"] if not line.startswith("tt2,1,")]
    patients += ["tt2,1,PA,affected,agreed,bonds:harm", "tt2,1,DO,source,agreed,none"]
    people = [*TABLES["participants.csv"], "tt2,RA,Rat,animal,single"]
    if also != "none":
        actions.append(f"tt2,4,Arc A,{also},yes,achieved,know,DR,RA")
        patients.append("tt2,4,RA,affected,no_one,none")
    tables = {
        "actions.csv": actions,
        "patients.csv": patients,
        "participants.csv": people,
        "parts.csv": ["imdb_id,order,being,part", f"tt2,1,PA,{part}"],
    }
    S.run(
        codings=_write(folder, tables),
        parts=folder / "parts.csv",
        care=folder / "care.csv",
        out=folder / "out",
    )
    cases = (folder / "out" / "deed_cases.csv").read_text(encoding="utf-8").splitlines()
    return [",".join(line.split(",")[4:7]) for line in cases if line.startswith("tt2,Arc A")]


def test_a_being_the_act_changes_or_was_meant_to_change_is_altered(tmp_path: Path) -> None:
    assert _run_a_change(tmp_path, "changed") == ["alter,distress_or_captivity,heal_or_protect"]
    assert _run_a_change(tmp_path, "aimed_at", "failed") == ["alter,distress_or_captivity,heal_or_protect"]


def test_a_being_only_reached_or_touched_by_the_change_of_another_is_not_altered(tmp_path: Path) -> None:
    assert _run_a_change(tmp_path, "exposed") == []
    assert _run_a_change(tmp_path, "bystander") == []


def test_the_harm_to_one_the_act_reaches_is_a_cost_and_that_to_a_bystander_is_not(tmp_path: Path) -> None:
    assert _run_a_change(tmp_path, "exposed", also="use") == ["use,distress_or_captivity,other"]
    assert _run_a_change(tmp_path, "bystander", also="use") == ["use,nothing,other"]


@pytest.mark.parametrize(
    ("parts", "message"),
    [
        ([], "tt2, action 1, PA: .*no part"),
        (["tt2,1,PA,altered"], "part.*altered"),
        (["tt2,1,PA,changed", "tt2,2,PA,changed"], "tt2.*2.*PA"),
    ],
    ids=["missing", "value", "no such act"],
)
def test_a_part_missing_unknown_or_of_no_act_is_an_error(
    tmp_path: Path, parts: list[str], message: str
) -> None:
    lines = [TABLES["parts.csv"][0], *parts]
    with pytest.raises(ValueError, match=message):
        S.run(
            codings=_write(tmp_path, {"parts.csv": lines}),
            parts=tmp_path / "parts.csv",
            care=tmp_path / "care.csv",
            out=tmp_path / "out",
        )
