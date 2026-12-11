# Feedback, agent A10 (stage 2)

## 1. Per work

- **Bedtime for Bonzo (tt0043325).** The work has no genetic science, only a dean's belief in "tainted blood" and an upbringing experiment that refutes it. The facts were easy. The portrayal was not: if the dean's ban on the marriage counts as eugenic selection (+1, condemned) and the experiment as defeating a genetic classification (−1, endorsed), the derived value is *negative*. I read the work as neutral, with an anti-determinist stance. Agency was also hard: Jane tells Bonzo to return the necklace and he does. The set-on-dog rule makes Jane the agent, so the chimp whose conduct is the test of the idea drops out of the agent slot.
- **The Boys from Brazil (tt0077269).** Rich and codable, but it runs to 18 actions because the protected steps pile up (reveals of origin, tests of the idea, ends of stories). Several things were hard to decide:
  - the murders that recreate Hitler's childhood: technique `upbringing` or `none`?
  - Lieberman's burning of the list: a `halt` (records of a project) or `care` (protecting the boys)?
  - Bobby's open ending (fascinated by the corpse): no slot holds it except `borne_out: open` and `expression: partly`.
- **Life Story (tt0093815).** A discovery story with almost no events in the dossier. The vocabularies have nothing for:
  - discovering the structure of DNA (`trait` and `technique` are built for acts on beings);
  - the film's central contrast, intuition against rigour. Ideas are only claims about heredity, so Watson's "Blessed are they who believed before there was any evidence" had to become a "practice".
  - Sexism is said to decide the race, but the dossier names no act or agent for it.
- **Multiplicity (tt0117108).** Easy to segment. Hard points:
  - Laura sleeping with the clones she takes for Doug: mutual sex with consent `deceived`, but nobody deceived her on purpose.
  - Doug's decree "no more clones": coded as `prevent`; `rule` is reserved for states.
  - The tiers give a light comedy as many negative contributions as a horror film.
- **Sliders, "The Return of Maggie Beckett" (tt0702789).** A thin dossier with no resolution.
  - A parallel-world double whose DNA matches has no relation term.
  - The genetic harm (alien-DNA vaccines) is told only by the antagonist, so it stays `unmarked`. The derived negative then rests on one failed act by the antagonist.
- **The Island (tt0399201).** 16 actions, even after merging the cover-ups. Hard points:
  - Laurent's narrative role (hunter, then helper).
  - Tom's death: Lincoln's deception, then Laurent's killing. The act (killing for the programme) and the fate it brings (fitting) part, so the action ended up `contested`.
  - Is organ harvesting from clones genetic? The stage 1b rule ("material taken for its genetic content") does not decide it. I coded it `by_heredity` (the organs match because the genome matches).
- **Womb (tt1216520).** The identity and heredity theme is clear in the plot ("increasingly similar to the original Tommy"). But whether the work is *built to test* it rests on the director's statement, which is makers' intent and not evidence. Also hard:
  - the rape: `use`, with consent `overridden` rather than `coerced`;
  - Rebecca giving in to the neighbours' prejudice against "copies": the dossier sentence is ambiguous.
- **Code of a Killer (tt3847626).** Thin: premise and result only.
  - The portrayal rests on one action, because the worked reading gives forensic tests direction 0. That is odd for a work whose subject is the birth of a forensic test.
  - Jeffreys's sacrificed family life has no act and no patient.
- **War of the Worlds (2019) (tt9686194).** A time loop breaks story-world order: the transmission from Emily and Sacha to the invaders happens in the future and causes the first scene.
  - Bill pushing Emily off a roof is both a killing (always `damage`) and a `prevent` (stopping a line). The decision key's first "yes" gives `prevent`.
  - The direction of the invaders' massacre is unclear. Its motive is to stop a genetic weapon, and −1 × condemned would count it in favour of genetics.
  - Genetic "Adam and Eve" ancestry has no relation term.
- **The Gorge (tt13654226).** Is the contaminant genetic? The dossier calls it both a chemical leak and a bioweapon, but frames its effect as "cross-mutated". The Hollow Men are natural soldiers transformed later, and `origin: natural` hides that. Levi's refusal to kill Drasa is both a refused order (`reject`) and an act declined (`damage`, success `stopped`).

## 2. Unclear or contradictory rules

