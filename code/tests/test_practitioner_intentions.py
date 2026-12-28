"""Tests of the table of what the practitioners mean (code/practitioner_intentions.py)."""

import json
from collections.abc import Collection, Mapping
from pathlib import Path

import pytest

import harm_cells as C
import practitioner_intentions as I
import research_storylines as R

NA = "not_applicable"


def _motives(of_cell: Collection[str] = (), of_story: Collection[str] = ()) -> I.Motives:
    return I.Motives(of_cell=frozenset(of_cell), of_story=frozenset(of_cell) | frozenset(of_story))


@pytest.mark.parametrize(
    ("aims", "motives", "stance", "intention"),
    [
        ({"benevolent"}, _motives(), I.Stance.NOT_ARMY, "good"),
        ({"curiosity"}, _motives(), I.Stance.NOT_ARMY, "good"),
        ({"ideological"}, _motives(), I.Stance.NOT_ARMY, "good"),
        ({"commercial"}, _motives(), I.Stance.NOT_ARMY, "selfish"),
        ({"power"}, _motives(), I.Stance.NOT_ARMY, "selfish"),
        ({"revenge"}, _motives(), I.Stance.NOT_ARMY, "selfish"),
        ({"malevolent"}, _motives(), I.Stance.NOT_ARMY, "selfish"),
        ({"benevolent", "commercial"}, _motives(), I.Stance.NOT_ARMY, "mixed"),
        ({"not_stated"}, _motives(), I.Stance.NOT_ARMY, "not_stated"),
        ({"personal"}, _motives(), I.Stance.NOT_ARMY, "selfish"),
        ({"personal", "benevolent"}, _motives(), I.Stance.NOT_ARMY, "good"),
        ({"personal"}, _motives(of_story=["love"]), I.Stance.NOT_ARMY, "good"),
        ({"personal"}, _motives(of_story=["compassion"]), I.Stance.NOT_ARMY, "good"),
        ({"personal", "curiosity"}, _motives(), I.Stance.NOT_ARMY, "mixed"),
        ({"not_stated"}, _motives(of_story=["love"]), I.Stance.NOT_ARMY, "not_stated"),
        ({"curiosity"}, _motives(of_cell=["reputation"]), I.Stance.NOT_ARMY, "mixed"),
        ({"not_stated"}, _motives(of_cell=["ambition"]), I.Stance.NOT_ARMY, "selfish"),
        ({"curiosity"}, _motives(of_story=["ambition"]), I.Stance.NOT_ARMY, "good"),
        ({"military"}, _motives(), I.Stance.DEFENDS, "good"),
        ({"military"}, _motives(), I.Stance.INVADES, "selfish"),
        ({"military"}, _motives(), I.Stance.NOT_TOLD, "not_stated"),
        ({"military", "curiosity"}, _motives(), I.Stance.INVADES, "mixed"),
        ({"military", "power"}, _motives(), I.Stance.NOT_TOLD, "selfish"),
    ],
)
def test_the_intention_is_read_from_the_practitioners_own_point_of_view(
    aims: set[str], motives: I.Motives, stance: I.Stance, intention: str
) -> None:
    assert I.find_intention(aims, motives, stance).value == intention


def _act(order: int, agents: list[str], motive: object, **slots: object) -> dict[str, object]:
    patient = {"id": "PAT", "role": "affected", "consent": "agreed", "outcomes": []}
    usual: dict[str, object] = {
        "order": order,
        "unit": NA,
        "act": "use",
        "agents": agents,
        "instigator": ["none"],
        "purpose": ["heal"],
        "motive": motive,
        "experimental": "no",
        "success": "achieved",
        "caused_by": [],
        "field": ["medical_research"],
        "patients": [patient],
    }
    return usual | slots


def _person(who: str, central: str = "yes", field: str = "medical_research") -> dict[str, object]:
    return {"participant": who, "central": central, "research_purpose": "power", "field": field}


def _write_json(path: Path, content: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content), encoding="utf-8")


def _write_work(
    folder: Path,
    actions: list[dict[str, object]],
    people: list[dict[str, object]],
    outcomes: Mapping[str, str] = frozendict(medical_research="negative"),
) -> None:
    """SOL is of an army; LAW is a law, with no affiliation."""
    being = {"kind": "human", "mind": "person", "origin": "natural", "changes": []}
    participants: list[dict[str, object]] = [
        {"id": who, "affiliation": "military" if who == "SOL" else "independent", **being}
        for who in ("DOC", "BOSS", "PAT", "GEN", "IDLE", "SOL")
    ]
    participants.append({"id": "LAW", "abstract": "law"})
    _write_json(folder / "facts.json", {"participants": participants, "actions": actions})
    by_field = [{"field": field, "intervention_outcome": outcome} for field, outcome in outcomes.items()]
    _write_json(folder / "derived.json", {"practitioners": people, "by_field": by_field})
    _write_json(folder / "warnings.json", {"entries": []})


