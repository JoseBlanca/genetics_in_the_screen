# Feedback of facts-b19-c1

## (a) Rules that were unclear

- **A person studied "as nature"** (tt9144838, *The Prince's Voyage*: "The subject is a person of the story's monkey world, treated as a 'specimen'"). §2.1 speaks of animals, plants and their environment; the settled fields make it `nature_study`. `animal_experiment`, `cost_to_animal` and `consent` are written for either an animal or a person, and he is both. I coded `use`, `no`, `disturbance`, `overridden`.
- **People who are animals.** In the same work every agent has `kind: animal`, `mind: person`. The validator then warns that `practice_status` should be `not_applicable` "on an act with no human agent" (actions 2, 3, 4, 5, 7, 14). I kept the values: these monkeys are the story's people. The sheet could say so.
- **A new preparation against S4** (tt9035000, *Notzilla*: "Hiro has tried to make a formula that reverses the effect of beer"). A1 makes a new drug a `create`; S4 merges every preparation except the making of a germ. I coded the `create`.
- **`cost_to_animal` when a rescue catches and moves the animal** (tt7575480, *Penguin Rescue*: "they catch her"). "Caught, moved" is `disturbance` by the letter; the enrichment says "at no stated cost". I coded `none`.
- **Ordinary farming around a pest** (tt8329296, *Fatuma*). The growing is setting until the worms come; I coded it once, because the harvest is what the pest, the sale and the recovery are about.
- **S1 (c) and the end of a storyline** (tt8329296). The harvest sold by the husband is one step from the spraying, its recovery two; the recovery is kept only by S1 (d).
- **An idea about killing pests** (tt9077038, *Monster*: "Even a small being like a fly or an ant has a meaningful life!"). `practice` and `natural_order` are both near; I took `practice`, `denies`.

## (b) Values needed that the lists did not have

- `claim`: the worth of living beings (tt9077038); the superiority of a people by culture and not by descent (tt9144838, coded `group`).
- `affiliation`: a named body whose nature is not told (the Space Explorers, tt7575480; coded `not_stated`).
- `profession`: a physicist or other scientist from outside biology who studies nature (tt9035000, coded `other`).

No value was used outside the lists; these are notes, not entries in `proposals`.

## (c) Where the sheet did not decide, ranked

1. A person treated as a specimen: field, `animal_experiment` and `cost_to_animal` (tt9144838, action 5).
2. The making of a remedy: its own `create` or merged into its use (tt9035000, actions 12 and 15); with it, `nature_practice` or `veterinary` for a remedy given to a wild animal.
3. How far to follow the money of a harvest after the pest is gone (tt8329296, actions 5 and 6).
4. A search with a net and a tranquilliser gun: `discover` or `confine` (tt9035000, action 9).
5. Who sets a trap or calls the exterminators when the files do not say (tt9077038, actions 10 and 11).

## (d) Units of series too thin to code

None: the five works are films, coded whole.

## (e) Minutes per work

From the clock between validator runs, reading included; the works overlap a little, because the next one was read while the last was being checked.

| Work | Minutes |
|---|---|
| tt7575480 | about 1.5 (with the helper script) |
| tt8329296 | about 0.5 |
| tt9035000 | about 1.5 |
| tt9077038 | about 1 |
| tt9144838 | about 1 |
