# Blind validation: results

2026-12-31. 82 passages, two readers for each packet, a third for the 6 passages where they differed. Sample, queries, sheet and
analysis plan were frozen before any reader started. About 400,000 tokens of the 600,000 approved.

**This tests whether the activity is present in the passage.** It says nothing about mechanism, terminology or attribution, which belong to
R010's clarification 02 and to later coding.

## Agreement before the third reader
| | Compared | Equal | On presence | On absence | Kappa |
|---|---|---|---|---|---|
| Activity marked, any passage | 2,132 (82 × 26) | 99.9% | **98.5%** (66 both, 2 only one) | 100% | 0.985 |
| Activity marked as real | 2,132 | 99.8% | **96.7%** (58 both, 4 only one) | 99.9% | 0.966 |
| The application searched for | 42 | 100% | **100%** (32 both) | 100% | 1.0 |
| The comparison searched for | 20 | 95% | 96.3% (13 both, 1 only one) | 92.3% | 0.886 |
| The lines show the step, where both marked it | 66 | 98.5% | 97.9% | 98.8% | 0.967 |

Agreement on presence ignores shared absences, so it is the figure to quote.
**It is not proof of being right.** The readers are the same model with the same sheet, and most cases are easy. They would share the same mistakes.

## Verdicts
| Searched as | Passages | Confirmed | False positive | Insufficient evidence |
|---|---|---|---|---|
| Crop breeding | 4 | 4 | 0 | 0 |
| Donor match, any kind | 4 | 4 | 0 | 0 |
| Insulin | 4 | 4 | 0 | 0 |
| Kinship test | 4 | 4 | 0 | 0 |
| Livestock breeding | 4 | 3 | 1 | 0 |
| Prenatal test | 4 | 3 | 1 | 0 |
| Yeast, any | 4 | 3 | 1 | 0 |
| Forced sterilisation | 4 | 3 | 1 | 0 |
| Police identification | 4 | 2 | 2 | 0 |
| Hepatitis vaccine | 2 | 1 | 1 | 0 |
| Modified crops | 4 | 1 | 3 | 0 |
| **Applications** | **42** | **32** | **10** | **0** |
| Comparisons without genetics | 20 | 14 | 6 | 0 |

With 4 passages, no single application can be judged. No reader used "unclear" for a target, so "insufficient evidence" was never needed.

**False positives:** other senses ("amnio tank", "sterilized pliers"), jokes and comparisons (people bred like horses, yeast in dough), another
disease (hepatitis C), engineered kittens instead of crops, and DNA with no police.

## Precision
| | Applications | Unweighted | Weighted by hits, validation part |
|---|---|---|---|
| Main ones | 8 | 23 of 30, **77%** (59-88%) | **84%** (62-89%) |
| All, with police, kinship and sterilisation | 11 | 32 of 42, **76%** (62-87%) | **63%** (36-85%) |

- The weights are the hits of each application **in the validation part**, from which the passages were drawn at random. There the estimate is defensible.
- The weights count all hits of the validation part, but the passages came only from its films and series that I had not read. Weighting by the unread ones instead gives 84% for the
  main ones and 63 to 65% for all.
- The weighted estimate and its interval come from different methods: the interval is a simulation whose own mean is 77% for the main ones. **Do not quote 84% without its interval.**
- The second weighted figure is mostly police identification: 2 of 4 right, with 64% of the hits. It is too uncertain to use alone.
- **Full archive:** 86% (63-90%) and 63% (36-86%), only *if* long and old series behave like those read. That was not tested: series over 50
  episodes hold 54% of the episodes with a main application and 4% of their episodes are in this part.
- **Six applications had no blind passage:** hormone in milk, carrier tests, newborn screening, germ comparison, tumour tests and inherited cancer
  risk. **No figure is given for them.** Applying the average would assume that they are like the rest, and the earlier, non-blind reading suggests
  they are not (2 of 9 for germs, 3 of 10 for tumour tests).

## A confirmed activity is not always R010's application
The sheet asks for the activity in broad terms. I compared the 32 confirmed with R010's definitions. **This count is mine, not blind.**

| Confirmed as | Does not meet R010's definition | How many |
|---|---|---|
| Donor match | by blood group, which R010 excludes | 3 of 4 |
| Yeast | baking or food, no strain chosen | 3 of 3 |
| Insulin | the body's own, not given | 1 of 4 |
| Hepatitis vaccine | B is not said | 1 of 1 |
| Police identification | samples taken, no comparison | 1 of 2 |
| Forced sterilisation | hereditary ground not said in the lines | 3 of 3 |

So at most 20 of 42 (48%) meet both. Most of these are not errors of the search, which already labels blood groups and plain yeast as
"product" or "not counted". **Quote 77% for "the activity is there", never for "an application of genetics is shown".**

## Passages the search did not select (20)
One possible miss: a donor heart chosen by size and blood group, which R010 would not count. The others held a vaccine against other diseases, a
hormone injection and a fermenter, none of them applications. Twenty passages cannot give a rate of misses.

## Limits
- The readers load the project's instructions, which say what the project is about.
- Nobody has checked the passages against the scenes.
- Single passages of 25 lines: what the rest of the film would clarify is unknown.

Files: `blind/analysis_plan.md`, `blind/verdicts.csv`, `blind/answers/`, `tables/blind_*.csv`, `blind.py`.
