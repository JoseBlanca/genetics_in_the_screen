"""Tests of the practitioners' counts and endings (code/practitioner_counts.py)."""

import json
from pathlib import Path

import pytest

import practitioner_counts as C
import practitioners as P


def _record(
    participant: str, unit: str = "not_applicable", changes: tuple[tuple[str, str], ...] = (), **values: str
) -> dict[str, object]:
    traits = dict.fromkeys(P.TRAITS, "not_shown") | {"capacity": "scientist"} | values
    if traits["capacity"] not in P.SCIENTIFIC_CAPACITIES:
        traits |= dict.fromkeys(P.SCIENTIST_TRAITS, "not_applicable")
    return {
        "participant": participant,
        "unit": unit,
        "traits": traits,
        "evidence": {},
        "changes": [{"trait": trait, "to": to, "when": "later", "evidence": "x"} for trait, to in changes],
    }


def _write(folder: Path, imdb_id: str, records: list[dict[str, object]]) -> None:
    path = folder / f"{imdb_id}.practitioners.json"
    path.write_text(json.dumps({"imdb_id": imdb_id, "records": records}), encoding="utf-8")


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    """AA: a film scientist. BB: four storylines, a clinician in one. CC: a parent."""
    _write(tmp_path, "tt1", [_record("AA", fate="downfall", fate_as="punishment", warmth="cold")])
    _write(
        tmp_path,
        "tt2",
        [
            _record("BB", "u1", fate="success", fate_as="reward"),
            _record("BB", "u2", fate="downfall", fate_as="neither"),
            _record("BB", "u3"),
            _record("BB", "u4", capacity="clinician", fate="success", fate_as="reward"),
            _record("CC", "u1", capacity="parent", fate="downfall", fate_as="punishment"),
        ],
    )
    return tmp_path


def _get_row(rows: tuple[C.ValueCount, ...], group: str, trait: str, value: str) -> C.ValueCount:
    (row,) = [row for row in rows if (row.group, row.trait, row.value) == (group, trait, value)]
    return row


def test_each_person_has_one_vote_shared_among_their_storylines(folder: Path) -> None:
    votes = C.read_votes(folder)
    assert [(vote.participant, vote.unit, vote.weight) for vote in votes] == [
        ("AA", "not_applicable", 1.0),
        ("BB", "u1", 0.25),
        ("BB", "u2", 0.25),
        ("BB", "u3", 0.25),
        ("BB", "u4", 0.25),
        ("CC", "u1", 1.0),
    ]


def test_the_same_id_in_two_works_is_two_people(tmp_path: Path) -> None:
    _write(tmp_path, "tt1", [_record("AA")])
    _write(tmp_path, "tt2", [_record("AA")])
    assert [vote.weight for vote in C.read_votes(tmp_path)] == [1.0, 1.0]


def test_shares_are_of_the_votes_where_the_story_shows_a_value(folder: Path) -> None:
    rows = C.count_values(C.read_votes(folder))
    downfall = _get_row(rows, "scientist", "fate", "downfall")
    # Shown for scientists: AA downfall 1, BB success 0.25, BB downfall 0.25.
    assert (downfall.votes, downfall.shown_votes) == pytest.approx((1.25, 1.5))
    assert downfall.share == pytest.approx(0.8333, abs=1e-4)
    assert (downfall.n_records, downfall.n_people, downfall.n_works) == (2, 2, 2)


def test_not_shown_is_counted_and_has_no_share(folder: Path) -> None:
    row = _get_row(C.count_values(C.read_votes(folder)), "scientist", "fate", "not_shown")
    assert row.votes == pytest.approx(0.25)
    assert row.share == C.NO_SHARE


def test_scientists_and_clinicians_are_also_counted_together(folder: Path) -> None:
    rows = C.count_values(C.read_votes(folder))
    assert _get_row(rows, "scientist_or_clinician", "fate", "success").votes == pytest.approx(0.5)
    assert _get_row(rows, "scientist", "fate", "success").votes == pytest.approx(0.25)


