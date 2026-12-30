# Psychology: what fiction condemns in it

2026-12-30. Psychology split by what it does, 84 works, beside the same split of psychiatry (`runs/psychiatry_split/private/README.md`). Not for coders. Exploratory: the settled codings were not touched.
**No person has checked these portrayals, and all coders are the same language model.**

## Answer

1. **Care is mostly not what is condemned.** Judged alone it is negative in 21% of the works that show it and positive in 40%. Experiments (61%) and other ends (70%) are negative far more often.
2. **In the same work, care never comes out worse than other ends:** better in 12, level in 10 (sign test, p < 0.001).
3. **Psychology has the same dark side as psychiatry, but shows less of it.** Experiments and other ends are about as negative in both fields. Other ends appear in 40 of 84 works of psychology and 67 of 93 of psychiatry;
   imposed care in 20 and 45.
4. **Imposed care is the difference:** 25% negative in psychology, 58% in psychiatry. This is the least secure result: 20 works, and the two sheets sort these acts differently.

## 1. Each kind

| | Works | Negative | Mixed | Neutral | Positive | % negative (95%) | Psychiatry, % negative (95%) |
|---|---|---|---|---|---|---|---|
| As a whole, as coded before | 83 | 32 | 19 | 7 | 25 | 39 (29–49) | 52 (42–62) |
| **Care** | 57 | 12 | 12 | 10 | 23 | **21 (12–33)** | 28 (19–39) |
| **Imposed care** | 20 | 5 | 6 | 2 | 7 | **25 (11–47)** | 58 (43–71) |
| **Experiment** | 18 | 11 | 3 | 3 | 1 | **61 (39–80)** | 62 (41–79) |
| **Other ends** | 40 | 28 | 3 | 5 | 4 | **70 (55–82)** | 73 (61–82) |

- Of the 32 works with a negative psychology, 13 show no willing care; in 9 of the other 19 the care itself is negative.
- As a whole the two fields are not clearly different (p = 0.10); nor is care (p = 0.42). Imposed care is (p = 0.02).
- *Other ends* holds abuse and silencing by definition, so its figure says little by itself.
- **Imposed care is not shown to be worse than care here:** in the 15 works with both, care is better in 6 and worse in 2 (p = 0.29). In psychiatry it was 18 to 6.
- Examples: *Good Will Hunting*, care positive, the therapy a court orders mixed; *Toc Toc*, where the hidden doctor's ruse works, imposed care positive; *The Unsaid*, care mixed, a therapist's abuse of a boy negative.

## 2. How far the comparison with psychiatry holds

After the pilot, this sheet got rules that the psychiatry sheet lacks: on patients deceived within a treatment, grudging patients, impostors, suicides, kindly practitioners and characters' opinions. They move acts between the kinds and can move values.
- **Care of either kind together** gets round the first two rules: with the worse value of each work, 24% negative against 49% (p = 0.002); with the better, 19% against 28% (p = 0.25). The first favours psychology because
  fewer of its works show both kinds (15 of 62 against 35 of 85). In the works with only one of them, 21% against 38%. So care looks better in psychology, by an amount that cannot be told from none at its lower end.
- **Impostors** are not covered by that: here they can go to other ends (*Trip*, *All in the Mind*), in psychiatry they were sorted case by case.
- Only judging some works of psychiatry again with this sheet would measure the effect of the rules.
- Two works are in both splits (*The Soul Keeper*, *Prodigy*). *The Death of Richie* has acts of psychology and no portrayal of it as a whole; the 93 works of psychiatry were chosen by having one.

## 3. Limits

- One work, one vote: this describes these works, not fiction in general. With the weights of the draw, other ends is 69% negative, imposed care 22%, care 16% and experiment 27%, but one work can hold half of the weight
  (care) or 28% (experiment), so the weighted figures are not to be used. The list is short before 1990.
- The same coder judges all the kinds of a work, and an act can be of two kinds, which favours "level".
- Two coders gave the same value in 77 of 84 works for care, 79 for imposed care, 81 for experiment and 81 for other ends; acts sorted alike, 374 of 412. A third reader decided in 17 works.

## 4. Code and cost

Four-category review, 30 December: every number was recounted from the coders' files and matched. Changed after it: the row "as a whole" for both fields, the row of works with only one kind of care, the reasons for leaving works out,
`cannot_tell` kept apart, tests from 18 to 25. The p values and weighted figures were calculated apart, not by `results.py`.
Inputs: codings of `run_u` (80 works), `run_r` (3) and `run_s` (1); the psychiatry table as of 29 December.
Tokens: 3.7 million, and 0.5 million for the pilot.

Files: `plan.md`, `pilot_results.md`, `results/`. Run `results.py`.
