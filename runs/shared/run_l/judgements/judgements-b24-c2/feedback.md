# Feedback, judgements-b24-c2 (tt1190634, The Boys)

## (a) Where the sheet was unclear or forced a choice

- **§9, self-dosing (Temp V).** Butcher and Hughie take an untested drug themselves. Applying a product of genetics makes them practitioners of `genetic`; for `medical_research` lay people are left out unless the work is theirs. I gave them `genetic` only, while their acts point at both fields. The sheet has no case for a lay person who experiments on himself.
- **§9, D5, removing an alteration (Taking powers away).** Burning V out of a person undoes the practice (`-1`), but it is done with a power made by an experiment (`1`). I read the acts by what they are for: `-1` toward genetics (134, 141, 143), and `1` toward research for the trial on Sage (141).
- **§9, using a being born with powers (Ryan).** "Using a made person as a means" is `1`, but Ryan was born, not made. I gave `1` to the observation (23) and to the plan to use him as a weapon (111), and `0` to his father forcing his powers out (42).
- **§9, a parent who agrees to a genetic intervention (Compound V, Donna).** The sheet says that the parent who commissions a child is a practitioner of `reproductive`; it does not say it for a parent who lets a company alter her child. I recorded her as one of `genetic`.
- **§9, someone who starts and gives up (Hughie's father, Hughie, act 99).** He is the agent of a genetic act coded `stopped`. I did not record him as a practitioner.
- **§5, an endorsed pole's act with a terrible cost (Ryan, act 112).** The boy's escape kills Mallory. The table of overrides has cases for the losing pole and for practitioners, none for this; I overrode to `contested`.
- **§5, a compromise that is celebrated (Taking powers away).** I overrode 138, 140, 143, Frenchie and the relation to `endorsed`, and left the exposures (136, 137) and Sage and Butcher `contested`. Where to stop was a matter of judgement.
- **§4, relations cited on a losing pole.** They carry `contested` though nobody questions the bond (Hughie and Annie, Hughie and his father). I confirmed them except for Frenchie and Kimiko.
- **§9-10, `medical` in Hughie's father.** The field is central, but its acts are done by a wife and a son, whom the sheet does not count as practitioners. The portrayal then rests on lay acts; I gave `mixed`.
- **§10, `intervention_outcome`** has no unit, so it was given once per field for the whole series.

## (b) Scientist descriptions

- Too thin to describe: Dr. Carlton, Henry, Edison Cardosa, A-Train's doctor, Dr. Park, the psychologists, Vought in Ep 3.4. Some of these have only two or three sentences and say so.
- Three to six sentences fit the others. Sameer Shah, Vogelbaum and Butcher in Virus needed all six.
- A person in several units (Butcher, Frenchie, Vought, Edgar, Sage, Neuman) needs a new description in each, which repeats the frame.

## (c) What the facts or the conflicts lacked

- Maeve's leap with Soldier Boy (3.8) has no act of her own; act 85 is his reflex.
- Why Neuman kills Vogelbaum (51) is coded only `evade`.
- Chelsea's death (60) is not in `story_end`.
- Act 12 is called an experiment, but lacks `medical_research`.
- Act 133 codes Golden Geisha as agent of a dosing that she refused.
- A-Train's later turn to the heroes' side has no act, so his `condemned` in Compound V stands without a change.
- Seasons 4 and 5 have no dialogue; the judgements there rest on wiki pages and recaps.

## (d) Minutes

- tt1190634: about 7 minutes, by the clock from the first command to the clean check.

## Note on procedure

- At the start I ran one read-only listing of the facts and conflicts with `python3` and not with `uv run`. It wrote nothing; everything after it used `uv run`.
- Besides the listed files I opened no other; the files in `scratch/` are my helpers (`dump.py`, `spec.py`, `build.py`, `fix.py`).
