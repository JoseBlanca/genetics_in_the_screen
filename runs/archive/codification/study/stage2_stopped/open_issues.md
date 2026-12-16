# The stopped stage 2 run: problems found, for the curator's decision

The run was stopped on 2026-12-11 so that it could restart from scratch with revised documents.
Before it stopped:
- 4 coders had finished: A1, A2, A3 and A5 (40 works);
- 2 tension batches were complete: b1 and b2, each read by two analysts and adjudicated (40 works);
- A4 and A6–A9 had partial files, and T1-b3 had none.

The sources are the agents' `feedback.md` files in this folder.

**Already decided and written** (`3_judgements.md` draft 9, `pilot/format.md`, `pilot/rulings.md`):
- the directions toward genetics are the analyst's judgement;
- `analyst_reading` is required;
- `heredity_stance` covers made beings;
- an idea that proposes a eugenic practice points +1.

Each item below gives the case that raised it, the problem, and a recommendation. The
recommendations follow the curator's approach: state the principle and let the agent judge. Rules
are added only where the documents contradict each other or lack something.

## Coding (facts and judgements)

**C1. One act decides the whole portrayal** (A2, A3).
- **Cases:**
  - *28 Days Later* comes out positive on a single act. The activists release the infected chimps,
    which counts against genetics; the film condemns it, which adds +1.
  - *Contagion* comes out positive on two acts.
  - *The Escape* (1914) comes out positive on its prologue alone.
- **Problem:** with few directed acts, the result is fragile.
- **Recommendation:** no rule change. The new `analyst_reading` flags these cases for the curator,
  and judged directions should also stop *28 Days Later*'s release from counting as resistance to
  genetics.

**C2. Long series: a continuing arc plus stand-alone episodes** (A1).
- **Case:** *Stargate SG-1* has one continuing genetic arc (the Asgard) and a dozen unrelated
  genetic episodes. The unit rule only knows "one continuing story" or "an anthology". A1 coded 22
  actions and still dropped episodes, and had to judge 15 protagonists and antagonists.
- **Recommendation:** code the continuing arc in full, plus the stand-alone genetic episodes the
  dossier describes, one or two actions each; one portrayal for the series; protagonists and
  antagonists judged only for the arc. Say this in `1_foundations.md`, Units.

**C3. The work itself states a thesis** (A1).
- **Case:** *The Escape* (1914) opens with a prologue arguing that people should be bred as
  carefully as animals. A1 coded it as an `argue` by `the_work`, but nothing in the documents
  allows or describes this.
- **Problem:** without it the film has no genetic act; with it, the prologue decides the
  portrayal.
- **Recommendation:** allow `argue` with agent `the_work`, only for an explicit statement by the
  work (a prologue, a title card, an epilogue, a narrator speaking for the film). Its agency is
  `intentional`, and its judgement is always `endorsed`.

**C4. `expression` when the maker and the story predict different things** (A5).
- **Cases:** in *Alraune* the professor predicts that heredity will not show, and the film shows
  that it does. In *The X-Files* "Eve", the makers expect nurture to win.
- **Problem:** the definition says "as the agent or the story predicted", which gives opposite
  values here.
- **Recommendation:** always relative to the agent's design or prediction, so that `contrary`
  marks a failed experiment; the story's own view is recorded by the judgements.

**C5. `by_heredity`: three unclear uses** (A1).
- **Cases:**
  - designed natures: Lilo raising Stitch against his engineered destructiveness;
  - acts done to use what someone inherits: *Assassin's Creed* takes Cal for his ancestor's
    memories;
  - an agent hiding their own heredity: Dobie Gillis hides his father's character from a girl who
    rejects boys for their fathers' genes.
- **Problem:** `by_heredity` is defined as "because of what the patient inherits … to test,
  reproduce or counter it". Is a designed nature inherited? Does "to use" count? Does the agent's
  own heredity count?
- **Recommendation:** `yes` in all three: the act turns on what the being inherits or was given by
  design, whoever bears it.

