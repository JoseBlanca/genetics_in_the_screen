# Feedback, agent A5 (stage 2)

Works: Alraune (tt0017621), Flesh for Frankenstein (tt0071508), Star Trek II (tt0084726), The X-Files "Eve"
(tt0751116), Pokémon: The First Movie (tt0190641), Corn (tt0330175), Splice (tt1017460), Starbuck
(tt1756750), The Escape (tt6078822), Big Mouth "Twenty Two and You" (tt23062732).

## 1. Per work: what was hard

- **Alraune.** `expression` when the maker and the story predict opposite things: the professor
  predicts heredity will *not* show, the film shows it does. "as the agent or the story predicted"
  gives opposite values. The genetic tie begins in the story, so `known_at_start` is `not_applicable`,
  which loses the secrecy from Alraune that drives the plot (only `knows_origin` keeps it). "Mad
  scientist" [web_1] fills `mental_state: unstable` for the whole film, but the plot shows him going
  insane only at the end: a label cannot be dated. The German-only redemption ending changes Alraune's
  judgement.
- **Flesh for Frankenstein.** Not genetic except the aim of "a new Serbian race". No `origin` fits
  bodies assembled from corpses (I used `engineered` and proposed `assembled`). A head transplant onto
  a made body is not `create`, not quite `modify`, not care/damage. A killing during sex, and a sexual
  use that kills, fall under two rules (killing = damage; consent on sex).
- **Star Trek II.** Khan's engineering is backstory; nothing of the revenge plot is "because of" his
  genetic status, so S11 leaves 5 actions and the film's antagonist acts outside the coding. The
  portrayal comes out neutral, which I think is right.
- **Eve.** 15 actions for an episode (target 10): the backstory chain (programme, cancellation,
  confinement, escape, re-cloning) can't be shortened without losing the maker. Whether the IVF
  mothers are sources or carriers depends on contradictory dossier sentences. The nature-against-nurture
  test is about engineered beings, so `heredity_stance` excludes it by rule even though the episode is
  built around it.
- **Pokémon.** 18 actions. A product (Mewtwo) that itself clones: §4 says +1 for creating and 0 for
  acts of a product. The originals fighting weapon-clones gets −1, and the film condemns the fight, so it
  contributes +1 to genetics: pure sympathy for clones turned into a pro-science point. Two versions of
  the film (Japanese and English) with different motives and judgements in one dossier.
- **Corn.** Thin: no resolution. The harms reach the sheep through a weed and a baby through eaten lamb;
  §2.3 puts them all on the `free` of the organism, which works but makes the agent of the baby's death
  invisible.
- **Splice.** 23 actions, nearly all protected by S8 (maker-product acts, ends of stories, the origin
  reveal). The rule "a maker's damage to its product is +1" turns Clive's endorsed defence of Elsa
  against the creature into a positive point for genetics.