def test_scientist_only_traits_have_no_rows_for_a_parent(folder: Path) -> None:
    rows = C.count_values(C.read_votes(folder))
    assert not [row for row in rows if row.group == "parent" and row.trait == "warmth"]


def test_a_value_no_one_has_is_counted_as_zero(folder: Path) -> None:
    row = _get_row(C.count_values(C.read_votes(folder)), "parent", "fate", "mixed")
    assert (row.votes, row.n_records) == (0.0, 0)


def test_a_group_with_nothing_shown_has_no_share(folder: Path) -> None:
    assert _get_row(C.count_values(C.read_votes(folder)), "parent", "remorse", "none").share == C.NO_SHARE


def test_endings_cross_fate_with_how_it_is_presented(folder: Path) -> None:
    pairs = {
        (pair.group, pair.fate, pair.fate_as): pair.votes for pair in C.count_endings(C.read_votes(folder))
    }
    assert pairs["scientist", "downfall", "punishment"] == pytest.approx(1.0)
    assert pairs["scientist", "downfall", "neither"] == pytest.approx(0.25)
    assert pairs["parent", "downfall", "punishment"] == pytest.approx(1.0)
    assert ("scientist", "not_shown", "not_shown") not in pairs


def test_an_unknown_value_is_an_error_that_names_it(tmp_path: Path) -> None:
    _write(tmp_path, "tt9", [_record("AA", fate="doom")])
    with pytest.raises(ValueError, match="tt9.*AA.*fate.*doom"):
        C.read_votes(tmp_path)


def test_a_repeated_record_is_an_error(tmp_path: Path) -> None:
    _write(tmp_path, "tt9", [_record("AA"), _record("AA")])
    with pytest.raises(ValueError, match="tt9.*AA.*twice"):
        C.read_votes(tmp_path)


def test_an_empty_folder_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no codings"):
        C.read_votes(tmp_path)


def test_records_people_and_works_are_counted_apart(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "tt1",
        [
            _record("AA", "u1", fate="downfall"),
            _record("AA", "u2", fate="downfall"),
            _record("BB", "u1", fate="downfall"),
        ],
    )
    _write(tmp_path, "tt2", [_record("AA", fate="downfall"), _record("DD", fate="success"), _record("EE")])
    row = _get_row(C.count_values(C.read_votes(tmp_path)), "scientist", "fate", "downfall")
    assert (row.n_records, row.n_people, row.n_works, row.votes) == (4, 3, 2, 3.0)
    assert (row.shown_people, row.shown_works, row.shown_votes) == (4, 2, 4.0)


def test_scientists_have_rows_for_the_scientist_only_traits(folder: Path) -> None:
    assert _get_row(C.count_values(C.read_votes(folder)), "scientist", "warmth", "cold").votes == 1.0


def test_a_change_counts_for_the_value_it_leads_to(tmp_path: Path) -> None:
    """Three scientists: committed and then regretful; committed; aligned, coerced, aligned again."""
    attitude = "attitude_to_own_work"
    _write(
        tmp_path,
        "tt1",
        [
            _record("AA", attitude_to_own_work="committed", changes=((attitude, "regretful"),)),
            _record("BB", attitude_to_own_work="committed"),
            _record(
                "CC",
                organisation="aligned",
                changes=(("organisation", "coerced"), ("organisation", "aligned")),
            ),
        ],
    )
    rows = C.count_values(C.read_votes(tmp_path))
    regretful = _get_row(rows, "scientist", attitude, "regretful")
    assert (regretful.votes, regretful.share, regretful.ever_votes, regretful.ever_share) == (
        0.0,
        0.0,
        1.0,
        0.5,
    )
    committed = _get_row(rows, "scientist", attitude, "committed")
    assert (committed.votes, committed.ever_votes) == (2.0, 2.0)
    assert _get_row(rows, "scientist", "organisation", "aligned").ever_votes == 1.0
    assert _get_row(rows, "scientist", "organisation", "coerced").ever_votes == 1.0


