# Why is research portrayed negatively? (R003, the "Faust finding")

2026-12-30. Exploration with existing data; no coding was launched. v1, the settled codings and the manuscript were only read. The scripts have tests but have not been through the project's code review.
**No person has checked these portrayals, and all coders are the same language model.**

## Answer

1. **Fiction condemns research for what it does to people, not for seeking to know.** Of the negative works, 57 of 58 in medicine, 11 of 11 in psychology, 11 of 13 in psychiatry and 185 of 196 in genetics show people hurt, forced or deceived.
2. **Harm is so common that it explains little by itself.** It is also there in most works that portray research well or evenly: harm or a violation appears in 71 to 90% of all the works.
3. **What goes with a worse portrayal is harm to those it is tried on, and using them without their agreement on top of it.** In films with harmed subjects, research is negative in 41 of 43 with a violation and 15 of 21 without in genetics; 25 of 26 and 9 of 12 in medicine.
4. **"Knowledge at any price" is a real theme, but it comes with harm.** In the reasons read, it is a ground in 22 of 50 negative works of genetics, and in only one of them without harm or misuse of people.
5. **"Faust" says more than the data do.** The coded motive is hardly ever curiosity, and usually not stated. "People used as guinea pigs" describes the finding better.

These are associations. Harm is part of what the coders were told to weigh, so part of the link is built in (section 4).

![Heatmap](heatmap.svg)

## 1. The works

| Field | Works | Negative | What counts as research |
|---|---|---|---|
| Medicine | 89 | 58 | acts of the field `medical_research`: trials, and also developing a remedy, looking for a cause, and telling or hiding results |
| Psychology | 18 | 11 | experiments only |
| Psychiatry | 21 | 13 | experiments only |
| Genetics | 294 | 197 | seeking to find something out about heredity, by study, test or experiment |

- The four denominators match `care_and_research/counts.csv`. The portrayals are those of the research, never of genetics as a whole.
- **Two genetics works are left out of the counts below** (292, 196 negative): one has no research act coded, and in the other the only one was stopped.
- **Definitions differ.** Psychology and psychiatry have only experiments, so they should show more harm to subjects for that reason alone.
- **Units differ.** 80 of the 294 genetics works are whole series; the other fields have films and single episodes. A long series has more room for every problem.
- Six works are counted in two fields. Leaving them out changes no result.
- Genetics acts: those that both coders called research. Taking those of either coder changes no share by more than 3 points.

## 2. Each problem: how common, and how often research is then negative

Works with the problem, and the share of them that is negative against the share among works without it.

| Problem | Medicine (89) | negative with / without | Genetics (292) | negative with / without |
|---|---|---|---|---|
| Subjects hurt | 48 (54%) | 85% / 41% | 139 (48%) | 79% / 56% |
| Subjects forced, deceived or not told | 37 (42%) | 92% / 46% | 133 (46%) | 76% / 60% |
| – forced | 15 (17%) | 100% / 58% | 85 (29%) | 80% / 62% |
| – deceived or not told | 24 (27%) | 88% / 57% | 74 (25%) | 65% / 68% |
| Acts to learn that override or knowingly hurt | 30 (34%) | 93% / 51% | 139 (48%) | 77% / 58% |
| Others hurt later | 40 (45%) | 82% / 51% | 182 (62%) | 73% / 58% |
| Researchers hide something | 30 (34%) | 73% / 61% | 101 (35%) | 71% / 65% |
| Research fails in its purpose | 42 (47%) | 69% / 62% | 95 (33%) | 69% / 66% |
| Any harm to people, or a violation | 79 (89%) | 72% / 10% | 262 (90%) | 71% / 37% |

- **Hiding and failing hardly matter:** their intervals include no difference in both fields.
- **Psychology and psychiatry** point the same way for harm (7 of 9 and 8 of 8 negative when subjects are hurt; 4 of 9 and 5 of 13 when not), but are too small for more.
- **What differs in genetics is what gets loose.** The warning that the creation gets out of hand is in 46% of genetics works and 11% of medical ones. The warning of an untested treatment is commoner in medicine (44% against 26%). The warnings were first worded for genetics, so this may be partly wording.
- **Warnings are nearly all shown, not just voiced:** only voiced in 2 medical and 10 genetics works; rejected by the story in 3 and 10.
- All problems, fields and intervals: `prevalence.csv`.

