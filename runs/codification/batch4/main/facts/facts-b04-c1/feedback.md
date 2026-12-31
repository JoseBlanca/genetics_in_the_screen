# Feedback, facts-b04-c1

## (a) Rules that were unclear

- **A formula or serum made by genetic engineering** (sheet §5.4; *Swamp Thing*, *Silent Rage*). The sheet does not say
  whether taking it is `biologic` or `engineering`, nor whether the preparation is a being (a `create` with a `product`)
  or a thing. Swamp Thing: "A simple vegetable cell with an unmistakable animal nucleus." Silent Rage: the formula is
  never described, but the patient's "genetic structure" is "Completely altered". I coded `biologic` in both, and a
  `create` of the cells only in *Swamp Thing*.
- **`use` plus `modify` for an experiment that changes genes** (§5.2). It is not said on which of the two the outcomes
  go when the act both saves the patient and changes him (*Silent Rage*: "Phillip proposes saving him with a formula").
  I put the life saved on the `use` and the changes of body, mind and genome on the `modify`.
- **`backstory` in a film told as a flashback** (§5.5; *Bagi*: "The narrative flashes back five years"). Read
  literally, "before the first scene as told" makes nearly the whole film backstory. I used `yes` only for what
  precedes the flashback's own story.
- **`regime` when the engineers are not human** (§7; *Macross*: "They were advanced in genetic engineering."). "None by
  humans" gives `natural_only`, and the validator then requires `access` `not_applicable`, although whole peoples were
  made to fight.
- **An accident that changes the agent himself** (§5.2; *Swamp Thing*: "Alec grabs the beaker but trips"). The act is
  intentional, but `consent` and `expression` have no clear value.
- **Death of the only product of a project** (A7; *Reflections in Terror*: "both" were destroyed). It is not said whether
  this is also a `halt`. I coded none.
- **Descendants of a made population** (§4.1; *Macross*): I gave living humans `engineered`, as their ancestors.

## (b) Values needed that the lists did not have

- `act`: moving others by art or example (Minmay's song unites two peoples); coded `accept`, with a proposal.
- `act`: control of a mind (Bagi hypnotizes the Chief); coded `use`.
- `technique`: taking genetic material (Elizabeth's blood, taken to copy her); coded `cloning`.
- A loss of engineered abilities with no stated cause (Bagi loses speech and intelligence); coded `damage`, agent `none`.

## (c) Where the sheet did not decide, ranked

1. *Macross*, action 12: the act of the song.
2. *Swamp Thing* and *Silent Rage*: technique of the formula, and being or thing.
3. *Bagi*, action 16: `damage` or `modify` for the loss of her human traits.
4. *Macross*: `regime` with non-human engineers.
5. *Bagi*, actions 13-14: the refusal to mass-produce the rice as a stopped `create`; the sources differ on whether the
   samples are destroyed or one rice ball is hidden.
6. *Reflections in Terror*: agency of the clone, and who destroys her.
7. *Bagi*: `backstory` under a flashback.
8. *Silent Rage*: whether Kirby deliberates after the treatment.

## (d) Units of series too thin to code

None. *Reflections in Terror* is one episode, coded as a whole work.

## (e) Minutes per work (by the clock, reading included)

| Work | Minutes | Actions |
|---|---|---|
| tt0084684 Silent Rage | 2 | 18 |
| tt0084745 Swamp Thing | 1.5 | 21 |
| tt0087660 Macross | 1 | 13 |
| tt0497532 Bagi | 2 | 20 |
| tt0738551 Reflections in Terror | 1 | 13 |

The files were built with small scripts in `scratch/`. All the quotes were checked word for word against the dossier and
the enrichment. The script flags two, both correct: one has escaped quotation marks in the source, and one has my note
of who does not know the relation, as the sheet asks.
