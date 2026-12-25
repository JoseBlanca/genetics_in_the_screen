"""Tests of what the panels of heroes and villains share (code/analysis/framing_bars.py)."""

import itertools
import re

import framing_bars as B


def _tally(n_works: int) -> B.Tally:
    shares = frozendict(zip(B.Framing, (0.4, 0.3, 0.2, 0.1), strict=True))
    return B.Tally(n_cases=9, n_judged=8, n_people=7, n_works=n_works, shares=shares)


def test_the_cells_are_in_the_order_of_the_columns() -> None:
    assert B.TALLY_COLUMNS == (
        "n_cases",
        "n_judged",
        "n_people",
        "n_works",
        "villain",
        "ambivalent",
        "neutral",
        "hero",
    )
    assert B.format_tally_cells(_tally(6)) == ("9", "8", "7", "6", "0.400", "0.300", "0.200", "0.100")


def test_the_segments_follow_one_another_with_their_colours_and_tooltips() -> None:
    svg = "".join(B.format_segments(_tally(15), B.Box(x=100, y=10, width=200, height=20), "Army"))
    assert svg.startswith("<g opacity='1'>")
    assert re.findall(
        r"<rect x='([\d.]+)' y='10' width='([\d.]+)' height='20' fill='([^']+)'><title>([^<]+)<", svg
    ) == [
        ("100.0", "78.0", "#e34948", "Army: Villain 40% (8 cases, 15 works)"),
        ("180.0", "58.0", "#eda100", "Army: Ambivalent 30% (8 cases, 15 works)"),
        ("240.0", "38.0", "#8a8984", "Army: Neutral 20% (8 cases, 15 works)"),
        ("280.0", "18.0", "#008300", "Army: Hero 10% (8 cases, 15 works)"),
    ]


def test_a_bar_of_fewer_than_fifteen_works_is_pale() -> None:
    assert (
        B.format_segments(_tally(14), B.Box(x=0, y=0, width=200, height=20), "Army")[0]
        == "<g opacity='0.45'>"
    )


def test_the_legend_names_each_colour_in_the_order_of_the_bar() -> None:
    svg = "".join(B.format_head("Title", "Note."))
    swatches = [
        (int(x), colour) for x, colour in re.findall(r"<rect x='(\d+)' y='72'[^>]* fill='([^']+)'", svg)
    ]
    labels = [(float(x), words) for x, words in re.findall(r"<text x='([\d.]+)' y='83.0'[^>]*>([^<]+)<", svg)]
    assert [colour for _, colour in swatches] == ["#e34948", "#eda100", "#8a8984", "#008300"]
    assert [words for _, words in labels] == [
        "Villain",
        "Ambivalent",
        "Neutral",
        "Hero",
        "Note. Pale: fewer than 15 works.",
    ]
    assert [x for x, _ in labels[:4]] == [x + 19 for x, _ in swatches]
    starts = [x for x, _ in swatches]
    assert all(after - before >= 80 for before, after in itertools.pairwise(starts))


def test_a_share_of_zero_has_no_segment_and_a_tiny_one_is_still_seen() -> None:
    shares = frozendict(zip(B.Framing, (0.995, 0.0, 0.0, 0.005), strict=True))
    tally = B.Tally(n_cases=9, n_judged=8, n_people=7, n_works=20, shares=shares)
    svg = "".join(B.format_segments(tally, B.Box(x=0, y=0, width=200, height=20), "Army"))
    assert re.findall(r"width='([\d.]+)' height='20' fill='([^']+)'", svg) == [
        ("197.0", "#e34948"),
        ("0.5", "#008300"),
    ]


def test_what_stands_for_a_bar_with_too_few_works_or_no_case_judged() -> None:
    assert ">too few (8 cases, 1 work)<" in B.format_too_few(_tally(1), 0, 0)
    assert ">none<" in B.format_too_few(B.count_tally([]), 0, 0)
