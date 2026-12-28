# Technology, subject and fear

What goes with the moral dangers of biotechnology on screen: the technique, the purpose, the kind of being it is done to, that being's moral standing, or the context? Exploration of 2026-12-28, **corrected the same day** (section 11). The manuscript, v1 and the earlier explorations are unchanged. Associations only: nothing here shows a cause.

## In short
1. **The earlier finding holds, smaller.** Dangers differ between technologies and hardly at all between decades. With stricter checks the difference falls by about half, and it is weak for threatened goods and moral tensions.
2. **What happens in the stories and what they warn of are two different things.** In the events, engineered and cloned people are used or confined about equally often (47% and 40%). Technique separates the *warnings* much more than the *events*.
3. **Loss of control goes with the kind of being.** Animals harm others or break free more often than people (+14 points, 4 to 25; +21 in the second sample, 1 to 37). Kind of being and mind overlap too much to say which of the two matters.
4. **Being used goes with nothing we can measure in the events.** People, animals, persons and creatures that only feel are used about equally often. Works *warn* of it more for people, for beings with a person's mind, and for beings that were created.
5. **The two concerns are not opposites.** 19% of beings carry both, against 14% if they were unrelated, and in 163 of the 183 works with both, they meet in the same being.
6. **"Loss of control" is often liberation.** When a being with a person's mind breaks free, the works endorse it in 54% of cases and condemn it in 6%.

**The sentence** "engineering other creatures, we worry they might escape us; creating human beings, we worry they might never escape": as a description of what works *warn* of about *created* beings, it is a fair tendency (figure A, right). It fails in three ways. People *modified* by engineering bring more warnings of loss of control (54%) than of use (44%). In the events the contrast is much weaker. And many created beings are both used and dangerous. Part of the contrast also comes from our own coding sheet (below).

![main figure](figure_main.svg)

## How it was measured
Definitions were written before any comparison by kind of being, mind or purpose: [definitions.md](definitions.md).
- **Unit:** a being that somebody made or changed by genetics; someone only harmed or helped by the change of another is not one. First sample (v1): 1,643 beings in 491 works (1,438 in 423 without microbes). Second sample (batch 7): 296 in 85 (262 in 72).
- **Votes:** each work has one vote in each group; intervals (95%) redraw whole works.
- **Loss of control, events:** the being harms somebody else, or breaks free. **Use, events:** others use or confine it.
- **The same, warnings:** loss = a creature out of control, a person made a monster, the creation turns on its maker, uncontrolled powers; use = made as a weapon, owned, or taken from. Warnings that the work itself rejects are left out.

**Why the events are the main measure.** The warnings sheet builds in the kind of being: the warning about dangerous creatures is defined "for animals, hybrids and other creatures", with a separate one for people, and the one about ownership says "people as property". A contrast between people and animals made with those codes is partly true by definition. Grouping both creature warnings together repairs the first problem but not wholly the second.

This reads the codings directly (chains of events, minds, judgements), not only v1's input tables.

## 1. Does the earlier result hold?
Difference between groups in their dangers (F_ST; 0 = none), [audit_fst.csv](audit_fst.csv):

| | By technology | By decade |
|---|---|---|
| Works with one technology (168), as before | 0.19 (0.14 to 0.25) | -0.01 |
| The same, only dangers that name no technology | 0.15 | -0.00 |
| All works, each danger linked to its technology | 0.13 (0.11 to 0.15) | -0.00 |
| The same, naming neither technology nor kind of being | 0.09 | 0.00 |
| Between technologies *inside the same work* (318 works; chance 0.04) | 0.11 | does not apply |
| No links used: all the dangers of the work | 0.07 | 0.00 (p = 0.03) |
| Threatened goods, no links | 0.01 | -0.00 |
| Tensions and violations, no links | 0.02 | 0.01 |
| Second sample (batch 7) | 0.13 (0.07 to 0.21) | -0.01 |

- The links between a danger and a technology carry part of the result: without them it halves again.
- Tensions and violations are the counterexample: technology and decade differ about equally little.
- Technologies have similar profiles of dangers in both samples (correlation 0.78; 0.64 with the strictest set).
- Batch 7 was coded with a newer sheet. The codes used here are the same, except that research on made beings now has a warning of its own for animals, which could take some cases from ownership.

