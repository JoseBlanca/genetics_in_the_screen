# Exploration: what practitioners seek (2026-12-28)

**Promoted to v1 (2026-12-28):** the rules are now in `code/practitioner_intentions.py`, the figure in `code/analysis/intention_outcome.py`, the results in
`results/why_they_fear_us/v1/intentions/`, and `armies.csv` in `source_data/army_stances.csv`. Two rules changed on the way (the curator, 2026-12-28): the
aims are those of the acts of each column, and what is made does not tell what its maker seeks. So the numbers here are not those of v1. This folder is not
updated, and `intentions.py` no longer runs with today's `code/harm_cells.py`.

The curator's schema: in science (generating knowledge), unselfish (shared knowledge itself) or selfish (prestige, secret or private knowledge); in technology, unselfish
(helping people or nature) or selfish. First count, not reviewed, rules not yet decided by the curator.

`intentions.py` writes `people.csv` (a row per practitioner, story and column) and `counts.csv`. The columns and stories are those of `code/harm_cells.py`.

- Counted: a practitioner of the field who does or orders an act of the column. Percentages are of these people, not of stories; one can be in both columns of genetics.
- Unselfish: the aims "to help" (benevolent) and "knowledge" (curiosity). For oneself: money, power, a private goal, revenge, to harm, and prestige. A cause: ideology, the army.
- Prestige: the motives reputation or ambition in the person's acts of the column. 28 to 39% of the people have no motive stated in any act, so it is an undercount.

Limits
- The aim "curiosity" is defined in the sheet as knowledge for its own sake, scientific ambition or fame: "knowledge" here mixes the two.
- "Private goal" includes helping one's own child, which the sheet codes as private goal and to help together.
- The aims are those of the person's whole work, not of each act: in genetics the same aims count in research and in technology.
- `hides` (does an act of concealing) is no measure of secret knowledge: most are lies to escape or to protect somebody.

# Intention and outcome (2026-12-28)

Decided by the curator: intentions are read from the practitioner's own point of view. A eugenicist who believes he helps humanity means well; so does somebody who
wants to cure a loved one; wanting to win an argument can be selfish. Telling shared knowledge from prestige waits for a later recoding.

Set by the session:
- Meaning well: to help, for knowledge, for a cause (ideology), or a private goal for a loved one (coded with "to help", or with love or compassion
  among the motives of the person's acts). Selfish or to harm: money, power, revenge, harm, prestige, or any other private goal. "Mixed": both.
- How it turns out: the coders' judgement of how the work of the field turns out in the work as a whole (`intervention_outcome`), not of each person's acts. In a series told in
  several storylines it is one judgement for the series, and it is the same for genetic research and technology.
- `by_work.py` counts each work once, by its central practitioners: all mean well, or somebody is mixed, selfish or wants harm. Works without a central practitioner of the column
  are not in it. This is the main table; `turns_out.py` counts people, who share the outcome of their work with the others in it.
- `outcomes.py` counts benefit and harm to others act by act. It says little: far down the chain somebody nearly always gains and somebody loses.
- Armies (the curator, 2026-12-28): one that defends means well, one that invades is selfish. The codings do not tell them apart, so the session read the plots of the 33 works
  where it could matter: `armies.csv` has those where the plot tells it, with the reason. For the rest (a laboratory that makes a weapon) the person's other aims decide; without
  any, the intention is not stated. Before this, all armies counted as meaning well; it moved no share of the main table by more than one or two points.

`figure.py` draws `intention_outcome.svg` from `by_work_counts.csv`.
