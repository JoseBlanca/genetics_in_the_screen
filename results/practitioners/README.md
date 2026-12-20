# Practitioners: counts and endings

Made by `uv run code/practitioner_counts.py` on 2026-12-20 from the settled practitioner codings,
`runs/codification/practitioners_trial2/settled/` (sheet draft 5), and the `track` of
`results/codings/works.csv` (run `runs/archive/codification_trial100`): 331 people in 88 works, 400
person-and-storyline records. 180 of the people are scientists or clinicians, in 79 works.

Of the pilot's 98 works, 10 are not counted:

- the 7 tags-only works (the curator, 2026-12-20), where genetics is marginal: tt0094739, tt0131484,
  tt0214137, tt0825346 and tt3512956, with 11 people coded, and tt0002241 and tt1256105, with none;
- 3 works with no individual practitioner: tt0003890 and tt0557346 (none) and tt0076458 (only
  organisations).

- `trait_counts.csv`: each trait by group of people. `votes` adds one vote per person, shared
  equally among the storylines they appear in (curator, 2026-12-20; `docs/rulings.md`, "Analysis of
  the pilot", 10). `share` is of `shown_votes`, the votes where the story shows a value; the rest
  is the row `not_shown`. `shown_people` and `shown_works` are the people and works behind it. The
  group `scientist_or_clinician` adds the first two capacities together.
- `endings.csv`: how the story leaves the person, by how it presents that ending. The records with no
  ending shown are left out.
- `fates.svg`, `presented_as.svg`: the endings of scientists, clinicians, parents and authorities.
  The number at the right is the votes behind the bar.

How to read them:

- **Before and after a turn.** The sheet gives the value before the story turns and records the turn
  apart (P4). `share` is before any turn; `ever_share` adds those who change to the value, so a trait's
  ever shares add up to more than 1. Scientists and clinicians who regret their work: 5% and 14%.
  A change that starts from `not_shown` cannot be recorded, so `ever_share` is a lower bound.
- The storylines of a person are those they are coded in, not all those the facts name them in.
- Capacity is set per storyline, so a person can add part of a vote to two groups, and `n_people`
  added over the capacities is more than 331. The votes add up to 331.
- `other` holds test subjects and people who do no genetic work. It is in the tables and not in the
  charts.
- People are nested in works: a work with many practitioners weighs more than one with a single
  scientist. `n_works` says how many works are behind each value.
- "Shown" is not "true of them": a trait is coded only when the story shows it, and stories may show
  the marked value (obsessive) more readily than the ordinary one (balanced).
- The coders knew how each story ends when they coded the traits, so a link between a trait and an
  ending may be partly the coders'.
