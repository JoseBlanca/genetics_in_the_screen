# Feedback of facts-b21-c1

One work: tt0429422 ReGenesis, 29 settled units, 297 actions, 228 participants.
Validator: 0 errors, 2 warnings, both left on purpose (see the end of section a).
The passages are quoted from the episode dossiers; the episode id is given.

## (a) Rules that were unclear

1. **A dormant virus of the genome is woken by a chemical: `damage` or `modify`?** (Korean line /
   Lethargica, tt0756585: "they had found, by luck, a steroid derivative that released lethargica".)
   The virus is part of everybody's genome, its sequence does not change, and it sickens. I used
   `damage` with technique `biologic`. The same question returns in the finale, where the 2010
   influenza reactivates Robert's retroviruses, in his germ cells too; there the change is
   inherited and I used `modify`. The two codings are not fully consistent.
2. **Gene therapy trials: `use` alone, or `use` and `modify`?** In the leukemia trial "an altered
   virus carries an inhibitory RNA into the cancer cells" and no change of the genome is stated: I
   used `use` alone. For Owen, one patient, I used both (`use` for the volunteering, `modify` for
   the therapy). The sheet does not say when one treated person takes two actions.
3. **Implanted cells that carry viral DNA.** Bob's stem cells are put into Nina ("she was the first
   volunteer for the procedure"). By §4.1 that is a transplant and Nina stays natural, but her new
   organ comes from the altered DNA in the cells.
4. **A natural germ used as a weapon by somebody who is not a researcher** (HIV escape mutant: Sean
   "says that he has a new strain, and attacks her with a syringe"). §5.4 speaks of scientists and
   weapons. I used `biologic`. For the 1918 influenza released by Popov I did the same.
5. **Harm by the product of an engineered organism** (Mexico: the anticoagulant in the mosquito's
   saliva; Engineered marijuana: "the modified plants give off an ester that disables the HPRT
   enzyme"). It is not clear whether the harm keeps a genetic technique or only the making does.
6. **A claim that is never proved false: `reveal` or `conceal`?** Walsh's cloned Christ (`reveal`,
   since no episode refutes it), the Greenway investors who "never approved transgenic work"
   (`conceal`) and the US President's "proof of Cuban terrorism" (`conceal`, since NorBAC had given
   no such proof).
7. **`story_end` across units.** Popov's poison ends his story in Miranda and in Spanish flu; I coded
   it once. Danny's death (Gene doping) is known only from tt0683346, which is outside the unit's
   episodes ("a taxi driven by his dead friend Danny"); I coded it, with the agent not stated.
8. **Backstory in a unit that runs over several episodes.** I took it as what happened before the
   unit's first scene. "Before the first scene of the work" is another possible reading.
9. **An escape by negligence** (Mexico: Rafause "discovers that insects have got out"). `free` asks
   for a purpose and a success, and neither fits an omission.
10. **A compost that selects resistant bacteria** (Resistant C. difficile: "it killed the weak
    bacteria and left the strong"). I used `care`, with the bacterium as the one that benefits; it
    reads oddly, and no other act fitted better.
11. **Outcomes of a transmitted disease.** The validator warns on action 104 (Gamelan) and action 178
    (Kenny and the other sick children) because a product's outcomes should have valence none "unless
    shown suffered". Both are shown suffering, so I left them as harm. The rule is clear; the warning
    cannot see that the exception applies.

## (b) Values that the lists did not have

Written as proposals in the coding:

- `genetic_status`: **chimera** (Julie Henshaw, tt1002508: "two fertilised eggs fused in the womb, so
  that she has two sets of DNA").
- act: **activate** (a dormant part of a genome is made active, with no change of sequence).
- relation: **ancestor_of** (Gail and Declan Perry, 1812, and the Newfoundland parents, tt0844798). I
  used `genetic_parent_of`, which is not literally true.
- outcome domain: **infrastructure** (Blackout, tt0683339: "An explosion in underground cables has
  blacked out the north-east of the continent"). I used wealth.

## (c) Where the sheet did not decide, most important first

1. **The finale's future** (Bob, Roth and the clone, from the ValTest pandemic to the hearing): I
   coded it as events of the story. The dossier says that the dialogue does not settle whether it is
   literal. If it is a vision, the last seven actions go, with 189 million dead among their outcomes.
2. **The woken retrovirus** as `damage` and not `modify` (a1). It decides whether the longest arc of
   season 2 contains an alteration of human genomes.
3. **Consent under pressure or doubt.** Owen: `coerced` (he volunteers to get out of detention). Bob:
   `agreed` (he says that he went willingly; David says that Roth took advantage of him). Nina as
   carrier of the clone: `agreed` (she first denies it, then says that she had agreed).
4. **The size of the Bob/Roth arc**: 39 actions, over the target. It covers the end of season 3 and
   all of season 4 as one unit, and I found nothing to drop that the sheet does not protect.
5. **Who made the smallpox**: I coded the secret programme and McCain together. He says that he did it
   alone from the internet; Riddlemeyer says that he took two samples of the programme's.
6. **Who released the magnetobacteria**: I coded Roth. He states the aim and the bacteria are called
   his, but the release is not shown.
7. **Genetic storylines in no settled unit.** I left them out and noted the main ones as doubts:
   bacteriophages that move toxic genes (1.10), the BRCA test (1.11), bacteria against mercury (3.6),
   the 1945 glanders and anthrax balloons (3.8 and 3.9), the dog virus (4.4) and cord blood (4.10).
8. **The massacre in Moldova** (tt1229314, Bob/Roth arc): Lupu is on the list of leaders
   who had Bob's cells, but the dossier does not say that the cells caused it. I kept it in the arc.

## (d) Units too thin to code

None was left uncoded. These are the weakest:

- **Ep 3.10 "Unbearable"**: the dossier has no dialogue and rests on a personal blog; the end of the
  pregnancy comes from the next episode.
- **Bob's dog**: 4 actions; a private diagnosis with no result, and the dog's death is not told.
- **Ep 1.7 "Faint Hope"**: neither the result of Lloyd's treatment nor the end of the embryo is told.
- **Cloned Christ**: the claim is never resolved.

## (e) Minutes per work

- tt0429422 ReGenesis: about 16 minutes by the clock (from 13:14 to 13:30).

## Notes on the procedure

- One small tidy of a scratch script was run with `python3` and not with `uv run`. It touched only my
  scratch folder.
- The JSON is generated by the scripts in `scratch/`, which take every quote directly from the
  dossiers. I then read the list of actions and relations against their quotes.
