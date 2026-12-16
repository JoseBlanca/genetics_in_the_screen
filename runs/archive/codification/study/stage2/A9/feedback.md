# Feedback, agent A9 (stage 2)

Works: tt0040585 Michurin, tt0076590 Rabid, tt0091064 The Fly (1986), tt0114508 Species, tt0388629 One Piece,
tt0629615 SVU "Birthright", tt1532709 Numb3rs "Hydra", tt3316960 Still Alice, tt6806448 Hobbs & Shaw,
tt30327451 The Marching Band.

## 1. Per work

- **Michurin (tt0040585).** Lysenko-era propaganda: the hero intervenes in heredity (crossing, mentor grafts) and the villains are "genetics" (Mendel's laws, held by a priest and by academics). The derived portrayal comes out **positive** because the breeding counts as "genetic intervention" and the Mendelians as resisting it. My reading is **mixed**: the work attacks genetics by name. Nothing in the vocabulary fits plant hybridisation by crossing, grafting, or a plant's origin. The Lamarckian thesis only fits as a `natural_order` idea, which keeps it out of `heredity_stance`.
- **Rabid (tt0076590).** The genetic act is thin (a graft whose cells are "reprogrammed"), and the rest of the film is an epidemic. Hard points: who infects (Rose, a host who bites, or the pathogen?), `modify` against `damage` for a "rabies-like", "zombie-like" disease, and a containment statement that is only the dossier writer's.
- **The Fly (tt0091064).** Clear, but long: 15 actions. The fusion is an accident inside an intentional self-experiment; the rule (§2.2) settles it. The abortion feared for heredity raises three questions: consent of the fetus when the mother is the agent (`no_one` or `proxy`), the role `affected` or `prevented`, and success when the dossier contradicts itself. The unborn child's genetic status should be "contested", but `genetic_status` has no such value.
- **Species (tt0114508).** The maker-product rules work well here. Two problems: one source alone (the Spanish one) has the heroine's second experiment, and agency for a being the dossier says "only follows her instinct" but who also plans.
- **One Piece (tt0388629).** This was the hardest. There are two separate genetic arcs and no stand-alone episodes, which the units rule does not foresee. I coded two units and 29 actions (the target is 15). Affiliations of heroic pirates and of a king's army do not fit the values. Warmth from labels like "cruel" is a stretch.
- **SVU "Birthright" (tt0629615).** Many courtroom `argue` actions share one order number, and the judgement format cannot tell them apart by `ref`. `identity_stance` has no value for "the genetic mother versus the birth and rearing mother". `continues` (Patty presented as the dead Anna) half fits.
- **Numb3rs "Hydra" (tt1532709).** Straightforward. Consent when no one has legal standing over a clone child (surrogate, company, legal father) is not decided. A surrogate's "kidnapping" could be `free` or `confine`.
- **Still Alice (tt3316960).** Rules that bend: the husband leaving coded as "help declined" (`care`, `stopped`); a planned suicide consented by an earlier self for a later self who has forgotten; `mind` has no value for dementia. Derived and read: neutral.
- **Hobbs & Shaw (tt6806448).** The virus is a MacGuffin. Coding the fights over it as resisting (−1) or advancing (+1) genetic intervention makes the work **negative**. Applying the plot-device clause (0) makes it **positive**, because tier 3 is then decided by one sympathetic maker. My reading is neutral.
- **The Marching Band (tt30327451).** A DNA test only starts the plot. I inferred an idea ("musical talent is inherited") so that the separated-brothers premise would be recorded, and it alone makes `heredity_stance` hereditarian. The film's real weight is class, which no idea slot captures.

## 2. Rules that were unclear, contradictory, or that I had to interpret

1. **§4 direction question** (3_judgements): "advance genetic intervention ... and the people who practise them". It has two readings: the *practice of intervening in heredity*, or *genetic science as a discipline*. They split in Michurin, where the interventionist is anti-genetics. It also leaves open whether a fight over possession of an engineered product (a bioweapon MacGuffin) advances or resists genetic intervention. The plot-device clause and the "resist" reading give opposite results (Hobbs & Shaw).
2. **§4 tiers.** When every tier-1 action is 0, `unmarked` or `contested`, one endorsed maker in tier 3 sets the portrayal (Hobbs & Shaw: positive). The contrast of a good scientist with a bad sponsor is outvoted by tier-1 acts (One Piece, Egghead: derived negative, read mixed).
3. **Units** (1_foundations): there is no rule for a series with *two or more continuing genetic arcs* and no stand-alone episodes. It is also unclear where shared backstory goes (MADS in One Piece).
4. **§2.7 consent**:
   - An incapable patient whose parent is the agent and acts for herself (the abortion in The Fly) or for a war (Judge): the rule gives `no_one`, though a parent with standing decided.
   - Surrogates and clones with no legal guardian.
   - Consent given by an earlier self (Still Alice).
   - Consent of plants (Michurin).
5. **§2.2 contagion, and C9.** When the infected host also bites deliberately (Rabid), it is unclear whether an infection is an outcome of the bite or a `modify` by the pathogen.
6. **§2.3 "help declined"** fits a doctor's refusal. Applied to a husband who leaves his ill wife for a job, it gives a `care` action whose motive (`ambition`) is the reason for *not* caring.
7. **§1.2 built_to_test.** No test is given for when a premise (twins raised apart, a hybrid's nature) counts as an idea the work is built to test. An inferred idea can then decide `heredity_stance` alone (The Marching Band).
8. **Format.** A judgement's `ref` is an action `order`, but S2 allows several actions to share an order (SVU has four at order 6), so refs become ambiguous. I added an `agent` key.
9. **S8.** The 15-action target cannot be met for a long series with two arcs while keeping every protected action. I reached 29.
10. **Portrayal labels** (§1.1). A label that states no trait fills none, but "cruel" and "contemptuous" sit close to `cold`. I filled `warmth` and flagged it in `doubts`.

## 3. Vocabularies

- **Missing terms:**
  - `technique`: `hybridisation` (crossing species: Michurin), `grafting` (mentor grafts), `cell_reprogramming` (Rabid's grafts, stem cells). A machine fusing two genomes (The Fly) also has no technique.
  - `origin`: nothing for bred or hybridised by crossing (I used `selected`).
  - `genetic_status`: no `contested` (the Fly's unborn child) and no "unknown because untested" (Lydia, Still Alice; I used `not_stated`).
  - `mind`: no value for a mind lost to dementia.
  - `identity_stance`: no value for "the genetic parent is not the real parent" (SVU). `person_defines` is the closest.
  - `heredity_stance`: nothing for an environmentalist or Lamarckian thesis (Michurin).
  - `affiliation`: nothing for an outlaw crew of heroes (pirates) or a royal army (Germa).
  - Expertise: no `scholar` (a linguistics professor).
- **Never used:** `gender`; `access` (always `not_applicable`); `substitute`; `halt` (Species' lab burning and Vegapunk's bombed island fitted `damage`); `transmit` was used only for natural cases.
- **Hard to tell apart:**
  - `confine` against `free` when a mother takes a child from a guardian (Numb3rs).
  - `modify` against `damage` for rabies-like infections.
  - `reject` against help declined.
  - `rule` against `accept` for a state adopting a scientist's work (Michurin).

## 4. What the coding misses, and what seems useless

- **Missed:**
  - The distinction between *genetics as a discipline* and *intervention in heredity* (Michurin).
  - Whether genetic content is a **MacGuffin**. A context slot (for example `genetic_role`: `device`, `theme`, `cause_of_world`) would let the portrayal ignore fights over a device.
  - The contrast of **good scientist, bad sponsor** (Vegapunk and the World Government; Andreiko and Eteon), which carries the view of science in several works.
  - Class and circumstances as the answer to a nature question when no character voices them (The Marching Band).
  - **Body horror** register: the Cronenberg films' view of science is in their genre, and `register` has only dramatic, comic, satirical and didactic.
- **Little use for the objectives:**
  - `access` in nearly every work here.
  - `revealed_late` on relations.
  - Long lists of addressees.
  - `defies` on non-genetic fights.

## 5. central_conflict

Writing it first was easy for nine works. For One Piece, one sentence had to cover two unrelated arcs, so it is long and joins them with "while". The coding did not make me want to change any sentence. The Michurin sentence already names the conflict that the derived value misses (the hero against "Mendelian" science). For Hobbs & Shaw, the sentence ("a lab-made supervirus") is truer to the film's indifference to genetics than the derived value is.

## 6. Changes I would make, ranked

1. **Clarify the §4 direction question** for works hostile to genetics as a science but favourable to intervening in heredity, and for fights over a genetic MacGuffin. Allow `direction: 0` by a stated "device" context flag.
2. **Stop one tier-3 maker from deciding** when all tier-1 actions are 0, `unmarked` or `contested`. Either require at least two non-zero contributions, or report neutral.
3. **Give actions a unique id** (or forbid shared orders) so that judgements can refer to them without ambiguity.
4. **Extend the units rule** to several continuing arcs, and scale S8 to a serial's number of arcs.
5. **Add the missing terms:** `hybridisation`, `grafting`, `cell_reprogramming`; `genetic_status: contested`; an `identity_stance` value for genetic against gestational or rearing parenthood; a Lamarckian or environmentalist `heredity_stance`.
6. **Consent:** let a parent who decides for an incapable child be coded as `proxy` even when the act is not for the child's benefit, with a flag such as `proxy_self_interested`, instead of `no_one`.
7. **Give `built_to_test` a test**, for example: the premise sets up a comparison that the ending resolves. Do not let an idea that is only inferred set `heredity_stance` without a doubt flag.
8. **Add `body_horror` (or `horror`)** to `register`.

## 7. Time and effort

Most of the work went into One Piece, about a third of the total: a long dossier, two arcs, and many participants and relations. Next came the minimum-set judgements of action-heavy films (The Fly, Species). Reading the documents and setting up a builder script for the JSON took about a fifth. For each work, the judgement pass and its directions took about as long as the fact coding. Recording doubts as I went was cheap and useful.
