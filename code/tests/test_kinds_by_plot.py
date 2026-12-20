"""Tests of the kinds of main scientist in each plot group (code/analysis/kinds_by_plot.py)."""

import re

import pytest

import kinds_by_plot as K
from kinds_by_plot import Kind, Plot


def test_a_person_has_one_vote_shared_among_their_grouped_storylines() -> None:
    people = (K.Person(imdb_id="tt1", participant="A", name="A", kind=Kind.RUTHLESS),)
    storylines = {("tt1", "A"): ("u1", "u2", "u3")}
    plots = {("tt1", "u1"): Plot.CREATURE, ("tt1", "u2"): Plot.GERM}  # u3 is not grouped
    votes, left_out = K.count_votes(people, storylines, plots)
    assert votes[Kind.RUTHLESS, Plot.CREATURE] == pytest.approx(0.5)
    assert votes[Kind.RUTHLESS, Plot.GERM] == pytest.approx(0.5)
    assert left_out == ()


def test_a_person_in_no_grouped_storyline_is_left_out() -> None:
    people = (K.Person(imdb_id="tt1", participant="A", name="A", kind=Kind.CARING),)
    votes, left_out = K.count_votes(people, {("tt1", "A"): ("u1",)}, {})
    assert sum(votes.values()) == 0
    assert left_out == people


def test_a_person_without_storylines_is_an_error() -> None:
    people = (K.Person(imdb_id="tt1", participant="A", name="A", kind=Kind.CARING),)
    with pytest.raises(ValueError, match="tt1 A"):
        K.count_votes(people, {}, {})


def test_the_bands_are_as_thick_as_their_votes() -> None:
    votes = {(Kind.RUTHLESS, Plot.CREATURE): 3.0, (Kind.CARING, Plot.CREATURE): 1.0}
    svg = K.format_sankey_svg(votes, n_people=4)
    heights = sorted(float(h) for h in re.findall(r"data-votes='[^']+' data-height='([\d.]+)'", svg))
    assert heights[1] == pytest.approx(3 * heights[0])