GENETICS = {"field": ["genetic"], "instigator": ["none"]}


def _write_sources(root: Path, armies: str = "") -> I.Sources:
    """tt1, medical research; tt3, nature; tt4, medical practice; tt2, genetics in two storylines, X with an act of
    research and two of technology, and Y with one of technology; tt5, of genetics too, where nobody does a genetic act."""
    tables = root / "tables"
    tables.mkdir()
    listed = "activity,imdb_id,title,portrayal\n"
    (root / "medicine.csv").write_text(
        listed + "research,tt1,One,negative\ntreating,tt4,Four,positive\n", encoding="utf-8"
    )
    (root / "nature.csv").write_text(listed + "nature,tt3,Three,positive\n", encoding="utf-8")
    (root / "armies.csv").write_text("imdb_id,title,who,stance,reason\n" + armies, encoding="utf-8")
    medical = [
        _act(1, ["DOC"], "reputation", purpose=["know"]),
        _act(2, ["PAT"], "ambition", instigator=["BOSS"], purpose=["control"], caused_by=[1]),
        _act(3, ["IDLE"], "love", field=["none"]),
    ]
    people = [_person("DOC"), _person("BOSS", "no"), _person("IDLE"), _person("PAT", field="medical")]
    _write_work(
        root / "medical" / "tt1", medical, people, {"medical_research": "negative", "medical": "positive"}
    )
    _write_work(
        root / "medical" / "tt3",
        [_act(1, ["DOC"], ["curiosity", "belief"], purpose=["not_stated"], field=["nature_study"])],
        [_person("DOC", field="nature_study")],
        {"nature_study": "positive"},
    )
    _write_work(
        root / "medical" / "tt4",
        [_act(1, ["DOC"], "wealth", field=["medical"])],
        [_person("DOC", field="medical")],
        {"medical": "neutral"},
    )
    genetic = [
        _act(1, ["GEN"], "curiosity", purpose=["know"], unit="X", **GENETICS),
        _act(2, ["GEN"], "not_stated", purpose=["weapon"], unit="X", **GENETICS),
        _act(3, ["SOL"], "not_stated", purpose=["weapon"], unit="X", **GENETICS),
        _act(4, ["GEN"], "not_stated", purpose=["food"], unit="Y", **GENETICS),
    ]
    _write_work(root / "genetics" / "tt2", genetic, [])
    _write_work(root / "genetics" / "tt5", [_act(1, ["GEN"], "love", field=["none"])], [])
    for name, text in {
        "works.csv": "imdb_id,title,overall_portrayal,intervention_outcome\ntt2,Two,mixed,mixed\n"
        "tt5,Five,neutral,not_applicable\n",
        "units.csv": "imdb_id,unit,overall_portrayal\ntt2,X,mixed\ntt2,Y,mixed\n",
        "actions.csv": "imdb_id,order,genetic\ntt2,1,yes\ntt2,2,yes\ntt2,3,yes\ntt2,4,yes\ntt5,1,no\n",
        "participants.csv": "imdb_id,id,expertise\ntt2,GEN,scientist\n",
        "practitioners.csv": "imdb_id,unit,participant,central,research_purpose\n"
        "tt2,X,GEN,yes,military\ntt2,X,SOL,no,power\ntt2,Y,GEN,no,power\n",
        "warnings.csv": "imdb_id,unit,warning,how,stance,acts\n",
    }.items():
        (tables / name).write_text(text, encoding="utf-8")
    return I.Sources(
        tables=tables,
        medicine=root / "medicine.csv",
        nature=root / "nature.csv",
        armies=root / "armies.csv",
        codings=root / "genetics",
        medical_codings=root / "medical",
    )


