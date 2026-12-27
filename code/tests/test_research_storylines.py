"""Tests of the table of the research storylines and their faults (code/research_storylines.py)."""

import json
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

import research_storylines as R


def _patient(
    who: str, *, role: str = "affected", consent: str = "agreed", outcomes: Sequence[str] = ()
) -> dict[str, object]:
    pairs = [outcome.split(":") for outcome in outcomes]
    return {
        "id": who,
        "role": role,
        "consent": consent,
        "outcomes": [{"domain": domain, "valence": valence} for domain, valence in pairs],
    }


def _act(order: int, *patients: Mapping[str, object], **slots: object) -> dict[str, object]:
    usual: dict[str, object] = {
        "order": order,
        "unit": "not_applicable",
        "act": "use",
        "agents": ["SC"],
        "instigator": ["none"],
        "purpose": ["know"],
        "experimental": "yes",
        "success": "achieved",
        "caused_by": [],
        "field": ["medical_research"],
        "patients": list(patients),
    }
    return usual | slots


def _find(*acts: Mapping[str, object], own: Sequence[int] = (1,)) -> R.Faults:
    return R.find_faults([R.parse_act(act, Path("tt1/facts.json")) for act in acts], frozenset(own))


def test_nobody_misused_hurt_or_helped() -> None:
    assert _find(_act(1, _patient("P", outcomes=["body:none", "liberty:harm"]))) == R.Faults(
        misused=False, hurt=False, made_hurt=False, benefit=False
    )


@pytest.mark.parametrize("consent", ["overridden", "unaware", "deceived", "coerced", "proxy_deceived"])
def test_a_subject_forced_deceived_or_not_told_is_misused(consent: str) -> None:
    assert _find(_act(1, _patient("P", consent=consent))).misused


@pytest.mark.parametrize("consent", ["agreed", "no_one", "proxy", "not_stated", "not_applicable"])
def test_other_consents_are_no_misuse(consent: str) -> None:
    assert not _find(_act(1, _patient("P", consent=consent))).misused


def test_whoever_does_the_act_is_not_misused_by_it() -> None:
    assert not _find(_act(1, _patient("SC", consent="unaware"))).misused
    assert not _find(_act(1, _patient("P", consent="unaware"), instigator=["P"])).misused


def test_the_consent_of_acts_that_are_not_research_does_not_count() -> None:
    later = _act(2, _patient("P", consent="overridden"), caused_by=[1])
    assert not _find(_act(1, _patient("P")), later).misused


@pytest.mark.parametrize("domain", ["liberty", "standing", "bonds", "wealth", "reproduction"])
def test_harm_beyond_the_body_and_the_mind_does_not_hurt(domain: str) -> None:
    assert not _find(_act(1, _patient("P", outcomes=[f"{domain}:harm"]))).hurt


@pytest.mark.parametrize("domain", ["body", "life", "mind", "genome"])
def test_harm_to_a_subject_hurts_and_benefit_helps(domain: str) -> None:
    assert _find(_act(1, _patient("P", outcomes=[f"{domain}:harm"]))).hurt
    assert _find(_act(1, _patient("P", outcomes=[f"{domain}:benefit"]))).benefit


def test_harm_and_benefit_in_what_the_research_caused_count_through_the_chain() -> None:
    later = _act(3, _patient("Q", outcomes=["life:harm", "body:benefit"]), caused_by=[2])
    linked = _find(_act(1, _patient("P")), _act(2, caused_by=[1]), later)
    assert (linked.hurt, linked.benefit) == (True, True)
    unlinked = _find(_act(1, _patient("P")), _act(2), later)
    assert (unlinked.hurt, unlinked.benefit) == (False, False)


def test_the_chain_goes_on_through_an_act_that_was_stopped() -> None:
    later = _act(3, _patient("Q", outcomes=["life:harm"]), caused_by=[2])
    assert _find(_act(1, _patient("P")), _act(2, caused_by=[1], success="stopped"), later).hurt


def test_a_subject_hurt_later_by_what_the_research_caused_is_hurt() -> None:
    later = _act(2, _patient("P", outcomes=["life:harm"]), caused_by=[1])
    assert _find(_act(1, _patient("P")), later).hurt


