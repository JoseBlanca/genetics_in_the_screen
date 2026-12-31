# R002: does genetics look bad because our rules are harder on it?

2026-12-29. Not for coders. Exploratory; v1, the settled codings, the therapy work and the manuscript were not touched.

**Answer: there is no sign of it.** Judged by one rule, 106 of 120 portrayals stay the same, and genetics stays about as far from clinical medicine and natural history as before. The samples are small, so a moderate effect of the rules cannot be excluded: up to about 20 points in clinical medicine, and more in the other fields.

## What was done

- **100 works, 120 judgements.** 16 works drawn for each of five fields, and 20 works that show both clinical medicine and genetics, with the two fields judged by different coders.
- **One common rule** (`../sheet_a.md`): all harm that comes from the activity counts, blamed or not; so does every benefit; acting on people against their will counts against, unless the work presents it as right. A second value leaves out the harm nobody is blamed for ("lenient").
- **The original rules again** (`../sheet_b.md`, condensed) on 40 of the works, to see how much changes just by judging twice.
- Two blind coders for each judgement and a third reader where they differ. Same evidence and same list of acts as the first time. Design, saved before coding, with dated amendments: `design.md`.

## 1. The same works, before and after

Negative / mixed / neutral / positive, of 16 works:

| Field | Original | Common rule | Lenient | Same value under the common rule |
|---|---|---|---|---|
| Natural history | 1/2/2/11 | 2/3/1/10 | 2/3/1/10 | 14 |
| Clinical medicine | 2/1/3/10 | 2/1/3/10 | 2/1/3/10 | 16 |
| Medical research | 11/4/0/1 | 12/2/0/2 | 11/3/0/2 | 14 |
| Psychiatry | 9/3/2/2 | 11/2/1/2 | 11/2/1/2 | 13 |
| Genetics | 9/5/1/1 | 11/4/0/1 | 10/3/1/2 | 13 |

No field gets fewer negative works under the common rule.

## 2. The distance from genetics, projected to all the works of each field

Points between the share of negative works in genetics and in each field, with 95% intervals:

| Field | Original | Common rule, as planned | Common rule, weighted | Lenient, weighted |
|---|---|---|---|---|
| Natural history | 62 (53–69) | 68 (47–90) | 63 (50–76) | 60 (48–71) |
| Clinical medicine | 59 (50–67) | 71 (55–91) | 64 (54–74) | 62 (52–71) |
| Medical research | 11 (0–21) | 17 (−5–40) | 12 (−2–25) | 15 (−1–33) |
| Psychiatry | 24 (14–35) | 24 (0–50) | 11 (−6–34) | 9 (−8–32) |

- **Read the weighted columns.** The planned estimate adds the mean change of the sample to the field. The genetics sample happened to have fewer negative works than its field (56% against 76%), so it had more room to get worse. The weighted estimate corrects that. It was added after seeing the results, at the suggestion of the code review.
- **The large distances hold**, about 60 points, under both rules and both estimates.
- **The small ones are uncertain.** Psychiatry may be nearer to genetics than we thought, and medical research is not clearly different from it. The two estimates disagree for psychiatry, so nothing should be claimed from these 16 works. A second round with 32 more is in `psychiatry.md`.
- The planned figures can pass 100% for a single field; the weighted ones cannot. Ten works stand behind both the medical research and the genetics bars, and the intervals take the fields as independent.
- The intervals are too narrow where no sampled work changed (clinical medicine). By an exact calculation, no change in 16 works is compatible with up to 21% of the works changing.

## 3. Is a change due to the rule or to judging again?

Of the 40 works judged a third time:

| Compared | Same value |
|---|---|
| Original value and original rules again | 38 |
| Original value and common rule | 37 |
| Original rules again and common rule | 35 |

Judging again changes 2 values and the common rule 3 to 5: hardly more than noise. The clearest candidates for an effect of the rule, unchanged under the original rules and changed under the common one, are two psychiatric works (*Hunger Point* and *Borderline*, mixed to negative) and *Chaos Theory* in genetics (neutral to mixed). The two genetics works that became negative were not among the 40, and with the first coders alone genetics does not change (9 and 9).

Two coders agreed in 109 of 120 judgements under the common rule and 38 of 40 under the original ones.

