# Feedback, facts-b21-c1 (tt0213327, Andromeda)

## (a) Rules that were unclear
- **`caused_by` and order in a time loop.** Peter takes Beka's DNA in 5.12 ("That's why Peter took your DNA", tt0512264) and uses it to found the race in the remote past. Story-world order puts the effect before its cause, and `caused_by` takes earlier orders only, so the two actions are not linked.
- **`backstory` in units.** "Before the first scene as told" can mean the series or the unit. I read it as the unit's own first scene (the prison of 1.9, Venetri's clones in 1.15).
- **Events shared by two units.** Freya's death is coded in the purity arc and also ends her part in the Progenitor arc. I coded it once and cited it.
- **A genetic copy that nobody made** ("genetic reincarnation", 2.8 and 2.21): `clone` says "made as a copy, by any means". I used `trait_variant` and `lineage`, with `shares_genome_with`.
- **Reproduction that consumes the host** (the Magog of 1.18, tt0512271): `modify` by contagion or `create`? The dossier speaks both of infestation and of "The transformation of the Hajira into a new kind of Magog".
- **The bred army** (4.17, tt0512217): ordinary couples settled to raise an army for a purity war. S1 (b) makes the army a product, but no `origin` value fits exactly: "Whether the moon's population is selected or altered in any way is not stated".

## (b) Values needed and missing
- `relation`: `ancestor_of` (Beka and Telemachus Rhade; Rev Bem and the evolved Magog). Used `genetic_parent_of`.
- `trait`: `memory` (the Hajira). Used `ability`.
- `act`: a ruler giving up power (1.15). Used `free`, of his people.

## (c) Where the sheet did not decide, ranked
1. The time loop of the race's making: one `create` in the past and one `use` in 5.12.
2. The infestation of the Hajira: `modify` or `create`.
3. `access` and `realism` for a whole series: one value for eleven storylines that differ.
4. Who ends the Genites' laboratory: Hunt's plan or the Patriarch's self-destruction.
5. Whether the harvesting of Gogol is a death, and whether his making is genetic.

## (d) Units too thin to code
None was left out. The thinnest is Ep 1.15 "Forced Perspective" (5 actions): the clones take one short scene, and their purpose is Hunt's deduction.
The enrichment also lists 1.19, 2.5 and 5.11 as genetic episodes; they are not among the settled storylines and were not coded.

## (e) Minutes per work
- tt0213327: about 10 minutes from the first reading to the last validation (clock time).
