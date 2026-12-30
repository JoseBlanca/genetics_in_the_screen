# Is knowledge itself suspect? (R005)

2026-12-30. Exploration with existing data. No coding was launched; v1, the settled codings and the manuscript were only read. The scripts have not been through the project's code review.
**No person has checked the portrayals, and all coders are the same language model.** The case readings are mine alone, made knowing the portrayals.

## Answer

1. **Mostly not. Fiction objects to what is done to find out, and above all to making and changing living things.** An objection to finding out as such is rare in what we have.
2. **Genetic research that only finds something out is seldom portrayed badly:** 5 of 31 works (16%, 7–33), against 144 of 190 (76%, 69–81) when it also makes or changes something.
3. **None of the ten unexplained negatives objects to knowledge,** nor do the B cases ("breaks the order of nature").
4. **The exceptions are about a discovery too dangerous to exist,** not about curiosity: *Renaissance* and *Patrik Pacard*. One film has a character blame curiosity itself (*Another World*).
5. **How common such objections are is unknown.** No coder was asked, and silence is not approval. That needs the blind test in `pilot_design.md`.

## 1. Audit of R003

- **It overlooked two codes that bear on the question:** `MT-A2`, a tension between what is veiled and what is known, and `MV-received_order`, an order that somebody breaks. Both are used below.
- **B does not measure objections to knowledge.** Confirmed: all ten have another ground, and in the nine I can name the object is making or altering something. The tenth is in R002's sample and is not described.
- **K ("knowledge put before people") is an objection to the means,** by its own definition. I did not read its cases again.
- **"Nothing found" is partly a gap in the coding.** In 3 of the ten residual negatives the harm or the captivity is there but was not tied to the research: *Panic*, *Tobi*, *Konga TNT*.
- **R003's conclusion stands,** but "forbidden knowledge as such: 10 of 132" should not be quoted: the ten are not about knowledge.

## 2. Finding out against making

Genetics, 292 works, by what the coded research acts are (`act_kinds.py`).

| The research | Works | Neg. | Mixed | Neutral | Pos. | % negative (95%) |
|---|---|---|---|---|---|---|
| only finds something out | 31 | 5 | 2 | 11 | 13 | 16 (7–33) |
| also tests, uses or treats, but makes nothing | 71 | 47 | 17 | 2 | 5 | 66 (55–76) |
| also makes or changes something | 190 | 144 | 35 | 6 | 5 | 76 (69–81) |

- **Where no harm or violation was found:** 0 of 12 negative when it only finds out, 10 of 17 otherwise. All ten residual negatives are in the second group.
- **Where one was found:** 5 of 19 against 181 of 244.
- **Same works:** in the 28 finding-out works judged for both activities, the research is negative in 5 and the application in 17.
- **With the acts that either coder chose:** 4 of 30 against 192 of 262.
- **The five negatives:** captives examined by force (*Evolution Rock*, *Turtles Forever*), an enemy's tests (*Nemesis 3*), animals killed in trials (*Felidae*), and a false finding told to parents (*CSI: Miami* "Born to Kill").

**Limits**
- **I chose this split after seeing the data.** It is a lead, not a test.
- **Most of the 31 are not basic science.** They are diagnoses, detection or an enemy's tests; by my reading about 8 show a study or a general finding. So this does not show that fiction approves of curiosity-driven research.
- **Finding out is often a small part of the story,** and often the hero's.
- **The sheet is partly behind it:** harm done by using a discovery counts against research only when the work blames the research.
- **It cannot be repeated in the other fields:** medicine has 1 such work, psychology 3 and psychiatry 2.

## 3. What is said to break the order of nature

`MV-received_order` and `MT-A1`, when they cite a research act.

| Research act cited | Genetics | Medicine |
|---|---|---|
| makes | 55 of 154 acts | 11 of 69 |
| changes | 51 of 187 | 9 of 13 |
| uses or tries on somebody | 22 of 286 | 11 of 134 |
| finds something out | 8 of 363 | 0 of 56 |

- 81 of 292 genetics works and 15 of 89 medical ones have such a charge on their research.
- In 6 of the 8 genetics cases the finding is cited together with the making it led to. It stands alone in *Renaissance* (eternal life) and in *Black Lightning*, where the issue is suppressing a girl's powers.
- **Partly built in:** the sheet defines this code by making or changing, and sends forbidden inquiry to `MT-A2`. So the next table matters more.

## 4. Where a story does weigh knowing against not knowing

