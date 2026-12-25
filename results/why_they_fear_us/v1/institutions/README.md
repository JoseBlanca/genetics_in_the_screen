# Heroes or villains, by who the scientists work for

Written by `code/analysis/scientist_institutions.py`; do not edit. Inputs: `works.csv`, `practitioners.csv`,
`scientists.csv`, `participants.csv` and `traits.csv` in `../inputs/codings/`; their runs and rules versions are in
`../README.md`, except those of `traits.csv`: the practitioners sheet was coded apart, and the trial's works have an
earlier draft of it (`runs/codification/practitioners_trial2/`), settled before the rule of 2026-12-22 that someone
who serves an organisation outwardly for a private aim is on their own account.

- A case is one scientist or clinician, a single person, in one storyline, among the practitioners: those who do,
  order, pay or argue for genetic work. 1001 cases, 887 people.
- The works at each step:
  - 584: coded;
  - 540: with a practitioner;
  - 500: with a scientist or clinician among them;
  - 432: with a single person among these;
  - 432: with a case;
  - 420: with a case judged in the coding;
- Of the 2373 rows of the practitioners table, 959 are not scientists or clinicians and
  413 are groups of them, organisations or populations: not cases (organisations are in the third part).
- 84 cases are not judged in the coding: counted, not in the shares.
- There are more cases than in `../deeds/`, which needs an act of their own on a being.
- How they are shown is the story's verdict at the start; it changes later in 120 cases. Those who serve a
  powerful institution and turn against it have a second bar, by the last verdict (the curator, 2026-12-25); the last
  verdict of every case is in `scientist_cases.csv` (`framing_end`).
- Who they work for is their affiliation at the start of the work, one for the whole work even if it changes. The
  powerful institutions are companies, the army and the government: 476 cases, the ones of the second part.
- On their own: 191 cases with no institution. 17 of them are people for whom the question hardly arises (the
  facts sheet says they act for none): 26% villains, 43% heroes; the other 174: 62% villains, 17% heroes.
  48 of the 191 serve, are forced by or oppose someone all the same, a patron for example.
- Where they stand is their relation to whoever the genetic work is done for, at the start of the storyline
  (practitioners sheet, `organisation`). It can be someone other than the employer: some are forced by an armed band,
  and some of those on their own account have left the institution or work apart from it; others use it for aims of
  their own. Those who serve it are split by whether they ever turn against it; other changes are not shown.
- The institutions of the third part are the organisations among the practitioners: 456 cases, 316 works
  (62 not judged). They do, order, pay or argue for genetic work; others in the stories are not counted.
- Shares: one vote per work in each bar, shared among its cases there. Not weighted by the draws. A work can be in
  several bars, so the works of the bars add up to more than the works.
- Bars of fewer than 5 works are not drawn, and those of fewer than 15 are pale (guessed, not measured).
- The curator asked the question and chose this panel from a draft (2026-12-25). The groups are the session's.

How to read it:

- Where they stand is close to the verdict itself: a story that excuses a scientist may do it by making them a
  captive or a rebel. The second part shows how the blame is placed, not what causes it.
- `institution_shares.csv`: one row per bar, and with `drawn` no the affiliations and positions left out of the
  panel (`n_people`, `n_works` and the shares are of the cases judged). `scientist_cases.csv` and
  `institution_cases.csv`: the cases, sorted by work, unit and participant.