## 2 and 4. Technique and kind of being
Shares of beings in the first sample, [cells.csv](cells.csv):

| | Beings / works | Events: loss | Events: use | Warnings: loss | Warnings: use |
|---|---|---|---|---|---|
| People, modified by engineering | 195 / 78 | 34% | 46% | 54% | 44% |
| People, created by engineering | 87 / 48 | 37% | 51% | 38% | 72% |
| People, cloned | 203 / 96 | 29% | 40% | 19% | 65% |
| Part-human, engineered | 46 / 29 | 50% | 33% | 64% | 56% |
| Animals, engineered | 114 / 70 | 48% | 35% | 64% | 32% |
| Animals, cloned | 36 / 22 | 28% | 28% | 22% | 33% |

- **Too few to compare:** cloned part-human beings (12 works), engineered plants (16), cloned microbes (2). Plants and microbes are not merged with animals: engineered plants show each concern in under 10% of cases in the events, and a germ that is "used" is a tool, not somebody mistreated.
- **Cloning against engineering, people:** no clear difference in the events. The higher warning of use for clones disappears among *created* people (65% against 72%). What cloning keeps is *fewer warnings of loss of control*, for people and for animals.
- **Same being:** neither 45%, loss alone 18%, use alone 18%, both 19% ([four_states.csv](four_states.csv)). Beings with a large part have more of everything, but among leading characters used beings still harm or break free more often (73% against 54%).
- **Limit of the events measure:** clones made as soldiers count as used only if a separate act of use was coded. With a wider definition (made for use or as a weapon), the groups are again alike: 62% to 69% for people and animals ([wider_use_cells.csv](wider_use_cells.csv)).

## 3. Biological humanity and personhood
The coding has independent evidence: the being's mind (a person's, only feeling, none), whether it pursues its own aims, speaks and has bonds, and how the work judges it ([standing_evidence.csv](standing_evidence.csv)). Beings coded with a person's mind pursue aims of their own about three times as often as those that only feel, so the code is coherent.
- **Warnings of use follow personhood, not species.** Animals with a person's mind: 61%; animals that only feel: 24%. People: 47%. Only 22 works have animals with a person's mind.
- **In the events** neither matters for use (36% and 34% among animals).
- **Loss of control:** beings that only feel cause unendorsed harm more often (25 points more). Once kind of being, purpose and context are held equal, the difference in harm or escape is small and uncertain (6 points, -7 to 21).
- **What is missing:** nearly all humans have a person's mind, so the two can only be separated in animals and other beings, where numbers are small. Whether *characters* recognise the being, as opposed to the work, is coded for few cases.

## 5. Whose loss of control?
[whose_loss_of_control.csv](whose_loss_of_control.csv), [victim_or_threat.csv](victim_or_threat.csv)

| First sample | Cases | Endorsed | Contested or unmarked | Condemned | Not judged |
|---|---|---|---|---|---|
| Breaks free, person's mind | 78 in 59 works | 54% | 15% | 6% | 25% |
| Breaks free, only feels | 17 in 16 | 6% | 9% | 0% | 84% |
| Harms its maker, person's mind | 57 in 52 | 29% | 33% | 35% | 3% |
| Harms anybody, person's mind | 337 in 196 | 28% | 27% | 43% | 2% |
| Used or confined, person's mind | 419 in 207 | 9% | 11% | 74% | 6% |

- By rule a creature with no will of its own is left unmarked and its maker is judged, so only the endorsed column can be compared between minds.
- When others free a being that only feels, the works condemn it in 45% of cases (a person: 18%). Letting the animals out is a fault; letting the clones out is a rescue.
- Two in three persons who are a threat are also victims (17% both, 8% threat only). Among beings that only feel it is one in six.
- Where a being harms its maker, a maker is condemned in 74% of cases.

