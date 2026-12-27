# How stories portray the field of doctors, medical researchers and geneticists

Written by `code/analysis/field_portrayal.py`; do not edit. Inputs: `works.csv` and `units.csv` in
`../inputs/codings/` (genetics) and `../inputs/medicine.csv` (the medical works, with their runs and
rules versions; made by `code/medical_portrayals.py`).

- treating: 98 works; left out: 1 not driving, 1 not coded.
- research: 89 works; left out: 9 not driving, 2 not coded.
- genetics: 766 storylines in 560 works; left out: 24 not rated.

What is counted:

- Treating patients and medical research are kept apart, never joined as medicine. A work is judged by
  the activity of the list it was drawn for; one in both lists, by each (the curator, 2026-12-27).
- Medical works in both medical bars: 1. Counted in one bar only, though they show both: 61.
- Medical works that also count in genetics: 11. The bars are not independent.
- Genetics is counted by storylines, as in `../portrayal/`; a medical series is one episode, so there a
  work is a storyline.
- Not driving: the settled coding found that the activity the work was listed for does not drive the
  story. Not coded: the scope check found that no field drives it. Not rated: coded for its themes only;
  each such work is one row.
- Plain counts, not weighted by the draws.
- The figure is what the curator kept (2026-12-27) of a panel that also showed the people.

How to read it:

- The bar of the geneticists is of all the stories about genetics, those with no geneticist included.
- The rules are kinder to treating. Harm with nobody at fault does not count against it unless the story
  blames it, nor does treatment against someone's wishes for their own good; good care that the story
  does not comment on is positive when scenes show it doing somebody good (the curator, 2026-12-26;
  `runs/medical/decisions.md`, decision 13). The genetics sheet has no such rows. Medical research keeps
  the genetics rule on harm, so it is the closer comparison (the session's reading).
- The medical works were found by their dialogue in a subtitle collection, the genetics works drawn from
  this database. The medical lists were drawn with 61 central and 39 relevant works each, to match the
  genetics works; the bars are without the works left out.

Files: `field_portrayal.svg`; `field_counts.csv` (by field and value; what is left out has no share).
