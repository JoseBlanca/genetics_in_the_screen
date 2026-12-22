# Feedback, judgements-b20-adj (tt0805960 Speed Grapher)

The analysts agree on 48 of the 49 values in the final coding, on every direction they both give, on `intervention_outcome` and on `portrayal` (negative). Fourteen decisions were needed, mostly on who gets a row.

## Disagreements and their causes

1. **Who is a practitioner when the patient pays (§9).** Analyst 2 records the club members (EU) because they "pay for" the intervention; analyst 1 does not, because they receive it. The sheet says "carries out, orders or pays for" and does not mention patients. I followed the letter and kept them. By the same letter Saiga, who asks for his own DNA test, could be one, and both analysts leave him out.
   *Change:* add to §9 either "a person who orders or pays for an intervention only on themselves is (or is not) a practitioner", with this case. The curator decides which.

2. **Which fates to record (§7).** Analyst 1 records four deaths without a `story_end` (GO, CM, TJ, MB) but not the guards (GU) and the soldiers (SD). Analyst 2 records all six. The sheet says "each participant" and gives no limit for anonymous groups.
   *Change:* say whether an anonymous minor group killed in one act gets a fate. If it does not, limit §7 to participants that are named or have a `narrative_role` above minor.

3. **`fate_earned` when a victim is rescued (§7).** The values name reward (`yes`) and luck or misfortune (`no`), but not a good end given to someone by others. Kagura is dragged out against her will and cured by a doctor. I chose `no`, with `fate_just: yes`.
   *Change:* add "a rescue or cure that others give, not brought about by the participant's own acts: `no`".

4. **A backstory genetic act that no entry cites (§6).** Action 3, the remodelling of Shinsen, was `contested` for one analyst and left out by the other. §6 asks for a clear judgement, and also keeps as `contested` what the work "both endorses and condemns". On thin evidence both readings are open.
   *Change:* add to §6 that `contested` also needs both sides to be clear in the work, and that an unlabelled or ambiguous line is not enough.

5. **`expertise` with two values (§10, format §2).** The facts give a list (scientist and clinician); analyst 2 kept only the first in three rows.
   *Change:* in the format, say "all the values of the fact coding, joined by a comma", or let the script copy them.

6. **A bearer who later acts for the other pole (§8).** Ginza bears the losing pole of MT-D1 and then acts in action 35, of the endorsed pole. Only analyst 2 wrote the change. The rule is clear but easy to miss.
   *Change:* add a check to `codify.py` that lists each participant who bears one pole and is an agent of an act of the other, or of the endorsed one, for confirmation.

7. **Entries named as evidence for a fate (§7).** One analyst names every entry in which the participant appears, the other only the one that bears on the end.
   *Change:* "name only the entries that support the two values".

Action 14 (the hero kills his executioners) was a difference of reading, not of rules.

## Limits

Two things stay open because the facts lack an action: Suitengu's killing of Kamiya, so Kamiya has no fate, and his sparing of Saiga, which would be the evidence for a change in Suitengu.

`description`: decisions recorded only for SU and FL; elsewhere one analyst's text is taken whole.

## Time

About 2 minutes for the one work.