## 6. Purpose and context
[purpose_and_context.csv](purpose_and_context.csv), [contrasts.csv](contrasts.csv), [overlap_by_purpose.csv](overlap_by_purpose.csv). Points of difference, holding technique, kind of being, mind and creating or changing equal:
- **Weapon:** harm or escape +16. (Weapon and use are never used to explain use: they are nearly its definition.)
- **Military maker:** +16 loss, +18 use. **Experiments:** +12 use.
- **A child or a bond:** -15 loss, -12 use. The gentlest purpose, though the second interval reaches zero.
- **Horror:** +12 loss, no difference in use. Science fiction: none.
- **People who agreed to be changed** (against those who did not): -19 use.
- **Corporations:** +7 use, uncertain (-1 to 17).

Over 100 contrasts were looked at, so single results are suggestions. Of those above, in the second sample (batch 7) only the lower use for a child or a bond (-22) and the higher use in experiments (+25) are clear again.

**What explains most** ([what_explains.csv](what_explains.csv), percent of deviance in works not used to fit): for the events, all features together explain 4% of loss of control and nothing of use. For the warnings, 16% and 17%, with technique the largest single set (10% and 7%). Technique, creating or changing, and purpose overlap: cloning always creates, and copying is what cloning is for.

## 7. The hypotheses
| | Support | Against |
|---|---|---|
| **H1 Technique** | Clear for the warnings; adds something after all the rest | Little in the events; use of clones is that of created people in general |
| **H2 Kind of being** | Loss of control: animals +14 points; +21 in batch 7 (1 to 37) | None for use; shrinks to +4 (-9 to 17) once mind and context are held equal |
| **H3 Moral standing** | Warnings of use follow a person's mind, also within animals; escape is endorsed for persons | No difference in the events of use; overlaps with species |
| **H4 Purpose and context** | Weapon, military, experiments, a wanted child, consent | Small in the models; many contrasts tried, few repeated |
| **H5 Creating or changing** | Warnings: created people +25 for use, -43 for loss (-23 with technique held equal; for use +12, no longer clear: -1 to 24) | Nothing consistent in the events (batch 7 even has both lower) |
| **H6 Ambivalence** | The best supported: both concerns in the same being more than expected; threats who are victims; endorsed escapes | Few beings that only feel are shown this way |

No single factor organises the dangers. The clearest pattern is H6 together with H3: whether losing control of a being is a disaster or a rescue goes with whether the story grants it a person's mind.

## 8. Does it last?
[contrasts_by_period.csv](contrasts_by_period.csv), [by_period.csv](by_period.csv), [mix_by_period.csv](mix_by_period.csv)
- Animals show more loss of control than people in all three periods (+12, +11, +18); clones bring fewer warnings of it in all three (-35, -32, -18).
- **A possible change:** animals are used or confined more often since 2010 than before 2000 (+24 points, 8 to 38). It is one of many comparisons and does not show in the warnings.
- Before 1980 there are too few works (8 with engineered people) to say anything. The kinds of being shown barely change, so they do not hide a trend. Finding no change is not proof of stability: intervals are 20 to 30 points wide.

![supplement](figure_supplement.svg)

## 9. Cases
Chosen by rule: the works with most IMDb votes in each group, first sample ([cases.csv](cases.csv), with plot, warnings and events).

| Pattern | Works | Case |
|---|---|---|
| Created person, dangerous, not used | 33 | *Dune: Part Two*: the heir bred by a sisterhood escapes its control and starts a holy war |
| Created animal or other, used, not dangerous | 23 | *Guardians of the Galaxy Vol. 2*: a father kills the children who did not inherit his gift |
| Created person, used, not dangerous | 62 | *Cloud Atlas*: cloned servants are killed and turned into food |
| Created animal or other, dangerous, not used | 37 | *Alien: Romulus*: a company's bred parasites kill the crew |
| Victim and threat | 59 | *Star Trek Into Darkness*: an engineered man, exploited by an admiral, takes revenge |
| Endorsed escape | 32 | *Alien: Resurrection*: a part-alien clone breaks out of the laboratory that made her |
| Condemned escape | 4 | *Krispr*: an enhanced clone poisons the house and gets away |
| Control that holds, and is condemned | 91 | *Star Wars: Attack of the Clones*: an army made to obey any order |

