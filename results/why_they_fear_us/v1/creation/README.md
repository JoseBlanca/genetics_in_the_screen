# Is creating life shown worse, whoever the scientist works for?

Written by `code/analysis/scientist_creation.py`; do not edit. Inputs: `../inputs/act_parts.csv`, `../inputs/genetic_care.csv` and the tables in `../inputs/codings/` that
`../deeds/` and `../institutions/` read; their runs and rules versions are in `../README.md`, and the works and rows
left out at each step in the READMEs of those two.

- The cases are the 716 of `../deeds/`, in 360 works: scientists and clinicians with a genetic act on a being. The
  other 285 of the 1001 cases of `../institutions/` are not cases there, for the reasons the deeds README counts.
- 51 cases are not judged in the coding: counted, not in the shares. They are 35 of the 106 who observe, 1 of the 27 who treat,
  3 of the 96 who use, 6 of the 220 who alter, 6 of the 267 who create.
- What they do, what it costs and what it is for are defined in `../deeds/README.md`; who they work for, in
  `../institutions/README.md`. How they are shown is the story's verdict at the start.
- The aim is the person's, over all their genetic acts on beings: a creator who heals may heal in another act.
- To heal or protect: someone who also means to use the being as a tool (a weapon, labour, spare parts...) counts
  under the tool, in any other aim: 24 of those who create and 13 of those who alter. Someone who heals
  and also wants to know, or to have a child, is a healer.
- Part 2 has the 137 cases judged of the companies' scientists, whatever they do, `use` and `treat` included.
- Part 3, rows 2 to 4: direct standardisation. The shares of those who alter are taken inside each kind of employer
  (the three of part 1 and the others), cost or aim, and averaged with the weights these have among the creators. A
  difference that changes much goes with that variable; it does not prove that it is caused by it.
- Shares: one vote per work in each bar; in part 3, one per work among the creators and one among those who alter.
  Not weighted by the draws. A work can be in several bars.
- Bars of fewer than 5 works are not drawn, and those of fewer than 15 are pale (guessed, not measured).
- The curator asked the three questions and chose this panel from a draft (2026-12-25). The comparisons are the
  session's.

How to read it:

- As they are, 63% of the creators against 57% of those who alter are villains; heroes, 6% of the creators against 19%.
  With the same aims: villains, 63% of the creators against 71%; heroes, 6% of the creators against 8%.
  Only those who heal or protect: villains, 46% of the creators against 27%; heroes,
  15% of the creators against 40%. The shares in each aim are in `creation_shares.csv`.
- The aim is part of how a story tells creation, so holding it equal does not clear creation.
- The row of the same aims leans on few cases in one place: 8 of those who alter, in 7 works, want a child or a
  copy of someone, and stand against 48 creators. The last row has 24 creators.
- `creation_shares.csv`: parts 1 and 2, with rows the panel does not draw, and the shares by aim and deed.
  `creation_comparisons.csv`: part 3. `creation_cases.csv`: the cases, sorted by work, unit and participant.
