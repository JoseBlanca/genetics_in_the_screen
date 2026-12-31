# How far the validation reaches

The validation titles come only from films and series that Phase A never sampled. That keeps them independent. It also
makes them different from the archive, because Phase A had already sampled nearly every long or old series.

## What is under-represented
Titles with at least 100 lines:

| | Titles in the archive | In the validation part | Share |
|---|---|---|---|
| Episodes before 1960 | 2,576 | 0 | none |
| Episodes 1960-1989 | 32,721 | 711 (156 series) | 2% |
| Episodes 1990-2009 | 69,168 | 6,153 (663 series) | 9% |
| Episodes 2010 on | 163,709 | 40,902 (3,450 series) | 25% |
| **Episodes of series with over 50 in the archive** | **125,514** | **4,801 (66 series)** | **4%** |
| Episodes of shorter series | 145,221 | 43,026 | 30% |
| Films before 1960 | 9,510 | 3,377 | 36% |
| Films 1960 on | 94,183 | 42,403 | 45% |

- **Long series are most of what is missing.** They hold 46% of the episodes, and 54% of the episodes with a main application
  (1,952 of 3,585). Only 101 of those 1,952 are in the validation part.
- **Old works are missing as television, not as film.** Films of every period are well covered. No episode from before 1960 can be
  validated, and few before 1990.
- **The readings lean further to recent works.** One title was read for each film or series, so a long series counts as much as a single
  film. In the end, of the 211 passages read for plain-word queries, 14 are from before 1990 and 20 from series with over 50 episodes.

## What this does to each result
| Result | Holds for the full archive? |
|---|---|
| Number of titles retrieved | Yes. It is a count of the whole archive |
| Precision for films | Reasonably, from 1990 on. Older films were available but few were drawn |
| Precision for shorter series, 1990 on | Reasonably |
| Precision for long series | Not shown |
| Precision for television before 1990 | Not shown; before 1960, not testable at all |
| Number of true cases (retrieved × precision) | Only if long and old series behave like the rest. An assumption, not a finding |
| Changes over time | No. Precision may differ by period, and the readings cannot show it |
| What the search misses | Not measured anywhere |

## Which way could the error go?
Two existing readings give a hint, no more. The kinds of application differ between groups, so these shares are not comparable strictly.

| Share right | Series over 50 | Shorter series | Films |
|---|---|---|---|
| Phase B readings | 16 of 20 | 51 of 71 | 64 of 120 |
| Phase A readings still retrieved | 26 of 32 | 8 of 12 | 35 of 48 |

Nothing suggests that long series are worse; they may be better, being mostly medical and police dramas. Phase A's figures flatter
the search, because the queries were corrected on those same titles. For works before 1990: 9 of 14 right in Phase B and
16 of 21 in Phase A, close to the later ones. The Phase B group is too small to rely on.

Old works carry a risk of their own: words change. "Breeding stock" in a western and "blood group" in an old crime series are the
main finds there, and neither was tested in television of that age.

**A few series weigh a lot.** *ER* gives 12 of the 24 titles with newborn screening and 45 of those with insulin;
*McLeod's Daughters* gives 45 with livestock breeding. An archive total can change with how one series is read.

## Affected applications
| | Retrieved | From series over 50 | From television before 1990 |
|---|---|---|---|
| Newborn screening | 24 | 19 | 0 |
| Germ comparison | 50 | 27 | 0 |
| Inherited cancer risk | 53 | 26 | 0 |
| Prenatal tests | 262 | 121 | 21 |
| Donor matching | 1,271 | 548 | 28 |
| Livestock breeding | 1,385 | 440 | 201 |
| Insulin | 1,544 | 521 | 66 |

## R012 inherits this
`candidates.csv` comes from the same kind of titles: no series that Phase A sampled. Those titles are 188,550, and R012 draws only from
its own half: its weights represent **94,943 titles**, not the full archive. Any figure from R012 should say so.

## If the full archive must be covered
Read about 40 passages from long series and television before 1990 among the titles already used in Phase A, leaving out those whose
passages were read. They would not be independent of the corrections, since the queries were adjusted on that sample, and should be reported
apart. A clean test is impossible: those series are used up. Not done, and not requested.