@pytest.mark.parametrize(
    ("purposes", "motives", "in_army", "aims"),
    [
        ({"know"}, {"not_stated"}, False, {"curiosity"}),
        ({"heal", "control"}, {"not_stated"}, False, {"benevolent", "power"}),
        ({"food"}, {"compassion"}, False, {"benevolent"}),
        ({"food", "labour", "material", "spectacle", "spare_parts"}, {"not_stated"}, False, set()),
        ({"food"}, {"wealth"}, False, {"commercial"}),
        ({"weapon"}, {"not_stated"}, False, {"malevolent"}),
        ({"weapon", "protect"}, {"not_stated"}, False, {"benevolent"}),
        ({"weapon", "contain"}, {"not_stated"}, False, {"benevolent"}),
        ({"weapon"}, {"orders"}, False, set()),
        ({"weapon"}, {"orders", "wealth"}, False, {"malevolent", "commercial"}),
        ({"weapon", "protect"}, {"cruelty"}, False, {"benevolent", "malevolent"}),
        ({"weapon"}, {"not_stated"}, True, {"military"}),
        ({"not_stated"}, {"love", "belief"}, True, {"personal", "ideological"}),
    ],
    ids=[
        "to know", "two purposes", "food out of compassion", "products", "food for money", "a weapon",
        "a weapon to protect", "a weapon to contain", "a weapon under orders", "a weapon for more than orders",
        "a cruel weapon", "a weapon of an army", "motives alone",
    ],
)  # fmt: skip
def test_the_aims_of_an_act_come_from_its_purposes_and_motives_not_from_the_product(
    purposes: set[str], motives: set[str], in_army: bool, aims: set[str]
) -> None:
    assert I.find_aims(purposes, motives, in_army=in_army) == aims


def test_the_table_has_the_practitioners_of_every_field_with_the_aims_of_each_cell(tmp_path: Path) -> None:
    rows = I.read_rows(_write_sources(tmp_path, "tt2,Two,SOL,defends,at home\n"))
    # In tt1, IDLE does no research, PAT practises another field, and BOSS, who orders PAT's act, has its aims but not
    # the motives that PAT does it for as prestige. In tt2 GEN's weapon is technology's, not research's.
    assert [
        (row.cell, row.imdb_id, row.unit, row.participant, row.central, row.aims, row.prestige, row.intention, row.turns_out)
        for row in rows
    ] == [
        ("nature_research", "tt3", NA, "DOC", "yes", "curiosity|ideological", "no", "good", "positive"),
        ("medical_research", "tt1", NA, "BOSS", "no", "curiosity|power", "no", "mixed", "negative"),
        ("medical_research", "tt1", NA, "DOC", "yes", "curiosity", "yes", "mixed", "negative"),
        ("genetic_research", "tt2", "X", "GEN", "yes", "curiosity", "no", "good", "mixed"),
        ("medical_practice", "tt4", NA, "DOC", "yes", "benevolent|commercial", "no", "mixed", "neutral"),
        ("genetic_technology", "tt2", "X", "GEN", "yes", "malevolent", "no", "selfish", "mixed"),
        ("genetic_technology", "tt2", "X", "SOL", "no", "military", "no", "good", "mixed"),
        ("genetic_technology", "tt2", "Y", "GEN", "no", "not_stated", "no", "not_stated", "mixed"),
    ]  # fmt: skip


def test_an_army_without_a_stance_is_not_told_and_one_that_invades_is_selfish(tmp_path: Path) -> None:
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    without = I.read_rows(_write_sources(tmp_path / "a", "tt2,Two,GEN,defends,not an army\n"))
    invading = I.read_rows(_write_sources(tmp_path / "b", "tt2,Two,SOL,invades,abroad\n"))
    assert [(row.army, row.intention) for row in without if row.participant == "SOL"] == [
        ("not_told", "not_stated")
    ]
    assert [(row.army, row.intention) for row in invading if row.participant == "SOL"] == [
        ("invades", "selfish")
    ]
    assert {row.army for row in without if row.participant != "SOL"} == {NA}


def test_a_stance_of_somebody_who_is_not_in_the_table_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="IDLE"):
        I.read_rows(_write_sources(tmp_path, "tt1,One,DOC|IDLE,defends,at home\n"))


