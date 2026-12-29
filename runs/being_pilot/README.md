# Pilot: the standing and use of made beings. Results

Run on 2026-12-28: 36 blind coders (opus), 60 works of v1, 134 beings; all finished and passed the format check. Plan, written before: `design.md`.
A trial: nothing in the sheets, the rulings or `works/` changed. 60 works are too few for claims about the corpus.

## 1. Agreement
Every question is above the limit set in advance (kappa 0.6): from 0.73 (who is blamed) to 0.90 (`agreement.csv`). The view of the escape stays at 0.90 when
only the 79 beings that both coders call out of control are counted (`agreed.txt`).
Both coders are the same model reading the same files, so this shows that the rules are clear enough to repeat, not that the answers are right.

## 2. The mind: the files often do not say
"Knows itself" was answered `not_shown` in 43% of the answers for beings already coded as persons, and "feels" in 45%. It was never answered "no" for them.
Both coders gave an answer to "knows itself" for only 57 of 134 beings. The coders say why: the dossiers seldom report feelings.
These questions measure the dossier as much as the work. They do not contradict the coded mind, and they cannot replace it.

## 3. Use
- 50 of the 61 beings that the coded facts call used are also used, or meant to be, for both coders.
- So are 40 of the 73 that the facts do not call used. The facts miss much of the use, as suspected: it is folded into the making.

## 4. Escape (74 beings on which both coders agree)
| How the work treats the being | threat | liberation | both | neither | works |
|---|---|---|---|---|---|
| as somebody | 1 | 24 | 4 | 2 | 22 |
| as somebody and something | 15 | 4 | 4 | 1 | 22 |
| as something | 17 | 0 | 0 | 1 | 17 |

One more being, a liberation, has no answer on how the work treats it. Animals without a person's mind: 9 threats, no liberation. Animals with one: 3 threats,
4 liberations, 3 both. The same coder answered both questions, so part of this link may come from one answer colouring the other.

## 5. The wording of the ownership warning
| Works with | works | settled coding | "people" | "living beings" |
|---|---|---|---|---|
| an animal with a person's mind | 12 | 25% | 62% | 67% |
| another animal | 12 | 8% | 8% | 8% |
| a part-human being | 10 | 50% | 70% | 65% |
| another being | 6 | 33% | 58% | 58% |
| people only | 20 | 30% | 55% | 52% |
| all | 60 | 28% | 50% | 49% |

The wording made no visible difference: 2 works got more with "living beings", 3 with "people".
**Flaw of the test:** both sheets offered `animal` as an answer to who is made so, which told the "people" coders that animals can count; several of them say so in
the feedback. The test therefore shows that the word does not matter *when the rest of the sheet lets animals in*. The real sheet also says "beings" in its rule
for this warning (B4 against B5), so it is close to that case, but it was not tested itself.

**What cannot be concluded:** that the wording has no effect. Two sheets that both name animals as possible victims cannot show what "people" does alone; 60 works
and four coders of one model would miss a modest difference; and each coder was asked about this single warning, not the whole list. A proper test would give one group a
sheet that never mentions animals. The curator keeps "people" for now (28 December 2026).

## 6. Not expected: the warning is found far more often when it is asked alone
All 17 works with the warning in the settled coding were found again (16 by all four coders, 1 by three). Another 16 were found by at least one coder, 9 of them by
all four (`extra.md`). In 8 of those 9 the settled coding has the weapons warning (B3).
Two explanations cannot be separated here: a coder with the whole list gives the story to a neighbouring warning, or a question asked alone invites a yes. My sheet
also words the rules differently from the real one.
Nearly all the warning coders name the same gap in their feedback: when is a being made as a weapon "also treated as property"?

## 7. Faults of the being sheet, if it is used again
- A being that nobody ever kept could not be recorded as a threat (the format check refused it); at least 10 such cases were lost.
- No rule for beings changed back, changed twice, or changed at the very end; for accidents; for harm done *by* against *to* the being; for infected people.
- Two listed beings are not made or changed: Shindo (Godzilla vs. King Ghidorah) and Dr. Oliver (Repligator). See section 8.
- One coder searched the episode dossiers of five series instead of reading them whole, and one read all ten works before writing.

## 8. An error found in the exploration `technology_subject_and_fear`
Its list of beings took everybody "affected" by an act of changing, also people the act only harmed (Shindo loses money, Oliver his standing). The coded facts are
right: they give both as never changed. In v1, 71 of the 1,493 beings (54 works) have no change recorded; some of them were changed all the same (people infected, for
example), so 71 is the most that can be wrong. Without all 71, in a temporary copy:
- engineered people used or confined: 48% instead of 45%; cloned people, 40%, and animals do not move;
- the largest shift in the 160 contrasts of v1 is 3.4 points; 9 of the 160 cross the line between clear and unclear, all of them already close to it;
- the view of a being's own escape does not move (54% endorsed, 6% condemned for persons).
The conclusions hold. Six of the 71 are in this pilot. (Afterwards, the same day, the exploration was corrected case by case: 55 beings of v1 leave the list; its README,
section 11, has the final figures.)

## Files
`weapon_or_property.md`: the nine works read under the curator's new rule. `compare.py` writes the tables planned beforehand. `agreed.py` and `extra.py` were written after seeing the answers. Coders' answers: `main/coders/`.
