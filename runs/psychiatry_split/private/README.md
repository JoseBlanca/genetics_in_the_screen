# Psychiatry: what fiction condemns in it

2026-12-29. Joint account of two rounds of blind coding: psychiatry split by what it does (93 works, this folder) and psychiatry judged again under the common rule (48 of the same works, `runs/portrayals/private/psychiatry.md`). Not for coders. Exploratory: v1, the settled codings and the manuscript were not touched. **No person has checked these portrayals, and all coders are the same language model.**

## Answer

1. **Care is portrayed better than the rest of psychiatry, but it is part of the bad image.** Judged alone it is negative in 28% of the works that show it; psychiatry as a whole, in 52%. Of the works with a negative psychiatry that show care, the care itself is negative in half (17 of 34).
2. **Force is condemned even when it is meant for the patient's good:** 58% negative. The sheet did not tell the coders to count force against psychiatry.
3. **Care is still less admired than clinical medicine:** 32% positive against 57%.
4. **Under the common rule psychiatry as a whole looks somewhat worse,** about 63% negative (52–75), and still better than genetics, by about 18 points (5–32).

## 1. Each kind on its own

| | Works | Negative | Mixed | Neutral | Positive | % negative (95%) | % positive (95%) |
|---|---|---|---|---|---|---|---|
| Psychiatry as a whole, as coded before | 93 | 48 | 26 | 6 | 13 | 52 (42–62) | 14 (8–22) |
| **Care** | 75 | 21 | 21 | 9 | 24 | **28 (19–39)** | 32 (23–43) |
| **Imposed care:** for the patient's good, by force, deceit or without their knowledge | 45 | 26 | 7 | 8 | 4 | **58 (43–71)** | 9 (4–21) |
| **Experiment** | 21 | 13 | 1 | 2 | 5 | 62 (41–79) | 24 (11–45) |
| **Other ends:** silencing, punishing, gain, courts, guarding | 67 | 49 | 6 | 6 | 6 | 73 (61–82) | 9 (4–18) |
| *Clinical medicine* | 98 | 17 | 11 | 14 | 56 | 17 (11–26) | 57 (47–66) |
| *Medical research* | 89 | 58 | 15 | 1 | 15 | 65 (55–74) | 17 (10–26) |

- **Of the 48 works with a negative psychiatry,** 14 show no willing care at all, and in 17 of the other 34 the care is not negative while another kind is.
- **Other ends** includes abuse and silencing by definition, so its figure says little.
- **Guarding a dangerous patient** is part of it. In 11 works it is the only other end: 3 negative, 2 mixed, 3 neutral, 3 positive. In the three negative ones the person locked up is no danger. Without these works, other ends is negative in 46 of 56 (82%). I sorted these works by hand, knowing the portrayals.
- **Care against clinical medicine:** the difference in positive portrayals is clear (p = 0.001), the one in negative ones is not (p = 0.10). The sheets differ: this one counts harm that nobody is blamed for, and ridicule.

## 2. In the same work

| Works that show both | Works | First better | Same level | Second better |
|---|---|---|---|---|
| Care / imposed care | 35 | 18 | 11 | 6 |
| Care / other ends | 51 | 25 | 22 | 4 |
| Care / experiment | 16 | 7 | 9 | 0 |
| Imposed care / other ends | 32 | 7 | 22 | 3 |

- *55 Steps*: a doctor who asks his patients about their drugs is positive; drugging Eleanor by force and locking her in, negative.
- *Regeneration*: Rivers' talking cure of soldiers broken by the war is positive; Yealland, who gives electric shocks to a mute soldier until he speaks, negative.
- Against the pattern: *Sorrow and Joy* and *Zelig*, where care by force or by a trick is positive.
- **Care against imposed care in the same works, the central comparison:** 18 to 6 (sign test, p = 0.02).
- One coder judges all the kinds of a work, and an act can be of two kinds, which favours "same level" (they share an act in 16 of the 32 works with imposed care and other ends, in 2 of the 35 with care and imposed care).

## 3. The two rounds together

- **They are compatible, which is a weak test.** In 45 of the 48 works the value of the common rule lies within the values of the kinds, mixed and neutral counted as one level; in 42 it is exactly one of them. The original values pass the same test in 47, so it does not favour the common rule. In 7 works the kinds go from negative to positive and the test cannot fail.
- **Why psychiatry looks worse under the common rule is open.** Five works went from mixed to negative. In three of them (*Borderline*, *Hunger Point*, *Fire Pink*) the split coders found nothing negative. The common rule counts force against psychiatry; the split sheet does not. That clearly fits only *Fire Pink*. In *Borderline* the two rounds disagree on whether there is force at all, and in *Hunger Point* there is none.

## 4. What it means for "Do they fear us?"

- **It supports "power over others".** Within psychiatry, a worse portrayal goes with acting against the patient's will and with serving somebody else.
- **Force alone matters,** not only bad ends: imposed care is by definition meant for the patient's good.
- **Not shown:** that this explains genetics. Genetics was not coded in this way. Works that show force may also differ in other things (period, asylum stories).
- It revises an earlier remark that experiments do not stand out in psychiatry. That compared works with and without an experiment; judged on its own the experiment is negative in 13 of 21, as in medical research.

## 5. Limits

- One model, no human reader. Same evidence for both rounds.
- One work, one vote. With the weights of the draw, imposed care is 69% negative and other ends 56%, so their order is not settled; care stays lowest (26%).
- Two coders gave the same value in 79 of 93 works for care, 84 for imposed care, 90 for experiment and 87 for other ends. A third reader decided in 27 works.
- The genetics side of the 18 points rests on 16 works.

## 6. Code and cost

The scripts of the split went through the project's four-category review: every number was recounted from the coders' files and matched. Changed after it: two works added to the guarding group (1 of 9 negative became 3 of 11), clearer labels, tests from 10 to 17. The weighted figures in section 5 come from a reviewer's own count. The script of the common-rule psychiatry round (`analyse_psych.py`) was recounted but not reviewed.

Tokens: 5.4 million for the split, pilot included; 1.6 million for the common-rule round.

Files: `plan.md`, `pilot_results.md`, `results/`. Run `results.py`, then `compare.py`.
