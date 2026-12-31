# Blind validation: analysis plan

Fixed on 2026-12-31, after approval and before any reader started. Approved: 82 passages, two readers for each packet, a third
where they differ, at most 600,000 tokens. Sample, queries and sheet are the frozen ones.

**What is tested:** whether the application is present in the passage. Not its mechanism, its terms or who is credited: those belong to
R010's clarification 02 and to later coding. The answers on `science_named` are kept but not analysed here.

## Verdict on each passage that the search selected (42 applications, 20 comparisons)
Each has one target activity (`TARGETS` in `blind.py`).

| Verdict | When |
|---|---|
| confirmed | the target activity is marked and `real` |
| insufficient evidence | it is marked and `unclear` |
| false positive | it is not marked, or it is a `figure` |

Confirmed ones are split by how far the lines go: `step`, `thing_only`, `unclear`.
For sterilisation, the activity is sterilising a person. The sheet does not ask for a hereditary ground, so confirming it is **less** than
R010 requires. The same holds for hepatitis vaccines that do not say B.

## Agreement, before the third reader
- Over all passages and activities: share of equal answers, agreement on presence, agreement on absence, and kappa.
  Agreement on presence is 2 × both / (first + second), so shared absences do not raise it.
- On the target verdict of the 62 selected passages, with the full table of answers.
- On how far the lines go, where both found the activity.

## Third reader
Reads, without seeing the answers, every passage where the two differ in the activities found, in their use, or in how far they go.
The verdict of two of three stands. If all three differ, it is insufficient evidence.

## Precision
1. **Unweighted:** confirmed of the 42, with Wilson's interval. Insufficient evidence counts as not confirmed, and is also shown the other way.
2. **Weighted:** each application's share, weighted by its number of hits. Drawn by a known random procedure, so it is defensible **for the
   validation part**, for the 11 applications with passages. With 4 passages each, the interval comes from drawing each share from its
   posterior (Jeffreys), so 4 of 4 is not taken as certainty. Main applications alone, and all with police, kinship and sterilisation. The
   second is dominated by police DNA.
3. **Full archive:** the same shares with archive weights are shown only as conditional on long and old series behaving alike.
4. **Six applications have no blind passage. No figure is given for them.**

## Passages not selected (20)
Applications that the readers find there are listed as possible misses. No rate.
