# Pilot feedback, agent B2 (fact coder and judgement analyst)

Works: The Third Twin, Pokémon: The First Movie, Code 46, Godsend, Extraordinary Measures, Womb,
Contagion, Starbuck, Annihilation, Helix. In total: 126 doubts and 10 proposals in the fact codings,
and 123 actions (12 per work on average, between 9 and 14).

## 1. Per work: what was hard

- **The Third Twin.** Which act firing someone is (`damage` by the decision key, `reject` by the §2.3
  example). I had to infer that Steve was arrested, which the dossier never says. The heroine's
  research is genetics done well and the cloning is genetics done badly, so the derived portrayal
  comes out `mixed`. There is no motive for "a scientist studying the trait her own family carries".
- **Pokémon.** The prologue is the creature's story and the rest is the boy's, so `narrative_role`
  was hard to set. The scientist's motive (secretly, his dead daughter) differs from the instigator's
  purpose (a weapon), and there is one purpose slot. The S8 cap (15 actions) made me drop actions
  from S3's "two sides are two actions" battle. There is no purpose for "to prove his superiority".
  The dossier mixes the Japanese and English versions.
- **Code 46.** The regime is the antagonist: Sphinx, "the state" and the Genetic Police blur
  together. Maria reports the violation in her sleep, an act done against her will by conditioning,
  and the agency key has no value for that. Termination, memory erasure and the conditioning virus
  are three acts I merged into one to save the cap. The society-list form of `regime` and `access`
  needs participants for the city and the outside that take part in no action. `fate_earned`
  breaks here: the lovers are punished for their own acts, which §3.2 makes `yes`, but the film
  presents that punishment as the injustice.