**Where the coding strains.** *Oblivion*'s cloned soldiers are plainly used, yet count as "not used" because no separate act was coded. *Guardians* lands in the "not human" group with children who are persons. In *Alien: Resurrection* the same film holds an endorsed escape (the clone) and a dangerous one (the aliens).

*Jurassic Park*, *Blade Runner*, *Never Let Me Go*, *Splice*, *Okja*, *Moon* and *Rise of the Planet of the Apes* are in the catalogue but were not drawn. They may illustrate the text, marked as such, and are in no number here.

## 10. What can be said, and for the manuscript
**Can be said:** dangers differ by technology far more than by decade; animals are out of control more often than people; use is as common for engineered as for cloned people; the two concerns meet in the same beings; works mostly side with persons who break free.

**Cannot be said:** that a technique, species or purpose *causes* a fear; that species rather than mind matters, or the reverse; that people are used more than animals; that nothing changed over time.

**Recommendation.** Worth a place in the manuscript: the audited technology result with the stricter figures, and "whose loss of control" (panel C) with the overlap (panel B). Panel A belongs there only with both columns, events and warnings, side by side. Leave the models and the period trends for the supplement, and do not use the sentence as a finding.

**Exploratory or tested?** Everything here is exploratory except where batch 7 is given, and batch 7 is small (18 works with animals, 18 with cloned people). The direction repeats for loss of control in animals and for fewer loss warnings about clones. It does not repeat for use: in batch 7 cloned people are used *less* than engineered ones (-33, -52 to -12).

### Recoding worth doing, in order (written before the pilot; its results: `runs/being_pilot/README.md`)
1. **A pilot on moral standing and use**, about 60 works: 40 with animals, part-human or other beings in more than a minor role, 20 with people. Two independent coders who do not see the warnings answer, for each made or changed being: does it feel, know itself, plan, speak, have bonds; who recognises it, among the characters and by the work itself; was it made to be used, and by whom; when it escapes, is that a threat, a liberation or both (for animals too).
2. **The ownership warning worded for any being**, tried on the same 60 works, to measure how much of the contrast comes from the sheet.
3. Only if the pilot's coders agree: extend it to all non-human beings.

## Checks and limits
- Recounted from the raw codings with separate code before the correction: all 1,493 beings and 80 cells agreed. That recount shared the mistaken rule, so it could not find the error.
- Who counts as a being has tests ([test_prepare.py](test_prepare.py), 13). Not done: other tests, type checks and code review, which come if this is promoted.
- The mind of a being and the warnings were coded from the same dossiers, so they are not fully independent.
- Different coders' habits cannot be told apart from differences between works.

## 11. Correction of 2026-12-28
**The error.** The list of beings took everybody "affected" by an act of changing. The coding also lists there people the act only harms or helps: in *Godzilla vs. King Ghidorah* the businessman Shindo, who loses money. It also took changes that were planned and stopped.

**The rule now.** A being counts when somebody created it, or when the coding says it was itself changed (its origin, kind or genetic status, or an effect on its genome). Where the coding does not say, the case was read and decided: 93 decisions in [change_decisions.csv](change_decisions.csv), two of them only on one act of a being that stays. A new case of this kind stops the program until it is decided.

**The effect.** 55 of the 1,698 beings of v1 and 10 of the 306 of batch 7 leave the list. Clones, created beings, and nearly all animals stay as they were; people modified by engineering go from 215 to 195.
- The largest change among the 160 contrasts of v1 is 4.1 points (median 0.4). 11 of the 160 cross the line between clear and unclear, all close to it before.
- Among the results in this text, one weakens: created people no longer bring *clearly* more warnings of use once technique is held equal.
- Every conclusion of "In short" stays. How the works judge a being's own escape does not move at all. Section 1 does not use the list of beings.
- The case groups and the cases shown are the same.

## Running it
`prepare.py` (it reads `change_decisions.csv`), then `audit.py`, `analysis.py`, `context.py`, `wider_use.py` and `cases.py` (any order), then `figures.py`; each with `uv run`. `prepare.py` needs the tables of `../new_technologies_old_fears/`.