def test_endings_count_records_people_and_works(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "tt1",
        [
            _record("AA", "u1", capacity="authority", fate="downfall", fate_as="punishment"),
            _record("AA", "u2", capacity="authority", fate="downfall", fate_as="punishment"),
            _record("BB", "u1", capacity="other", fate="success", fate_as="not_shown"),
        ],
    )
    assert C.count_endings(C.read_votes(tmp_path)) == (
        C.EndingCount(
            group="authority",
            fate="downfall",
            fate_as="punishment",
            n_records=2,
            n_people=1,
            n_works=1,
            votes=1.0,
        ),
        C.EndingCount(
            group="other", fate="success", fate_as="not_shown", n_records=1, n_people=1, n_works=1, votes=1.0
        ),
    )


@pytest.mark.parametrize(
    ("values", "message"),
    [
        ({"capacity": "not_shown"}, "capacity"),
        ({"warmth": "not_applicable"}, "warmth"),
        ({"fate": "not_applicable"}, "fate"),
    ],
    ids=["capacity not shown", "scientist trait not applicable", "fate not applicable"],
)
def test_a_sentinel_out_of_place_is_an_error(tmp_path: Path, values: dict[str, str], message: str) -> None:
    record = _record("AA")
    record["traits"] = dict.fromkeys(P.TRAITS, "not_shown") | {"capacity": "scientist"} | values
    _write(tmp_path, "tt1", [record])
    with pytest.raises(ValueError, match=f"AA.*{message}"):
        C.read_votes(tmp_path)


def test_a_scientist_only_trait_of_a_parent_is_an_error(tmp_path: Path) -> None:
    record = _record("AA")
    record["traits"] = dict.fromkeys(P.TRAITS, "not_shown") | {"capacity": "parent", "warmth": "cold"}
    _write(tmp_path, "tt1", [record])
    with pytest.raises(ValueError, match="AA"):
        C.read_votes(tmp_path)


def test_a_missing_trait_is_named(tmp_path: Path) -> None:
    record = _record("AA")
    record["traits"] = {trait: "not_shown" for trait in P.TRAITS if trait != "remorse"} | {
        "capacity": "scientist"
    }
    _write(tmp_path, "tt1", [record])
    with pytest.raises(ValueError, match="missing.*remorse"):
        C.read_votes(tmp_path)


def test_a_file_named_for_another_work_is_an_error(tmp_path: Path) -> None:
    _write(tmp_path, "tt1", [_record("AA")])
    (tmp_path / "tt1.practitioners.json").rename(tmp_path / "tt2.practitioners.json")
    with pytest.raises(ValueError, match="tt2.*tt1"):
        C.read_votes(tmp_path)


def test_a_change_to_an_unknown_value_is_an_error(tmp_path: Path) -> None:
    _write(tmp_path, "tt1", [_record("AA", warmth="cold", changes=(("warmth", "tepid"),))])
    with pytest.raises(ValueError, match="AA.*warmth.*tepid"):
        C.read_votes(tmp_path)


def test_there_is_a_bar_for_each_capacity_but_other(folder: Path) -> None:
    _write(folder, "tt3", [_record("DD", capacity="authority", fate="mixed", fate_as="neither")])
    _write(folder, "tt4", [_record("EE", capacity="other", fate="success", fate_as="reward")])
    bars = C.make_group_bars(C.count_values(C.read_votes(folder)), "fate", C.FATE_SEGMENTS)
    assert [(bar.label, [(seg.label, seg.votes) for seg in bar.segments if seg.votes]) for bar in bars] == [
        ("Scientists", [("Success", 0.25), ("Downfall", 1.25)]),
        ("Clinicians", [("Success", 0.25)]),
        ("Parents", [("Downfall", 1.0)]),
        ("Authorities", [("Mixed", 1.0)]),
    ]


