# What goes with a bad image of research

Written by `code/analysis/research_faults.py`; do not edit. Input: `../inputs/research_storylines.csv`, made by
`code/research_storylines.py` from the codings tables, the medical works (`../inputs/medicine.csv`) and the
`facts.json` and `derived.json` of the settled codings; its heading gives the exact rule of each answer. The
runs and the versions of the rules are in `../inputs/medicine.csv` and `../inputs/codings/works.csv`; the
works left out before this table (not rated, not driven by research, not coded) in `../fields/README.md`.

- medical_research: 89 works.
- genetics: 591 storylines in 470 works; left out: 60 where no practitioner does a genetic act, 115 where nobody trained does research.
- 10 works are counted in both fields.

What is counted:

- Medical research: the works of its bar in `../fields/`. Genetics research: the rated storylines, as in
  `../portrayal/`, where a scientist or clinician does a genetic act that is experimental, seeks to know, makes
  or changes something. So its first bar is not the genetics bar of `../fields/`, which has every storyline.
- Used without consent: a subject of the acts was forced, deceived or not told, whoever does the act on
  themselves apart. In genetics the acts are all the genetic ones of those who practise it: thefts, attacks
  and releases count, not only the experiments. None recorded includes those who agreed, those nobody asked
  (animals, corpses, captives coded so) and those whose consent is not stated.
- Hurt, benefit: harm or benefit to somebody's body, life, mind or genome in the research or in what it caused,
  small or deadly alike. What it caused is counted as the coders chained it, with what others did in
  response, what an illness does and, at times, acts that were stopped.
- Wants to help: helping others is among the aims of somebody who does or orders the work, trained or not; the
  same person or another can have other aims.
- In a series coded by storylines, only what happens in the same storyline counts.
- Plain counts, not weighted by the draws; no tests or intervals. The groupings are the session's; the curator
  asked for the comparison and chose the figure (2026-12-27).

How to read it:

- These things go together, so no pair of bars gives the effect of one alone. Where people are used without
  consent somebody is nearly always hurt.
- The sheets tell the coders to count the harm of an experiment against research whatever its intention: part
  of the link between harm and a bad image is in the rules.
- The sheets take lay people as practitioners more easily in genetics (whoever argues for an intervention)
  than in medicine (those who do the work as theirs, or run, fund or command it).
- Harm to a being that the research made (a clone, a creature) does not count as somebody hurt, unless the
  research then uses it as a subject; benefits to it do count. If all harm to made beings counted, the bars
  without harm would be:

| field | bar | as in the figure | negative | made beings counted | negative |
|---|---|---|---|---|---|
| medical_research | nobody hurt | 9 | 11% | 9 | 11% |
| genetics | nobody hurt | 70 | 49% | 55 | 49% |
| medical_research | none of the three problems | 6 | 0% | 6 | 0% |
| genetics | none of the three problems | 19 | 16% | 15 | 7% |

- What some answers leave open:

| field | used without consent | of them, in an act of research | none recorded | of them, some consent not stated | no wish to help | of them, no aim stated |
|---|---|---|---|---|---|---|
| medical_research | 37 | 37 | 52 | 26 | 27 | 0 |
| genetics | 316 | 202 | 275 | 98 | 266 | 8 |

Files: `faults.svg`; `fault_counts.csv` (a row per bar).
