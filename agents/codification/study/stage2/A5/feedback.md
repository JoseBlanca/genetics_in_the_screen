# Feedback, agent A5 (stage 2)

Works: Alraune (1928), Flesh for Frankenstein (1973), Star Trek II (1982), X-Files "Eve" (1993), Pokémon: The First Movie (1998), Corn (2004), Splice (2009), Starbuck (2011), The Escape (2016), Big Mouth "Twenty Two and You" (2022).

Method note: I used a small helper script to fill the slots that are fixed by rule (technique `not_applicable` on non-genetic acts, purpose/motive/success on non-intentional agents, portrayal traits `not_stated`). I checked every default against the dossier and recorded in `doubts` the places where a default stood in for a decision.

## 1. Per work

- **Alraune.** The experimenter argues against the idea he tests, so the codebook's own example has to be coded as an `argue` against plus a `create` whose `expression` is `contrary`. That part works well. The hard parts: the narrative role (he opens the film but opposes the title character), and whether a sourced "mad scientist" label sets the starting value of `mental_state` when the plot shows him going insane only at the end. The German source adds a redemption at the end, which leaves `borne_out` between `yes` and `mixed`.
- **Flesh for Frankenstein.** The dossier says outright that there is no genetics in the film. Under draft 9, assembling bodies from corpses counts as the practice (technique `none`), so the derivation runs. But the film satirises sex and domination, not science. There is no purpose term for sexual gratification. Whether Katrin is one person (wife and sister) or two is ambiguous.
- **Star Trek II.** I coded it as `mention`/minor. Under S11, Khan's revenge drops out of the thread, yet his death (S9) needs it as its cause. I kept one summary action and recorded the doubt. The derived value is neutral, which seems right.
- **Eve.** Seventeen actions, against a target of 10 per episode. Most are protected: the origin reveals, the maker-product killing, the ends. `origin` takes a single value, but the Eves are both cloned and engineered. The dossier contradicts itself on whose ova Kendrick used, which decides whether the IVF mothers are `carrier` or `source`.
- **Pokémon.** The two language versions differ in Mewtwo's motive and in the message. The unit rules say nothing about versions. No `kind` value fits Pokémon. Two makings happen at the same time and share an order number, so the judgement refs (`ref: 1`) are ambiguous.
- **Corn.** The dossier is thin and rests largely on one review, and the ending is unresolved. The causal link to the baby's death is only implied.
- **Splice.** Twenty-one actions, almost all protected (maker against product, product against maker, ends). Several rules did not decide: the pheromone seduction (consent of the maker), the rape that leads to a `transmit` (S10 names the parents as agents, but one of them is the victim), and the negligence that kills Fred and Ginger (purpose, motive and beneficiary for a `by_omission` act are not defined).
- **Starbuck.** Every act in the story is kinship, so it has direction 0. The derivation therefore falls to tier 3, where the sued clinic makes the work **negative**. My reading is **positive**. This case should go to the curator.
- **The Escape.** A single endorsed act (the maker takes maternal custody) decides tier 1, so the derived value is **positive**. I read the work as neutral.
- **Big Mouth.** The dossier has only a teaser, a summary and dialogue. There are three subplots in one episode, and the unit rule does not apply to subplots. No act ends a participant's story, so the S9 part of the minimum set is empty or forced.

## 2. Unclear or contradictory rules

1. **The lowest tier decides when the top tiers are all zero** (`3_judgements.md` §4). In kinship works (Starbuck) and thin action works (The Escape), one maker or sponsor judgement, or one act, decides the portrayal against the reading. The "highest tier with a non-zero contribution" rule needs a minimum weight before a lower tier is used, or else a `neutral` result.
2. **Changes over time (`after`, `because_of`).** It is not clear whether `after` is the order of the act that causes the change or of the act before it. I used the causing act's order.
3. **`by_omission` acts.** `purpose`, `motive`, `beneficiary` and `defies` are required for intentional agents, but they make no sense for negligence (§2.4).
4. **S11 against S9.** In minor works, the end of a genetic being is kept but its cause is not (Khan).
5. **S10 when a parent is unwilling** (a rape), and consent in a `transmit`.
6. **Shared order numbers** (§2.1) make the judgement refs ambiguous; a judgement needs an action id.
7. **Labels against the plot for portrayal traits.** Does a label set the start value, the end value, or both?
8. **`stance` on an `argue` or `reveal` whose topic is a knowledge** (lawsuits over a donor's identity) is undefined; I used `not_applicable`.
9. **Organisations as participants.** `kind` has no value for a company or a government programme, and the person-only traits must be set to `not_applicable` by hand.

## 3. Vocabularies

- **Missing terms:** purpose `gratification` (Flesh for Frankenstein); a `kind` for organisations (`institution`); a `kind` for fictional creatures (Pokémon); a way to record a revival after an injury (Ash).
- **Unused terms:** `intersex`, `gender`, `swap`, `recombination`, `evolution`, `prevented`.
- **Hard to tell apart:** `genetic_source_of` against `genetic_parent_of` (Elsa's DNA in Dren); `confine` against `use` (a clone delivered to a buyer); `care` against `free` (a rescue); `accept` against `use` for seduction aimed at revenge (Alraune); `reform` against `bond` as the purpose of an `argue` that urges a judgement rather than an action.
- **`identity_stance`:** `origin_defines` is defined for made beings, but Starbuck needs a value for "genetic kinship makes a family", which is a different claim.

## 4. What the coding misses or records uselessly

- **Misses:** the genre and register of satire. Flesh for Frankenstein mocks sexual mores, not science, yet its derived value comes out like a straight horror film's. It also misses differences between versions or cuts of a work (Pokémon), and how the work presents a practice that is the backdrop rather than an act (The Escape, Star Trek II).
- **Useless for these works:** `realism`; `gender`; `life_outside_work` and `method`, which were almost always `not_stated`; and repeating the same plot quote in the `evidence` of both the participants and the actions.

## 5. `central_conflict`

Writing it first was easy and quick. The later coding never made me want to change any of them. For Big Mouth, the sentence had to merge two subplots. For Star Trek II, it is about revenge rather than genetics, which is an honest signal that genetics is only mentioned in that work.

## 6. Changes I would make, ranked

1. Make the portrayal tiers require a minimum weight, or return `neutral` when only a lower tier speaks (the Starbuck and The Escape cases).
2. Give each action a unique id separate from `order`.
3. Define the slots for `by_omission` acts, and a rule for an unwilling parent in a `transmit`.
4. Add an `institution` kind and the purpose `gratification`.
5. Let S11 keep the cause of a genetic being's end.
6. Add a rule for versions of one work (dub against original).

## 7. Time and effort

The longest parts were segmenting Splice and Eve under the protected-action rules, and the consent and agent decisions for sex acts. The judgements were faster: the directions were mostly clear once the acts were coded, and judging the minimum set was mechanical.