def test_bars_that_leave_out_a_value_of_the_sheet_are_an_error(folder: Path) -> None:
    with pytest.raises(ValueError, match="mixed"):
        C.make_group_bars(
            C.count_values(C.read_votes(folder)), "fate", [s for s in C.FATE_SEGMENTS if s[0] != "mixed"]
        )


def test_bars_show_each_share_and_the_votes_behind_it() -> None:
    bar = C.Bar(
        "Scientists", "fate", (C.Segment("Success", 1.0, "#008300"), C.Segment("Downfall", 4.0, "#e34948"))
    )
    svg = C.format_bars_svg(title="How they end", subtitle="", bars=(bar,))
    # 540 wide: 108 and 432, each less the gap of 2.
    assert "width='106.0'" in svg
    assert "width='430.0'" in svg
    assert ">20%</text>" in svg
    assert ">80%</text>" in svg
    assert ">5.0</text>" in svg
    assert ">Votes</text>" in svg


def _write_works(tmp_path: Path, *rows: str) -> Path:
    path = tmp_path / "works.csv"
    path.write_text("\n".join(("imdb_id,title,track", *rows)) + "\n", encoding="utf-8")
    return path


def test_tags_only_works_are_left_out(folder: Path) -> None:
    tracks = C.read_tracks(_write_works(folder, "tt1,One,tags_only", "tt2,Two,full", "tt3,Three,full"))
    kept, left_out = C.leave_out_tags_only(C.read_votes(folder), tracks)
    assert {vote.imdb_id for vote in kept} == {"tt2"}
    assert {vote.imdb_id for vote in left_out} == {"tt1"}


def test_a_coded_work_missing_from_the_works_table_is_an_error(folder: Path) -> None:
    tracks = C.read_tracks(_write_works(folder, "tt1,One,full"))
    with pytest.raises(ValueError, match="tt2"):
        C.leave_out_tags_only(C.read_votes(folder), tracks)


@pytest.mark.parametrize(
    ("rows", "message"),
    [(("tt1,One,partial",), "tt1.*partial"), (("tt1,One,full", "tt1,One,full"), "tt1.*twice")],
    ids=["unknown track", "work listed twice"],
)
def test_a_bad_works_table_is_an_error(tmp_path: Path, rows: tuple[str, ...], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        C.read_tracks(_write_works(tmp_path, *rows))


def test_the_run_writes_the_tables_and_each_chart(
    folder: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    out = tmp_path / "out"
    _write(folder, "tt5", [_record("ZZ", fate="downfall", fate_as="neither")])
    works = _write_works(tmp_path, "tt1,One,full", "tt2,Two,full", "tt5,Five,tags_only")
    arguments = ["--codings", str(folder), "--works", str(works), "--out", str(out)]
    monkeypatch.setattr("sys.argv", ["practitioner_counts.py", *arguments])
    C.main()
    traits = (out / "trait_counts.csv").read_bytes().decode().split("\n")
    assert traits[0] == (
        "group,trait,value,n_records,n_people,n_works,votes,shown_people,shown_works,shown_votes,share,"
        "ever_votes,ever_share"
    )
    assert "scientist,fate,downfall,2,2,2,1.2500,2,2,1.5000,0.8333,1.2500,0.8333" in traits
    endings = (out / "endings.csv").read_bytes().decode().split("\n")
    assert endings[0] == "group,fate,fate_as,n_records,n_people,n_works,votes"
    assert "scientist,downfall,neither,1,1,1,0.2500" in endings
    assert ">Downfall</text>" in (out / "fates.svg").read_text(encoding="utf-8")
    assert ">Punishment</text>" in (out / "presented_as.svg").read_text(encoding="utf-8")