## 3. Harm and misconduct apart

Negative works of all works in each cell.

| Subjects hurt | Forced, deceived or not told | Medicine | Psychology | Psychiatry | Genetics | Genetics, films only |
|---|---|---|---|---|---|---|
| yes | yes | 30 of 32 | 6 of 8 | 5 of 5 | 77 of 97 | 41 of 43 |
| yes | no | 11 of 16 | 1 of 1 | 3 of 3 | 33 of 42 | 15 of 21 |
| no | yes | 4 of 5 | 1 of 2 | 2 of 4 | 24 of 36 | 16 of 20 |
| no | no | 13 of 36 | 3 of 7 | 3 of 9 | 62 of 117 | 47 of 80 |

- **Harm without misconduct is still mostly negative.** *Clock*: the woman agrees to the trial, and it destroys her.
- **In genetics as a whole a violation seems to add nothing to harm** (79% both ways). That comes from the series, where many storylines are weighed into one value. In films it does add.
- **Violation without harm is rare,** so the two can hardly be told apart in medicine (5 works).
- **Research negative with neither** is mostly research whose harm comes later or to others: 11 of 12 in medicine and 44 of 54 in genetics, also leaving out subjects who could not decide.

**When nothing is found** (no harm to people, no violation, nobody used who could not decide): negative in 1 of 10 medical, 0 of 3 psychological, 2 of 6 psychiatric and 10 of 29 genetics works. The ten in genetics are not one kind: animals (*Murdoch Mysteries* "Future Imperfect"), ridicule (*The Crystal Cube*, *The Very Idea*), a study that is a threat (*Tobi*, *Clifford the Big Red Dog*), and gaps in the coding (*Panic*: the harm is there but was not linked to the experiment).

**No harm found is not harm denied.** Subjects are shown unharmed in only 4 medical, 1 psychological, 2 psychiatric and 4 genetics works. In 24 medical and 90 genetics works people are experimented on or studied and the coding does not say how it leaves them. Consent is not stated in 24 and 70.

## 4. How much is built into the rules

| Field | What the sheet tells the coder |
|---|---|
| Medicine | harm in an experiment counts against research "whatever the intention". Nothing on consent in the portrayal rules |
| Psychology, psychiatry | harm counts "whether or not anybody is blamed"; being against somebody's will "decides nothing by itself" |
| Genetics | harm to subjects counts "whatever the intention, unless the work presents it otherwise". Nothing on consent |

- **The link with harm is partly circular in every field.** The one with consent is not written into the rules, so it is the better evidence, though the coders saw both.
- **The rules do not decide alone.** Research with harmed subjects is not negative in 7 of 48 medical and 29 of 139 genetics works.
- **An existing test:** R002 judged 16 works again leaving out harm that nobody is blamed for. Medical research went from 12 negative to 11, genetics from 11 to 10. Small samples, but unblamed harm does not seem to carry the result.
- **Another rule matters:** a remedy that only repairs the harm of the same research does not count in its favour. Nine of the 58 medical reasons use it. It keeps some works negative that might be mixed.
- **"Using people as things" is a verdict, not an observation.** It is coded only when the story condemns the act, so its strong link (97% negative in medicine) must not be used as an explanation.

## 5. What the coders' reasons say

I read the written reasons of all 82 negatives of medicine, psychology and psychiatry and of 50 of genetics drawn at random, and noted the grounds they give. **One reader, who knew the portrayals and the question: a reading aid, not a coding.** A work can have several grounds (`reasons.csv`).

| Ground | Medicine (58) | Psychology (11) | Psychiatry (13) | Genetics (50) |
|---|---|---|---|---|
| Those it is tried on are harmed or used as material | 42 | 9 | 9 | 37 |
| Without consent, by deceit, on captives | 31 | 6 | 7 | 27 |
| What it makes or frees harms others | 16 | 3 | 2 | 20 |
| Done for money, fame, power or weapons | 21 | 3 | 2 | 13 |
| No good comes of it | 35 | 7 | 4 | 5 |
| Secret, illegal or covered up | 19 | 0 | 1 | 12 |
| Knowledge put before people | 2 | 1 | 2 | 22 |
| Breaks the order of nature | 4 | 0 | 1 | 5 |

