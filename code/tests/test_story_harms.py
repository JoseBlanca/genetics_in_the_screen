"""Tests of the table of the harms each story shows (code/story_harms.py)."""

import json
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

import research_storylines as R
import story_harms as H


def _patient(who: str, *outcomes: str, role: str = "affected") -> dict[str, object]:
    pairs = [outcome.split(":") for outcome in outcomes]
    found = [{"domain": domain, "valence": valence} for domain, valence in pairs]
    return {"id": who, "role": role, "consent": "agreed", "outcomes": found}


def _act(order: int, *patients: Mapping[str, object], **slots: object) -> dict[str, object]:
    usual: dict[str, object] = {
        "order": order,
        "unit": "not_applicable",
        "act": "use",
        "agents": ["DR"],
        "instigator": ["none"],
        "purpose": ["heal"],
        "experimental": "no",
        "success": "achieved",
        "caused_by": [],
        "field": ["medical"],
        "patients": list(patients),
    }
    return usual | slots


def _make_row(
    *acts: Mapping[str, object],
    own: Sequence[int] = (1,),
    research: Sequence[int] = (),
    field: str = "genetics",
) -> H.Row:
    storyline = R.Storyline(
        field=field,
        imdb_id="tt1",
        unit="X",
        title="A",
        portrayal="mixed",
        acts=tuple(R.parse_act(act, Path("tt1/facts.json")) for act in acts),
        own=frozenset(own),
        stopped=frozenset(),
        research=frozenset(research),
        aims=frozenset(),
    )
    return H.make_row(storyline)


def test_a_story_without_harm_says_none_and_a_benefit_is_no_harm() -> None:
    assert _make_row(_act(1, _patient("P", "life:benefit", "body:none", "mind:not_stated"))) == H.Row(
        field="genetics",
        imdb_id="tt1",
        unit="X",
        title="A",
        portrayal="mixed",
        practised="yes",
        research="no",
        by_own_acts="none",
        in_all="none",
        without_made_beings="none",
        by_research="not_applicable",
        without_stopped_acts="none",
        without_nobodys_acts="none",
        with_nobodys_acts="none",
        not_stated="mind",
    )


def test_harms_are_listed_once_and_sorted() -> None:
    row = _make_row(
        _act(1, _patient("P", "wealth:harm", "life:harm"), _patient("Q", "life:harm", "bonds:harm"))
    )
    assert (row.by_own_acts, row.in_all) == ("bonds|life|wealth", "bonds|life|wealth")


def test_what_follows_down_the_chain_is_told_apart_from_the_acts_themselves() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "liberty:harm"), caused_by=[1]),
        _act(3, _patient("Q", "life:harm"), caused_by=[2]),
        _act(4, _patient("Q", "genome:harm")),  # not caused by the field's acts
    )
    assert (row.by_own_acts, row.in_all) == ("mind", "liberty|life|mind")


def test_harm_to_beings_only_made_is_left_out_in_one_column() -> None:
    row = _make_row(
        _act(1, _patient("B", "body:harm", role="product"), _patient("P", "mind:harm")),
        _act(2, _patient("B", "life:harm"), caused_by=[1]),
    )
    assert (row.in_all, row.without_made_beings) == ("body|life|mind", "mind")


def test_harm_to_others_down_the_chain_stays_without_the_made_beings() -> None:
    row = _make_row(
        _act(1, _patient("B", "body:harm", role="product")),
        _act(2, _patient("Q", "life:harm"), caused_by=[1]),
    )
    assert (row.in_all, row.without_made_beings) == ("body|life", "life")


def test_harm_to_a_being_made_by_research_is_harm_by_research() -> None:
    row = _make_row(_act(1, _patient("B", "body:harm", role="product")), research=(1,))
    assert (row.without_made_beings, row.by_research) == ("none", "body")


def test_a_stopped_act_that_the_field_caused_counts_and_is_told_apart() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], success="stopped"),
        _act(3, _patient("P", "bonds:harm"), caused_by=[2]),  # the chain goes on through it
    )
    assert (row.in_all, row.without_stopped_acts) == ("bonds|life|mind", "bonds|mind")


def test_what_nobody_does_as_an_illness_counts_and_is_told_apart() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], agents=["none"]),
        _act(3, _patient("P", "bonds:harm"), caused_by=[2]),
        _act(4, _patient("P", "liberty:harm"), caused_by=[1], agents=["none"], instigator=["DR"]),  # ordered
    )
    assert (row.in_all, row.without_nobodys_acts) == ("bonds|liberty|life|mind", "bonds|liberty|mind")


def test_what_nobody_does_is_no_harm_of_treating() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "life:harm", "genome:not_stated"), caused_by=[1], agents=["none"]),
        _act(3, _patient("Q", "bonds:harm"), caused_by=[2]),  # somebody does it, though after the illness
        _act(4, _patient("P", "body:harm"), caused_by=[1], agents=["none"], success="stopped"),
        field="medical",
    )
    assert (row.by_own_acts, row.in_all, row.with_nobodys_acts) == (
        "mind",
        "bonds|mind",
        "body|bonds|life|mind",
    )
    assert (row.without_made_beings, row.without_stopped_acts) == ("bonds|mind", "bonds|mind")
    assert (row.without_nobodys_acts, row.not_stated) == ("bonds|mind", "none")


def test_an_act_of_the_treatment_itself_counts_though_nobody_is_said_to_do_it() -> None:
    row = _make_row(_act(1, _patient("P", "life:harm"), agents=["none"]), field="medical")
    assert (row.by_own_acts, row.in_all, row.without_nobodys_acts) == ("life", "life", "none")


