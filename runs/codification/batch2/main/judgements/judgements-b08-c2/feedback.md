# Feedback, judgements-b08-c2

## (a) The sheet

- **§9, parents who choose a termination on a genetic result** (tt0347016, Anna and Frank): "selecting" makes them practitioners, "the parents of a natural conception" suggests they are not. Neither text names the case. I took them as practitioners, `1`. The same question returns with every prenatal test.
- **§6, listing an unmarked practitioner** (tt0347016, the doctor): "a minor practitioner's routine work is `unmarked`" against "left out, not listed as `unmarked`". I listed the doctor, as the agent of the main genetic act.
- **§9 D2 against "releasing an engineered virus on people counts"** (tt0187738, Nomak, acts 4 and 18): a made person who deliberately spreads the strain he carries is both a product and someone applying a product. I gave `0`.
- **§9, accomplices** (tt0187738, Scud): an agent of a genetic act in the facts who only delivers the victim. I did not count him as a practitioner. The sheet could say whether being a coded agent is enough.
- **§9 D5 against D6, a made being escaping its maker** (tt0270688, acts 10 and 11): "escapes" gives `-1`, "a made being for what it is as a person" gives `0`. I gave `0`, because the clones do not reject cloning and one of them clones in turn.
- **§9 D5, rescues** (tt0260136, act 13): rescuing a sister from the man who takes her genes is both a kinship act and an end to the use. I gave `-1`.
- **§6, ideas that are borne out but not clearly endorsed** (tt0270688, ID; tt0260136, ID): I left them out with a doubt. It is not clear whether they should be listed.
- **§5, override of an MV violator who is also a victim** (tt0187738, Nomak): the four override cases are about tensions and practitioners; none covers a condemned violator whom the work pities. I overrode him to `contested`.
- **§10, `intervention_outcome`** (tt0347016): it is unclear whether anguish at a true test result is a harm of the practice or of nature. I counted it for the practice, hence `negative` with a `mixed` portrayal.
- **§4, minor carried values** (tt0270688): two-pole entries carry `contested` to relations, to Hopper and to KV, on which the film shows little. They are confirmed only because nothing departs.
- **Format, `expertise`**: the facts give a list, the format one value. I wrote the genetic or scientific one when there were several.

## (b) Scientist descriptions

- Too thin to describe well: Nicolae's scientists (tt0443567), the Federal Government's scientists (tt0260136), Damaskinos's scientists (tt0187738), Frank (tt0347016). Each description says what is missing.
- Three to six sentences fit Damaskinos, Rosetta, Combat 21, the doctor and Carpathia. For the unseen groups two or three would be enough.
- Marinne becomes a maker in one last scene, so her description is mostly about her as a clone.

## (c) Facts and conflicts

- tt0187738: Scud's death by Blade is not coded, so he has no fate.
- tt0443567: GC is a violator but has no part in acts 1 and 3. Carpathia's escape has no `story_end`. No source says that the pathogen is genetic, and the whole portrayal rests on accepting it.
- tt0260136: ID is `open` in the facts, while the central MV-received_order takes the trespass as the film's framing.
- tt0347016: act 6 has Kate as agent, but the pole it stands for is Anna's.

## (d) Minutes per work

The five works were read together and written in one pass, so there is no measured time for each. By the clock, the whole run took about 4 minutes from the end of reading the sheet to the clean check (03:01:49 to 03:05:21), under 1 minute per work on average.

## Checks

`codify.py check` reports 0 files with problems. The build script (`scratch/build.py`) worked out `source`, `entries` and `minimum_set` from the facts and conflicts; every value, direction, fate and reason was written by hand in `scratch/works.py`.
