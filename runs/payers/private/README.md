# Who pays for the treatment: result of the blind reading (30 December 2026)

Part of R004. 39 genetic works whose therapy helps the patients without notable harm to them. The
rules were fixed before coding (`plan.md`; `shasum -c rules.sha` passes). Eleven readers, one per
work, who saw neither the portrayals nor the first reading. Figures: `output.txt`, `counts.csv`,
`settled.csv`, from `results.py`; the main table was recounted separately from the raw answers.

| Does somebody else pay? | Works | Neg. | Mixed | Neutral | Pos. | % negative (95%) |
|---|---|---|---|---|---|---|
| Taken from them | 14 | 7 | 3 | 1 | 3 | 50 (27–73) |
| Given freely | 4 | 0 | 1 | 0 | 3 | 0 (0–49) |
| Unclear | 6 | 1 | 1 | 0 | 4 | 17 (3–56) |
| No | 15 | 0 | 0 | 1 | 14 | 0 (0–20) |

- **The first reading holds.** The same 7 of the 8 negative works have a cure taken from somebody;
  the eighth is unclear in both readings. Taken: 7 of 14 negative. All the rest: 1 of 25.
- **Agreement with the first reading:** 29 of 39 works on the four values (kappa 0.61), 35 of 39 on
  taken or not (kappa 0.77). None of the 10 differing works is negative.
- **Sensitivity.** Only payers who are the source of the treatment: 7 of 12 against 1 of 27. Only
  payers who lose more than blood or DNA: the same figures.
- **Other features, exploratory.** All 5 works where wealth, rank or power decides who is treated
  are negative; in 4 of them the cure is also taken from somebody, so the two cannot be separated.

## Limits

- An association in 39 works, not a cause. The therapy sheet itself counts harm to suppliers
  against the therapy.
- The readers and the coders of the portrayals are the same language model. No person has checked.
- One value per work hides mixed cases, above all in long series.
- The sheet left open: children who help willingly, prisoners used in tests, living bodies without
  a mind, a cure sought and never made, and treatments outside the list. Most of the differences
  between the readings turn on these.
- The scripts went through the project's code review on 30 December 2026; no figure here changed.

Cost: 2,379,935 tokens, against about 2.3 million announced.