1. **§2.4 "genetic" leaves out `halt`.** Destroying a genetic project or its records is not a genetic action, so `technique` and `trait` must be `not_applicable`/`none` on the act that most often ends these stories (Sibert destroying Mengele's lab; the Straydog blast). This looks unintended.
2. **Decision key vs. the killing rule (§2.3).** Step 1 ("a being kept from existing → `prevent`") comes before step 3 ("a killing is always `damage`"). Killing a person to stop their descendants (War of the Worlds) falls in both.
3. **The set-on-dog rule (§2.2)** removes the trained being from the agent slot even when its own taught conduct is the point (Bonzo). The rule should say what to do when the executor's conduct is what is tested.
4. **Directions for nature-versus-nurture acts (judgements §4).** "Classifying by heredity +1" and "defeating a genetic classification −1" clash with "ideas of heredity against upbringing point 0" when the classification is a folk belief with no science (Bonzo). The choice flips the derived value from neutral to negative.
5. **A plan announced, acted on by others, then renounced** (the Dean's sale of Bonzo). "Plans never carried out are not coded" and "the act declined, success `stopped`" both apply, and one action cannot hold both moments.
6. **`expression` for nonvolitional `transmit`.** It is relative to "the agent's design or prediction", but nonvolitional parents predict nothing.
7. **`practice_at_end`** must be "always a list", but there is no form for "no practice". I used `[]`.
8. **`built_to_test`** can be read only from the plot or from makers' statements. The latter are postponed (Womb).
9. **Judging an act vs. judging the fate it brings** (Tom in The Island) needs a note: one action can be condemned as an act yet bring an earned and just fate.
10. **`agency: not_stated`** is defined for a named agent. Sexism "in a male-built society" (Life Story) and a hit-and-run driver (Womb) have no named agent, and the text does not say what to code.

## 3. Vocabularies

- **Missing:**
  - an idea class for scientific method (Life Story);
  - a `trait` for the molecular nature of heredity itself (the DNA structure);
  - `access: not_stated` (Womb);
  - relation `ancestor_of` (War of the Worlds);
  - an `origin` for natural beings transformed later (`altered`: the Hollow Men, the Sliders Leader);
  - a relation for parallel-world doubles (Sliders);
  - `social_axis: criminality` (Bonzo).
- **Hard to tell apart:**
  - `halt` vs `care` when records are destroyed to protect products;
  - `reject` vs. a declined `damage` for a refused order to kill;
  - `use` vs `substitute` for clones covering for their original.
- **Never used:** `gender`, `relieve`, `the_work`, consent `proxy_deceived`.

## 4. What the coding misses, and what seems useless

- **Intensity and register.** A comedy where cloning backfires (Multiplicity) and a horror where clones are harvested (The Island) both come out "negative". The tiers count every act equally, so the number of acts weighs more than how serious they are.
- **A protagonist's absorption in the work** (Jeffreys) appears only as a trait. The "scientist sacrifices family" plot has no action, no patient (the wife) and no outcome.
- **Open endings** (Bobby's fascination, Bill's push with an unknown result) have no slot besides `borne_out: open` and success `unresolved`.
- **Forensic works.** Direction 0 for identification tests leaves works that celebrate forensic genetics resting on a single invention act.
- **Possibly redundant.** The five portrayal traits are rarely fillable without critics' labels, and those labels are usually criticisms ("stock obsessive boffin") rather than descriptions. `beneficiary` and `defies` on every non-genetic action (fights, arrests, reunions) add bulk and little information.

## 5. `central_conflict`

Writing it first was easy and quick. The coding did not make me want to change any sentence. In two works the coding showed what the sentence left out:

- Bonzo: the sentence is about nature and nurture, while the derived portrayal is about "genetics".
- War of the Worlds: the sentence mentions the killing of the girl "from whom they descend", which the coding then had trouble classifying (`prevent` or `damage`).

The sentences are closer to the analyst readings than the derived values are.

## 6. Changes I would make, ranked

1. Make `halt` genetic when its patient is a genetic project, its records or its products (§2.4).
2. Settle the order of the killing rule and the `prevent` rule in the decision key.
3. Say explicitly whether a hereditary exclusion with no science (a ban on marriage, "tainted blood") points +1, or 0 and goes to `heredity_stance`. It decides the portrayal of nature-versus-nurture comedies.
4. Add a weighting, or a register cue, so that a single light comic act does not count like a lethal one. At least make `analyst_reading` disagreements with comic works a reported category.
5. An exception to the set-on rule for trained or raised beings whose obedience is the test.
6. The missing terms in §3: `ancestor_of`, origin `altered`, `access: not_stated`, a method idea.
7. A note on story-world order in time loops.
8. A standard empty form for `practice_at_end`.

## 7. Time and effort

Most of the effort went into four things:

- **Segmentation and the S8 target.** Deciding what to merge in The Island and The Boys from Brazil.
- **Patients and consent per action.** Every slot is required on every action, including non-genetic ones.
- **The judgement directions.** Each needs a reason, and the hard ones (nature vs nurture, acts on products, forensics) took the most thought.
- **The doubts**, which were worth it.

Reading the dossiers and writing the `central_conflict` sentences was quick. The thin dossiers (Sliders, Life Story, Code of a Killer, War of the Worlds) took little time, but their codings are fragile: one action decides the portrayal.