## 4. Medicine and genetics in the same work (20 works)

| | Medicine better | Same level | Genetics better | Medicine positive, genetics negative |
|---|---|---|---|---|
| Original | 15 | 5 | 0 | 8 |
| Common rule | 15 | 5 | 0 | 8 |
| Lenient | 14 | 6 | 0 | 8 |

- **The contrast is not made by one coder comparing the two fields.** Here different coders judged each, with the same rule, and it stays.
- It also holds in the 10 works whose two fields share no acts (9 to 0 under the common rule).
- These 20 works were first judged with the shared sheet for both fields. So they test the common rule, but not the difference between that sheet and v1's own sheet for genetics.

## 5. The 63-work comparison

Medicine is better in 48 works, the same in 13 and genetics better in 2; positive against negative, 24 to 1. All confirmed (`results/audit63.csv`).

| Where the works come from | Works | Medicine better / same / genetics better | Positive–negative / reverse |
|---|---|---|---|
| Genetics batch 7 | 32 | 27 / 5 / 0 | 15 / 0 |
| List of medical scientists | 19 | 15 / 4 / 0 | 5 / 0 |
| List of practitioners | 10 | 5 / 3 / 2 | 4 / 1 |
| Applied knowledge of nature | 2 | 1 / 1 / 0 | 0 / 0 |
| *No shared acts* | 30 | 23 / 5 / 2 | 11 / 1 |
| *Medicine and genetics both central* | 10 | 10 / 0 / 0 | 7 / 0 |

- **No coding used here comes from a trial.** The label "drawn_for_genetics_or_trial" was wrong: 32 of its 35 works are batch 7 and 3 are from the scientists' list. One work, *The Last Chance*, was also in v1's trial, but its coding here is a later one.
- **Where the works come from does matter.** Works chosen for their genetics show the strongest contrast. In those chosen for doctors it is weaker, though there are only 10. The 24 to 1 should be given with its sources, not as an estimate for fiction in general.

## 6. What this changes in R001

R001 calculated that medicine would go from 17% to 42% negative, and natural history from 14% to 40%, if judged like genetics. **The coding does not support that scenario.** If a quarter of the medical works changed, seeing none in 16 would happen about once in 100. The reason shows in the codes: only 3 of the 16 medical works have harm nobody is blamed for, and in all 3 the good outweighs it.

## 7. Limits

- **It cannot say how many points the rules explain.** It can only say that no narrowing appears.
- **One model.** All coders are the same language model. It may judge by its own habits whatever the sheet says, and then two sheets would agree without the rule being harmless. A human reader on some of these works would be the real test. **No person has checked these portrayals:** a blind reading of 20 works is prepared (`../human/`) but postponed.
- **The common rule is mine.** It joins harm, consent and the bar for `mixed`; which of them matters is not separated. It also lets the work's own view prevail when it is clear.
- **The rule is one text, but it did not act quite alike.** In genetics the list of acts includes heredity itself, so bad news from a true test counted as harm in *In Your Hands*, *Chaos Theory* and *El Justiciero*, but not in a medical film with a fatal diagnosis. This pushes genetics down a little; the lenient value removes it.
- **The evidence was gathered field by field.** The dossiers, the acts and the unit (whole series in genetics, often episodes elsewhere) were left as they were.
- Sheet B leaves out the first coders' element-by-element judgements and conflict entries, and adds that the ending prevails.
- Applied knowledge of nature and psychology were not tested.

*Familiar against experimental intervention*, and *care against control*, were not coded or tested. The coders were not told of them.

## Files

`design.md`, `sample.csv`, `draw.py` (seed 20261230), `build.py`, `third.py`, `analyse.py` (seed 20261232, 10,000 draws), `posthoc.py` (seed 20261234, 2,000 draws), `audit63.py`, `test_analyse.py`. Settled values as used: `baseline/`. Results: `results/`: `units.csv` has every judgement with its reason, `output.txt`, `audit63.txt` and `weighted.csv` the tables. Reviewed on 2026-12-29 in the project's four categories; the count was redone independently and matches. Coders' answers: `../main/coders/`.

Cost: 9.3 million tokens of coding, the pilot included, against about 9 approved.
