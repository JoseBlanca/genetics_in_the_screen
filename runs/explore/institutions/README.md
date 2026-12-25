# Exploration: scientists in institutions or on their own (2026-12-25)

**Promoted (2026-12-25)** to `results/why_they_fear_us/v1/institutions/`, by `code/analysis/scientist_institutions.py`.
The bars here are the same; three labels were corrected and one bar was added (those who turn against the institution,
by the last verdict). Use that version.

Question (the curator, 2026-12-25): is there a difference in portrayal if the scientist works for an
institution, specially a powerful one, or is independent? Definitions at the top of `institutions.py`.

- Works: the 584 coded, from `results/why_they_fear_us/v1`; 1001 rows (one scientist or clinician in one storyline).
- Percentages are of those judged, one vote per work in each cell. No tests or intervals. Not reviewed.
- The grouping (powerful: corporation, military, government; knowledge: academia, medical) is the session's.
- `panel.svg`: the figure, drawn by `panel.py` from `people.csv` and `organisation_cases.csv`.
- `organisations.csv`: the institutions themselves, only those that do or order genetic work in the story.

Cautions:
- Heading, turning against or being forced are close to the verdict itself: a story that condemns someone
  tends not to make them a captive or a rebel. They describe how blame is placed, they do not cause it.
- Mixed organisations (Starfleet, for example) have no affiliation value of their own.
