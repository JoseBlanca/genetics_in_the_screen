# Feedback, facts-b16-c1

## (a) Unclear rules
- **A made germ that nobody meant to make** (Zombie Reddy: "The vaccine I invented developed a new virus in him"). §5.4 makes it a genetic `create`, although the enrichment says that the sources show no genetic act. I coded a `use` (the trial), a `create` (the virus) and a `modify` (patient zero). §5.2 (an accident is an outcome of the intended act) would give fewer actions.
- **Curing people a germ had transformed** (Zombie Reddy: the divine water). The change is coded as `modify` {contagion}, but it is unclear whether undoing it is `care` or `modify`. I used `care`, not genetic.
- **An ending the sources leave open** (A Cup of Coffee: the "strong decision" with coffee and new shoes). S9 asks for the action that ends a story "if the dossier states it". Here the act is stated and its result is not. I used `damage`, purpose `relieve`, `unresolved`, no `life` outcome, and `story_end` `[]`.
- **`expression` of a `transmit` nobody predicted** (A Cup of Coffee, Natural Order, Jessie's Story). "As the agent designed or predicted" does not fit unknowing parents. I followed the *Bad Seed* example: `as_predicted` when the trait shows.
- **A test ordered but not shown** (Natural Order: "a DNA test is ordered"). It is unclear whether this is a plan (not coded) or a `discover`, `unresolved`. I coded the second for the test and nothing for the therapy.
- **`variant_origin` when a disease is only called "genetic"** (A Cup of Coffee; Natural Order; Jessie's Story). I used `inherited` for siblings who share it and `not_stated` for Jessie.

## (b) Values missing
- `technique`: crossing two species (Mutation on Mars, lizard and chameleon). I used `selection`.
- `story_end` fate: recovery, a return to health. I used `gain`.
- No formal proposals were made; the closest values served.

## (c) Where the sheet did not decide, ranked
1. The open ending of A Cup of Coffee (action 10, `story_end`, `coding_basis: thin`).
2. How to split the accidental virus of Zombie Reddy.
3. Richard's death in Mutation on Mars: only implied by the count of the dead. I coded it on the creature's attack. The order of that scene and the fall of the escape pod is also inferred.
4. A family bond formed on finding a shared parent (Jessie's Story, action 16): `by_heredity: yes`, which makes it a genetic action.
5. A main conflict off the genetic thread (Natural Order, the chief's post): left out of the actions.

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work
Approximate, from the clock between validator runs. Reading one work overlapped with writing the previous one, so the split is rough; the total was about 5 minutes.
- tt12851324: 2
- tt15360764: 1
- tt15617690: 1
- tt15797200: 1
- tt22325992: 0.5

## Validator warnings left as they are
Five "product's outcomes" warnings on the `transmit` actions of A Cup of Coffee (2), Natural Order (2) and Jessie's Story (1): the disease is shown suffered, so `body: harm` stays.
