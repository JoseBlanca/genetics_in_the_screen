# Feedback: heroes-judg-join (Heroes, tt0813715, six units)

The mechanical join was clean. The three parts cover disjoint units, and every record already carried its own unit. Concatenating them gave 210 judgements, 170 directions, 29 fates, 12 changes and 35 scientist records, with no ref repeated in a unit. Every participant id, action order, relation and entry exists in the joined facts and conflicts, and the file has no null. Nothing had to be merged.

What made the join hard, or could:

1. **The prompt and the format disagree on scientist descriptions.** The prompt foresees a description "the format keeps once per participant", but the format's `<scientist>` record has a `unit` key and its own description. So Mohinder has six descriptions, one per unit, and Chandra, the Company, Bennet, the US government, Peter and Nathan have several each. I kept them per unit. If the site needs one description per person for the whole series, the format should say so, and a joiner or script should write it.
   *Change:* in the format, say whether `description` is per unit or per participant in a series.

2. **Fates in two units.** Adam Monroe and Sylar each have a fate in two units. The format allows this, but it does not say which fate is the participant's end for the series.
   *Change:* in the format, say that the last unit's fate is the series' end, or that series fates are only read per unit.

3. **The series portrayal has no rule of its own.** Sheet §10 asks for a judgement "for the whole entry". Format D20 pools only the count. My judgement (negative) agrees with D20's pooling applied to the unit portrayals: three negative votes, no positive vote, and the two mixed votes and one neutral vote set aside. A case where the two differ would need guidance.
   *Change:* one line in §10 saying the series row is a judgement, with D20's pooling of the unit rows as its check.

4. **The parts' storyline rows are a useful but ambiguous input.** Each part wrote a `not_applicable` row that covers only its own storylines. These rows are labelled like a whole-series row, so a script reading a part file alone would take them for the series value. They were dropped as instructed.
   *Change:* give split parts a row label such as `part` instead of `not_applicable`.

5. **The adjudication records for the join have no field for who decided.** I followed the given template, which has no `part` key. The parts' records carry `part`.

Time: about 20 minutes, most of it reading the sheet, the three feedback files and the series enrichment.

## After the derivation check (fix round)

The check found five errors. Two were part A records (ID1 and MK) that named the WK entry, whose cited ideas carry nothing under sheet B, so I dropped WK from their `entries`. The other three were minimum-set gaps (NB in Coyote Sands and Fugitives, NP in Coyote Sands). The facts give these participants minor or supporting roles in those units. The check reads a `narrative_role` change from another unit as applying to every unit, so it counts them. I added them as judged with `minimum_set: no` (NB Coyote Sands `unmarked`, NP Coyote Sands `unmarked`, NB Fugitives `contested`).
*Change:* the check should read role changes only in the unit where they happen. About 15 minutes.