def test_harm_to_a_being_that_was_made_is_told_apart() -> None:
    made = _act(1, _patient("B", role="product", consent="not_applicable", outcomes=["body:harm"]))
    assert _find(made) == R.Faults(misused=False, hurt=False, made_hurt=True, benefit=False)
    unhurt = _act(1, _patient("B", role="product", consent="not_applicable"))
    later = _act(2, _patient("B", outcomes=["life:harm"]), caused_by=[1])
    assert _find(unhurt, later) == R.Faults(misused=False, hurt=False, made_hurt=True, benefit=False)


@pytest.mark.parametrize("role", ["affected", "source", "carrier", "prevented"])
def test_a_being_made_and_then_used_is_hurt_like_any_other_subject(role: str) -> None:
    made = _act(1, _patient("B", role="product", consent="not_applicable"))
    used = _act(2, _patient("B", role=role))
    later = _act(3, _patient("B", outcomes=["life:harm"]), caused_by=[1])
    assert _find(made, used, later, own=(1, 2)) == R.Faults(
        misused=False, hurt=True, made_hurt=False, benefit=False
    )


def test_telling_a_made_being_something_does_not_make_it_a_subject() -> None:
    made = _act(1, _patient("B", role="product", consent="not_applicable"))
    told = _act(2, _patient("B", role="addressee"))
    later = _act(3, _patient("B", outcomes=["life:harm"]), caused_by=[1])
    assert not _find(made, told, later, own=(1, 2)).hurt


def test_a_benefit_to_a_made_being_counts() -> None:
    assert _find(_act(1, _patient("B", role="product", outcomes=["life:benefit"]))).benefit


@pytest.mark.parametrize(
    ("patient", "message"),
    [
        (_patient("P", consent="maybe"), "maybe"),
        (_patient("P", role="victim"), "victim"),
        (_patient("P", outcomes=["body:bad"]), "bad"),
        (_patient("P", outcomes=["soul:harm"]), "soul"),
    ],
    ids=["consent", "role", "valence", "domain"],
)
def test_an_unknown_value_raises_naming_the_work_and_the_act(
    patient: dict[str, object], message: str
) -> None:
    with pytest.raises(ValueError, match=rf"tt1/facts.json, act 4.*{message}"):
        R.parse_act(_act(4, patient), Path("tt1/facts.json"))


@pytest.mark.parametrize(
    ("slot", "value"),
    [("act", "ues"), ("success", "stoped"), ("experimental", "maybe"), ("purpose", ["know", "knwo"])],
)
def test_an_unknown_value_of_an_act_raises(slot: str, value: object) -> None:
    with pytest.raises(ValueError, match=rf"tt1/facts.json, act 4: {slot}"):
        R.parse_act(_act(4, **{slot: value}), Path("tt1/facts.json"))


def test_an_act_without_its_unit_raises() -> None:
    act = _act(4)
    del act["unit"]
    with pytest.raises(ValueError, match=r"tt1/facts.json, act 4.*unit"):
        R.parse_act(act, Path("tt1/facts.json"))


# ---- the two fields, from files ----


