# Coder's review of the fact codebook (draft 4)

Reviewer: adversarial, angle "I am the coder". Evidence: `1_foundations.md`, `2_facts.md`,
`round2/rulings.md`, skim of `3_judgements.md`; four works coded from their dossiers only:
*Trading Places* (tt0086465, nature/nurture), DS9 "The Abandoned" (tt0708611, episode),
*Minority Report* (tt0181689, genetics `mention`), *Defending Jacob* (tt2304589, series arc).
No ruling is challenged except where noted (P4, P11), each with the case that breaks it.

---

## 1. Problems, most serious first

**P1. §2.6 / §2.3 `argue`: no stance slot.** An `argue` action names the idea as `topic` but not
whether the agent argues for or against it. The Bad Seed example has to write "(he argues against
it)" as free text. 3_judgements judges ideas partly from who argued what and whether they failed.
- *Trading Places*: Mortimer argues "breeding decides", Randolph argues the opposite, same idea,
  same act; coded identically. *Defending Jacob*: Andy ("He has nothing to do with you") vs
  Logiudice (links Jacob to Billy); identical codings. *The Abandoned*: Kira's "cannot be
  reprogrammed" vs Odo's attempt.
- Fix: slot `stance` on `argue` (and on `reveal` of a claim): `for` · `against` · `not_applicable`,
  relative to the topic participant. Make it compulsory whenever the topic is an `idea`.

**P2. §1.2 / §2.8: the answer of a nature-nurture test has no place in the coding.** §1.2 says for
*Trading Places* "the outcomes answer it", but the answer is what the *subjects* become (Valentine
succeeds in business and grows well-mannered; Winthorpe frames, robs, attempts suicide), not what
the Dukes do to them. These are the subjects' own conduct: no act fits "succeeds at a job", and no
trait records conduct or competence. Coding them as outcomes of the Dukes' `use`
(`wealth:benefit`) records the gift, not the test result. Same gap in *The Abandoned* (the boy
"remains driven solely by the desire to fight") and *Defending Jacob* (did Jacob kill? does he
lack empathy?). About 70 works are `nature_nurture`; this is the core of their meaning.
- Fix: a participant trait `expressed_trait` (or reuse `trait` values: behaviour, ability...) with
  values `as_inherited` · `as_raised` · `mixed` · `contested` · `not_stated`, recorded as a trait
  change with `because_of`; or an explicit `test_result` on each idea "built to test":
  `confirmed` · `refuted` · `mixed` · `open`, with its quote. The second is cheaper and is what
  3_judgements actually needs.

**P3. §2.4 vs §2.5: `genetic` is circular for `discover`.** §2.4: `discover` is genetic if it has a
reading technique. §2.5: technique is coded only on genetic actions, else `not_applicable`. A coder
cannot know whether to code a technique before knowing whether the action is genetic.
- *The Abandoned*: Bashir's tests and "advanced genetic engineering" suspicion; *Defending Jacob*:
  the knife and fingerprint (forensic, not genetic) vs Vogel's MAOA test. With `inference` covering
  "records, resemblance, deduction", any detective's deduction becomes genetic if a coder codes a
  technique.
- Fix: `discover` is genetic iff its `trait` (what is learnt) is something the story treats as
  inherited/genetic, i.e. iff the topic is a genetic fact; code technique on every `discover`.
  Better: add a coded yes/no `genetic_topic` on knowledge acts (discover, reveal, conceal) and
  compute from it.

