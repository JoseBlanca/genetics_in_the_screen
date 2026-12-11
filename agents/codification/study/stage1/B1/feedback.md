# Feedback, agent B1 (stage 1)

Works: tt0007558 *Where Are My Children?*, tt0160056 *The Black Stork*, tt0077269 *The Boys from
Brazil*, tt0091064 *The Fly* (1986), tt0096320 *Twins*, tt0104756 *Lorenzo's Oil*, tt0708767 TNG
"Rightful Heir", tt2234222 *Orphan Black*.

## 1. Per work: what was hard

- **Where Are My Children?** The only genetic content is eugenic framing, yet §2.3/§2.4 make every
  abortion a `prevent`, so a genetic act. The thread becomes "abortions", with no fitting
  `technique`. The two "eugenicist" characters exist only in the cast list, so the eugenic idea had
  to be voiced by `the_work`. Co-agents (Edith and Malfit) cannot have different motives.
- **The Black Stork.** The central act, a doctor withholding life-saving care, falls between two
  rules: §2.3 says leaving someone in peril is "the help declined" (`care`, success `stopped`,
  explicitly *not* `by_omission`), and §2.4 gives "the doctor who withholds treatment" as *the*
  example of `by_omission`. I coded `damage` + `by_omission`. The mother's vision has no agent: no
  value for a supernatural or unseen sender. The dossier mixes real-life Haiselden facts with the
  film's plot, so I had to filter carefully.
- **The Boys from Brazil.** The tested idea is "Hitler's genome *plus* Hitler's upbringing makes a
  Hitler". §1.2's single asserting form "heredity decides X" does not fit a test that is itself
  half nurture. Bruckner's line is against "genes alone" but supports Mengele's method, so its
  `stance` is ambiguous. I had to go over S8 (17 actions).
- **The Fly.** Is it genetic at all? It is a teleportation accident framed as "molecular-genetic
  fusion". The decision key (genome changes → `modify`) beats "a self-test is `use`". No
  technique fits a machine fusing two genomes. The conception and its timing ("before or after")
  could not be placed in `order`.
- **Twins.** It was unclear whether Mary Ann is the egg donor or a carrier. The embryo "splits",
  an agentless event inside a `create`. The twins are both `identical_twin` and variants, which the
  story treats as different genomes. Whether the abandonment was `by_heredity` is only implied.
- **Lorenzo's Oil.** This is easy as facts. The hard part is that the clinical/lay conflict, the
  heart of the film, is all `argue` actions with no `stance` (their topic is knowledge, not an
  idea), and every treatment gets direction 0. The derived portrayal is "neutral" for a film that is
  plainly enthusiastic about medical research.
- **Rightful Heir.** The idea is about identity ("a genetic copy of Kahless is Kahless"), and
  `decided_by` has no value for what the story says decides it (faith, memory, "the words"). Data's
  "leap of faith" is not really about heredity, but it is the nearest idea.