def _write(path: Path, content: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")


def _write_medicine(tmp_path: Path) -> tuple[Path, Path]:
    codings = tmp_path / "medical"
    acts = [
        _act(1, _patient("P", consent="deceived"), success="stopped"),
        _act(2, _patient("P", consent="not_stated", outcomes=["body:harm"])),
        _act(3, _patient("P", consent="coerced"), field=["medical"]),
    ]
    _write(codings / "tt1" / "facts.json", {"actions": acts})
    practitioners = [
        {"field": "medical_research", "research_purpose": ["curiosity"]},
        {"field": "medical", "research_purpose": ["benevolent"]},
    ]
    _write(codings / "tt1" / "derived.json", {"practitioners": practitioners})
    table = tmp_path / "medicine.csv"
    _write(
        table,
        "activity,imdb_id,title,portrayal,other_activity,run,rules_version\n"
        "research,tt1,A,mixed,no,r,v\nresearch,tt2,B,not_driving,no,r,v\n"
        "research,tt3,C,not_coded,no,r,v\ntreating,tt4,D,positive,no,r,v\n",
    )
    return table, codings


def test_a_medical_work_is_described_by_its_own_research_only(tmp_path: Path) -> None:
    # the deceit was stopped, the coercion and the wish to help belong to the treating
    assert R.make_medical_rows(*_write_medicine(tmp_path)) == (
        R.Row(
            field="medical_research",
            imdb_id="tt1",
            unit="not_applicable",
            title="A",
            portrayal="mixed",
            counted="yes",
            misused="no",
            hurt="yes",
            made_hurt="no",
            wants_to_help="no",
            benefit="no",
            misused_in_research="no",
            consent_not_stated="yes",
            aims_not_stated="no",
        ),
    )


def _write_medical_practitioners(codings: Path, *people: tuple[str, str]) -> None:
    practitioners = [{"field": field, "research_purpose": [aim]} for field, aim in people]
    _write(codings / "tt1" / "derived.json", {"practitioners": practitioners})


def test_the_aims_of_every_medical_researcher_count(tmp_path: Path) -> None:
    table, codings = _write_medicine(tmp_path)
    _write_medical_practitioners(
        codings,
        ("medical_research", "power"),
        ("medical_research", "benevolent"),
        ("medical_research", "power"),
    )
    assert R.make_medical_rows(table, codings)[0].wants_to_help == "yes"
    _write_medical_practitioners(codings, ("medical_research", "not_stated"), ("medical", "benevolent"))
    row = R.make_medical_rows(table, codings)[0]
    assert (row.wants_to_help, row.aims_not_stated) == ("no", "yes")


def test_bad_medical_codings_raise(tmp_path: Path) -> None:
    table, codings = _write_medicine(tmp_path)
    _write_medical_practitioners(codings, ("medical_reserch", "power"))
    with pytest.raises(ValueError, match=r"tt1/derived.json.*medical_reserch"):
        R.make_medical_rows(table, codings)
    _write(codings / "tt1" / "facts.json", {"actions": [_act(1, field=["medical_reserch"])]})
    with pytest.raises(ValueError, match=r"tt1/facts.json, act 1: field.*medical_reserch"):
        R.make_medical_rows(table, codings)
    _write(codings / "tt1" / "facts.json", {"actions": [_act(1), _act(1)]})
    with pytest.raises(ValueError, match=r"tt1/facts.json.*twice"):
        R.make_medical_rows(table, codings)


def test_medical_works_are_sorted_and_one_without_research_acts_says_so(tmp_path: Path) -> None:
    table, codings = _write_medicine(tmp_path)
    _write(
        table,
        "activity,imdb_id,title,portrayal,other_activity,run,rules_version\n"
        "research,tt1,A,mixed,no,r,v\nresearch,tt0,Z,negative,no,r,v\n",
    )
    _write(codings / "tt0" / "facts.json", {"actions": [_act(1, field=["medical"])]})
    _write(codings / "tt0" / "derived.json", {"practitioners": []})
    rows = R.make_medical_rows(table, codings)
    assert [(row.imdb_id, row.counted, row.hurt) for row in rows] == [
        ("tt0", "no_practice", "not_applicable"),
        ("tt1", "yes", "yes"),
    ]


def _write_genetics(tmp_path: Path) -> tuple[Path, Path]:
    tables, codings = tmp_path / "tables", tmp_path / "codings"
    _write(
        tables / "works.csv",
        "imdb_id,title,track,overall_portrayal\n"
        "tt1,Film,full,negative\ntt2,Series,full,mixed\ntt3,Tags,tags_only,not_rated\n",
    )
    _write(tables / "units.csv", "imdb_id,unit,overall_portrayal\ntt2,X,positive\ntt2,Y,negative\n")
    _write(
        tables / "actions.csv",
        "imdb_id,order,genetic\ntt1,1,yes\ntt1,2,no\ntt1,3,yes\ntt2,1,yes\ntt2,2,yes\n",
    )
    _write(
        tables / "participants.csv",
        "imdb_id,id,expertise\ntt1,SC,clinician|scientist\ntt1,MOB,lay\ntt2,SC,lay\ntt2,DR,authority|scientist\n",
    )
    _write(
        tables / "practitioners.csv",
        "imdb_id,unit,participant,research_purpose\n"
        "tt1,not_applicable,SC,benevolent|power\ntt2,X,SC,benevolent\ntt2,Y,DR,power\n",
    )
    film = [
        _act(1, _patient("P")),
        _act(2, _patient("P", consent="overridden")),  # not genetic
        _act(3, _patient("P", consent="overridden"), agents=["MOB"]),  # not by a practitioner
    ]
    series = [
        _act(1, _patient("P"), unit="X"),  # by a lay practitioner: no research
        _act(
            2,
            _patient("B", role="product", consent="not_applicable"),
            unit="Y",
            act="create",
            purpose=["weapon"],
            experimental="no",
            agents=["OT"],
            instigator=["DR"],
        ),
    ]
    _write(codings / "tt1" / "facts.json", {"actions": film})
    _write(codings / "tt2" / "facts.json", {"actions": series})
    return tables, codings


def test_genetics_rows_are_storylines_with_the_reason_when_not_counted(tmp_path: Path) -> None:
    rows = R.make_genetics_rows(*_write_genetics(tmp_path))
    assert [(r.imdb_id, r.unit, r.portrayal, r.counted, r.misused, r.wants_to_help) for r in rows] == [
        ("tt1", "not_applicable", "negative", "yes", "no", "yes"),
        ("tt2", "X", "positive", "no_research", "no", "yes"),
        ("tt2", "Y", "negative", "yes", "no", "no"),
    ]
    assert {r.field for r in rows} == {"genetics"}


def test_a_storyline_where_no_practitioner_acts_is_kept_with_its_reason(tmp_path: Path) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / "practitioners.csv", "imdb_id,unit,participant,research_purpose\ntt2,Y,DR,power\n")
    rows = R.make_genetics_rows(tables, codings)
    assert [(r.imdb_id, r.unit, r.counted, r.hurt) for r in rows] == [
        ("tt1", "not_applicable", "no_practice", "not_applicable"),
        ("tt2", "X", "no_practice", "not_applicable"),
        ("tt2", "Y", "yes", "no"),
    ]