**C6. Hereditary insanity: `health` or `mind`?** (A3).
- **Case:** *Married in Name Only*. The feared inheritance is insanity. Coded as `health`, the
  film's `heredity_stance` is `unmarked`; coded as `mind`, it is `hereditarian`, which is what a
  1917 eugenic film is.
- **Recommendation:** `mind` for character, temperament, criminality and insanity; `health` for
  diseases of the body.

**C7. Parents treating their own child** (A2).
- **Case:** in *Lorenzo's Oil*, the parents give their son an untested treatment.
- **Problem:** the consent rule says "the agent and its instigator are never the proxy for their
  own act". It was written for owners experimenting on animals, and it makes the parents' consent
  `no_one`, which reads as nobody consenting.
- **Recommendation:** a parent or guardian acting for the patient's benefit is the `proxy`. The
  rule stays as it is for owners, makers and experimenters.

**C8. A regime that continues cannot be recorded** (A2, A1).
- **Case:** *GATTACA*'s registry and selection regime continues at the end, but `practice_at_end`
  needs a practice participant, and the documents create one only "when something is done to it as
  a whole". A2 had to point the entry at the in-valids, which is wrong.
- **Recommendation:** whenever `regime` is coded (a world with a genetic regime), add the regime as
  a practice participant so its fate can be recorded. An empty list means no practice has a shown
  fate.

**C9. Accidental infections are coded two ways** (A2).
- **Cases:** Franklin's death in *Rise of the Planet of the Apes*, and a scientist's infection in
  *Containment*.
- **Problem:** "an accident is an intentional act with an unforeseen outcome, coded on that act"
  puts the death on the scientist's act; "for a contagion the pathogen is the agent" makes it a
  `damage` by the virus.
- **Recommendation** (corrected from the first version): the infection that the accident causes is
  an outcome of the act in which the accident happens. Later spread, from person to person, has
  the pathogen as agent. One example in `2_facts.md`.

