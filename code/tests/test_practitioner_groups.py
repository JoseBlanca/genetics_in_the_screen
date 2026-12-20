"""Tests of the grouping of practitioners (code/practitioner_groups.py)."""

import json
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

import practitioner_counts as C
import practitioner_groups as G
import practitioners as P

MAIN = G.Role.PROTAGONIST


def _vote(participant: str, unit: str = "not_applicable", imdb_id: str = "tt1", **values: str) -> C.Vote:
    traits = dict.fromkeys(P.TRAITS, "not_shown") | {"capacity": "scientist"} | values
    return C.Vote(
        imdb_id=imdb_id,
        participant=participant,
        unit=unit,
        weight=1.0,
        traits=frozendict(traits),
        changes=frozendict(),
    )


def _person(**roles: str) -> G.Person:
    return G.Person("Ann", frozendict({unit: G.Role(role) for unit, role in roles.items()}))


def _character(name: str, roles: tuple[G.Role, ...] = (MAIN,), **shares: float) -> G.Character:
    return G.Character(
        imdb_id="tt1", participant=name, name=name, roles=roles, records=(), shares=frozendict(shares)
    )


def _partition(*groups: set[int]) -> G.Partition:
    return frozenset(frozenset(group) for group in groups)


def _quote(cell: str) -> str:
    return '"' + cell.replace('"', '""') + '"'


_A = '{"unit": "a", "value": "minor"}'
_B = '{"unit": "b", "value": "minor"}'


def _write_people(path: Path, *rows: str) -> Path:
    path.write_text("imdb_id,id,name,narrative_role\n" + "\n".join(rows) + "\n", encoding="utf-8")
    return path