- **Godsend.** Nothing says who is responsible when a child acts "with Zachary's personality in
  control". The ending (a dead child's arm pulls the boy into a closet) is not an action. Secrecy
  between third parties: `known_at_start` asks whether A and B know, but the secret is kept from the
  parents. The hereditarian result is decided by one rule sentence ("violence in its genes claims
  mind"), although what returns is a dead boy's memories.
- **Extraordinary Measures.** No genetic intervention happens: the drug is an enzyme. The work
  enters the genetic thread only because §2.3 lists lab-made products under `create`, and because I
  coded the treatment `by_heredity`. Selling a company, excluding a partner, and stealing a drug have
  no clean act. "A refusal later reversed is not coded" removes Zymagen's infant-only trial, which is
  the film's main conflict with the company.
- **Womb.** It is unclear whether the clone was conceived by Rebecca or by the institute (agent or
  instigator). The opening pregnancy by the clone is implied, not stated. Rape is coded with consent
  `overridden` or `coerced` depending on how "she fights, then gives in" is read. The film's real
  thesis (the clone becomes the original) is an `identity` idea, so it never reaches
  `heredity_stance`.
- **Contagion.** The genetic-thread rule (S1) excludes most of the film, including its clearest
  villain (Krumwiede) and the WHO placebos. A natural recombinant virus fits neither `create`,
  `transmit` nor `modify`. The spillover is a chain of agents (bulldozer, bat, pig, chef). Natural
  immunity has no `trait` term.
- **Starbuck.** The overuse rule ("use on the donor") conflicts with coding the 533 children as
  products of a `create`. The derived portrayal comes out `negative` because the only act with a
  direction is the condemned overuse, while the film celebrates the family it made. Acts of kinship
  done `by_heredity` have no direction.
- **Annihilation.** No human does anything genetic. Whether an alien mutagen's acts count as "genetic
  intervention" (+1) decides the portrayal. The agency of the Shimmer is the film's open question.
  The frame story (an interrogation after the events) makes every action "backstory" by the letter
  of §2.1.
- **Helix.** The dossier has no resolution, so I coded it `thin`. Season 2 is set-up only. The
  viruses (Narvik-A/B and Vector) may or may not be the same. The release that causes the global
  outbreak has no stated agent.

## 2. Rules that were unclear, contradictory, or needed interpretation

1. **Firing / refusing a job** (§2.3): decision key step 3 (lot worse → `damage`) wins before step
   6, but the text gives "a company refusing a job by genotype is `reject`". I used `damage` twice
   (Third Twin, Extraordinary Measures).
2. **Overuse is `use` on the donor** (§2.3) vs. the children as `product` of a `create`. Both cannot
   hold in one action, and two actions spend the cap on one event (Starbuck).
3. **Tier 1 of the portrayal rule** (3_judgements §4) is "genetic actions", but the −1 list names
   `halt`, `damage` to a product and `free`/evasion, which are not genetic under §2.4. Read literally,
   most −1 acts never count. I counted every action with a non-zero direction in tier 1, and the
   results depend on this.
4. **Directions are undefined** for: acts by products (a virus spreading, a clone fighting); a genetic
   test that both tests (+1) and exposes a secret (−1) (Third Twin 7); acts of kinship done
   `by_heredity` (Starbuck); hiding a clone's origin from the clone (Womb 8); an alien or natural
   mutagen (Annihilation, Contagion).
5. **`fate_earned`** (§3.2) cannot separate "punished for one's acts" from "deservedly punished".
   An unjust regime punishing the lovers is `yes` by the definition and `no` by its intent
   (Code 46).
6. **`known_at_start`** describes A's and B's knowledge, but in most of my works the secret is kept
   from a third party: the parents in Godsend, the clone's mother in Womb. I propose
   `secret_to_others`.
7. **`backstory`** with a frame story (Annihilation opens after the events): what counts as "the
   first scene"?
8. **Agent or instigator**: whoever orders the work of someone who decides how is the instigator,
   but the one who orders is often also a patient and the one the story holds responsible. Rebecca
   orders the cloning and also carries the clone (Womb).
9. **One purpose and one motive slot per action, but several agents.** Fuji (love) and Giovanni (a
   weapon); Lena (love) and the team (curiosity). Per-agent motives get mixed in one list.
10. **Foresight has no `not_stated`**, although every slot may take sentinels. I used it a few
    times. The sentinel principle and the foresight list disagree.
11. **Empty `caused_by`**: the format example uses `[]`, while principle 6 says no slot is empty.
    I followed the format.
12. **`by_heredity` for a genetic status that is not inherited** (excluding a child because he is a
    clone): the definition's "origin ... or genetic status" covers it, but "what it inherits" does
    not. I coded `yes`.
13. **The S8 cap and S3 conflict**: two-sided fights cost two actions each, and the cap forced me to
    drop one side (Pokémon).
14. **The S1 genetic thread excludes major judged characters**, so the minimum set (§3.1) never
    sees them (Contagion's Krumwiede).
15. **The minimum set** uses only `narrative_role` and harm. A protagonist's action with harm to
    themselves only (Ash's sacrifice) or to their co-agent (the lovers' crash) is in or out by
    accident of coding.

## 3. Vocabularies

**Missing terms (proposed in the files):**
- purpose `bond` (form or keep a relationship for its own sake). Love affairs, adoptions and the
  father's speech to his children had to take `not_stated` or `reproduce` (Code 46, Third Twin,
  Starbuck).
- purpose `prove` (show one's worth or superiority by a contest) (Pokémon).
- purpose `oppose` (activism, sabotage against a practice) (Womb).
- motive `self_understanding` (a scientist studying the trait her family carries) (Third Twin).
- agency `compelled` (a will overridden by conditioning or mind control) (Code 46). Also
  `unknown_will` for an agent whose intentions the story withholds (Annihilation).
- technique `recombination` (Contagion).
- `known_at_start: secret_to_others` (Godsend).
- A rule on whether care for a hereditary disease (a drug, not gene therapy) is genetic
  (Extraordinary Measures).
- trait: no term for immunity or resistance; I used `disease`.
- kind: Pokémon and psychic creatures were coded `animal`, which works but is a stretch.

**Never used across my 10 works:** act `halt` (the Pokémon cloning machine could have been one),
`raise`; technique `selection`, `swap`, `upbringing`, `evolution`, `spontaneous`; purpose
`spare_parts`, `labour`, `food`; motive `pleasure`, `cruelty`; consent `proxy_deceived` once,
`coerced` never. Of the portrayal traits (`manner` to `mental_state`), only 6 values were not
`not_stated`, across 64 eligible individuals (about 9%): the dossiers rarely state them.

**Hard to tell apart:** `overridden` vs `coerced` (refuses, then gives in); `use` vs `damage` for
rape; `reject` vs `damage` for firing; `discover` vs `use` for a self-test of a vaccine (the decision
key's step 5 says both); `protagonist` vs `supporting` in ensemble and two-strand films; `contain`
vs `protect` vs `control` for enforcement; `near_future` vs `far_future` (no line given).

## 4. What the coding misses, and what seems useless

**Misses:**
- **The thesis of the whole story.** Womb's determinism (the clone becomes the man), Starbuck's
  "genetic ties make a family" and Pokémon's "judge by choices, not origins" sit in `identity` or
  `group` ideas. The portrayal rule either ignores them (`identity` does not enter
  `heredity_stance`) or does not use them in `science_valence`. As a result, Starbuck derives
  `negative`.
- **Genre and register.** The portrayal is derived without them. Comedy (Starbuck) and horror
  (Godsend, Womb) judge differently, and the cues table lists genre, but no field carries it into
  the derivation.
- **What the genetics stands for.** Contagion's and Extraordinary Measures' "genetics" is
  virology and enzyme medicine. Their positive portrayals are positive views of medicine, not of
  genetic intervention. Annihilation's genetics is an alien force. A context slot for "genetics as
  human technology vs natural or alien process" would stop these entering the same aggregate.
- **Large casts outside the thread** (Contagion), which matter for scientist types:
  the CDC scientists' traits and ethics are recorded only when they touch a genetic act.
- **Systems as antagonists** (Code 46, Helix): an institution's rule is coded once, as backstory,
  and then acts through unnamed enforcers. The regime's persistence is in `practice_at_end`, but its
  cruelty is spread over many actions.
- **Scientist types**: `scientist_ethics` was `unmarked` for most scientists (7 of 14 entries),
  because the dossiers show what scientists do, not how they weigh people.

**Seems useless or low-yield:** the five portrayal traits (filled about 9% of the time from
synopses); `version` (always `not_stated`); `heritable` (almost always `not_stated`);
`expression` on natural or alien processes; `defies` on non-genetic everyday acts (almost always
`none` or `not_stated`).

## 5. `central_conflict` first

Easy, one or two minutes per work, and done before seeing any template. The coding did not make me
want to change any sentence, but it showed how little of it the coding captures. Code 46's sentence
("the state wins") becomes a dozen condemned actions. Starbuck's ("he grows up by choosing to be a
father") lands in no slot at all: a protagonist's development is only a judgement change. Contagion's
("the spread of the disease, of fear and of lies") is mostly outside the genetic thread. The
sentences seem to me the best single check on whether the derived portrayal makes sense.

## 6. Changes I would make, ranked

1. **Fix the portrayal derivation.** Put every action with a non-zero direction in tier 1, not
   only genetic actions. Give directions to kinship acts, products' acts and natural or alien
   processes (probably 0). Let the work's built-to-test idea (any claim) weigh in, or add a
   work-level "thesis" judgement. Test on Starbuck, Womb and Extraordinary Measures.
2. **Split `fate_earned`** into "linked to own acts" (yes/no) and "presented as just" (yes/no/
   unmarked). One field cannot hold punishment and injustice at once.
3. **Resolve the act conflicts** with one decision key and no contrary examples: firing (`damage` or
   `reject`), overuse (`use` vs `create`), self-test (`use` vs `discover`), rape (`use` vs `damage`).
4. **Let the purpose and motive slots be per agent** (or require one action per agent when
   motives differ).
5. **Add `secret_to_others`**, a frame-story rule for `backstory`, and sentinels in `foresight`.
6. **Widen S1 to include the antagonist's and protagonist's main acts**, even off the genetic
   thread, or the minimum set misses the characters who carry the judgement (Contagion).
7. **Add the proposed terms**: purpose `bond`, `prove`, `oppose`; agency `compelled`; technique
   `recombination`.
8. **Drop or demote the five portrayal traits** unless the dossiers are rewritten to describe
   characters. At about 9% filled, their agreement will be noise.
9. **A rule for medicine for hereditary disease**, and for works whose "genetics" is a natural or
   alien process (a context slot such as `genetic_agent: human | natural | alien`).

## 7. Time and effort

The most work went into the actions (segmenting, choosing the act, then purpose, motive and consent
per patient), and above all into deciding what to leave out under S1 and S8. Next came the evidence
quotes: each had to be an exact dossier sentence, and I checked them by script. Writing `doubts`
took about a quarter of the time and was worth it. The judgement analysis was faster, about a third
of the fact coding, except the portrayal derivation, where most of the time went into deciding the
direction of acts the rule does not list. Participants and context were quick. Relations were
quick, except `known_at_start`.
