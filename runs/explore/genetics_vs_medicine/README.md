# Exploration: genetics against treating and medical research (2026-12-27)

**The portrayal of the fields was promoted 2026-12-27** to `code/analysis/field_portrayal.py` (results in
`results/why_they_fear_us/v1/fields/`). The people and the other cuts stay here, not reviewed.

Question (the curator, 2026-12-27): how does the portrayal of genetics compare with that of medical doctors? Not reviewed; plain
counts, not weighted by the draws; no tests or intervals. Scripts: `compare.py` (tables `shares.csv`, `storylines.csv`), `by_aim.py`, `panel.py` (figure `panel.svg`).

- **Genetics:** the 584 works of the v1 snapshot, 560 of them rated (766 storylines). Batch 3 is in it, as in v1, although
  `runs/codification/coordination.md` still calls it a hold-out.
- **Treating** (98 works) and **research** (89): the works of each list whose settled coding has that activity driving the story,
  judged by it (decision 8). Left out: three never coded, and ten where the listed activity turned out not to drive the story.
  A work can be in both groups, and some are also among the genetics works.
- **People:** single persons with training (scientist or clinician), not sponsors, whom the work judges; one vote per storyline.

Cautions
- The rules are milder for treating than for genetics: blameless harm, and treatment against someone's wishes, do not count
  against it (decision 13). Medical research keeps the genetics rule on harm, so it is the like-for-like comparison.
- The tag for experiments without consent is set for a whole series, so the genetics rows of that cut are works, not storylines.
- Warnings E1-E5 were added for the medical works, after the genetics works were coded: genetics cannot have them. A1-A10 and B1-B4
  are mostly worded for genetics. Only B5 and B8 (and A6, with care) compare across groups.
- Medical works found by their dialogue in the subtitle collection; genetics works from the project's database. Series: one episode in
  medicine, storylines in genetics.
