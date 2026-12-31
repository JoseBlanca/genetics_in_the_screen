# R011 Phase B: protocol

Written on 2026-12-31, before any title outside Phase A's sample was searched. Changes are dated at the end.
Phase A's files are not touched; everything new is in this folder, plus `candidates.csv` one level up, where R012 looks for it.

## What had been seen before writing
Phase A's results and readings; R010's frozen handoff; the drafts of R012; the rules of R010's addendum, not its results.
No title outside the 24,025 of Phase A.

## 1. Three parts of the archive, by whole series and films
| Part | What | Use |
|---|---|---|
| used | every title of a film or series that Phase A sampled, in either half | correcting the queries |
| validation | the rest of the development half | precision, settings, blind validation |
| held for R012 | the rest of the test half | nothing is read here in Phase B |

No series is in two parts. **Known cost:** long series were nearly all sampled in Phase A, so the last two parts
have only the shorter ones, and none from before 1960. Precision measured there is that of films and shorter series.

## 2. Levels of visibility
Kept in separate columns, and one title can have several.
- **product:** a thing or service whose making may depend on genetics. The words do not settle it (insulin, "a match" for a kidney).
- **application:** an identifiable use of genetic knowledge or technology, whether or not genetics is named
  (choosing the bull to breed from, tissue typing, amniocentesis).
- **named:** a genetic word within 6 lines of one of the two above. It says that the word is near, not that the
  dialogue attributes the use to genetics; only a reader can say that.
- **by a genetic word:** found by a query that needs one ("GM corn"). Outside every figure on naming.
- **historically probable** is never a level. It comes from R010's dates against the year of release, in a separate
  file for each R010 specification. The year and place of the story are unknown, so it stays "possible by date".

## 3. Families, never added together
Main applications; police identification; kinship; eugenic coercion. Harmful uses are only a proposal
(`harm_proposal.md`), with draft queries run on used titles.

## 4. Settings
A strong term with two different others within 12 lines (Phase A's rule). *Firm* = at least 4 such lines. That
cut was chosen on Phase A's readings, so it is tested again here. A setting counts as validated when the lower
limit of the 95% interval of its precision is at least 0.70. That covers false settings only, not missed ones.
**No rate per setting is calculated in Phase B, whatever the result.**

## 5. Reading by this session (not blind)
From the validation part, one title for each film or series, in an order fixed by the seed: up to 10 titles for
each application and level, and 12 firm settings each. Yes, no or unclear, by R010's "counts if".
Precision is given with "unclear" as no, and again as yes.

## 6. Blind validation (prepared, not launched)
100 other passages from the validation part, from films and series not read under 5. See `blind_validation.md`.

## 7. Absolute prevalence
The whole archive is searched, so a count has no sampling error. What is uncertain is precision (measured) and
what the search misses (not measured). Titles under 100 lines are left out and counted.

## 8. First search
Joined only after the selection is frozen. "Got nothing" is split in two: *left out by its rule* (DNA near
police words was worth nothing on purpose) and *missed*.

## 9. Candidates for R012
For each setting and half: genetic practice; found only by a genetic word; comparison only; setting with neither;
outside. Within each group, format and period, up to 40 titles at random, so that controls match on format and
period. The key keeps the size of each group and the probability. The "development" half for R012's trial is the
validation part, the "test" half is the held part.

## Changes
None.
