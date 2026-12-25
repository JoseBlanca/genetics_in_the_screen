# Exploration: what scientists do, crossed with who they work for (2026-12-25)

**Promoted (2026-12-25)** to `results/why_they_fear_us/v1/creation/`, by `code/analysis/scientist_creation.py`. The numbers
are the same; a row for those who heal or protect was added. Use that version.

Questions (the curator, 2026-12-25): does the negative portrayal of creation persist among university scientists; are
company scientists condemned even when they heal or protect; does the affiliation explain part of the penalty for
creating life? The draft. Input: the case tables of v1 (`deeds/`, `institutions/`).

- `cross.py`: the shares by deed, employer and aim. `adjust.py`: creators against those who alter (or observe) with the
  same employer, cost or aim, by direct standardisation. `check_aims.py`: the shares inside each aim.
- `panel.py` (needs `PYTHONPATH=code/analysis`): `panel.svg`, `panel.csv`, `panel_gaps.csv`.
- With the same aims the heroes' gap nearly closes and the villains' reverses, but not among those who heal or protect;
  the aim is itself part of how a story tells creation.