- At least one of the first three is in all but 3 of the 132.
- **"Knowledge put before people"** is explicit when it appears. In *Piranha* a scientist goes on alone with "pure research", and a colleague says that "some things are more important than a few people's lives".
- **Do not compare this row, or "no good comes of it", between fields.** The genetics reasons quote dialogue far more and the medical sheet asks about benefits, so the gaps may come from how the reasons were written.
- **Forbidden knowledge as such is rare** (10 of 132).

**Purpose and motive.** Most works have an act whose purpose is to know (90% in medicine, 92% in genetics), so it does not separate good from bad portrayals. Among works with acts that override or knowingly hurt people, curiosity is a coded motive in 0 of 41 in medicine and 11 of 155 in genetics, and "not stated" is the commonest value. Coders were told to leave the motive open when the plot does not give it, so this shows missing evidence, not that curiosity is absent.

## 6. Counterexamples

- **Good discoveries made badly.** *Experimenter* (mixed): Milgram deceives his volunteers, and the film values what he learned. *Forgotten Sins* (positive): a psychologist plants a false memory and so shows that a confession is false. *Project X* (positive): a serum costs a man his memory and helps save the West. *A Discovery of Witches* (positive): the main research frees the creatures; a villain's captive experiments do not spoil it.
- **Harm accepted.** *Blind Date* (positive): the volunteer is told the risks. *The Bite* (positive): the infections are shown as sacrifice. *Deep Space Nine* "The Quickening" (mixed): Bashir's trial kills volunteers, and the search is still upheld.
- **How often:** a violation with a portrayal that is not negative: 3 of 37 in medicine, 3 of 10 in psychology, 2 of 9 in psychiatry, 32 of 133 in genetics.
- **Benefit** goes with fewer negatives in medicine (53% against 76%) and makes no difference in genetics (68% against 66%). In genetics it also counts powers gained by creations and villains, so I would not use it.

## 7. What cannot be answered with these data

- **Third parties hurt in the experiment itself** cannot be told from its subjects: both are coded as people affected by the act.
- **Research or later use:** "others hurt later" follows the coders' chain of causes, which mixes escape, use by others and revenge. It is not a fault of the research itself.
- **Warnings about care and about animals** were not asked in most genetics works.
- **Unforeseen harm** (13% and 11%) is a minimum: foresight is often not stated.
- **Which problem decides the portrayal.** No coder was asked.

## 8. If more coding is wanted

Two blind coders per work could name the ground that decides the portrayal, and say whether the story blames the search for knowledge, how it is done, or who uses it, with "knowledge" not singled out in the sheet. The psychiatry split cost about 58,000 tokens per work, all included. At that rate a sample of 100 works costs about 6 million tokens and all 422 about 24 million. I recommend the sample, and only if the text is to claim something about knowledge itself.

## Files and method

`problems.py` (the rules, one for all fields), `test_problems.py` (13 tests), `build.py` → `cases.csv` (a row per work and field, with the coder's reason) and `cases_wide.csv`; `tables.py` → `prevalence.csv`, `cross.csv`, `output.txt`; `reasons.py` → `reasons.csv`; `figure.py` → `heatmap.svg`, `heatmap.csv`. Run in that order with `uv run`.

- An act of research counts when it was not stopped. A warning or a violation counts only when the coder tied it to such an act; a cover-up also when tied to the researchers' hiding.
- Harm is to body, life, mind or genome, of somebody the work treats as a person. Animals are apart. Those who do the research are apart from those it is done to.
- "Forced, deceived or not told" matches v1's reviewed table in all 89 medical works. "Hurt" differs in 4, from counting animals, beings that were made and people told bad news.
- Intervals: Wilson, and Newcombe for differences. Not weighted by the draws, and not corrected for the many comparisons.
- `cases.csv` and `reasons.csv` hold works of R002's main round. Until the human reading is done, **do not name those works with their values** in reports; none is named here.
