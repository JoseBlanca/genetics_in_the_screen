"""The counts for the three reports, on invented rows."""

import tomllib

import pytest

import feasibility as f


def test_effect_is_read_apart_from_judgement() -> None:
    harm, benefit = {"outcomes": [{"valence": "harm"}]}, {"outcomes": [{"valence": "benefit"}]}
    assert f.get_effect([harm]) == "harm"
    assert f.get_effect([harm, benefit]) == "both"
    assert f.get_effect([{"outcomes": [{"valence": "none"}]}, {}]) == "none"


def test_a_pair_needs_both_judgements_on_one_technique() -> None:
    def act(technique: str, genetic: str = "yes") -> dict[str, str]:
        return {"technique": technique, "genetic": genetic}

    acts = {
        ("w1", "1", "u"): act("cloning"),
        ("w1", "2", "u"): act("cloning|selection"),
        ("w2", "1", "u"): act("cloning"),
        ("w2", "2", "u"): act("selection"),
        ("w3", "1", "u"): act("cloning"),
        ("w3", "2", "u"): act("cloning", "no"),
    }
    judged = {k: f.APPROVED if k[1] == "1" else f.CONDEMNED for k in acts}
    assert set(f.pair_by_technique(acts, judged)) == {("w1", "cloning")}


def test_series_count_once_and_leave_out_other_studies() -> None:
    def title(imdb: str, cluster: str, year: str) -> dict[str, str]:
        return {"imdb": imdb, "cluster": cluster, "year": year, "queries": "insulin|yeast_any"}

    rows = [
        title("a", "s", "2012"),
        title("b", "s", "2013"),
        title("c", "c", "1990"),
        title("d", "d", "2015"),
        title("e", "e", "not_stated"),
    ]
    asked = frozenset({"insulin"})
    assert f.count_series(rows, asked, 2010, frozenset()) == 2
    assert f.count_series(rows, asked, 2010, frozenset({"d"})) == 1
    assert f.count_series(rows, frozenset({"paternity"}), 0, frozenset()) == 0


def test_every_frozen_genetic_query_has_one_category() -> None:
    placed = [q for group in f.DISTANCE.values() for q in group]
    assert len(placed) == len(set(placed))
    frozen = tomllib.loads((f.HERE / "queries.toml").read_text(encoding="utf-8"))
    assert set(placed) == {q["id"] for q in frozen["query"]}
    assert f.place(["insulin", "carrier"]) == ("1 product used", "3b inherited characteristics investigated")
    assert f.place(["breeding_trade"]) == ("not settled by the words",)


def test_the_kinds_of_no_effect_stay_apart() -> None:
    assert f.get_effect([{"outcomes": [{"valence": "not_stated"}]}]) == "not_stated"
    assert f.get_effect([{"outcomes": []}]) == "no_outcome_coded"


def test_a_title_is_open_from_the_year_itself() -> None:
    row = {"imdb": "e", "cluster": "s", "year": "2017"}
    assert f.is_open(row, 2017, frozenset())
    assert not f.is_open(row, 2018, frozenset())
    assert not f.is_open(row, 2017, frozenset({"s"}))
    assert not f.is_open(row, 2017, frozenset({"e"}))


def test_an_undated_title_counts_only_when_no_year_is_asked() -> None:
    row = {"imdb": "e", "cluster": "s", "year": "undated"}
    assert f.is_open(row, f.ANY_YEAR, frozenset())
    assert not f.is_open(row, 1900, frozenset())


def test_an_episode_of_another_study_keeps_its_series_out() -> None:
    assert f.add_series(frozenset({"e1", "film"}), [("e1", "s1"), ("e2", "s2")]) == {"e1", "film", "s1"}


def test_reserved_works_are_read_from_their_item_only() -> None:
    text = "- tt0000001 other\n- **Reserved, not to be drawn:** tt0000002,\n  tt0000003.\n- tt0000004"
    assert f.parse_reserved(text) == {"tt0000002", "tt0000003"}
    with pytest.raises(ValueError, match="no reserved work"):
        f.parse_reserved("- **Reserved, not to be drawn:** none")


ACTS = {
    ("w", "1", "u"): {"technique": "engineering", "genetic": "yes", "act": "modify"},
    ("w", "2", "u"): {"technique": "engineering", "genetic": "yes", "act": "use"},
    ("w", "3", "u"): {"technique": "engineering", "genetic": "yes", "act": "halt"},
}
FIRST, SECOND, STOP = ACTS


def test_stopping_a_project_is_not_applying_it() -> None:
    judged = {FIRST: f.CONDEMNED, SECOND: f.CONDEMNED, STOP: f.APPROVED}
    pairs = f.pair_by_technique(ACTS, judged)
    assert set(pairs) == {("w", "engineering")}
    assert f.keep_applied(pairs, ACTS, judged) == {}
    assert set(f.keep_applied(pairs, ACTS, judged | {SECOND: f.APPROVED})) == {("w", "engineering")}


def test_clear_effects_need_a_harmless_benefit_and_a_harm() -> None:
    judged = {FIRST: f.CONDEMNED, SECOND: f.APPROVED}
    assert f.has_clear_effects(judged, judged, {FIRST: "both", SECOND: "benefit"})
    assert not f.has_clear_effects(judged, judged, {FIRST: "harm", SECOND: "both"})
    assert not f.has_clear_effects(judged, judged, {FIRST: "benefit", SECOND: "benefit"})


def test_harm_beside_benefit_ignores_the_judgement_and_the_stopped_project() -> None:
    assert f.find_harm_beside_benefit(ACTS, {FIRST: "harm", SECOND: "benefit", STOP: "none"}) == {"w"}
    assert f.find_harm_beside_benefit(ACTS, {FIRST: "harm", SECOND: "both", STOP: "benefit"}) == set()
