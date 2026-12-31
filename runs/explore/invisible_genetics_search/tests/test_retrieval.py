"""Tests of the retrieval functions, on dialogue written by hand."""

import math
import re
import zipfile
from pathlib import Path

import pytest

import retrieval as r

QUERIES_TEXT = (Path(__file__).resolve().parents[1] / "queries.toml").read_text(encoding="utf-8")
QUERIES = r.parse_queries(QUERIES_TEXT)
NOWHERE = r.Place(0, 0, 0)
BASIC = {"titleType": "movie", "primaryTitle": "A", "isAdult": "0", "startYear": "1950", "genres": "Drama"}


def names(domain: str, *lines: str) -> set[str]:
    return {n for n in r.search_title(QUERIES, lines)[domain]}


@pytest.mark.parametrize(
    ("domain", "query", "line"),
    [
        (
            "breeding",
            "application:cross",
            "I crossed the red one with a wild rose. Finest flowers in the county.",
        ),
        ("breeding", "application:improve_stock", "A new bull would improve the herd."),
        ("breeding", "application:variety", "He made a new variety of wheat."),
        ("breeding", "application:selective_breeding", "We only breed from the best."),
        ("brewing", "application:yeast_strain", "It's our own strain of yeast that makes this beer."),
        ("insulin", "application:insulin", "She needs her insulin."),
        ("insulin", "application:insulin_source", "They used to extract insulin from pigs."),
        ("tumour", "application:marker", "Your breast cancer is HER2 positive."),
        ("tumour", "application:tailored", "The drug targets the tumor."),
        ("prenatal", "application:named_test", "They want me to have an amnio."),
        ("prenatal", "application:condition_foreseen", "You are pregnant, and the baby has Down's."),
        ("transplant", "application:a_match", "Your brother is a match. He can give you a kidney."),
        ("transplant", "application:tissue_typing", "The kidney needs tissue typing."),
        ("forensic", "application:trace_compared", "The hair found on the victim matches yours."),
        ("forensic", "application:sample_taken", "Detective, we'll need a cheek swab."),
        ("forensic", "application:lab_match", "We ran the blood. It's a match."),
        ("forensic", "application:body_traces", "They found semen on the victim."),
        ("forensic", "kinship:paternity", "I want a paternity test."),
        ("breeding", "application:breed_animals", "He breeds horses, like his father."),
        ("breeding", "application:cross", "It's a cross between a sheep and a goat."),
        ("brewing", "application:other_culture", "The sake needs koji."),
        ("prenatal", "application:something_wrong", "The tests say something's wrong with the baby."),
        ("tumour", "application:tumour_kind", "This tumor responds well to a new drug."),
    ],
)
def test_application_is_found_in_ordinary_words(domain: str, query: str, line: str) -> None:
    assert query in names(domain, line)


@pytest.mark.parametrize(
    ("domain", "query", "line"),
    [
        ("transplant", "application:a_match", "You two are a perfect match."),
        ("brewing", "application:yeast_any", "It is only a yeast infection."),
        ("breeding", "application:variety", "A new breed of cop."),
        ("forensic", "application:sample_taken", "The nurse took a blood sample."),
        ("breeding", "application:cross", "It's a cross between a pedal scooter and a gas plant."),
        ("forensic", "application:sample_taken", "Police! Let the swab find his own rum."),
        ("forensic", "application:blood_group_crime", "We need a positive identification of the victim."),
        ("forensic", "application:body_traces", "The clinic keeps sperm in a refrigerator."),
        ("prenatal", "application:test_unborn", "They took some fluid from the womb of the pregnant girl."),
        ("forensic", "kinship:paternity", "Another maternity case coming in."),
        ("insulin", "application:insulin", "The insulin spike from the candies."),
        ("transplant", "application:tissue_typing", "Type and cross-match four units. The donor blood."),
        ("tumour", "application:tumour_kind", "What kind of cancer was it?"),
        ("tumour", "application:marker", "Room HER2 is down the hall."),
    ],
)
def test_ambiguous_words_need_their_setting(domain: str, query: str, line: str) -> None:
    assert query not in names(domain, line)


def test_opportunity_needs_three_different_terms_within_the_window() -> None:
    filler = ["Yes."] * 12
    assert "opportunity" not in names("transplant", "A transplant.", "Another transplant.", "The surgeon.")
    assert "opportunity" in names(
        "transplant", "A transplant.", "Dialysis.", *filler[:10], "The surgeon is here."
    )
    assert "opportunity" not in names(
        "transplant", "A transplant.", "Dialysis.", *filler, "The surgeon is here."
    )


def test_opportunity_is_defined_without_the_application() -> None:
    assert "opportunity" not in names("transplant", "Are you a match?", "We tested the family.")
    assert "opportunity" not in names("insulin", "Insulin.", "The doctor has insulin.")


def test_a_phrase_broken_between_lines_is_found_at_its_first_line() -> None:
    found = r.search_title(QUERIES, ["No.", "It is a paternity", "test."])
    assert found["forensic"]["kinship:paternity"] == [1]


def test_an_optional_space_is_optional() -> None:
    assert "application:cross" in names("breeding", "We crossbreed sheep.")
    assert "application:cross" in names("breeding", "We cross breed sheep.")