- **Orphan Black.** A five-season serial with dozens of genetic acts. S8's target of 15 forced me to
  drop many things (Helsinki, Abel's failed cloning, Parsons, Charlotte, Marion). Antagonists are
  numerous (12), which makes the minimum set large. The henchman rule (§2.2) and S6/`works_under`
  ("anyone acting on another's orders") contradict each other for Duko and for Helena.

## 2. Rules that were unclear or contradictory

1. **Withholding care (§2.3 "leaving someone in peril" vs §2.4 `by_omission` example).** These are
   directly contradictory on *The Black Stork*'s central act. They need one rule: deliberate
   withholding by someone with a duty to treat (a doctor) is `damage` + `by_omission`; a bystander
   who could help is the help declined.
2. **Henchmen (§2.2) vs `works_under` (§4, rulings: "works_under for anyone acting on another's
   orders") and S6 (named assistants are co-agents).** Is a named killer acting on orders (Duko,
   Helena for the Proletheans, the Kameraden executing Mengele's plan) a co-agent, dropped, or
   only in a relation?
3. **§4 direction for `argue` with no `stance`.** Arguments whose topic is a practice or knowledge
   (the doctors' outrage in *Black Stork*, Bennett urging the killing of the clones, the scientists'
   caution in *Lorenzo's Oil*) have no direction by the letter. Giving them −1 by meaning changes
   the result: in *Boys from Brazil* it flips science_valence from negative to mixed.
4. **§4 "both signs in the tier → mixed, whatever the sum".** One minor endorsed or condemned act
   decides the value: *Twins* (four −1, one +1) is mixed. *Orphan Black* would be mixed through the
   condemned Prolethean killings alone. I think this is too sensitive.
5. **§4 identity kept apart, but `argue` against an identity idea is −1.** In *Rightful Heir* two
   endorsed argues against "a copy is the original" push science_valence negative, so identity
   re-enters the portrayal through the back door.
6. **Abortion as a genetic act.** §2.3 puts abortion under `prevent`, and §2.4 makes every
   `prevent` genetic. Ordinary abortions with no hereditary reason should probably be genetic only
   when `by_heredity` is yes, or when the story frames them eugenically. Their §4 direction is
   unspecified too ("prevent of a product" covers made beings only).
7. **`argue` definition (§2.3) vs skepticism.** "Nothing can be done" (the support group) urges no
   act and voices no idea about heredity, yet it is how the conflict is told.
8. **Ideas that test heredity and upbringing together** (*Boys from Brazil*, partly *Twins*,
   *Rightful Heir*'s programmed memories). §1.2 assumes the test is heredity versus something else.
9. **Order of conception** (§2.1). When the dossier says the timing is unknown, sharing order numbers
   breaks references; a value such as `order: not_stated` with `before`/`after` bounds would help.
10. **Products' outcomes (§2.8).** Are Vincent's "deposited defects" in *Twins* a built-in condition
    (an outcome) or his existence (no outcome)? I coded body harm.

## 3. Vocabularies

Missing (proposed in the facts files):
- `technique`: **termination** (abortion) and **sterilization**. `prevent` has no technique at all
  (*Where Are My Children?*, *The Fly*, *Orphan Black*). Also **fusion**: a machine merging two genomes
  (*The Fly*).
- `purpose`: **eradicate**, the destruction of a kind of being as such (the Proletheans; the
  vigilantes in *Boys from Brazil*). `punish` and `contain` both misfit.
- `motive`: **jealousy/spite** (*The Fly*: "embittered and convinced she is rekindling her
  relationship").
- `affiliation`: **civil_society**: vigilantes, support groups, activists (Bennett; the ALD
  parents).
- `agency`/`agent`: a **supernatural or unseen sender** (the vision in *Black Stork*).
- `decided_by`: **belief/faith/memory** (*Rightful Heir*).
- `defies`: no value for acting against someone's *request* (Lieberman refusing Bennett); `refusal`
  is only the patient's or the agent's own.

Hard to tell apart: `damage` with `by_omission` vs `care` declined; `raise` vs `modify` for
programmed memories; `reject` vs `conceal` when someone lies to refuse a bond (Mary Ann in *Twins*);
`genetic_parent_of` vs `genetic_source_of` for donors who combine into a child; `exceptional` vs
`clandestine` regime (no definitions given).

Never used across my 8 works: `gender`, `expression: contrary` outside *The Fly*, `substitute`
(once), `mutagenesis`, `evolution`, `swap`, `spectacle`, `food`, `labour`, `spare_parts`. Portrayal
traits (`manner`, `warmth`, `practical_sense`, `mental_state`) could be filled rarely (Brundle,
Julius, Cosima); `not_stated` dominates.

## 4. What the coding misses, and what seems useless

- **The establishment versus the outsider** (*Lorenzo's Oil*; partly *Black Stork*, where the whole
  profession objects): the coding records `argue` actions but cannot say who is proved right about a
  *knowledge* claim, because `borne_out` exists only for ideas about heredity. A `borne_out` on
  contested knowledge (a cure works; a child is or isn't Kahless) would capture "lay persistence
  against cautious science", a major plot type.
- **Portrayal of medicine around genetic disease.** Direction 0 for non-genetic therapy makes the
  disease films neutral, though the rubric's "impression about genetic science and its
  practitioners" would plausibly count the ALD researchers.
- **Eugenic films score "positive" science_valence.** *Black Stork* and *Where Are My Children?*
  come out positive on science and negative only through the hereditarian rule. That is correct by
  the design, but the reader of `science_valence` alone would be misled.
- **Serials.** One arc coded with about 15 actions loses most of *Orphan Black*. Per-season coding,
  or a higher target for serials, seems needed for clustering and typical plots.
- **Useless or nearly so here:** `practice_at_end` for works without a genetic practice (*Lorenzo's
  Oil*'s oil is not genetic); `knows_origin` for infants; consent on murders made genetic by
  `by_heredity` ("unaware" fathers in *Boys from Brazil*).

## 5. central_conflict first

It was easy, and worth doing: writing it before the templates made me notice the human conflict
(the DA's own wife in *Where Are My Children?*; the mother's choice in *Black Stork*) before the
coding reduced it to acts. The coding made me want to change two of them, and I did not:
- *Lorenzo's Oil*: I wrote "against cautious doctors, scientists and other parents". The coding
  shows how little of that conflict the codebook can hold, which confirms the sentence rather than
  the coding.
- *Rightful Heir*: I framed it as faith versus copy. After coding, the political compromise
  (Gowron's power against the clone's symbolic rule) looks as central. I would add it, but the
  sentence stays.

## 6. Changes I would make, ranked

1. Resolve the withholding-care contradiction (§2.3 vs §2.4) with a rule based on duty to treat.
2. Revise the §4 tier rule: use the sign of the sum, with "mixed" only when both signs are
   substantial (e.g., the minority sign is at least a third of the contributions), and give a
   direction to `argue` on practices and knowledge by what it urges.
3. Keep identity out of science_valence fully: argues about `claim: identity` ideas get direction 0.
4. Make `prevent` genetic only with `by_heredity` or eugenic framing, and give it techniques
   (termination, sterilization).
5. Settle the henchman / `works_under` / S6 conflict with one rule for named order-takers.
6. Add `borne_out` (or a "proved right" slot) for contested knowledge, not only ideas.
7. Allow ideas that test heredity plus upbringing ("heredity and upbringing together decide X").
8. Give serials a higher S8 target or per-season units.

## 7. Time and effort

Most of the effort went to segmentation and to the rule collisions. Choosing the act for borderline
events (withholding care, programmed memories, a lie that refuses a bond) and keeping to S8 in
*Orphan Black* took longest. Slot filling for intentional actions (purpose, motive, beneficiary,
defies) was steady but heavy: about 20 slots per action. The judgement pass was fast once the facts
were coded. Computing the derived portrayal was quick, but it repeatedly showed the tier rule's
sensitivity (*Twins*, *Boys from Brazil*, *Rightful Heir*), which I recorded in the doubts.