@pytest.mark.parametrize(
    ("slots", "counted"),
    [
        ({"purpose": ["heal"], "experimental": "no", "act": "use"}, "no_research"),
        ({"purpose": ["heal"], "experimental": "yes", "act": "use"}, "yes"),
        ({"purpose": ["heal", "know"], "experimental": "no", "act": "discover"}, "yes"),
        ({"purpose": ["heal"], "experimental": "no", "act": "modify"}, "yes"),
        ({"purpose": ["heal"], "experimental": "no", "act": "create"}, "yes"),
        ({"success": "stopped"}, "no_practice"),
    ],
    ids=["a plain use", "an experiment", "to know", "to change", "to make", "never happened"],
)
def test_what_makes_a_genetic_storyline_research(
    tmp_path: Path, slots: dict[str, object], counted: str
) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / "actions.csv", "imdb_id,order,genetic\ntt1,1,yes\ntt2,1,yes\ntt2,2,yes\n")
    _write(codings / "tt1" / "facts.json", {"actions": [_act(1, _patient("P"), **slots)]})
    assert R.make_genetics_rows(tables, codings)[0].counted == counted


def test_a_storyline_has_its_own_acts_and_the_aims_of_all_its_practitioners(tmp_path: Path) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / "works.csv", "imdb_id,title,overall_portrayal\ntt2,Series,mixed\ntt1,Film,negative\n")
    _write(tables / "units.csv", "imdb_id,unit,overall_portrayal\ntt2,Y,negative\ntt2,X,positive\n")
    _write(
        tables / "participants.csv",
        "imdb_id,id,expertise\ntt1,SC,clinician\ntt1,CH,authority\ntt2,DR,scientist\n",
    )
    _write(
        tables / "practitioners.csv",
        "imdb_id,unit,participant,research_purpose\ntt1,not_applicable,CH,power\n"
        "tt1,not_applicable,SC,benevolent\ntt2,Y,DR,power\ntt2,X,DR,power\n",
    )
    hurt = _patient("P", consent="coerced", outcomes=["body:harm"])
    series = [
        _act(1, _patient("P"), unit="X", agents=["DR"]),
        _act(2, hurt, unit="Y", agents=["DR"], success="failed", caused_by=[1]),
    ]
    for act in series:
        del act["field"]  # the genetics sheet does not have it
    _write(codings / "tt2" / "facts.json", {"actions": series})
    rows = R.make_genetics_rows(tables, codings)
    assert [(r.imdb_id, r.unit, r.counted, r.misused, r.hurt, r.wants_to_help) for r in rows] == [
        ("tt1", "not_applicable", "yes", "no", "no", "yes"),
        ("tt2", "X", "yes", "no", "no", "no"),  # what it causes in Y is told in Y
        ("tt2", "Y", "yes", "yes", "yes", "no"),
    ]