**P4. §2.1 vs S1: two different definitions of the genetic thread; with `caused_by` closure the
whole film qualifies.** S1(c) admits events that *cause or resolve* a genetic event; §2.1 "core"
admits anything that *follows from* one, transitively. In practice every later plot event follows
from the genetic act.
- *Trading Places*: experiment → Winthorpe's ruin → suicide attempt → rescue → reveal → report
  swap → short-selling → bankruptcy: every event is core. *Minority Report*: use of precogs →
  Lively's murder → Anderton frame → Witwer's murder → jailbreak: the whole thriller.
  *Defending Jacob*: the stabbing (causes the test) and the crash (follows from Laurie's doubt).
- S8's tie-break ("drop those furthest in the `caused_by` chain") requires coding all of them
  first to know distances.
- Fix: one definition. Proposed: an event is in the thread if it is genetic, `by_heredity`, S1(b),
  **one step** away (direct `caused_by` to or from a genetic action), or is S9 (the end of a
  participant central to the thread). No transitive closure. Drop "core" as a separate notion or
  define it as exactly this.

**P5. §7 Jurassic Park example breaks the rules it illustrates.** The example is what both coders
will imitate, so each error will be copied.
- (a) `EM embryos (thing)` vs §1.1 "embryos are beings, not things".
- (b) Action 2 `prevent{fertility}` → DN is a separate action, but §2.8 says sterility is a built-in
  condition of the product, i.e. an outcome of action 1 (sterility is the rule's own example).
  Action 1 then also codes the frog-DNA breeding as `reproduction:benefit:unforeseen`: the same
  fact is coded twice.
- (c) Action 2/3 consent `incapable/no_one`, but §2.7 `proxy` = "a parent, guardian or owner
  decided for it": InGen owns the animals, so the key gives `proxy`. Needs the rule "the agent or
  its instigator is never the proxy" (or the example is wrong).
- (d) Action 4 `MA argue → HA(addressee)` has no `topic`: what is argued is not coded.
- (e) Action 6 `NE free → DN`: the act is named by its unintended effect, while §2.3 names `damage`
  and `care` "by the agent's intention". Nedry's act was disabling security to `evade`. Two
  principles for naming acts (intention for body acts, effect for the rest) with no rule saying
  which wins; `damage`'s own definition says "or injures or kills without intent" while key step 3
  says "by the agent's intention". Fix: one rule: the act is named by the change the agent
  brought about on that patient; intention goes in purpose and foresight.
- Bad Seed: action 7 (Christine poisons Rhoda because she believes the bad seed is inherited)
  lacks `by_heredity: yes`, the defining example of "to counter what it inherits"; action 1 omits
  the `not_stated` second parent S10 requires; action 6 has the free-text stance (P1).

**P6. §2.3 acts: no act for harm that is not bodily or a bond.** `damage` is "health and safety";
`reject` is bonds/exclusion; `rule` needs a state. Ruin, framing, exposure-as-punishment have no
act, yet they are often the S9 ending of the experimenters.
- *Trading Places*: the Dukes' bankruptcy (their end, required by S9) and the framing of
  Winthorpe (a `conceal` with no addressee, or `reject`?). *Defending Jacob*: Billy has Patz
  intimidated into a false confession (`conceal`? `damage`? patient role?).
- Fix: widen `damage` to "worsens the patient's life, body, wealth or standing" (the domains
  already exist in outcomes), or add `harm` under a new branch "condition" covering non-bodily
  ruin. Keep the act for the change, the domain in outcomes.

**P7. §2.3 key step 5 and §2.6: `use` vs `confine` vs `discover` overlap for people held and
studied.** The key orders confine before use, but captivity-for-use is the normal case; and
"test subject" is listed under `use` while testing a person is `discover` with role `source`.
- *The Abandoned*: Starfleet orders the boy "taken to Starbase 201 for study": confine (taken),
  use (test subject) or discover (study)? *Minority Report*: precogs "kept in a stasis tank" and
  "used as tools": one action or two (S3 says the act changed → two)? *Defending Jacob*: Vogel
  tests Jacob: discover. *Trading Places*: the swap is a human experiment: `use` (test subject)
  or a sequence of `reject` (fired), `conceal` (framed), `free` (bail), `accept` (installed)?
  I coded it both ways before settling; two coders will diverge.
- Fix: rule "a being kept to serve is one `use` action, with `liberty` as an outcome; `confine`
  only when holding is the end in itself (prison, quarantine, zoo)". And "testing a being's body
  or genome = `discover` (source); keeping or manipulating a being's life to observe it = `use`".
  Add S-rule: "an experiment on people is one `use` action; its parts are outcomes".

**P8. §2.5 `trait`: single value with an ordering rule that picks the wrong one.** "Take the first
particular feature named, in this order" can be read as dossier order or list order. In list order
`disease` beats `behaviour`.
- *The Abandoned*: the Jem'Hadar are engineered for aggression and reverence (behaviour, the point
  of the episode), rapid growth (ability/lifespan) and enzyme dependency (disease?). List order
  gives `disease`. *Defending Jacob*: "murder gene" (behaviour) vs "empathy" (behaviour) fine;
  *Trading Places*: ability (capacity for success) vs behaviour (manners): coin-flip.
- Fix: allow several; or "the feature the story turns on; if several, list all". Drop the order.

**P9. §2.2 / S10: `transmit` is always `nonvolitional`, so a known-risk conception cannot be
coded.** A parent who knows of a heritable risk and conceives anyway intends the child; foresight
(`foreseen`) is exactly what hubris and blame are computed from, and it is barred by rule.
- *Defending Jacob*: Andy hides that his father is a murderer and has a son; the series turns on
  whether he passed something on. S10 also makes Laurie a co-agent of transmitting a variant the
  story attributes to the Barber line (the receptor "all three Barbers" carry).
- Fix: transmit agency `intentional` when the dossier says the parents knew of the variant/risk
  (then foresight applies); and the agents of `transmit` are the parent(s) the story names as the
  source of the variant, not automatically both.

**P10. §1.1 `origin` / `genetic_status` / `variant_origin` / `create`: one fact, four places, with
a conditional.** An engineered being gets `origin: engineered` (only "when its making is not a
coded action"), `genetic_status: trait_variant` (is a whole engineered species a "variant"? of
what?), `variant_origin: induced`, and possibly a `create` action whose product is the species,
not this individual.
- *The Abandoned*: the boy's making is a backstory `create` by the Founders with product "the
  Jem'Hadar" (population). Is the boy's origin then coded? He is not himself the product.
  *Minority Report*: precogs: `modify` by neuroin in utero, plus `trait_variant`, `induced`, plus
  `origin: natural`?
- Fix: always code `origin` (drop the conditional), and let a member of a created population
  inherit it; add `genetic_status: engineered` (or `designed`) as a copy/variant sibling; make
  `variant_origin` derivable from origin when origin is `engineered`.

**P11. §4 relations vs actions: secrecy has two homes.** "A relation established by a coded action
is not coded again", so a genetic parenthood created by `transmit` cannot carry `known_at_start:
secret`; the secret must then be a `conceal` of a `knowledge` participant. Bad Seed uses both
mechanisms in one example (relation RB rearing_parent_of CH *secret*; and KN conceal). Coders will
split between them.
- *Defending Jacob*: Billy genetic_parent_of Andy (via transmit, so no relation) and Andy's secret
  that his father is a murderer: relation or conceal? *Minority Report*: Anne Lively is Agatha's
  mother, revealed only at the banquet: relation `genetic_parent_of` (no transmit coded, so yes)
  with secret, or reveal of KN, or both?
- Fix: always code genetic relations as relations (they are cheap) with `known_at_start`; code a
  `conceal`/`reveal` action only when someone acts to hide or disclose it. Also say whether
  `rearing_parent_of` is coded when the rearing parent is the genetic parent (Andy, Laurie of
  Jacob): proposed "only when they differ or when the rearing is at issue".

**P12. §2.9 purpose: missing values hit in every coding.**
- raise/educate/reform: Odo teaching the Jem'Hadar free will (*The Abandoned*); there is no purpose
  for "make him good / free"; `control` misstates it, `protect` stretches it.
- preserve/keep (one's project, position): Burgess kills Lively "to preserve the program"
  (*Minority Report*); neither `acquire` nor `protect` (someone) fits.
- inform: purpose of a `reveal` that is just telling the truth (Valentine tells Winthorpe of the
  experiment; Hineman tells Anderton the precogs' origin). `identify` is for "who someone is".
- Fix: add `reform` (under others or bodies?) — better a branch `persons: reform`; `preserve`
  under possession; and rule "purpose of reveal/discover defaults to `know`" or add `inform`.

**P13. §2.7 consent: capacity undecidable for adolescents and odd beings.** "mind and age in the
story" with "young child" as the only age anchor.
- Jacob, 14, tested for MAOA (*Defending Jacob*): capable? proxy? The Jem'Hadar boy: two weeks old,
  mentally a teenager. The precogs: adults in a drug-induced stasis: incapable/no_one or capable/
  overridden? Billy refuses a DNA sample, then "changes his mind after Laurie persuades him":
  agreed (§2.3 "declining" rule suggests a separate stopped action; I merged it into consent).
- Fix: `life_stage` add `adolescent`; rule "adolescents are capable unless the story treats
  their decision as their parents'"; "a being held in induced unconsciousness is `incapable`";
  "a refusal later reversed by persuasion is `agreed`; by threat `coerced`; record no separate
  declining action".

**P14. S3 segmentation: test and disclosure, order and plan.**
- Test + telling the results: one `discover` or `discover` + `reveal`? (*Defending Jacob*, Vogel.)
  Who is the agent of discover when the family commissions it (they learn; Vogel tests)? I coded
  Vogel agent, family instigator, plus a separate reveal; the harm (Laurie's doubt) can only sit on
  the reveal, because the family are not patients of the test. Make that the rule.
- Plans that are overheard but not carried out (the Dukes "plot to return Valentine to the
  streets"): not an action? an action with success `stopped`?
- Overhearing: `discover` (not told) or `reveal` with an unwitting agent? Key says "told →
  reveal"; overheard is neither. Rule needed: overheard = discover.
- Two antagonists arguing opposite sides of one idea in one wager: one action (agents "act
  together") or two? With P1 fixed: two.

**P15. Evidence: the dossiers' "How the work presents them" sections mix plot description with
critics and the dossier model's own labels.** "Villains. They are described as 'greedy'"
(*Trading Places*, cited `[wikipedia_en]`, source unclear), "Sympathetic victims" (*Minority
Report*), "Critics note his efforts are 'doomed to fail'" (*The Abandoned*). The rule "critics
never evidence" cannot be applied when the citation is just `[wikipedia_en]`; and for the
portrayal traits (warm, cold, obsessive) these sections are the only source.
- Fix: rule "fact coding quotes only the Synopsis, People→Methods/Aims/Fate, and Genetic elements
  sections; never 'How the work presents them', 'Framing and tone' or 'Critical reception'".
  Value judgement may read 'How the work presents them' but must cite a plot sentence.

**P16. §2.2 agent `not_stated` is used for "deliberately ambiguous".** *Defending Jacob*: did Jacob
or Patz kill Ben? The dossier says it is left ambiguous; `not_stated` ("the story does not name
who") loses the fact that ambiguity is the story's point. Same for Laurie's crash (intentional or
accident): agency/foresight have no `contested`.
- Fix: allow `contested` (as in `mind`) for agent, agency and foresight, with both candidates.

**P17. `order` assumes the dossier gives a chronology.** Speeches and attitudes are often reported
without a time (Andy's "He's one guy, one bad man" comes from a news source, not the synopsis).
`after` for trait changes has the same problem. Fix: allow `order` ties and a note
`order_uncertain`; do not ask α on `order`.

**P18. Collectivity, kind and minor value gaps.**
- Founders: `organisation` or `population`? (a species ruling a state). The Jem'Hadar species vs
  the boy. Rule needed: a species acting as one will is `organisation`; as a kind of being,
  `population`.
- `expertise` for executives and brokers (Dukes, Winthorpe) and lay/criminal for a street hustler:
  `affiliation` has no value for "none/street" (`independent`? `unknown`?).
- Outcome valence of a power acquired by mutation (precognition): harm or benefit "from the
  patient's side"? Dossier: "gifted" and kept as tools. Rule: code the body change `none` unless
  the story says it is suffered or welcomed; captivity goes to the `use`.
- Product outcomes: is programmed aggression or reverence a `mind:harm` built-in condition of the
  Jem'Hadar? The ketracel dependency is clearly `body:harm:intended`.
- `by_heredity` when heredity is one of several reasons (Laurie doubts Jacob "due to his childhood
  aggression and genetic markers"). Rule: `yes` when the dossier names heredity among the reasons.

**P19. Units: a `mention` work costs a full coding.** *Minority Report*: one genetic sentence
("mutated offspring of drug addicts"), but S1(b) plus caused_by pull in Precrime, Lively's murder,
Burgess's cover-up and suicide, Agatha's kidnap, the shutdown: 11 actions. 54 works are `mention`.
Fix: for `scope.prominence: mention` code only the genetic actions, the actions done because of a
genetic status, and S9 ends of the beings with a genetic status (here: modify, use, free = 3–4
actions), coding note `minor`.

---

## 2. My four codings (compact; H = hesitation, with choice and reason)

Notation as §7. Quotes omitted for space; each action rests on one synopsis sentence.

### Trading Places (1983), tt0086465 — nature/nurture, comedy

Participants: RD Randolph Duke, MD Mortimer Duke (human, single, male, adult, authority,
corporation; H: executives as `authority`, chosen as "executive"); LW Winthorpe (human, single,
adult, authority, corporation→independent); BV Valentine (human, single, adult, lay; affiliation
H: `independent` vs `unknown` vs `criminal` for a "street hustler": chose `independent`); OP
Ophelia, CO Coleman (lay); KN the truth about the experiment (knowledge); ID "success is inborn:
some people succeed in any situation" (idea, built to test). Beeks (executes the framing) not coded
(§2.2 subordinate); his gorilla fate not coded. Portrayal traits: all `not_stated` except LW
`mental_state` → `unstable` after 4 (suicide) H (inferred from the attempt, not stated).
Relations: none.
1. MD argue → RD(addressee), ID(topic) [stance for: H, P1] | know | not_stated | achieved
2. RD argue → MD(addressee), ID(topic) [stance against] | know | not_stated | achieved
   H: one or two actions (they argue together in the wager but opposite sides): two.
   H: purpose of a wager: `know` or `acquire` ($1): `know`; motive: no dossier sentence; the
   "greedy" label is in "How the work presents" (P15) → `not_stated`.
3. RD, MD use{technique none; trait ability} by_heredity yes → LW(source? H: role for an
   experimental subject; chose `affected`; consent capable/unaware H vs `deceived` (he was framed,
   i.e. given a false account?) chose unaware; wealth:harm:intended, standing:harm:intended,
   bonds:harm:intended, liberty:harm:intended), BV(affected; consent not_stated (dossier silent);
   liberty:benefit:intended (bail), wealth:benefit:intended, standing:benefit:intended) | know |
   not_stated | achieved (Randolph wins) | caused_by 1, 2
   H: `use` (test subject) vs splitting into reject (fired), conceal (framed), free (bail), accept
   (installed). Chose one `use` (P7). H: technique: none of the values fits a social experiment;
   `none` sentinel. H: trait ability vs behaviour (P8).
4. LW damage → LW(affected; body:harm:intended) | relieve H (no stated purpose; suicide = relieve
   per §2.9) | not_stated | failed | caused_by 3. H: in thread? Only by caused_by (P4).
5. BV discover → KN(topic) (overhears the Dukes) | not_stated | not_stated | achieved |
   caused_by 3. H: overheard = discover or reveal (P14).
6. BV reveal → LW(addressee; mind:benefit:intended), KN(topic) | H: purpose (inform? punish?):
   `not_stated` (P12) | not_stated | achieved | caused_by 5
7. BV, OP, CO care → LW(affected; consent H: unconscious adult: incapable/no_one; body:benefit:
   intended) | heal | compassion H | achieved | caused_by 4
8. LW, BV conceal → RD, MD(addressee; mind:harm:intended), (forged crop report, thing: H not a
   genetic fact, but `conceal` is the only falsify act) | punish | redress, wealth | achieved |
   caused_by 6
9. LW, BV damage → RD, MD(affected; wealth:harm:intended; RD body:harm:unforeseen heart attack) |
   punish | redress, wealth | achieved | caused_by 8. H: `damage` is defined for body only; ruin has
   no act (P6). This is the S9 end of the Dukes.
Not codable: the answer of the test (BV succeeds, LW fails, both succeed together) (P2).
Coding note: complete. 9 actions, of which only 1–3 are genetic in any sense.

### Star Trek: DS9 "The Abandoned" (1994), tt0708611 — episode

Participants: FO the Founders (H: `organisation` vs `population`; chose organisation, a will;
kind alien); JP the Jem'Hadar (alien, population, person); JH the boy (alien, single, male, child
→ adult after 2 by `not_stated` H (growth is neither an action nor "inner development"); mind
person; origin `engineered` H: his making is coded on JP, not on him, so the conditional "only when
its making is not a coded action" is undecidable (P10); genetic_status trait_variant H;
variant_origin induced); BA Bashir (clinician, scientist, military); OD Odo (alien, authority,
military; warmth warm H, inferred); SF Starfleet Command (organisation, military); SI Sisko
(authority, military); KI Kira (authority, military); ID "Jem'Hadar nature cannot be changed"
(idea, built to test); KN the boy is an engineered Jem'Hadar (knowledge).
Relations: JH member_of JP (known). H: Odo's link to the Founders (same species, the source of the
boy's programmed reverence) has no relation value.
1. FO create{engineering; behaviour H (list order gives `disease` for the enzyme dependency; P8)}
   → JP(product; body:harm:intended (enzyme dependency), liberty:harm:intended (dependency as
   loyalty), mind:? H programmed aggression/reverence: valence for the product unclear, coded
   `mind:none:intended`) | weapon, control | power | achieved
2. BA discover{inference H (tests of growth vs suspicion of engineering; molecular_test?);
   ability H} → JH(source; consent not_stated), KN(topic) | identify | duty | partly H | caused_by
   none (finding the infant by Quark not coded)
3. SF use{not_applicable? H: genetic only if by_heredity yes → yes, technique none} by_heredity
   yes → JH(affected; consent capable H (2 weeks old, mentally teenage)/overridden) | know | duty |
   stopped | caused_by 2. H: confine ("taken to Starbase 201") vs use ("for study") vs discover
   (P7): chose use.
4. OD raise by_heredity yes (to counter what he inherits) → JH(affected; consent not_stated) |
   H purpose: no `reform`; chose `protect` (P12) | compassion | failed | caused_by 3
   H: Odo's argument to Sisko ("sentient lifeform, not a specimen") merged into 4 under S4
   (preparation) rather than coded as argue; the episode cap (6) forces it.
5. OD free → JH(affected; liberty:benefit:intended) | evade (H: Starfleet's retrieval; or protect
   the crew, "lethal if forced to stay") | compassion | achieved | caused_by 3, 4. S9 for JH.
   H: Sisko's permission is a second agent? He does not act together; not coded.
6. OD argue → KI(addressee), ID(topic) [stance for; "she was right"] | not_stated | duty? H |
   not_applicable H (an admission urges nothing) | caused_by 5
   H: an admission is "voices an idea" → argue; but purpose "what the agent urges for" is empty.
Dropped: Kira's earlier argue (same idea, cap 6), Bashir's enzyme `care`, Sisko–Jake subplot.
Coding note: complete.

### Minority Report (2002), tt0181689 — genetics a minor element

Participants: NE neuroin (thing); PC the precogs (human, group, adult, person; genetic_status
trait_variant; variant_origin induced H (a drug in utero: induced or new_mutation?); origin
natural H); AG Agatha (single, member of PC); AL Anne Lively; HI Hineman (scientist; affiliation
`unknown`); BU Burgess (authority, civil_government); PR Precrime (organisation,
civil_government); AN Anderton (investigator); KN1 the origin of the precogs' gift; KN2 the truth
about Lively's murder. ID "the future is fixed" not listed: H it is the film's idea but not a claim
about heredity, so §1.2 excludes it.
Relations: AL genetic_parent_of AG (secret_to_one? H; revealed_late yes H; no `transmit` coded,
so coded here; P11).
1. NE modify{mutagenesis; ability} → PC(affected; consent incapable/no_one; genome:none,
   body:? H: precognition benefit or harm; coded `body:none`) | agency nonvolitional
   H: agent neuroin vs the addicted mothers (`by_omission`? needs an intentional agent and a duty;
   not stated) vs `none`. Chose the substance per §2.2.
2. PR use by_heredity yes → PC(source? H; consent not_stated H (stasis: incapable?);
   liberty:harm:intended) | protect H (prevent murders) or labour ("immediate use") | duty |
   achieved | instigator BU H (founder and director: agent or instigator?)
   H: confine (stasis tank) + use: one action (P7).
3. AL accept → AG(affected) (tries to reclaim her) | reproduce? H: no purpose for "take back my
   child"; `not_stated` | love | stopped | caused_by 2
4. BU damage → AL(affected; life:harm:intended) | H "to preserve the program": `protect`
   stretched, `acquire` wrong (P12) | power H | achieved | caused_by 3
5. BU conceal → KN2(topic), PR(addressee) (vision deleted as an "echo") | evade | self_preservation
   | achieved | caused_by 4
6. HI reveal → AN(addressee; mind:benefit:unforeseen H), KN1(topic) | not_stated | not_stated |
   achieved
7. AN use → AG(affected; consent capable/overridden H (kidnapped); liberty:harm:intended) | identify
   (search her memories) | self_preservation | partly | caused_by 6. H: confine (kidnaps) vs use.
8. AN reveal → public (H: no participant; coded PR) , KN2(topic) | punish | redress | achieved |
   caused_by 7
9. BU damage → BU(affected; life:harm:intended) | H evade? relieve? `not_stated` | caused_by 8.
   S9 for BU (central? he runs the use of the precogs).
10. not_stated halt → PR | not_stated | caused_by 8, 9. H: Precrime is not a "genetic project"; halt
    stretched.
11. not_stated free → PC(affected; liberty:benefit:intended) | protect H | achieved | caused_by 10.
    S9 for PC.
Dropped (S8 distance): the Crow frame, Witwer's murder, the eye transplant, the jailbreak.
Coding note: complete. 11 actions for one genetic sentence (P19).

### Defending Jacob (2020, miniseries), tt2304589 — series arc

Participants: BB Billy Barber (human, single, adult, lay, criminal; genetic_status trait_variant H
vs lineage ("Bloody Billy", a family line) chose both); AB Andy (authority, civil_government;
trait_variant); LB Laurie (lay H: director of a children's home; mental_state sound → unstable after
8, because_of 7, 8, development); JB Jacob (child H: 14, no adolescent value; trait_variant); VO
Dr Vogel (clinician, scientist; affiliation `unknown`); NL Logiudice (authority, civil_government);
LP Patz (lay); BR Ben (child); KN1 Billy's conviction (Andy's secret); KN2 the test results;
ID "violence is inherited (genetic destiny)". Not coded: O'Leary (executes for BB).
Relations: AB partner_of LB (known). AB rearing_parent_of JB? H: same as genetic parent; not
coded. BB genetic_parent_of AB: established by 1, not coded; so its secrecy goes to action 3 (P11).
1. BB, not_stated transmit{natural_reproduction; behaviour} → AB(product; genome:none) |
   nonvolitional
2. AB, LB transmit{natural_reproduction; behaviour} → JB(product; genome:none) | nonvolitional
   H: S10 makes Laurie an agent of transmitting the Barber variant; the story attributes it to the
   paternal line (P9). H: Andy hid his lineage and had a child: known risk, foresight barred.
3. AB conceal → LB, JB(addressee; H outcome not stated), KN1(topic) | protect H | love H | partly
   (Laurie researches it) | H: dossier says "haunted by the secret" only; addressee not named.
4. not_stated damage → BR(affected; life:harm) H: agent `not_stated` for a deliberately ambiguous
   killer (Jacob or Patz) (P16)
5. NL argue by_heredity yes → court (H: no participant; addressee `not_stated`), ID(topic) [stance
   for] | punish | duty | failed H (judge's order; case dismissed for another reason) | caused_by 4
6. VO discover{molecular_test; behaviour} → JB(source; consent H capable at 14? chose
   incapable/proxy), AB(source; agreed), BB(source; agreed H: refused then persuaded), KN2(topic)
   | identify | duty | achieved | instigator AB, LB | caused_by 5 (anticipates it: H, order)
   H: Laurie persuading Billy: separate argue (declining rule) or consent detail: merged.
7. VO reveal → AB, LB(addressee; LB mind:harm:unforeseen), KN2(topic) | identify | duty | achieved
   | caused_by 6. H: one action with 6 or two (P14): two, so the harm has a patient.
8. AB argue → JB(addressee), ID(topic) [stance against] | protect | love | partly H | caused_by 7
   H: order unknown; the quote comes from the psychologicalscience.org article, not the synopsis.
9. BB conceal (forced false confession) → LP(affected; H role/consent: coerced; standing:harm),
   KN(topic: who killed Ben) | protect | love | achieved | caused_by 4. H: act (P6); in thread only
   because it resolves the prosecution where the genetic argument was made (P4).
10. not_stated rule → JB(affected; standing:benefit, liberty:benefit) (case dismissed) | caused_by 9
11. LB reject by_heredity yes H (heredity is one of two named reasons) → JB(affected; bonds:harm)
    (destroys his baby photos, confronts him) | not_stated | not_stated | caused_by 7
12. LB damage → JB(affected; body:harm (coma)), LB(affected; body:harm, mind:harm (amnesia)) |
    agency intentional, foresight H `not_stated` (accident or intent left open: P16) | caused_by 11.
    S9 for JB and LB.
13. not_stated rule → LB(affected; standing:benefit) (grand jury clears her) | caused_by 12
Dropped: Andy's investigation of Patz, Patz's suicide (H: S9 for Patz? not central), the Mexico
trip, Hope's disappearance.
Coding note: complete (resolution stated, though ambiguous).

---

## 3. Cut or simplify

- **The five portrayal traits** (manner, practical_sense, warmth, fixation, mental_state): in 4
  works I could code two values, both inferred (LW, LB unstable). Dossiers state them only in "How
  the work presents them", which mixes critics (P15). Expect mostly `not_stated` and low α. Keep
  `mental_state` (actions show it); cut or postpone the other four, or derive them from a separate
  targeted extraction later.
- **`life_outside_work`**: no dossier of the four says anything; cut to the pilot's evidence.
- **`gender` separate from `sex`**: identical in all my codings; keep one, add `gender` only when
  the story makes them differ (SVU "Identity").
- **`origin` + `genetic_status` + `variant_origin`**: merge to two slots (P10).
- **`instigator` vs agent** is fine, but drop `beneficiary` as a coded slot: in every action I coded
  it was the agent, the instigator or derivable from purpose/motive (`love` → the loved one).
- **Per-slot quotes**: require the action quote and one quote only for `motive`, `consent` and
  `foresight` (the slots most often inferred); the rest are visible in the action sentence.
- **S8 length caps**: replace "drop furthest in caused_by" (requires full coding first) with the
  one-step thread rule of P4.
- **`revealed_late`** on actions and relations: the dossiers almost never use "twist" or "revealed
  late"; it fires in perhaps 1 in 20 works. Keep only on relations and knowledge participants.
- **`success: partly` vs `failed` vs `unresolved`**: tolerable, but `stopped` for "declined" is a
  third meaning; drop the declining rule and code declines as consent (P13).
