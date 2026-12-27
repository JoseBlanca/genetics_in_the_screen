# Feedback, judgements-b20-adj

23 disagreements in 4 works: tt8273982 2, tt8327492 13, tt8610126 6, tt9490476 2.

## What recurs, its cause and the change that would prevent it

1. **Which optional elements are listed (12 of 23, in all four works).** Analyst 1 lists more: the
   abstract knowledge (KF, KM, KB, KC), a first clue, a lecture, a consultation, helpful minor
   practitioners. Cause: §6 "Also judged" leaves the choice to "clearly endorses or condemns", and in a
   friendly work almost everything on the field's thread can pass.
   - Say what "clearly" needs: a line, a reward or a punishment in the story, or an act the climax depends on.
     Being right or useful is not enough.
   - Say whether **knowledge** follows the row "an idea the story bears out". I kept it where it is what the
     work teaches or what resolves the story, and dropped nothing else for being knowledge.
   - Add: a helpful minor practitioner in a mystery is left out unless the work comments on the study.

2. **Direction toward a field the fact coding does not give the act (4, all in tt8327492).** An act of one
   driving field that uses or completes another's work (the cure given, the trial that uses the birds, the
   sale of the cure). Cause: §9 asks whether the element "advances" the field, while appendix C2 has only
   the row on ordinary care beside research.
   - Add to §9: when the facts give the act another field, its direction toward this one is `0` unless its aim
     is to further or stop this field; what the finding is worth is counted in the act that found it.
   - Add a C2 row: giving a newly found cure is `medical` `1`, `medical_research` `0`.

3. **Solving a mystery (tt8610126: act 6, outcome and portrayal, 3).** §10 excludes "settles a question or
   solves a mystery" only for a genetic test. Analyst 1 read `positive` from able, friendly practitioners;
   analyst 2 applied the sentence to the study of nature.
   - State the sentence for every field, and add a row to the portrayal table: the practice only serves an
     inquiry, with no comment on it → `neutral`.
   - Say in `intervention_outcome` whether finding a culprit is a benefit. I took it as none, since the
     facts give those acts no outcome.

4. **Which entries a fate names (2).** §7 "bears on this ending" is read narrowly or widely. Say that an
   entry whose violator goes unpunished bears on that violator's ending, and that the violation which
   fed a harm bears on its victims' recovery.

5. **`after` of an uncoded turn (1).** The turn and a coded act stand in the same dossier sentence, so one
   analyst used that act. Add to §8: if the turn comes first in the sentence, use the act before it.

6. **`weighs_people_first` with two records (1).** An act of self-risk in research was also used for the
   treating record. Say that each record rests on acts of its own field.

## Points to look at

- `medical` in tt9490476 is `positive` for both analysts with an outcome of `neutral` and no treatment seen.
  I kept it as agreed, but the table's last row (no good or harm to anyone → `neutral`) pulls the other way.
- `medical` in tt8327492 is `positive` for both, from a cure by a child and pigeons; the profession itself
  achieves nothing. The sheet does not say whether healing by a lay hero stands for the field.
- §9 says lay people are not practitioners in medicine, yet Tito needs a `medical` record if he is the one
  who heals. A line on a child hero whose task is the cure would settle it.

Descriptions that only differ in wording are not listed as disagreements: I took one of the two whole.

## Time

Not timed work by work. By the clock, about 2 minutes passed between opening the sheet and the clean check,
for the four works together; most of it went on tt8327492.