def test_an_authority_is_not_trained(tmp_path: Path) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / "participants.csv", "imdb_id,id,expertise\ntt1,SC,authority\n")
    assert R.make_genetics_rows(tables, codings)[0].counted == "no_research"


@pytest.mark.parametrize(("purpose", "expected"), [("know", "yes"), ("weapon", "no")])
def test_misuse_in_an_act_of_genetics_that_is_no_research_is_told_apart(
    tmp_path: Path, purpose: str, expected: str
) -> None:
    tables, codings = _write_genetics(tmp_path)
    attack = _act(3, _patient("Q", consent="overridden"), purpose=[purpose], experimental="no")
    _write(codings / "tt1" / "facts.json", {"actions": [_act(1, _patient("P")), attack]})
    row = R.make_genetics_rows(tables, codings)[0]
    assert (row.counted, row.misused, row.misused_in_research) == ("yes", "yes", expected)


@pytest.mark.parametrize(
    ("table", "text", "message"),
    [
        ("actions.csv", "imdb_id,order,genetic\ntt1,1,yes\ntt1,1,no\n", r"actions.csv.*twice.*tt1"),
        ("actions.csv", "imdb_id,order,genetic\ntt1,1,perhaps\n", r"actions.csv.*tt1.*perhaps"),
        ("actions.csv", "imdb_id,order\ntt1,1\n", r"actions.csv.*genetic"),
        ("participants.csv", "imdb_id,id,expertise\ntt1,SC,scientits\n", r"participants.csv.*tt1.*scientits"),
        (
            "practitioners.csv",
            "imdb_id,unit,participant,research_purpose\ntt1,not_applicable,SC,benevolnt\n",
            r"practitioners.csv.*tt1.*benevolnt",
        ),
        (
            "practitioners.csv",
            "imdb_id,unit,participant,research_purpose\ntt2,Z,DR,power\n",
            r"practitioners.csv.*tt2.*Z",
        ),
        (
            "practitioners.csv",
            "imdb_id,unit,participant,research_purpose\ntt2,X,DR,power\ntt2,X,DR,power\n",
            r"practitioners.csv.*twice.*tt2",
        ),
    ],
    ids=["act twice", "genetic", "no column", "expertise", "aim", "unknown unit", "practitioner twice"],
)
def test_a_bad_table_raises_naming_the_file_and_the_work(
    tmp_path: Path, table: str, text: str, message: str
) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / table, text)
    with pytest.raises(ValueError, match=message):
        R.make_genetics_rows(tables, codings)


def test_an_act_missing_from_the_tables_raises(tmp_path: Path) -> None:
    tables, codings = _write_genetics(tmp_path)
    _write(tables / "actions.csv", "imdb_id,order,genetic\ntt1,1,yes\n")
    with pytest.raises(ValueError, match=r"tt1.*actions"):
        R.make_genetics_rows(tables, codings)


def test_the_table_is_written_with_its_columns(tmp_path: Path) -> None:
    R.write_rows(R.make_medical_rows(*_write_medicine(tmp_path)), tmp_path / "t.csv")
    assert (tmp_path / "t.csv").read_text(encoding="utf-8") == (
        "field,imdb_id,unit,title,portrayal,counted,misused,hurt,made_hurt,wants_to_help,benefit,"
        "misused_in_research,consent_not_stated,aims_not_stated\n"
        "medical_research,tt1,not_applicable,A,mixed,yes,no,yes,no,no,no,no,yes,no\n"
    )
