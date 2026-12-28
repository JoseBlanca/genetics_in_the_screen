# Feedback: judgements-b33-c2 (tt4378456, Second Chance)

## (a) The sheet

- **J4 with several entries (§2, §4).** Otto is a redeemed violator in five MVs, which carry nothing to him, but MT-A1 and
  MT-C1 still carry `contested`. The sheet asks both to keep what the other entries carry and to judge him "over the
  violating acts (usually `condemned`)". I kept `contested` as his starting value, with a change to `endorsed`.
- **Change of a redeemed practitioner (§8 against §6 row 1).** "Never `endorsed`" for a practitioner whose work brings
  disaster, and a change to "the value the work gives it after the turn", pull apart when he redeems himself by ending
  that work. I read the first as a rule for the starting value only.
- **MT-C1 carrying to the cure (§4).** The losing pole holds both the treatment (21) and the claim on the donor (22).
  Carry-over makes the cure `contested`; I had to override 21 and PC to `endorsed` and IP to `condemned`.
- **Hiding a crime while the programme goes on (D5).** Actions 48 and 49 fit both "hides so that the programme can go on"
  (`1`) and "a culprit hiding a past crime" (`0`). I chose `1`.
- **Stopping a criminal practitioner (appendix C2).** The `1` reading presumes good practice elsewhere. Episode 6 shows none
  of that kind, so the rescue (39) has `-1`.
- **`intervention_outcome` (§10)** has no unit in the format, so in a series it is one value for the whole; the
  sheet does not say so.
- **`presented`** is asked only of a person with two records; I left it out of the others.
- **Fields that are only a `mention`** (§0): the sheet speaks of the "background". I took a mention as not driving; the check
  accepted it.

## (b) Scientist descriptions

- Too thin: Mary's oncologist (a voice on the telephone). The description says so.
- Three to six sentences fit Connor, Mary and Lesueur. Otto is tight at six in Regeneration, because he has a long arc.
- Otto's two records in Mary's cure share most of their sources; the enrichment does not separate treating from studying.
- Gloria is well described in the enrichment, but her tests only identify, so the sheet gives her `not_applicable`.

## (c) Facts and conflicts

- Action 6 has no outcome for Connor's subjects ("reborn dead"), so it is outside the minimum set and they have no fate.
- The people Lin kills have no `story_end` (46 ends it); neither does Lesueur, whose end the sources do not tell.
- Action 52 has no motive or purpose, which its direction depends on.
- Mary's "it's my life" has no action, so the endorsed pole of MT-D3 has no act to judge.
- The last warning (68) weighs much in the portrayal, but no entry carries a value to it.
- All ten listed episode dossiers were read. Episode 7 (action 40, the theft) has no dossier.

## (d) Minutes

- tt4378456: about 5 minutes by the clock (06:01 to 06:05, plus this file).
- The check (`codify.py check`) reported 0 files with problems, on the first run.
