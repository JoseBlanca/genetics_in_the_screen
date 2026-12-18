# Feedback: judgements adjudication judg-p2-b02-chosen-adj

Works: tt0056931, tt0059914, tt0708447, tt0063729, tt0065761. There were 36 disagreements. The two analysts agreed on every carried value, every fate value, every change and every portrayal value. The disagreements sit at the margins of the sheet.

## Recurring disagreements, their causes and fixes

1. **Optional elements judged by one analyst only (7).** These were Children act 4 and VI, Wild Planet CB, FA and KN, and Cat acts 3 and 5. Most were recorded `unmarked`. Cause: §6 "usually worth judging" and J6 are open lists with no point at which to stop. Fix, one line in §6: "Outside the minimum set and the practitioner rule, list an element only if you give it a value other than `unmarked`, or if §9 needs its direction."

2. **Who is a practitioner (4: Children GR and OF, Space Seed KH, Wild Planet CB).** Cause: §9 "clearly defends or pushes for one" leaves three cases open:
   - a co-agent of a test that both analysts direct 1;
   - a made being who praises its own making;
   - a funder that is not an agent of any coded act.

   Fix, in §9: the agent or co-agent of an act directed ±1 is a practitioner, and so is a made being who argues for its making. A funder counts only when the facts code it as agent or instigator, which matches D9.

3. **`weighs_people_first`: `no` against `not_shown` (4: Space Seed SC, Twisted Nerve EN, Cat CL, Children TL).** Cause: §10 does not say how much the work must show for `no`. A single characterising line or a choice told in backstory split the analysts. Fix: "`no` when a coded act of theirs that touches the genetic result has a self-serving motive or a foreseen harm; `not_shown` when the only evidence is a one-line backstory choice." Also add: "A scientist whose acts only identify or argue gets `not_applicable`."

4. **`expertise` when the facts give a list (3: CB, SP, TI).** Cause: the format says "as in the fact coding", but the field is a string. Fix in `judgements_format.md`: "all the fact coding's values, joined with ', ', in order."

5. **Direction of an act that touches a practice on the way (3: Twisted Nerve act 3, Space Seed act 14, Children act 5).** Cause: D5, D5b and D6 overlap. Fix in D5: take the facts' `purpose` and `by_heredity` as the default. "When `by_heredity: no` and no purpose names the practice, 0, unless the work plainly aims the act at it."

6. **Starting value of a participant who later changes (1: McGivers).** Cause: §8 does not warn against putting the later redemption into the starting value. Fix: "the starting value is read from the acts before the turn only."

7. **Single cases:**
   - Scientist descriptions (9): one version was chosen when it said how the story treats the person, which §10 asks for.
   - Fate `entries` (2). Fix in §7: "every entry naming the participant as violator or victim."
   - A party that only argues for a measure got a scientist record (Children OF). Fix in §10: "a practitioner for §9, but no scientist record."
   - `intervention_outcome` in Twisted Nerve. It turned on whether the anxiety a counselling warning brings a family is a harm laid at the practice's door. Fix: one example in §10.

## Minutes per work
tt0056931 about 14; tt0059914 about 8; tt0708447 about 10; tt0063729 about 9; tt0065761 about 10.
