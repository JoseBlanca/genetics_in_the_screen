# Feedback, judgements-b12-c2

## (a) The sheet

- **§5, last case (an element a pole cites although it opposes it).** The rule says "carries nothing: judge it from the facts", but it stands in the override table, so it is unclear whether to write `judged` or `overridden`. Used `overridden` with `carried_value` for KE in tt1877832 (the punish pole of MT-E3 cites Trask's experiments as its grievance).
- **§4, knowledge cited by the knowledge pole of an MT-A2.** KN in tt3949660 (the mutagen could make the Turtles human) is endorsed as something to be *told*. D7 ("the knowledge so gained", 1) would then count it in favour of genetics, although the work renounces the use. Gave 0; a rule would help.
- **§4, relations.** Bare membership relations (`MY member_of MU`) get values that mean little (tt1877832, tt3949660). In tt3949660 one even produced a clash.
- **§2 J4, redeemed violators.** Hamilton (tt3743126) starts `condemned` although he is a protagonist who warned against the test. The rule says "usually"; `contested` would describe him better.
- **§9, practitioners.** Unsure cases: a patient who is co-agent of his own treatment (XA, tt1877832: no); the supplier of a mutagen (KR, tt3949660: yes); a scientist who only hijacks a made creature (FU, tt3743126: no); a boy who suggests using DNA on a car, which is no living being (GA, tt3823912: yes, on the film's own terms).
- **§9 D5, one act in two timelines.** Mystique's attack on Trask (tt1877832, 4 and 11) has different coded purposes, so it gets 0 and -1.
- **§10, `weighs_people_first`.** Does a loss of goods, with no choice about people shown, make it `no`? (BR and RH, tt3823912: `not_shown`.)
- **§10, comic fantasy.** `mixed` against `neutral` is not settled when DNA is a gag that first causes trouble and then helps (tt3823912).

## (b) The scientist descriptions

- Three to six sentences fit Thorne, Trask, McCoy, Symes, Stockman and Donatello well.
- Thin: Stryker and Nixon (tt1877832), Symodyne (tt3743126), Gage (tt3823912; he has no enrichment section, only a mention under Brandon). Krang and Shredder (tt3949660) have one line each, completed from the dossier and the facts.
- The government (tt1877832) has no enrichment section: described from the dossier.

## (c) Facts and conflicts

- No `story_end` for people a coded act kills: the experimented mutants (tt1877832, action 1) and Rick (tt3743126, action 13). Fates recorded on those acts, with doubts.
- tt3743126: no act for the hush money or for locking Lorena up, so the MV-knowledge entry has empty `acts`.
- tt3823912: action 7 has success `not_stated`, so the good use of the DNA is judged from the plan alone.
- tt3949660: the making of the Turtles is not coded (the dossier does not tell it), so it cannot weigh in the portrayal.

## (d) Minutes per work

The five works were read and written together, not one at a time, so there is no separate measure for each. The whole took about 5 minutes by the clock (08:30 to 08:35), about 1 minute per work on average.

The facts and conflicts of the last four works were read through a compact printout (`scratch/show.py`) that leaves out empty and default values. The files were written with `scratch/build.py`, which computes the minimum set.
