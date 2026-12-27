# Exploration: what goes with a negative portrayal of medical research (2026-12-27)

Question (the curator, 2026-12-27): is it the lack of consent, the risk taken, or the motives? `faults.py` gives the definitions and
prints the tables; `works.csv` has one row per work (the 89 of v1's research bar). `--all` repeats it on the 106 works research drives.
Not reviewed; plain counts, unweighted; the groupings are the session's.

Cautions
- The sheets make coders count the harm of an experiment against research whatever its intention: part of the link with harm is in the rules.
- Consent violated without bodily or mental harm happens in one work, so consent cannot be told from harm there.
- Aims are of the people who do or order the research, from their acts; a work with several people can have both kinds.
- Harm is any harm, small or deadly; harm to others is in what the research acts caused, by the coded chain of causes.

## The same on genetics

`genetics.py` (writes `genetics_storylines.csv`) and `residue.py` (the reasons of the negative storylines with neither violation nor harm).
Main group: the 591 storylines (470 works) where someone trained experiments, seeks to know, or makes or changes something; 706 with any
genetic act of a practitioner; 60 rated storylines have none and are left out. Also unreviewed and unweighted.

- "Adjusted" gives genetics the mix of consent, harm and aims that medical research has. The cells of medical research are small (0 to 28 works).
- Harm to a being that was made is not in `harm`; `residue.py` counts it.
- Genetics adds the consent value `proxy_deceived` to the violations. Practitioners include lay people in genetics only.
- Figure: `faults.svg`, drawn by `figure.py` from the two tables.

## Promoted to v1 (2026-12-27)

The figure is now `results/why_they_fear_us/v1/research_faults/`, from `code/research_storylines.py` and
`code/analysis/research_faults.py`. Its numbers differ a little from the ones here: a subject hurt only by what the
research caused later now counts as hurt, and so does a made being that the research then uses.
