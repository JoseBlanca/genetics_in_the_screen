# Feedback: judgements-b10-c1

## (a) The sheet

- **Clash between two moments of one person** (J2, §8; tt1071203 Marco). MT-C1 endorses him while he is used as a model, MV-welfare condemns him once he kills. J2 sends this to `clash: yes`, but it is a turn, not a disagreement. I judged the starting value and added a change. The sheet could say so.
- **J4 with another entry that still carries** (tt1376282 McArdle). J4 says to judge a redeemed violator over the violating acts, and also that their other entries still carry. I wrote an override of the carried `contested` to `condemned`, plus a change. It is unclear whether this should be `judged`, `overridden` or simply `carried`.
- **`turn_after` when the regret is not a coded act** (§10; McArdle). The field asks for the order of the act of repentance. I used the last coded act before it (12), by analogy with §8.
- **Relations and knowledge cited on a pole** (§4; tt1071203 `KI`, `RL shares_genome_with MS`). Carry-over makes them `contested`, which means little for a kinship or for the killer's identity.
- **Practitioner, when the genetic act is ordinary medicine or psychology done because of a gene** (§9). tt1263287: surgeons who operate on a gene test's result (I said yes), a resident who only informs (no), a patient who argues for the surgery (yes, lay). tt1071203: a psychologist who is a coded agent of the profile (no).
- **A company's witness who explains the method** (§9; tt1471520 Huxley, tt1071203 clinic representative). I read them as "only talks about genetics", so their descriptions are `not_applicable`, although the enrichment describes them.
- **Rescue given by others** (§7; tt1263287). `fate_earned: no` fits badly when the patient chose and led the treatment.
- **A genetic claim that is a lie** (§9 D1; tt1190080). Direction `0` or `1` is not settled by the key. I chose `0`.

## (b) Scientist descriptions

- Too thin: the company's scientist (tt1471520, one line of dialogue), the Scandinavian panel (tt1376282), Paz Bonilla (tt1071203).
- Webber (tt1263287) is described mostly through a quarrel that is off the genetic thread.
- Three to six sentences fit the others well. For the thin ones, three sentences is already the maximum.

## (c) Facts and conflicts

- tt1471520: action 2 has no instigator, though Haft ordered and paid for the clone.
- tt1376282: McArdle's regret is not coded as an act, and Jono's plea is coded as `confine`.
- tt1071203: no `story_end` for Pygmalion's victims.
- tt1263287: action 2 (the gene test) has no agent, because the sources do not name one.
- tt1190080: no conflict entries and an empty minimum set, so only one element is judged.

## (d) Minutes per work

The five works were read together and written in one pass, so there is no true time per work. From the first clock reading (21:57, after the sheet and the first work's files had been read) to the clean check (22:01) it took about 4 minutes, under 1 minute per work on average. The reading before 21:57 was not timed.

## Checks

A scratch script (`scratch/build.py`) writes the files and confirms that every reference exists. `codify.py check` reports 0 files with problems.
