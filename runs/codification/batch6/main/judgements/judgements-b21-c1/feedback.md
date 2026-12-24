# Feedback of judgements-b21-c1 (tt0429422 ReGenesis, 29 units)

## The check passes files with wrong references

`codify.py check` reports 0 problems on the final file, but that says little. On copies I broke on
purpose it reported invalid JSON, and it **did not report an action that does not exist** (`ref: 9999`),
nor a missing direction. Adding `--ids tt0429422` or `--role coder` did not change that (tried with the
unknown action). I did not open its source, so I do not know why. Other coders' "0 problems" may be as weak.

I therefore checked the file with my own script (`scratch/validate_mine.py`), written from the "Checks"
of `judgements_format.md`: references, entries, carried values, minimum set, directions, repeated refs,
units, scientists. It finds no errors and caught the eight errors I planted. Its limit: it takes the
carried values and the minimum set from the functions that built the file, so a misreading of sheet §4
or §6 of mine would pass both.

## (a) The sheet

- **§9, practitioner, against routine sequencing.** NorBAC's staff test genes in nearly every unit. I made
  them practitioners when they test a person's or an altered being's genes to explain or treat (Mick,
  Miranda, GM fish), and not when they only identify a germ or a person (Ep 1.8, Ep 2.1, The chimera,
  Resistant C. difficile, Ep 3.10). Bob and Carlos in Korean line are at the edge: the virus sits in human genomes.
- **§9, a natural germ recovered for its genome** (Spanish flu). By the letter nobody makes or alters
  anything; I kept David, Popov and Jill as practitioners. The sheet has no case for it.
- **§9 D5, scientists who sabotage work they are forced to do** (Ep 4.9). They make the virus so as to spoil
  it. I gave acts and scientists `-1`, by purpose.
- **§9, a maker who protests against his own work** (Smallpox, McCain). As a maker he would be `1`; I gave `-1`.
- **§9, eliminating people by descent** (Bob, Roth and the clone, act 272). It is both selection by heredity
  (`1`) and the end of a programme's products (`-1`). I chose `1`.
- **J4 and §8, a redeemed violator who also bears a tension's pole** (Sloane, Roth). The tension carries
  `contested`, so the redemption shows only in `turn_after`. The sheet does not say whether a change is also due.
- **J4, `redeemed` for a group in which only some repent.** The brothers repent and Coffey does not (Korean
  line); Roth does and Woo is not shown doing so (the clone). I judged Coffey and Woo `condemned`, with no change.
- **§6, main genetic act, when it is natural** (Ep 1.8, Ep 2.1, Resistant C. difficile, Ep 3.10): listed as `unmarked`.
- **§10, `portrayal` when the good use is identification** (Cuba, Ep 4.11). Cuba is `mixed`, because the
  genome reading stops a war and the engineering itself is not blamed; `negative` was close.
- **§10, whole entry of a series.** The sheet does not say whether to weigh the units or the series' own
  statements. Most units are negative; I wrote `mixed` from how the series treats its geneticists and speaks of science.

## (b) Scientist descriptions

- Three to six sentences fit the main cast and the one-story scientists (Popov, Thomas, Starov, Roth, Campbell).
- They do not fit people or bodies who are only named: the two companies of Gene doping, the Melbourne
  laboratory, Fort Detrick in Ep 4.9, the Amsterdam scientist, the Swedish trial, the two hockey players,
  Sheila Woo. I wrote what there is and said so.
- The team recurs in many units, so the same person is described many times. One description per series,
  with a line per unit, would lose little.
- 164 scientist rows are needed, most of them `not_applicable`: a script could write those.

## (c) The facts and the conflicts

- **No `story_end`** although a coded act kills them: Ramona (165), Riddlemeyer (267), the people of Birku
  (263), the family killed by the missile (15), the prion victims (41). Fates recorded on those acts.
- **Ending in another unit:** Popov's death is coded only in Miranda, though it also ends Spanish flu.
- **No entry** in Ep 1.8 and Ep 3.10: everything there is judged from the facts.
- **Ep 3.10** has a thin dossier; its portrayal rests on little.
- **Antagonist with no act** (the government officials in Korean line): judged from the dossier.
- **The finale's future** may be a vision and not what happens; I took it as shown.
- The other uncertain points are in the file's `doubts`.

## (d) Minutes

About 15 minutes by the clock (from 19:18, the start I noted, to just after 19:32), for the one work.
