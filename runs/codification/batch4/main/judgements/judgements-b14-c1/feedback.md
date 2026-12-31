# Feedback, judgements-b14-c1

Works: tt4288674, tt6931938, tt3543918, tt5311542, tt5884052.

## (a) The sheet

- **§6, antagonist with no will of its own.** "Whoever made, released or used it is judged in its place, `minimum_set: yes`" does not say what to do when the makers are already carried by an entry. I kept them `carried` and set `minimum_set: yes` (RE and CI in tt4288674; LA in tt5884052). It also leaves open creatures that act on orders: the Greninja of tt5884052 are agents with motive `orders`, and I took them as made predators (`unmarked`).
- **§5, losing pole's `argue`.** The override case speaks of an act that brings the harm. Cera's speech for making life (tt3543918, action 6) brings none, but the didactic ending refutes it. I overrode to `condemned`; the sheet could say whether an argument that the ending refutes is a clear departure.
- **§9, deceived practitioners.** Derek (tt6931938) synthesises an engineered virus believing it an antiviral. The definition ("anyone who carries out") would include him; the facts make him a patient. I left him out as a practitioner.
- **§9, staff who run a diagnostic test.** Testing genes to diagnose makes the laboratory staff of tt3543918 practitioners, which asks for a description of nearly anonymous people.
- **§9 D5, undoing by powers.** Mewtwo's separation of the merged crowd (tt5884052, action 22) fits both "undoes it" (`-1`) and the rescue exception (`1`), or a being using its powers (`0`). I took `-1`, since the restoration is psychic and the merging is what it undoes.
- **§9 D5, freeing a made being.** Action 7 of tt5884052 fits both compassion for the being (D6, `0`) and taking it out of the programme (`-1`). I took `-1`.
- **§10, `turn_after`.** It is worded for violators. Cera (tt3543918) repents without being the violator of any MV; I recorded action 11.
- **§10, `weighs_people_first`.** For an organisation whose harm was unforeseen (New World Genetics) `no` and `not_shown` are close; I took `no`.
- **§7, `fate_earned` for a happy ending.** Whether a pregnancy or a reunion "follows from its own acts" is unclear (KU and LI in tt5311542; TI in tt5884052); I took `yes`.

## (b) The scientist descriptions

- Too thin to describe: the laboratory staff (tt3543918), the makers of Mewtwo (tt5884052), Chicane Industries (tt4288674) and the exhibition guide (tt5311542). Their descriptions say what is missing.
- Good material: Seeband, Kroll, Cera, Howard Clifford, Laurent, Renard.
- Three to six sentences fit in general. Seeband and Howard Clifford needed all six.

## (c) Facts and conflicts

- tt3543918: the pact between Cera and the Chairman has no action, so MV-integrity cites the making of the bees (10). That produces the clash with MT-A1. An action for the pact would remove it.
- tt3543918: the Chairman is `defeated` in MV-integrity, but the facts give him no ending action.
- tt5311542: the Soviet officer is a violator only for the concealment, while action 9 has him voice the indictment of Seeband; carried `condemned`, with a doubt.
- tt5311542: the aborted child has no `story_end`.
- tt6931938: Jenny's defence of the plan is folded into a reveal (7), which makes the direction of that action depend on the evidence and not on the act.
- tt5884052: the fusions (10, 20, 22, 25) are `modify` acts though the story never speaks of genes in them, so they may count as genetic for the script.

## (d) Minutes per work

The five works were read together and written in one pass, so there is no measured time per work. The clock shows about 4 minutes from the start of the first work's files (21:11:47) to the first clean check (21:15:29), under 1 minute per work on average; the sheet was read before that.

The JSON files are written by `scratch/build.py`, which holds the decisions and checks every reference. `code/codify.py check` reports 0 files with problems.