**C10. A product's ignorance of its origin is lost** (A5).
- **Cases:** *Alraune* and *Splice* (Elsa's own DNA in Dren).
- **Problem:** for a genetic relation that begins in the story, `known_at_start` is
  `not_applicable`, so the secret kept from the product, which drives the plot, shows only in
  `knows_origin`.
- **Recommendation:** A5's proposal. For a relation that begins in the story, code
  `known_at_start` as of the relation's beginning (did the product know when it came to exist?).

**C11. A willing donor disappears under the overuse rule** (A5).
- **Case:** in *Starbuck* the clinic is the agent and the donor only a `source`. That drops his
  motive: money, and, revealed late, his dying mother.
- **Recommendation:** when the dossier gives the donor's own act and motive, code the donor as a
  co-agent of the `create`. Add a way to mark a motive revealed late (`revealed_late` already exists
  for facts; extend it to motives).

**C12. Action targets** (A1, A2, A3, A5).
- **Cases:** 17–23 actions in *Rise*, *Splice*, *GATTACA*, *Blade Runner*, *The Lost World* and
  *Pokémon*, against a target of about 15. The protected categories (acts that end a story, harms
  by protagonists and antagonists) force them in.
- **Recommendation:** the target is a guide, not a limit; the protected categories come first.

**C13. Missing terms** (every coder).
- `origin: assembled`: bodies made from corpses (*Flesh for Frankenstein*).
- A patient role `prevented`: the beings never conceived in a `prevent` (*Married in Name Only*,
  Dobie Gillis).
- Motives: `liberty`, `jealousy` (raised again), `reputation`, `conscience`.
- Purposes: `reward`, `gratification` (sexual), `material` (breeding an animal for a product:
  spider silk in *Ice Spiders*).
- Expertise: `legal`, `engineer`.
- Affiliation: `community` (a clan or village).
- Agency: `not_stated`.
- The Deckard example in `2_facts.md` cannot be coded, because "replicant" is not a kind:
  `kind: contested` with `human` and `machine`.
- **Recommendation:** add all of these.

**C14. The abortion ruling empties *Where Are My Children?*** (A2).
- **Case:** under the stage 1 ruling only eugenic abortions are genetic, so three actions remain.
  The story's abortions for social reasons, its ending and Edith fall outside the coding.
- **Recommendation:** keep the ruling. The film's eugenic thread is what the coding records; the
  rest goes to the tension analysis, which does catch it (1.4, 2.3).

**C15. `stance` on an `argue` whose topic is a practice** (A2, A5).
- **Cases:** in *Ice Spiders* a character urges that the spiders be kept alive; in *Corn* someone
  urges that the testing stop.
- **Problem:** `stance` exists only when the topic is an idea, so these have no stance.
- **Recommendation:** allow `stance` (for or against) when the topic is a practice too.

**C16. Works that only mention genetics, and the minimum set** (A1, A5).
- **Case:** in *Savage Planet* and *Star Trek II*, the antagonist's acts are off the genetic thread
  (rule S11), but the minimum set still asks for the antagonist to be judged.
- **Recommendation:** in a `mention` work, the minimum set covers only participants on the genetic
  thread.

**C17. An episode that is one part of a serial** (A2, A4).
- **Case:** a dossier for *Hawaii Five-O* Part I, whose ending is in Part II.
- **Recommendation:** code what the episode shows, and mark `coding_basis: thin` when the
  resolution falls in another part.

**C18. `identity_stance` contradicts itself** (A1).
- **Case:** *I'm Not Jesus Mommy* denies that the copy is the person by making the copy soulless
  because it is a copy. By the letter that is `person_defines`; in spirit it is `origin_defines`.
- **Recommendation:** `origin_defines` when the work makes a being lesser because of its making,
  whatever it says about copies.

**C19. One idea used by both sides** (A1).
- **Case:** in *Assassin's Creed*, the villain's "violence is inherited" and the hero's "it's in
  your blood" merge into one hereditarian idea.
- **Recommendation:** code two ideas when the two sides mean different things by "inherited"; each
  is judged on its own.

## Tensions

**T1. The twist rule, your ruling (f)** (T1-b1, T2-b1; one broke it deliberately).
- **Cases:** in *Tomorrow's Children* and the *Family Guy* episode, the work argues one side
  throughout, and then a twist removes the conflict (in *Tomorrow's Children*, the sterilisation is
  stopped at the last moment). Under (f) the answer is `open`, although the work had clearly chosen.
- **Recommendation:** the answer is the side the work argued before the twist, if it argued one;
  `open` only if it never chose. This would also change *Married in Name Only* (stage 1b), which
  presents the couple's eugenic duty as right before the twist: its answer becomes that side, not
  `open`.

**T2. One conflict recorded under several numbers** (J-b1, J-b2).
- **Cases:**
  - *GATTACA*'s discrimination premise was recorded as 5.1, 2.6, 6 and 1.4;
  - *Tomorrow's Children* had a 5.1 on top of 1.4;
  - *Lilo & Stitch* had a 5.4 and a 6 on top of 2.4.
- **Problem:** the test "its own bearer or its own scene" separates nothing, because every beat has
  a bearer.
- **Recommendation:** J-b1's wording. A second number needs a scene where a character argues or
  acts for a good that is not one of the first number's poles; another victim, or another beat of
  the same struggle, does not count.

**T3. 5.1 or 5.2 when others try to change a person** (T1-b1, T2-b1, J-b1).
- **Cases:** Lilo teaching Stitch; a conversion camp in *Family Guy*; Dobie Gillis.
- **Recommendation:** 5.2 (nature against nurture) when others change a person by upbringing or
  therapy; 5.1 (destiny against freedom) when the person defies their own endowment or a prediction
  about them.

**T4. Who is a maker under 2.4** (T1-b1, T2-b1, T1-b2, T2-b2, J-b1).
- **Cases:**
  - Blanka in *Street Fighter* and Michael in *Stargate Atlantis*, beings transformed rather than
    created;
  - Caesar in *Rise*, made by accident by a drug that Will never meant to make him with.

  J-b1 had to treat Blanka and Michael differently.
- **Recommendation:** the maker is whoever made or transformed the being, by choice or by accident,
  and is answerable for it.

**T5. 2.4 "and 2.1.1 as well" for bred and sold creatures** (T1-b1, T2-b1).
- **Case:** *Okja*. The sheet says such creatures stage 2.4 "and often 2.1.1 as well", which
  contradicts "one conflict, one number".
- **Recommendation:** remove "as well": 2.4, unless the selling is argued in a scene of its own.

**T6. A single warning later proved right** (T1-b2, T2-b2).
- **Cases:** *Rise*, *Containment*, *The Wild, Wild Planet*. A character warns once; the sheet says
  "a single warning with no follow-up does not carry a pole".
- **Problem:** does the catastrophe that proves the warning right count as follow-up?
- **Recommendation:** yes, the catastrophe is the follow-up.

**T7. 1.1 or 7.2 for warnings about a dangerous organism** (T1-b2).
- **Cases:** *Ice Spiders*, *Warning Sign*.
- **Recommendation:** T1-b2's test. 7.2 (caution against urgency) if the objector would accept the
  work later and more safely; 1.1 (knowledge and power) if the making itself is wrong.

**T8. The examples of 1.4 and 1.5 are too narrow** (J-b2).
- **Cases:** *Where Are My Children?* (eugenic prevention of births) was recorded as new, and J-b2
  moved it to 1.4. *Annihilation* (mixing caused by an alien force) was recorded as new, and J-b2
  moved it to 1.5.
- **Recommendation:** add eugenic prevention of births as a case of 1.4, and mixing caused by an
  alien or natural force as a case of 1.5.

**T9. Candidate new tensions** (several analysts).
- Mercy killing decided by someone else: in *Street Fighter*, Guile prepares to shoot the
  disfigured Charlie to end his suffering. 1.2.1 requires the person's own will.
  - **Recommendation:** extend 1.2.1 to ending another's suffering.
- Genes as an excuse against responsibility: *Unloved*, partly *La Bête humaine*.
  - **Recommendation:** a case of 5.1.
- The animal as a loved companion against the animal as food: *Okja*.
  - **Recommendation:** a case of 2.1.1.

No new numbers.

**T10. Class 6 running both ways; a truce** (T1-b1, J-b2).
- **Case:** in *TMNT*, mutants and humans each fear and attack the other. Is that one entry or two?
  And class 6 has no answer for a truce between enemies.
- **Recommendation:** one entry; a truce is `tolerated`.

**T11. An institution covering up its own wrongdoing** (T2-b2, T1-b2).
- **Cases:** *Containment*, *Carnosaur 2*. The sheet's "a cover-up is 2.1 or 2.1.1" is about a
  person's interest.
- **Recommendation:** 2.1 covers an institution's interest too.

**T12. The 2.1/2.3 rule is easy to miss** (J-b2).
- **Case:** in *Where Are My Children?*, Edith's claim against her husband was recorded as 2.1. The
  rule that family claims are 2.3 sits only inside 2.1.
- **Recommendation:** repeat the rule under 2.3.

**T13. Thin series dossiers** (four analysts).
- **Cases:** *Stargate SG-1*, *Stargate Atlantis*, *Helix*, *Containment*: one line per episode, so
  the answers are close to guesses.
- **Recommendation:** no sheet change; the analysts mark low confidence.

## The new reliability draw

90 works were coded or analysed in the stopped run. Seven of the ten reliability works were among
them, and two (*Mork & Mindy*, *Ice Spiders*) informed the revisions.

The restart draws 10 from the 20 new works nothing has touched. The cost is that the leftovers are
thin: 6 of the 10 have dossiers under 4 kB.

The alternative is to draw from every new work whose coding informed no revision. That excludes
only the works named in the documents and the cases cited in this list.