def test_a_private_goal_is_for_a_loved_one_by_the_motives_of_the_whole_story() -> None:
    path = Path("facts.json")
    acts = tuple(R.parse_act(_act(order, ["GEN"], "x", purpose=["replicate"]), path) for order in (1, 2))
    story = C.Story(
        cell=C.Cell.GENETIC_RESEARCH, imdb_id="tt2", unit="s1", title="Two", acts=acts,
        harms=frozendict({1: (), 2: ()}), animals=frozenset(), changed=frozenset(), unchanged=frozenset(), bystanders=frozenset(), workers=frozenset({"GEN"}),
        own=frozenset({1}), of_field=frozenset({1, 2}), of_other_cell=frozenset({2}), warnings=(), n_of_other_fields=0,
    )  # fmt: skip
    person = I.Practitioner(participant="GEN", central="yes")

    def get(second: str) -> tuple[str, str, str]:
        motives = {1: "not_stated", 2: second}
        facts = I.Facts(
            acts=frozendict(
                {
                    order: I.ActMotives(agents=frozenset({"GEN"}), motives=frozenset({motive}))
                    for order, motive in motives.items()
                }
            ),
            in_army=frozenset(),
        )
        row = I.make_rows(story, [person], facts, {}, "mixed")[0]
        return row.aims, row.for_loved_one, row.intention

    assert get("love") == ("personal", "yes", "good")
    assert get("ambition") == ("personal", "no", "selfish")  # the ambition is of the other cell's act


def test_the_armies_table_has_a_row_for_several_people(tmp_path: Path) -> None:
    path = tmp_path / "armies.csv"
    path.write_text("imdb_id,who,stance\ntt1,A|B,invades\ntt2,A,defends\n", encoding="utf-8")
    assert I.read_armies(path) == {
        ("tt1", "A"): I.Stance.INVADES,
        ("tt1", "B"): I.Stance.INVADES,
        ("tt2", "A"): I.Stance.DEFENDS,
    }


@pytest.mark.parametrize(
    ("rows", "message"),
    [("tt1,A,attacks\n", "attacks"), ("tt1,A,not_told\n", "not_told"), ("tt1,A|B,invades\ntt1,B,defends\n", "B listed twice")],
    ids=["an unknown stance", "a stance only the code gives", "a person twice"],
)  # fmt: skip
def test_a_bad_armies_table_raises(tmp_path: Path, rows: str, message: str) -> None:
    path = tmp_path / "armies.csv"
    path.write_text("imdb_id,who,stance\n" + rows, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        I.read_armies(path)


@pytest.mark.parametrize(
    ("people", "outcome", "message"),
    [
        ([_person("DOC"), _person("DOC")], "negative", "DOC"),
        ([_person("DOC", central="perhaps")], "negative", "perhaps"),
        ([_person("DOC")], "not_rated", "not_rated"),
    ],
    ids=["a person twice", "an unknown central", "a work with no outcome"],
)
def test_a_bad_settled_work_raises(
    tmp_path: Path, people: list[dict[str, object]], outcome: str, message: str
) -> None:
    _write_work(tmp_path / "tt1", [], people, {"medical_research": outcome})
    with pytest.raises(ValueError, match=message):
        I.read_field(tmp_path / "tt1" / "derived.json", "medical_research")


def test_a_work_without_an_outcome_of_the_field_raises(tmp_path: Path) -> None:
    _write_work(tmp_path / "tt1", [], [])
    with pytest.raises(ValueError, match="0 outcomes of nature_study"):
        I.read_field(tmp_path / "tt1" / "derived.json", "nature_study")


def test_an_unknown_motive_raises(tmp_path: Path) -> None:
    _write_work(tmp_path / "tt1", [_act(1, ["DOC"], ["love", "fame"])], [])
    with pytest.raises(ValueError, match="fame"):
        I.read_facts(tmp_path / "tt1" / "facts.json")


@pytest.mark.parametrize(
    ("table", "old", "new", "message"),
    [
        ("practitioners.csv", "tt2,Y,GEN", "tt2,X,GEN", "twice"),
        ("works.csv", "tt5,Five,neutral,not_applicable", "tt2,Two,mixed,mixed", "twice"),
        ("works.csv", "tt2,Two,mixed,mixed", "tt2,Two,mixed,not_rated", "not_rated"),
    ],
    ids=["a practitioner twice", "a work twice", "a work with no outcome"],
)
def test_a_bad_table_of_genetics_raises(tmp_path: Path, table: str, old: str, new: str, message: str) -> None:
    sources = _write_sources(tmp_path)
    path = sources.tables / table
    path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        I.read_rows(sources)


def test_the_table_is_written_with_a_line_per_row(tmp_path: Path) -> None:
    I.write_rows(I.read_rows(_write_sources(tmp_path)), tmp_path / "out.csv")
    lines = (tmp_path / "out.csv").read_text(encoding="utf-8").splitlines()
    assert lines[:2] == [
        "cell,imdb_id,unit,title,participant,central,aims,prestige,for_loved_one,army,intention,turns_out",
        f"nature_research,tt3,{NA},Three,DOC,yes,curiosity|ideological,no,no,{NA},good,positive",
    ]
    assert len(lines) == 9