def test_roles_are_read_per_storyline_or_for_the_whole_work(tmp_path: Path) -> None:
    per_unit = '"{""unit"": ""a|b"", ""value"": ""minor""}|{""unit"": ""c"", ""value"": ""antagonist""}"'
    path = _write_people(tmp_path / "p.csv", "tt1,AA,Ann,protagonist", f"tt1,BB,Bob,{per_unit}")
    assert G.read_people(path) == {
        ("tt1", "AA"): G.Person("Ann", frozendict({G.WHOLE_WORK: G.Role.PROTAGONIST})),
        ("tt1", "BB"): G.Person("Bob", frozendict({"a|b": G.Role.MINOR, "c": G.Role.ANTAGONIST})),
    }


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        (("tt1,AA,Ann,hero",), "AA.*hero"),
        (("tt1,AA,Ann,minor", "tt1,AA,Ann,minor"), "AA.*twice"),
        ((f"tt1,AA,Ann,{_quote(_A + '|' + _A)}",), "AA.*repeats"),
        ((f"tt1,AA,Ann,{_quote(_A + ';' + _B)}",), "AA.*joined"),
        (("tt1,AA,Ann,{broken",), "AA.*not a list"),
        ((f"tt1,AA,Ann,{_quote('{"unit": "a"}')}",), "AA.*not a list"),
    ],
    ids=["unknown role", "listed twice", "unit twice", "wrong separator", "bad JSON", "no value"],
)
def test_a_bad_row_of_the_participants_is_an_error(
    tmp_path: Path, rows: tuple[str, ...], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        G.read_people(_write_people(tmp_path / "p.csv", *rows))


def test_a_trait_is_shared_among_the_storylines_that_show_it() -> None:
    votes = [
        _vote("AA", "u1", fixation="obsessive", warmth="cold"),
        _vote("AA", "u2", fixation="balanced"),
        _vote("AA", "u3", overreach="measured"),
    ]
    people = {("tt1", "AA"): _person(u1="minor", u2="antagonist", u3="minor")}
    (character,) = G.make_characters(votes, people)
    assert character.shares == {"fixation": 0.5, "overreach": 0.0, "warmth": 1.0}
    assert character.roles == (G.Role.MINOR, G.Role.ANTAGONIST, G.Role.MINOR)


def test_storylines_where_the_person_is_no_scientist_do_not_count() -> None:
    other = dict.fromkeys(P.SCIENTIST_TRAITS, "not_applicable")
    votes = [
        _vote("AA", "u1", warmth="warm"),
        _vote("AA", "u2", **({"capacity": "parent"} | other)),
        _vote("BB", "u2", **({"capacity": "authority"} | other)),
    ]
    people = {
        ("tt1", "AA"): _person(u1="supporting", u2="protagonist"),
        ("tt1", "BB"): _person(u2="antagonist"),
    }
    (character,) = G.make_characters(votes, people)
    assert (character.participant, character.roles) == ("AA", (G.Role.SUPPORTING,))
    assert not G.is_main(character)


def test_a_practitioner_missing_from_the_participants_is_an_error() -> None:
    with pytest.raises(ValueError, match="tt1 AA"):
        G.make_characters([_vote("AA")], {})


def test_one_main_storyline_is_enough_to_be_main() -> None:
    assert G.is_main(_character("a", (G.Role.MINOR, G.Role.ANTAGONIST)))
    assert not G.is_main(_character("b", (G.Role.MINOR, G.Role.SUPPORTING)))


def test_distance_is_the_mean_difference_over_the_traits_both_show() -> None:
    characters = [
        _character("a", fixation=1.0, overreach=1.0, warmth=1.0),
        _character("b", fixation=1.0, overreach=0.5, works_with=1.0),
        _character("c", works_with=0.0),
    ]
    # a-b: (0 + 0.5) / 2; a-c share no trait: halfway; b-c: 1
    assert G.calc_distances(characters) == pytest.approx(
        np.array([[0, 0.25, 0.5], [0.25, 0, 1], [0.5, 1, 0]]), abs=1e-12
    )


# Points on a line, 0, 1, 10, 11 and 30, so the groups can be seen.
LINE = np.abs(np.subtract.outer([0.0, 1, 10, 11, 30], [0.0, 1, 10, 11, 30]))


def test_the_tree_is_cut_into_the_groups_asked_for_whatever_the_order() -> None:
    assert G.find_partition(LINE, (0, 1, 2, 3, 4), 2, linkage=G.Linkage.AVERAGE) == _partition(
        {0, 1, 2, 3}, {4}
    )
    assert G.find_partition(LINE, (4, 2, 0, 3, 1), 3, linkage=G.Linkage.AVERAGE) == _partition(
        {0, 1}, {2, 3}, {4}
    )


def test_the_usual_partition_says_how_many_orders_give_it() -> None:
    usual = G.find_usual_partition(LINE, 3, seed=1, linkage=G.Linkage.AVERAGE)
    assert (usual.partition, usual.share) == (_partition({0, 1}, {2, 3}, {4}), 1.0)
    assert G.find_partition(LINE, usual.order, 3, linkage=G.Linkage.AVERAGE) == usual.partition


def test_a_tie_shows_as_orders_that_disagree() -> None:
    # 1 is as far from 0 as from 2: either pair can be joined first, half the time each.
    tie = np.abs(np.subtract.outer([0.0, 1, 2], [0.0, 1, 2]))
    usual = G.find_usual_partition(tie, 2, seed=1, linkage=G.Linkage.AVERAGE)
    assert 0.5 <= usual.share < 0.6


def test_groups_far_apart_are_stable_and_an_arbitrary_one_is_not() -> None:
    far = np.abs(np.subtract.outer([0.0, 0.1, 0.2, 10, 10.1, 10.2], [0.0, 0.1, 0.2, 10, 10.1, 10.2]))
    works = ("a", "b", "c", "d", "e", "f")
    halves = _partition({0, 1, 2}, {3, 4, 5})
    stable = G.calc_stability(far, works, halves, seed=1, linkage=G.Linkage.AVERAGE)
    mixed = G.calc_stability(far, works, _partition({0, 3}, {1, 2, 4, 5}), seed=1, linkage=G.Linkage.AVERAGE)
    assert stable.keys() == halves
    assert min(stable.values()) > 0.9
    assert max(mixed.values()) < 0.75


def test_people_of_one_work_are_drawn_together() -> None:
    # Two works: whenever both are drawn the halves come back whole, and a draw of one work alone
    # splits its half in two, {a, b} and {c}: 2/3. One draw in two has both works.
    far = np.abs(np.subtract.outer([0.0, 0.1, 0.3, 10, 10.1, 10.3], [0.0, 0.1, 0.3, 10, 10.1, 10.3]))
    stability = G.calc_stability(
        far,
        ("a", "a", "a", "b", "b", "b"),
        _partition({0, 1, 2}, {3, 4, 5}),
        seed=1,
        linkage=G.Linkage.AVERAGE,
    )
    # Over the draws holding the half: 2/3 have both works, 1/3 only its own.
    assert list(stability.values()) == pytest.approx([2 / 3 + 1 / 3 * 2 / 3] * 2, abs=0.03)


def test_kept_counts_people_of_the_first_partition_whose_group_matches() -> None:
    first = _partition({0, 1, 2}, {3, 4})
    assert G.count_kept(first, _partition({0, 1, 2, 5}, {3, 4, 6})) == 5
    # {0, 1} and {3, 4} match; 2 has moved.
    assert G.count_kept(first, _partition({0, 1}, {2, 3, 4})) == 4
    # One group cannot be the match of two.
    assert G.count_kept(first, _partition({0, 1, 2, 3, 4})) == 3


def test_a_group_is_described_with_one_vote_per_person() -> None:
    votes = [
        _vote("AA", "u1", fate="downfall"),
        _vote("AA", "u2", fate="success"),
        _vote("BB", "u1", fate="downfall"),
        _vote("CC", "u1"),
    ]
    people = {
        ("tt1", "AA"): _person(u1="protagonist", u2="minor"),
        ("tt1", "BB"): _person(u1="antagonist"),
        ("tt1", "CC"): _person(u1="antagonist"),
    }
    rows = {(row.trait, row.value): row for row in G.describe_group(G.make_characters(votes, people))}
    assert rows["fate", "downfall"] == G.Description(
        trait="fate",
        value="downfall",
        n_people=2,
        n_works=1,
        votes=1.5,
        shown_people=2,
        shown_works=1,
        shown_votes=2.0,
    )
    assert rows["fate", "success"].votes == 0.5
    assert rows["narrative_role", "antagonist"].votes == 2.0
    assert rows["narrative_role", "minor"].votes == 0.5
    assert rows["warmth", "cold"].votes == 0


def test_the_grouping_traits_and_their_values_are_those_of_the_sheet() -> None:
    assert all(marked in P.TRAITS[trait] for trait, marked in G.MARKED.items())
    assert set(G.DESCRIBING) < P.TRAITS.keys()


def test_each_marked_value_counts_as_one() -> None:
    marked = _vote("AA", fixation="obsessive", overreach="overreaching", warmth="cold", works_with="alone")
    ordinary = _vote("BB", fixation="balanced", overreach="measured", warmth="warm", works_with="team")
    people = {
        ("tt1", "AA"): _person(**{G.WHOLE_WORK: "minor"}),
        ("tt1", "BB"): _person(**{G.WHOLE_WORK: "minor"}),
    }
    first, second = G.make_characters([marked, ordinary], people)
    assert set(first.shares.values()) == {1.0}
    assert set(second.shares.values()) == {0.0}


def test_clinicians_count_and_the_same_id_in_two_works_is_two_people() -> None:
    votes = [_vote("AA", capacity="clinician"), _vote("AA", imdb_id="tt2")]
    people = {(work, "AA"): _person(**{G.WHOLE_WORK: "minor"}) for work in ("tt1", "tt2")}
    assert [character.imdb_id for character in G.make_characters(votes, people)] == ["tt1", "tt2"]


def test_a_role_for_the_whole_work_holds_in_every_storyline() -> None:
    people = {("tt1", "AA"): _person(**{G.WHOLE_WORK: "protagonist"})}
    (character,) = G.make_characters([_vote("AA", "u1"), _vote("AA", "u2")], people)
    assert character.roles == (G.Role.PROTAGONIST, G.Role.PROTAGONIST)


def test_a_storyline_without_a_role_is_an_error() -> None:
    with pytest.raises(ValueError, match="tt1 AA.*u2"):
        G.make_characters([_vote("AA", "u2")], {("tt1", "AA"): _person(u1="minor")})


@pytest.mark.parametrize(("role", "main"), [(role, role in {"protagonist", "antagonist"}) for role in G.Role])
def test_protagonists_and_antagonists_are_main(role: G.Role, main: object) -> None:
    assert G.is_main(_character("a", (role,))) is main


def test_the_people_grouped_and_the_wider_sets() -> None:
    shown = {
        2: {"fixation": 1.0, "warmth": 1.0},
        3: {"fixation": 1.0, "warmth": 1.0, "overreach": 1.0},
        4: {"fixation": 1.0, "warmth": 1.0, "overreach": 1.0, "works_with": 1.0},
    }
    scientists = [
        _character(f"{role[:3]}{n}", (role,), **shares) for role in G.Role for n, shares in shown.items()
    ]
    scientists.append(_character("pro1", (MAIN,), warmth=1.0))
    names = {name: [c.name for c in people] for name, people in G.select_sets(scientists).items()}
    assert names == {
        "main_3_traits": ["pro3", "pro4", "ant3", "ant4"],
        "main_2_traits": ["pro2", "pro3", "pro4", "ant2", "ant3", "ant4"],
        "main_and_supporting_3_traits": ["pro3", "pro4", "ant3", "ant4", "sup3", "sup4"],
    }


def test_groups_are_joined_by_their_average_distance() -> None:
    # 10-13 join at 3, 6 joins them at 5.5, then 19 at 9.33, before 0 at 9.67. Complete linkage
    # would join 0 and 6 first.
    points = np.abs(np.subtract.outer([0.0, 6, 10, 13, 19], [0.0, 6, 10, 13, 19]))
    assert G.find_partition(points, range(5), 2, linkage=G.Linkage.AVERAGE) == _partition({0}, {1, 2, 3, 4})


@pytest.mark.parametrize("seed", range(1, 6))
def test_the_order_kept_gives_the_usual_partition_of_a_tie(seed: int) -> None:
    tie = np.abs(np.subtract.outer([0.0, 1, 2], [0.0, 1, 2]))
    usual = G.find_usual_partition(tie, 2, seed, linkage=G.Linkage.AVERAGE)
    assert G.find_partition(tie, usual.order, 2, linkage=G.Linkage.AVERAGE) == usual.partition


def test_groups_are_numbered_from_the_largest() -> None:
    assert G.sort_groups(_partition({5}, {0, 2}, {1, 3, 4}, {6, 7})) == ({1, 3, 4}, {0, 2}, {6, 7}, {5})


def _make_two_kinds() -> list[G.Character]:
    """Four cold people and two warm ones, of six works."""
    cold = [_character(f"c{i}", fixation=1.0, overreach=1.0, warmth=1.0) for i in range(4)]
    warm = [_character(f"w{i}", fixation=0.0, overreach=0.0, warmth=0.0) for i in range(2)]
    return [replace(character, imdb_id=f"tt{i}") for i, character in enumerate(cold + warm)]


def test_stability_rows_go_with_their_group_and_kept_compares_with_the_reference() -> None:
    characters = _make_two_kinds()
    # In the reference c3 is with the warm ones, and there is someone not in the set grouped.
    reference = frozenset(
        {frozenset({"tt0 c0", "tt1 c1", "tt2 c2"}), frozenset({"tt3 c3", "tt4 w0", "tt5 w1", "tt9 x"})}
    )
    rows = G.summarise_stability("x", characters, 2, reference)
    assert [(row.group, row.n_people, row.n_works, row.kept) for row in rows] == [
        (1, 4, 4, G.Spread(5, 5, 5)),
        (2, 2, 2, G.Spread(5, 5, 5)),
    ]


def test_shuffling_keeps_each_traits_values_and_who_shows_it() -> None:
    characters = [_character(str(i), fixation=float(i % 2), warmth=i / 10) for i in range(10)]
    characters.append(_character("no warmth", fixation=1.0))
    shuffled = G.shuffle_traits(characters, np.random.default_rng(1))
    assert [c.shares.keys() for c in shuffled] == [c.shares.keys() for c in characters]
    assert sorted(c.shares["warmth"] for c in shuffled[:10]) == [i / 10 for i in range(10)]
    assert [c.shares["warmth"] for c in shuffled[:10]] != [i / 10 for i in range(10)]


def test_a_run_writes_the_groups_and_leaves_tags_only_works_out(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    kinds = {"cold": ("obsessive", "overreaching", "cold"), "warm": ("balanced", "measured", "warm")}
    works, participants = ["imdb_id,track,title"], ["imdb_id,id,name,narrative_role"]
    cases = ["cold", "cold", "cold", "warm", "warm", "warm", "warm"]
    for i, kind in enumerate(cases, start=1):
        fixation, overreach, warmth = kinds[kind]
        # tt6 shows two traits; tt7 is tags-only
        shown = {"fixation": fixation, "overreach": overreach} | (
            {} if i == 6 else {"warmth": warmth, "works_with": "team"}
        )
        traits = dict.fromkeys(P.TRAITS, "not_shown") | {"capacity": "scientist"} | shown
        record = {
            "participant": "AA",
            "unit": "not_applicable",
            "traits": traits,
            "evidence": {},
            "changes": [],
        }
        coding = {"imdb_id": f"tt{i}", "records": [record]}
        (tmp_path / f"tt{i}.practitioners.json").write_text(json.dumps(coding), encoding="utf-8")
        works.append(f"tt{i},{'tags_only' if i == 7 else 'full'},Work {i}")
        participants.append(f"tt{i},AA,Person {i},antagonist")
    (tmp_path / "works.csv").write_text("\n".join(works) + "\n", encoding="utf-8")
    (tmp_path / "people.csv").write_text("\n".join(participants) + "\n", encoding="utf-8")
    monkeypatch.setattr(G, "N_SHUFFLES", 2)
    inputs = ["--codings", str(tmp_path), "--works", str(tmp_path / "works.csv")]
    outputs = ["--participants", str(tmp_path / "people.csv"), "--out", str(tmp_path / "out")]
    monkeypatch.setattr("sys.argv", ["practitioner_groups.py", *inputs, *outputs])
    G.main()
    lines = (tmp_path / "out" / "members.csv").read_text(encoding="utf-8").splitlines()
    assert "not_grouped,tt6,Work 6,AA,Person 6,antagonist,0.00,0.00,not_shown,not_shown" in lines
    assert sorted(line.split(",")[1] for line in lines[1:]) == ["tt1", "tt2", "tt3", "tt4", "tt5", "tt6"]
    tree = (tmp_path / "out" / "tree.svg").read_text(encoding="utf-8")
    assert tree.count("Person") == 5
    group = {line.split(",")[1]: line.split(",")[0] for line in lines[1:]}
    assert (group["tt1"], group["tt4"]) == ("ruthless", "caring")
    assert tree.count("Caring") == 2


@pytest.mark.parametrize(
    ("warmth", "works_with", "kind"),
    [(0.9, 0.0, "ruthless"), (0.1, 0.2, "caring"), (0.1, 0.8, "haunted")],
)
def test_a_group_is_named_for_its_warmth_and_how_it_works(
    warmth: float, works_with: float, kind: str
) -> None:
    group = [
        _character("a", warmth=warmth, works_with=works_with),
        _character("b", warmth=warmth),
        _character("c", works_with=works_with),
    ]
    assert G.get_kind(group) == kind


def test_two_groups_of_the_same_kind_are_an_error() -> None:
    cold = _character("a", warmth=1.0, works_with=1.0)
    with pytest.raises(ValueError, match="ruthless"):
        G.get_kinds([[cold], [cold]])


# On a line. Average linkage: {1, 2, 8}, {17, 21} and {31, 39} form first; the mean distance from
# {1, 2, 8} to {17, 21} is 16.3, to {31, 39} 32.7, and from {17, 21} to {31, 39} 16.0, so the
# last two join, then {1, 2, 8} with {17, 21}: {0-4} against {5, 6} at the cut in two. Ward joins
# the pair that least raises the spread, n_a * n_b / (n_a + n_b) * (difference of means)^2:
# {1, 2, 8} with {17, 21} costs 3 * 2 / 5 * 15.33^2 = 282, {17, 21} with {31, 39} 1 * 16^2 = 256,
# so {17-39} forms and {1, 2, 8} stays apart: {0, 1, 2} against {3-6} (counted by hand, checked
# with a separate simple implementation in the review of 2026-12-20).
WARD_POINTS = np.array([1, 2, 8, 17, 21, 31, 39], dtype=float)
WARD_DISTANCES = np.abs(WARD_POINTS[:, None] - WARD_POINTS[None, :])
AVERAGE_HALVES = _partition({0, 1, 2, 3, 4}, {5, 6})
WARD_HALVES = _partition({0, 1, 2}, {3, 4, 5, 6})


def test_ward_linkage_splits_where_average_linkage_does_not() -> None:
    order = range(7)
    assert G.find_partition(WARD_DISTANCES, order, 2, linkage=G.Linkage.AVERAGE) == AVERAGE_HALVES
    assert G.find_partition(WARD_DISTANCES, order, 2, linkage=G.Linkage.WARD) == WARD_HALVES


def test_the_usual_partition_and_its_stability_use_the_linkage_given() -> None:
    usual = G.find_usual_partition(WARD_DISTANCES, 2, seed=1, n_orders=20, linkage=G.Linkage.WARD)
    assert usual.partition == WARD_HALVES
    works = tuple("abcdefg")
    # Ward finds its own halves again in every full draw; average linkage cuts them otherwise.
    ward = G.calc_stability(WARD_DISTANCES, works, WARD_HALVES, seed=1, n_draws=50, linkage=G.Linkage.WARD)
    average = G.calc_stability(
        WARD_DISTANCES, works, WARD_HALVES, seed=1, n_draws=50, linkage=G.Linkage.AVERAGE
    )
    assert min(ward.values()) > max(average.values())