All `MT-A2` entries of both stores (`veiled_knowledge.csv`). These works were drawn in several ways: read the counts as cases, not as rates.

| Knowing is for | Entries | Story sides with knowing | with not knowing | Other or open |
|---|---|---|---|---|
| oneself or one person (origin, illness, parentage) | 91 | 52 | 6 | 33 |
| science or mankind | 17 | 2 | 7 | 8 |

- **People should know the truth about themselves:** that is the usual verdict.
- **With science it is the other way round, but few stories are about genetics:** 2 of the 17 are in the genetics store (*ReGenesis*, on publishing dangerous data, and *Tainted Blood*), and neither is settled.
- **The seven that side with not knowing** are *The Aztec Mummy*, *Werewolf of London*, *Die Physiker*, *Loch Ness*, *The Lost World*, *Nukie* and *The Reincarnation of Peter Proud*. In five the reason is to protect somebody from harm; only *The Aztec Mummy* rests on the forbidden alone, and *Loch Ness* on both.
- So fiction can object to knowing, and the coding can record it. It hardly does so in the genetics we have.
- One work can have several entries, and 12 more concern what a people may know.

## 5. The cases read

43 readings with passages, targets and gaps: `cases_read.csv`.

- **Ten residual negatives.** Making or altering is the target in 7 and the means in 5; asking or finding out in none.
- **Nineteen others with nothing found** (10 positive, 3 mixed, 6 neutral). Six say something in favour of finding out, six reward it in the plot, and seven show no approval, mostly because it is background.
- **Clearest approval:** *The Fly Room*: "We're not improving on nature, but rather we're trying to understand the basic laws that determine who we are". It is the only work found that draws the line itself.
- **An objection voiced and answered:** *Son of Monarchs*: "I see the Frankenstein future here" / "We couldn't have left our cave without a risk".
- **Inquiry blocked, and the story sides with the inquirer:** *The Third Twin*, *The Fortress*, and *Planet of the Apes* ("How can scientific truth be heresy?"), whose research on captives is nevertheless negative.
- **Dangerous to possess:** *Renaissance*: "I've been hiding my discovery ... for 40 years to save us from hell". *Patrik Pacard*: the discoverer calls his finding "worse than all the atom bombs". In both the danger is also what others would do with it.
- **Curiosity blamed:** *Another World*: "the geeky obsessions of people like you with the truth, and how and the why". One angry survivor says it, and what got loose was a weapon.
- **Cannot be settled:** *The Henderson Monster* ("Some things should just be left alone" is its tagline). There is no dialogue and no account of the ending.
- **Safe and voluntary.** Subjects who agreed, with nothing found against the research: 5 works, 3 positive, 1 neutral, 1 mixed. "Nothing found" is not "shown safe": subjects are shown unharmed in 11 works.

## 6. Do the files leave out dialogue that matters?

`dialogue_lines.py` searched the dialogue of 368 of the 416 works for lines for and against knowing.

- **Usually not:** the decisive lines of *Renaissance*, *Another World*, *The Fly Room*, *Patrik Pacard* and *Planet of the Apes* are in the files.
- **Sometimes:** *Kyle XY* ("maybe some mysteries are better left unsolved"), *Zardoz* ("It's better not to know", which the film rejects) and *The Invisible Chronicles* are missing.
- **48 works have no dialogue under their own number:** 42 series and 6 films. For 35 of the series the corpus has episodes that were not searched here.
- The search is a net of set phrases. It finds candidates; its counts mean nothing.

## 7. Wording the data support

"In these stories, genetic research that only finds something out is seldom portrayed badly; research that makes or alters living things usually is. The charge of 'playing God' falls on making, not on knowing."

**Not supported:** that fiction approves of curiosity, that it never fears knowledge, any rate of such objections, or any comparison between fields.

## Files

Run in this order with `uv run`: `act_kinds.py` → `act_kinds.csv`; `existing_codes.py` → `codes.csv`; `checks.py` → `veiled_knowledge.csv`; `cases_read.py` → `cases_read.csv`; `dialogue_lines.py` → `dialogue_coverage.csv` and `scratch/dialogue_hits.csv` (not in git: copyrighted dialogue). Input: `../why_research_negative/cases.csv`.

**R002's blind cases:** `act_kinds.csv`, `codes.csv` and `dialogue_coverage.csv` include works of its sample with their portrayals. Do not name those works with their values. None is named here or in `cases_read.csv`.