- **Starbuck.** The overuse rule makes the clinic the agent and the donor only a `source`, which drops
  the donor's motive (money, and, revealed late, his dying mother). No slot for a motive revealed late
  when the act was shown. Direction of donor anonymity is undefined; my choice decides the portrayal
  (with +1 it is negative on one condemned act; with 0 it goes to the makers' tier, mixed).
- **The Escape.** A clone as cargo in an action film. Whether the mercenary's transport (ordered, as
  revealed late, by the clone's maker) counts as the maker's act decides between negative and neutral.
- **Big Mouth.** Three-line synopsis plus dialogue; three unresolved stories. Inheritance reported by a
  consumer test (`transmit` in backstory), an upbringing vowed to counter a family pattern (`raise`
  `by_heredity`?), and a mocked test whose results are true.

## 2. Rules unclear or contradictory

1. **`expression`** (§2.4): "as the agent or the story predicted" is ambiguous when they disagree
   (Alraune, Eve: makers expecting nurture to win). Suggest: always relative to the *agent's*
   prediction, so that `contrary` marks a failed experiment.
2. **`known_at_start` for genetic relations created during the story** (§4): rule gives
   `not_applicable`, losing secrecy from the product (Alraune, Splice: Elsa's DNA). Suggest: code the
   secrecy as of the relation's beginning.
3. **Product acts versus genetic acts** (§4): "0: the acts of a pathogen or product" against "+1:
   creating". Which wins when a product clones (Mewtwo) or makes (Eve 7 is a clone who clones)?
4. **Maker's damage to the product = +1** (§4) is designed for condemned cruelty, but endorsed
   self-defence by a maker (Splice 20) then counts *for* genetics. Likewise "others ending a made threat
   = −1" with a condemned battle (Pokémon 13) counts for genetics. The direction × judgement product
   gives perverse signs when the judgement is about violence, not about the science.
5. **Which acts are acts "of the practice"** (§4): conceal by the maker, accept/sex by the maker, care by
   the maker, rescue of a product from its maker, a mercenary acting on the maker's order. Only damage,
   confine, reject, use are listed. I had to decide each, and several decided the result.
6. **Overuse rule vs. a willing donor** (§2.3): the donor can be agent and source; the rule says source
   only.
7. **`argue` with a practice as topic** (§2.5): `stance` exists only for ideas, so the direction of
   "stop the testing" (Corn) has no rule.
8. **Halt patients** (§2.6): no role fits the project being halted; I used `topic`.
9. **Consent leaf names**: the tree nests `incapable/no_one`; the format shows only leaf strings. I used
   leaves (`no_one`, `proxy`), which loses the incapable/capable level when reading `not_stated`.
10. **`foresight` when the dossier does not say** (Alraune 5, Flesh 8): no value; I used the sentinel.
11. **S11 vs. S1 for `mention` works** (Star Trek): S11 forbids the exile that causes the whole plot.
12. **`heredity_stance` excludes made beings**, so Eve (a pure nature-against-nurture test on clones)
    and Alraune (natural heredity via insemination: included) are treated differently.

## 3. Vocabularies

- Missing: `origin` `assembled` (Flesh for Frankenstein); a purpose for sexual gratification (only the
  motive `pleasure` exists); a motive for ending one's own suffering (suicide: `self_preservation` is the
  opposite); a purpose for proving a thesis (`prove` is limited to one's own or one's kind's worth; I
  used `know` for Alraune's experiment); `kind` for fantasy creature species (Pokémon: `animal`).
- Hard to tell apart: `confine` vs `use` for a being held to be raised (Eve 10) or delivered to a buyer
  (Escape 3, 11); `accept` vs `use` for seduction with pheromones (Splice 12); `reject` vs `argue` for
  editorials maligning someone (Starbuck 10); `damage` vs `use` when sexual exploitation kills.
- Rarely or never used by me: `trait` `sexuality`, `lifespan`, `fertility`; technique `swap`,
  `recombination`, `evolution`; `gender`; `method` (never filled: dossiers do not describe it).

## 4. What the coding misses / records uselessly

- **Misses:** a late-revealed *motive* (Starbuck's donations for his dying mother); a work's two
  versions (Pokémon); the genre framing that makes Flesh for Frankenstein a spoof (register exists, but
  nothing connects it to judgements); the "a clone as cargo" pattern (genetics as MacGuffin) is not
  marked anywhere except by the analyst's choice of direction 0.
- **Useless or costly:** `beneficiary` on every minor action; `technique`/`trait` on reveals and
  conceals (always `none`/`identity`); outcomes on bystanders of action sequences; `life_outside_work`,
  `method` (almost always `not_stated`).
- **Portrayal:** in 3 of my 10 works one direction choice not settled by §4 decided the derived value
  (Starbuck action 2, The Escape action 3, Big Mouth action 9); in Alraune the unsettled choices
  (actions 4, 15) did not change it. The tier rule is sensitive to single acts in works with few
  genetic acts.

## 5. `central_conflict` first

Easy, about a minute each, and useful: it forced a reading of the story before the templates. The
coding did not make me want to change any. For Alraune I would now weigh the professor's possessive
love more than his experiment, but the sentence names both; for Star Trek II, the sentence is about
revenge and death, which confirms that genetics is minor there.

## 6. Changes I would make, ranked

1. Define the direction for maker acts not in the list (conceal, accept/sex, care, a hired agent on the
   maker's order) and for acts *against* the maker that protect the product.
2. Stop the sign inversion: when a maker damages its product in endorsed self-defence, or originals
   fight weapon-products in a condemned battle, the act should get 0 (the judgement is about violence,
   not about the science).
3. Fix `expression` to the agent's prediction.
4. Let a willing donor be a co-agent of overuse, and add a flag for a motive revealed late.
5. Record secrecy of relations that begin in the story.
6. Allow `stance` (for/against) on `argue` whose topic is a practice.
7. Add `origin: assembled` and a purpose for sexual gratification; clarify head/brain transplants.
8. S8 target for works with many maker-product acts: say explicitly that 20+ is expected for creature
   films (Splice 23, Pokémon 18).

## 7. Time and effort

The fact coding took about three quarters of the time, mostly segmentation (which acts to merge under
S3/S8) and consent/role choices per patient. Splice and Pokémon took the longest (many maker-product acts
that cannot be dropped). The judgement analysis was faster, but the portrayal working took most of its
time, because each act's direction needed a decision the rule did not make. Writing doubts was
worthwhile: most of them point to the same few gaps (maker acts, expression, relation secrecy).