def test_an_act_whose_doer_is_not_stated_counts_as_somebodys() -> None:
    row = _make_row(
        _act(1, _patient("P", "life:none")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], agents=["not_stated"]),
        field="medical",
    )
    assert row.in_all == "life"


def test_a_treatment_followed_only_by_the_illness_harms_nobody() -> None:
    row = _make_row(
        _act(1, _patient("P", "life:none")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], agents=["none"]),
        field="medical",
    )
    assert (row.in_all, row.with_nobodys_acts) == ("none", "life")


def test_what_a_germ_made_by_the_treatment_does_is_harm_of_treating() -> None:
    row = _make_row(
        _act(1, _patient("P", "body:benefit")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], agents=["VIRUS"]),
        field="medical",
    )
    assert row.in_all == "life"


def test_what_nobody_does_is_harm_of_medical_research() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "life:harm"), caused_by=[1], agents=["none"]),
        field="medical_research",
        research=(1,),
    )
    assert (row.in_all, row.by_research) == ("life|mind", "life|mind")


def test_an_outcome_not_stated_is_listed_unless_the_story_shows_that_harm() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:not_stated", "body:not_stated")),
        _act(2, _patient("Q", "body:harm"), caused_by=[1]),
        _act(3, _patient("Q", "life:not_stated")),  # not caused by the field's acts
    )
    assert (row.in_all, row.not_stated) == ("body", "mind")


@pytest.mark.parametrize("outcome", ["none:harm", "none:benefit"])
def test_a_harm_of_no_domain_raises(outcome: str) -> None:
    with pytest.raises(ValueError, match=r"tt1/facts.json, act 1.*none"):
        _make_row(_act(1, _patient("P", outcome)))


def test_the_harms_of_the_research_acts_and_their_effects_are_told_apart() -> None:
    row = _make_row(
        _act(1, _patient("P", "mind:harm")),
        _act(2, _patient("P", "body:harm")),
        _act(3, _patient("P", "life:harm"), caused_by=[2]),
        own=(1, 2),
        research=(2,),
    )
    assert (row.research, row.in_all, row.by_research) == ("yes", "body|life|mind", "body|life")


def test_a_story_where_nobody_practises_has_no_answers() -> None:
    row = _make_row(_act(1, _patient("P", "life:harm")), own=())
    assert (row.practised, row.research) == ("no", "no")
    assert (row.by_own_acts, row.in_all, row.without_made_beings, row.by_research) == ("not_applicable",) * 4
    assert (row.without_stopped_acts, row.without_nobodys_acts) == ("not_applicable",) * 2
    assert (row.with_nobodys_acts, row.not_stated) == ("not_applicable",) * 2


def _write(path: Path, content: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")


def test_the_table_has_the_three_fields_each_with_its_own_acts(tmp_path: Path) -> None:
    tables, codings, medical = tmp_path / "tables", tmp_path / "codings", tmp_path / "medical"
    _write(tables / "works.csv", "imdb_id,title,overall_portrayal\ntt1,Film,negative\ntt2,Tags,not_rated\n")
    _write(tables / "units.csv", "imdb_id,unit,overall_portrayal\n")
    _write(tables / "actions.csv", "imdb_id,order,genetic\ntt1,1,yes\ntt1,2,no\n")
    _write(tables / "participants.csv", "imdb_id,id,expertise\ntt1,DR,scientist\n")
    _write(
        tables / "practitioners.csv",
        "imdb_id,unit,participant,research_purpose\ntt1,not_applicable,DR,power\n",
    )
    film = [_act(1, _patient("P", "genome:harm"), purpose=["know"]), _act(2, _patient("P", "life:harm"))]
    _write(codings / "tt1" / "facts.json", {"actions": film})
    both = [
        _act(1, _patient("P", "body:harm")),
        _act(2, _patient("P", "mind:harm"), field=["medical_research"]),
        _act(3, _patient("P", "life:harm"), field=["medical"], success="stopped"),
    ]
    _write(medical / "tt3" / "facts.json", {"actions": both})
    _write(medical / "tt3" / "derived.json", {"practitioners": []})
    _write(
        tmp_path / "medicine.csv",
        "activity,imdb_id,title,portrayal\nresearch,tt3,C,mixed\ntreating,tt3,C,positive\n"
        "treating,tt4,D,not_driving\n",
    )
    H.run(tables, tmp_path / "medicine.csv", codings, medical, tmp_path / "out.csv")
    assert (tmp_path / "out.csv").read_text(encoding="utf-8") == (
        "field,imdb_id,unit,title,portrayal,practised,research,by_own_acts,in_all,without_made_beings,by_research,"
        "without_stopped_acts,without_nobodys_acts,with_nobodys_acts,not_stated\n"
        "genetics,tt1,not_applicable,Film,negative,yes,yes,genome,genome,genome,genome,genome,genome,genome,none\n"
        "treating,tt3,not_applicable,C,positive,yes,no,body,body,body,not_applicable,body,body,body,none\n"
        "medical_research,tt3,not_applicable,C,mixed,yes,yes,mind,mind,mind,mind,mind,mind,mind,none\n"
    )


def test_an_unknown_activity_raises(tmp_path: Path) -> None:
    _write(tmp_path / "medicine.csv", "activity,imdb_id,title,portrayal\nhealing,tt3,C,mixed\n")
    with pytest.raises(ValueError, match=r"medicine.csv: tt3: activity.*healing"):
        R.read_listed_storylines(tmp_path / "medicine.csv", tmp_path, "treating")
