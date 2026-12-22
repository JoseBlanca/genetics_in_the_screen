# Feedback, judgements-b10-c1

## (a) The sheet

- **§4, abstract ids cited by a pole.** "Carry the pole's value" gives odd results when the id is knowledge of a wrong. In tt1136608, KE ("MNU's secret experiments") is cited on the endorsed pole and so becomes `endorsed`. I kept it, read as knowing about the experiments, with direction -1. Read as the experiments themselves it would be `condemned`.
- **§4, `compromise` → everything `contested`.** In tt1798194 this carries `contested` to the reconciliation and to the boy, both clearly endorsed; I overrode both. The act that achieves a compromise probably deserves a rule of its own.
- **§4, a practice cited on both poles.** In tt1622894 eugenics (PR) is carried `contested`, though the answer is `pole_1` and the episode rejects it; overridden to `condemned`. The advocates' `argue` acts stay `contested`, so the practice and its arguments differ. The sheet could say whether that is wanted.
- **§9, who is a practitioner.** Unsure cases:
  - someone who offers a cure and never carries it out (Christopher, tt1136608);
  - someone who eats a body for its powers (Obasanjo, tt1136608; Bennett as Wesker's helper, tt1220634);
  - a violator who announces the plan but does not order it (Arda, tt1972022);
  - someone who turns a eugenic belief on himself (Allan, tt1622894).
  I recorded none of them.
- **§6 against §10.** A practitioner can need a `scientists` row without being judged (the eugenics society in tt1622894, the neighbours in tt1972022). I gave the row and no judgement.
- **§9 D5, removing an alteration by force.** Wesker's serum (tt1220634, action 8) undoes a genetic change, but to take back "property". I chose `1` (a maker controlling its product).
- **§9, population control of a natural kind.** The alien eggs (tt1136608, action 2): `0` as prejudice without genetics, though the facts mark it `by_heredity`.
- **§6, main genetic act in the background.** For the gene therapy of tt1798194 the "main genetic act" rule and the "routine act in the background" rule both lead to `unmarked`, but the only element left that points is the boy's line (action 6), so the count will probably lean negative against my `neutral`.
- **§6, comic works.** The sheet does not say how much mockery makes a condemnation. In tt1972022 I took it as unfavourable.
- **Format, `expertise`.** The facts give a list and the format one value; I joined them with commas ("clinician, scientist, authority").

## (b) Scientist descriptions

- Three to six sentences fit David, Algar, Pendrick, Wells, the professor, Wesker and the MNU laboratory staff.
- Too thin: Umbrella's researchers (one line of narration), the neighbours and the eugenics society (nothing on them as groups; put together from the synopsis and the lines quoted).
- Umbrella, MNU and Malling have no block of their own in the enrichment; I used the dossier and what the enrichment says of others.
- Smit: the most telling details come from a fan page, and I say so in the description.

## (c) Facts and conflicts

- tt1136608: the order to kill Christopher and the attempted execution of Wikus are not coded, so Venter's cruelty rests on the capture (13).
- tt1220634: the harm of making the virus is only in action 2, so action 1 falls outside the minimum set.
- tt1622894: Murdoch's words on perseverance and Malling's resignation are not actions. Dr. Julia Ogden is not a participant.
- tt1798194: the hiding of the departure is merged into action 7, though the boy resents it as much as the leaving.
- tt1972022: no `story_end`, so no fates. AC-H1 `nature` rests on ridiculous figures; `open` may fit §0 better.

## (d) Minutes per work

Not measured work by work: I read the five works together and wrote them in one pass. The clock gives about 4 minutes from the start of the first work to the clean check, so a little under 1 minute per work on average.

Helper scripts in `scratch/`: `show.py` prints the facts and conflicts; `works.py` holds my decisions; `build.py` fills the carried values and the minimum set by the sheet's rules, and checks the references.