def test_no_application_query_needs_a_genetic_word() -> None:
    words = re.compile(r"gene|dna|genom|chromos|heredi|mutat")
    applications = [q for d in QUERIES.domains for q in d.queries if q.role == "application"]
    assert len(applications) > 20
    assert [q.id for q in applications if words.search(q.pattern.pattern)] == []


def test_attribution_leaves_out_the_name_gene() -> None:
    assert r.find_attribution(QUERIES, ["Hello, Gene.", "It's in the genes.", "DNA."]) == (1, 2)


def test_a_series_is_never_in_both_halves_and_halves_are_both_used() -> None:
    splits = {r.get_split(f"tt{i:07d}") for i in range(50)}
    assert splits == {"development", "test"}
    title = make("tt0000009", "tt0000005", "tvEpisode")
    other = make("tt0000008", "tt0000005", "tvEpisode")
    assert title.split == other.split
    assert title.cluster == "tt0000005"


def make(imdb: str, series: str = "", kind: str = "movie") -> r.Title:
    member = r.Member(name="m", imdb=imdb, series=series, folder="1950", size=1, place=NOWHERE)
    basics = {imdb: BASIC | {"titleType": kind}, "tt0000005": BASIC | {"titleType": "tvSeries"}}
    title = r.make_title(member, 1, basics, {}, frozenset())
    assert isinstance(title, r.Title)
    return title


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"genres": "Documentary,Drama"}, "non-fiction: Documentary"),
        ({"genres": "\\N"}, "no genre in IMDb"),
        ({"isAdult": "1"}, "adult title"),
        ({"titleType": "videoGame"}, "game, podcast or music video"),
        ({"titleType": "tvEpisode"}, "episode of an unknown series"),
    ],
)
def test_titles_left_out_have_a_reason(change: dict[str, str], reason: str) -> None:
    member = r.Member(name="m", imdb="tt0000001", series="", folder="1950", size=1, place=NOWHERE)
    assert r.make_title(member, 1, {"tt0000001": BASIC | change}, {}, frozenset()) == reason


def test_the_largest_file_stands_for_the_title() -> None:
    small = r.parse_member("OpenSubtitles/raw/en/1990/12_34_1_2/5.xml", 10, NOWHERE)
    large = r.parse_member("OpenSubtitles/raw/en/1990/12_34_1_2/6.xml", 20, NOWHERE)
    assert small is not None
    assert large is not None
    assert r.select_largest([small, large]) == {"tt0000012": (large, 2)}
    assert large.series == "tt0000034"
    assert r.parse_member("OpenSubtitles/raw/en/1990/", 0, NOWHERE) is None


def test_sampling_probability_is_the_share_of_the_cell(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(r, "CELL_TARGET", 2)
    titles = [make(f"tt{i:07d}") for i in range(10, 30)]
    drawn = r.select_sample(titles)
    n_development = sum(t.split == "development" for t in titles)
    assert len(drawn) == 4
    assert {p for t, p in drawn if t.split == "development"} == {2 / n_development}
    assert drawn == r.select_sample(reversed(titles))


def test_wilson_interval() -> None:
    # statsmodels: proportion_confint(8, 10, method='wilson')
    assert r.calc_wilson(8, 10) == pytest.approx((0.4901625, 0.9433178), abs=1e-6)
    assert r.calc_wilson(0, 20)[0] == 0.0


def test_weighted_ratio_counts_only_the_denominator() -> None:
    rows = [
        r.Observation("a", 1.0, numerator=True, denominator=True),
        r.Observation("b", 3.0, numerator=False, denominator=True),
        r.Observation("c", 5.0, numerator=True, denominator=False),
    ]
    assert r.calc_ratio(rows) == pytest.approx(0.25)
    assert math.isnan(r.calc_ratio(rows[2:]))


def test_cluster_interval_is_wider_when_the_hits_share_a_series() -> None:
    alone = [r.Observation(f"c{i}", 1.0, numerator=i < 10, denominator=True) for i in range(100)]
    shared = [r.Observation(f"c{i // 10}", 1.0, numerator=i < 10, denominator=True) for i in range(100)]
    low, high = r.calc_cluster_interval(alone, seed=1)
    low_shared, high_shared = r.calc_cluster_interval(shared, seed=1)
    assert low < 0.1 < high
    assert high_shared - low_shared > high - low


def test_lines_and_origin_are_read_from_the_file() -> None:
    xml = '<s id="1">\n<time id="T1S" value="0" />\nHello &amp; you\n</s><s id="2"> </s><meta><original>French</original></meta>'
    assert r.parse_lines(xml) == ("Hello & you",)
    assert r.parse_origin(xml) == {"original": "French"}


def test_a_file_is_read_at_its_place_and_checked(tmp_path: Path) -> None:
    path = tmp_path / "a.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("first.xml", "first")
        archive.writestr("second.xml", "sécond")
        info = archive.getinfo("second.xml")
    place = r.Place(info.header_offset, info.compress_size, info.CRC)
    with path.open("rb") as f:
        assert r.read_member(f, place) == "sécond"
        with pytest.raises(ValueError, match="damaged"):
            r.read_member(f, r.Place(place.offset, place.compressed_size, 1))
        with pytest.raises(ValueError, match="no deflated file"):
            r.read_member(f, r.Place(place.offset + 1, place.compressed_size, place.crc))
