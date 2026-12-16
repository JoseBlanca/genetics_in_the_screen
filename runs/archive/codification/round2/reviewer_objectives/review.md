# Review of the codification (draft 4) against its objectives

Reviewer: objectives angle. Test works (not in the pilot): **Mimic** (tt0119675), **Hanna** (tt0993842), **Trading Places**
(tt0086465), **Decoding Annie Parker** (tt1464191). Their codings, from the dossiers, are in `codings.md` (same folder);
`[!Pn]` tags there point to the problems below. Rulings in `round2/rulings.md` are respected except where a case is shown.

---

## 1. Problems, by seriousness

**P1. §3.4 (3_judgements) The portrayal rule has no polarity, and its own example breaks it.**
- Problem: a judgement says whether the work favours an *element*, not whether that favours *genetics*. Endorsing the
  critic of genetics, the halt of a project, the killing of a created being, or a sympathetic victim of a programme pushes
  toward "positive" under the rule. And step 2 ("both present → mixed") ignores the weights of step 1.
- Examples: Jurassic Park (§5 of 3_judgements): action 1 condemned, action 8 (halt) endorsed, Malcolm endorsed, Hammond
  contested → rule gives **mixed**; the document says negative. Mimic: create condemned, Susan Tyler endorsed, destruction of
  the breed endorsed → mixed (site: negative). Hanna: modify condemned, Hanna (product) endorsed → mixed (site: negative). The
  very common "good scientist, bad science" and "sympathetic creature, bad programme" patterns all come out mixed.
- Fix: give each judged element a computed **polarity toward genetics** before aggregating: + for genetic acts and their
  makers, sponsors, practices, knowledge; − for acts that stop, destroy, ban or argue against them (halt, prevent of a product,
  damage → product, argue against, rule banning); 0 for victims and products as such (sympathy for a clone is not a view of
  cloning: report it apart as "product sympathy"). Contribution = polarity × (endorsed +1, condemned −1, contested 0).
  Then apply the weights of step 1 literally (sum by tier, the top non-zero tier decides; mixed only when the top tier is
  split). With this, JP, Mimic and Hanna come out negative, Annie Parker positive (see §2.1).

**P2. §3.4, §1.2 One portrayal axis conflates the technology and hereditarian ideas; ideas are free text.**
- Problem: the rubric's portrayal mixes "genetic science and its practitioners" with "hereditarian ideas". The Bad Seed is
  negative *because* it endorses "evil is inherited"; Decoding Annie Parker endorses "some breast cancer is hereditary" and is
  positive. Same act of the coder (idea endorsed), opposite contribution. GATTACA condemns determinism and is negative;
  Trading Places condemns the hereditarian idea and the experimenters: positive? negative? It is not about genetic science at
  all (site: not_evaluated). And ideas are named freely per work ("evil is inherited", "breeding decides"), so they cannot be
  counted across 700 works.
- Fix: (a) a **controlled vocabulary of ideas** (curator's list, extendable by the proposal rule), each with a fixed
  status by today's science: e.g. `hereditary_disease_risk` (sound), `genetic_identity_of_kin` (sound), `trait_determinism`
  (genes fix character, talent, criminality: unsound), `racial_hierarchy` (unsound), `eugenic_improvement` (prejudice),
  `nurture_decides`, `clone_is_same_person` (unsound), `natural_order` (meddling with heredity is wrong: value, not science).
  (b) Derive **two values**: `science_valence` (technology, practitioners, knowledge: P1 polarity) and `heredity_stance`
  (endorses sound ideas / endorses unsound determinist ideas / rejects determinism / unmarked). Keep `overall_portrayal`
  as a rule over both, for continuity. The site already has `nature_nurture`; `heredity_stance` is its grounded successor.

**P3. §2.2, §3 S5, 4 §1.2 Harms done through products and other new agents lose their foresight and their author.**
- Problem: S5 makes a consequence a new action when "a participant acts anew"; instinctive agents get foresight
  `not_applicable`. So the harms that define the creation story are never outcomes of the maker's act, and never
  `foreseen`/`unforeseen`. "Accident" (first harm `unforeseen`), "hubris" (harm `foreseen`), "helpless" (maker suffers
  `unforeseen` harm), "warning ignored" (harm from the genetic act) cannot fire.
- Examples: Mimic: the breed kills five people (action 7, instinctive): no foresight; Susan's create (2) has no human harm.
  "Why things go wrong" = **nature**, because the first harm in the work is the prologue disease (action 1), which has nothing
  to do with the engineering. Jurassic Park: Malcolm's warning (4) ignored, but the deaths (7) are the dinosaurs' act, not an
  outcome of action 1 → "warning ignored" needs a path through `caused_by` and a foresight there is none. Trading Places: the
  experiment's gravest harm (Winthorpe's suicide attempt) is Winthorpe's own act (3).
- Fix: computed **attribution**: a harm in an action whose agent is the product of, or is set in motion by, an earlier
  intentional act (via `caused_by`, or via the product role) is attributed to that act's agent, with foresight taken from a new
  slot on the earlier act: `risk_foresight` (`foreseen` · `unforeseen` · `not_stated`) = did its agent know of the risk that
  then came true. Coders code it once on the genetic act (Mimic 2: unforeseen; JP 1: foreseen, warned). "Why things go wrong"
  must look only at harms downstream of a genetic act.

**P4. §2.5, §1.2, S1 Determinism, the heart of the comparison, is not a fact anywhere.**
- Problem: what a geneticist most wants to compare across works is whether the story world makes the inherited or designed
  trait *show* as predicted. No slot says it. The answer of a built-in test (the ideas "built to test") is left to the
  judgement coder, inferred from outcome valences; and the nurture side of nature-nurture stories is excluded by S1 (an act
  of upbringing or kindness is not genetic, not caused by one, and the dossier does not name genetic status as its reason).
- Examples: Hanna is engineered for "no pity" yet "good-natured": no slot; the British family's kindness (11) that carries the
  film's thesis is out by S1. Trading Places: "Randolph wins" (the finding) has no slot. Mimic: the designed sterility and
  lifespan fail (not determinism of nature but of design). GATTACA: the predicted heart defect does not stop Vincent.
- Fix: on every genetic act with a `trait` (and on `transmit`), a fact slot `expression`: `as_predicted` · `partly` ·
  `contrary` · `not_shown`; and on acts with purpose `know` about an idea, `finding`: the idea id the story-world result
  supports, or `none`. Extend S1(b): an act is on the thread if the story sets it against a genetic act or status (the
  dossier names the contrast), e.g. upbringing that counters a designed trait.

**P5. §3 S9, 3_judgements §3.2 Fates of survivors and rewards of agents are not recorded.**
- Problem: fates exist only as outcomes of an action that "ends a story". Survivors, winners and rewarded scientists have no
  ending action, so `fate_earned` and the Celluloid-Closet count of who lives, who dies, who is rewarded, are blind on the
  winning side. Benefits go to patients only; an agent's gain is not an outcome.
- Examples: Hanna (alive, free), Susan Tyler, Peter Mann, Chuy (alive), Winthorpe and Valentine (rich), Mary-Claire King
  (Time cover; I had to code her as a self-patient of her own `reveal`).
- Fix: participant trait `condition` with changes like any trait: `alive` · `dead` · `captive` · `free` · `transformed` ·
  `exiled` · `not_stated`, plus the existing outcome domains for standing and wealth at the end. The fate is the last value
  (or the last outcomes); `fate_earned` judges it. Allow outcomes on agents explicitly (rule: an agent who gains or loses by
  its own act is also a patient, role `affected`).

**P6. 4 §2.1 "shape": patient-side valence with collectivity weights inverts works.**
- Problem: every harm counts, to any patient, weighted by collectivity (population highest). Exterminating pests, killing a
  created population, ruining the villains, all count as harms of the genetic thread.
- Example (Mimic): life outcomes downstream of create: CH population +, CR population −, JB population − (destroyed), 5 humans
  (group) −. With pests and creatures excluded, +population vs −group: shape **positive**; with them, two thirds of the
  negative weight is insects. Trading Places: the Dukes' ruin (5) is "harm" downstream of the experiment, cancelling the
  victims' harm → mixed.
- Fix: no scalar. Report a vector: harms and benefits to (a) human/person patients not agents of the genetic act,
  (b) products, (c) other sentient beings, (d) the agents and sponsors themselves (retribution). Weight by `focus` (P7), not
  by collectivity; count a population once.

**P7. §1.1 Focus (who the story follows) is a judgement cue and an analysis input, but is not coded.**
- Problem: 3_judgements §2 lists focus as a cue; 4 §1.2 "point of view" needs "the participant the dossier follows"; the
  Celluloid-Closet reading needs whether the clone or the scientist is the protagonist. No slot.
- Example: Mimic (scientist protagonist) vs Hanna (product protagonist) vs Annie Parker (carrier and scientist, two leads).
- Fix: trait `focus`: `protagonist` · `major` · `minor`, fixed by the dossier's synopsis.

**P8. §2.5 Genetics vocabularies: what a geneticist would compare is under-specified.**
- `trait` is single-valued with a priority order: Mimic's engineering is about ability *and* fertility *and* lifespan;
  Hanna's about strength, intelligence and fearlessness. Make it several-allowed. Add `intelligence` (the classic
  hereditarian object, now hidden in `ability`) and split `behaviour` into `temperament` and `criminality`? (curator); add
  `sexuality` (gay-gene plots).
- No **heritability of the intervention**: germline vs somatic is the main ethical line in real genetics. Add on `modify`
  and `create`: `heritable`: `yes` · `no` · `not_stated` (Hanna: embryo editing, not stated whether passed on; Spider-Man: no).
- `reading` lumps research, diagnosis, prediction, forensics and embryo selection: King's linkage mapping and a paternity test
  are both `molecular_test`. Add `test_aim`: `research` · `diagnose` · `predict` · `identify` (kin, forensic) · `select`
  (embryo, partner) — predictive testing drives the discrimination and determinism plots.
- No **natural evolution/selection** technique (Mimic's accelerated evolution; X-Men's "next step"): add `evolution` under
  alteration, distinct from `spontaneous` mutation.
- No technique for **nurture interventions** done `by_heredity` (swaps, cross-fostering, controlled upbringing: Trading Places,
  Boys from Brazil, SVU "Identity"): add branch `environment` (`upbringing`, `swap`).
- No **penetrance**: BRCA1 is a predisposition, Huntington's is near-certain. Covered if `expression` (P4) is added and
  `disease_variant` gets `certainty`: `determined` · `risk` · `not_stated`.
- Consent, beneficiary, instigator, wealth motive cover "who pays and who benefits" adequately at the action level; what is
  missing is **access** (who can get the technology: GATTACA's selection for those who can pay): context `access` (P-ctx).

**P9. 1_foundations, Evidence Dossiers of real-life stories mix the person with the film.**
- Example: Decoding Annie Parker: the BRCA test, the positive result, the relief, the ovarian cancer and FORCE come from the
  real Annie Parker's blog (web_3), not from the film. A coder following "code what the dossier states" codes them, and they
  are the strongest positive cues.
- Fix: evidence rule: only sentences describing the work (plot, characters as shown); a dossier sentence cited only to a
  biography or real-world source is not evidence. Context flag `based_on_real_events` (P-ctx) triggers the check.

**P10. §2.7, 4 §1.2 consent deficit counts `not_stated`; environmental release is outside consent.**
- Examples: Annie Parker: the research families' consent is `not_stated` → consent deficit 100% for an admired, ethical
  research project. Hanna: the mothers' consent `not_stated` (dossier: "recruited", "convinced"). Mimic: releasing an
  engineered organism into a city has no consent slot (`free` is not in the consent list).
- Fix: deficit = share of patients with coded consent ≠ agreed/proxy, over patients whose consent is stated; report the
  `not_stated` share apart. Put deliberate release (P11) in the consent list, patient = the exposed population.

**P11. §2.3, §2.9 No act for release into the environment, no purpose for biocontainment.**
- Examples: Mimic (release of the Judas breed; designed sterility), Jurassic Park action 2 (lysine/female-only control coded
  as purpose `control`, which the rulings define as power over people: the example contradicts the ruling), GMO crops, gene
  drives, engineered pathogens.
- Fix: widen `free` to "ends confinement or releases into the open, deliberately or not", or add `release` under liberty;
  purpose `contain` (keep a product from spreading or reproducing) under `others` or `nature`. Fix the JP example.

**P12. §2.9, §1.1 Agent types keyed on motive and portrayal traits, which synopses rarely state.**
- Problem: 4 §2.4's Haynes patterns use motive (idealist = compassion…, alchemist = ambition or curiosity…). In the four works
  motive is stated for 3 of ~25 intentional acts (Erik: love; Isaacs: cruelty; Winthorpe/Valentine: redress, wealth).
  Susan Tyler, King, the Dukes: not_stated (the Dukes' "greedy" is a critic's word). Portrayal traits (manner,
  practical_sense, warmth, fixation, mental_state, life_outside_work): stated for 0 of 4 scientists, except King's "personal
  crusade" (fixation?).
- Fix: let the types fall back on purpose, consent and foresight; measure fill rates on the pilot and cut portrayal traits
  filled in <10% of scientists (P-cut). Do not add more such traits.

**P13. §1, S6, 4 §1.1 Institutions and unnamed makers get no roles.**
- Examples: Hanna: the embryo editing has no named agent (dossier unsure whether Erik did it) → agent `not_stated` → no
  `maker`, and `sponsor` is "instigator of a maker's action" → the CIA is `other`; Marissa, the officer who runs and liquidates
  the programme, is `authority`, not sponsor (roles do not pass through `member_of`). The "faceless programme" is a type of
  its own and the analysis cannot see it. Mimic: CDC appears only through Peter Mann.
- Fix: an unnamed performer is a group participant ("the programme's scientists", expertise scientist, member_of the
  organisation) when the dossier implies one; roles of an organisation pass to members acting for it (`sponsor` via member_of
  + same purpose). Kinds of institution then cluster organisations by affiliation, roles, purposes, consent, fate.

**P14. §2, 3_judgements §2 Explicit statements have no fact slot.**
- Problem: the judgement document calls narration and title cards "decisive", but the fact coding has nowhere to record them
  (they are no participant's act). Where Are My Children? and The Black Stork carry their thesis in title cards.
- Fix: allow agent `the_work` for `argue` (narration, title cards, epilogue text), topic = the idea or practice.

**P15. §2.8 Valence of designed traits and safeguards.**
- Hanna's designed fearlessness and lack of pity: harm or benefit "from the patient's side"? Mimic's sterility and short
  lifespan: coded as harms to the insects, which makes the breed a "victim and victimiser" for a biosafety measure.
- Fix: built-in conditions of products get valence `none` unless the story presents them as suffered (the clones' short
  life in Blade Runner-type plots); add a decision line for designed mental traits (valence as the story presents them).

**P16. S8 vs S9 The cap conflicts with mandatory ends.** Hanna needs 15 actions; Mimic 11 with populations merged. S9 (ends of
every central participant) plus P5 crowd out the middle. Fix: ends move to the `condition` trait (P5); cap 15 for films.

**P17. 4_analysis is stale.** References to §3.3, §6.2 and `codification_draft3.md`; "unfeeling = sacrificed" though `warmth:
cold` now exists; "stupid virtuoso = register comic" though `practical_sense: unworldly` exists; `kin` uses relations without
saying which. Rewrite before the pilot so the pilot tests the computations that will be run.

**P18. 3_judgements §6 Makers' intent cannot be compared as specified.**
- Hanna: Joe Wright's statement is about adolescence ("overcoming the dark side"), not about genetics: `explore`? Mimic: del
  Toro disowned the theatrical cut; "makers not distinguished" fails when they disagree, and the coded version is unknown.
  Annie Parker: the intent is to inform; no value.
- Fix: each statement gets a `target` (genetics · heredity idea id · other theme) and the comparison runs only on targeted
  ones, against `science_valence` or the idea's judgement (P2), not the single portrayal; add `inform`; context `version`
  (P-ctx); maker `role` kept as data even if not used.

**P19. §1.1 Minor vocabulary gaps.** `expertise` has nothing for agents, soldiers, operatives (Erik, Isaacs, Beeks); the CIA
is neither clearly `military` nor `civil_government` (add `intelligence` or define). `sex` and `gender` differ in almost no
work: keep `sex` only for story-relevant cases (P-cut).

---

## 2. Per objective: computations tried

### 2.1 Perspective (portrayal)

| Work (site) | Judgements I would code | Rule as written | With P1 polarity + tiers |
|---|---|---|---|
| Mimic (neg.) | create 2 condemned; prevent 3 condemned (failed); ST endorsed; PM endorsed; destruction 10-11 endorsed | both → **mixed** ✗ | tier 1: create −1, prevent(+ for genetics, design) −1, destruction of product (polarity −) endorsed −1 → **negative** ✓; ST + in tier 3 does not override |
| Hanna (neg.) | modify 2 condemned; killing 3 condemned; HA endorsed; EH contested; MW, CIA condemned | **mixed** ✗ | tier 1 −2; HA polarity 0 (product sympathy, reported apart); CIA (sponsor) −1 → **negative** ✓ |
| Trading Places (n/e) | use 2 condemned; Dukes condemned; ID1 condemned; ID2 contested | **negative** (dubious) | science_valence: tier 1 −1 (an experiment on people, no genetic technique); heredity_stance: rejects determinism. Overall: the site does not evaluate it; with P2 the two values say why ✓ |
| Annie Parker (pos.) | discover 4, 5 endorsed; MCK endorsed; ID1 endorsed; transmit unmarked | **positive** ✓ | positive ✓ — but only because ID1 is a *sound* idea; under Bad Seed logic (endorsed hereditary idea → negative) it flips without P2 |

Also: misfortune (Annie: three transmit harms, nonvolitional) is separated correctly from shape ✓. "Why things go wrong":
Mimic → `nature` ✗ (P3); Hanna → `power` ✓ (organisation instigator, purpose weapon); Trading Places → `malice`? no
(motive not cruelty) → `hubris`? no → **unclassified** ✗ (needs a `experiment on people` reason, or `power`: the Dukes are
organisation members); Annie → `nothing` (no harm downstream of an intentional genetic act) ✓.

### 2.2 Clustering

Binary features (act branches × technique branches × purposes) separate the four sensibly: Mimic {create, prevent, free,
damage; engineering, spontaneous; heal, protect}, Hanna {modify, damage, confine, raise, conceal, reveal; engineering,
molecular_test; weapon, evade, punish}, Trading Places {use, argue, conceal, reveal; no technique; know, punish}, Annie
{transmit, discover, reveal, care; natural_reproduction, molecular_test; know, identify, heal}. Jaccard Mimic–Hanna ≈ 0.25,
Trading–Annie ≈ 0.25, Mimic–Annie ≈ 0.15. What fails:
- Trading Places' technique is `not_stated`, the same value as works that just do not explain their genetics (P8: add
  `environment`).
- Story-world order puts every backstory genetic act first (Hanna's editing is order 2, shown in the last act), so the
  alignment is dominated by a "create/modify first" prefix. Add per action `shown`: `on_screen` · `backstory` (cheap,
  high signal: creation stories vs consequence stories), and align a second time in telling order (`revealed_late` alone is
  not enough).
- Missing feature that would separate clusters: the determinism result (`expression`, P4), the release/containment arc
  (P11), the protagonist's role (P7).

### 2.3 Typical plots and agent types

- Beats: "creation turns on maker" = damage[product → maker]: Mimic has confine[product → maker] (abduction), not damage → widen
  the beat to harmful acts (damage, confine, use). Hanna kills the officer who liquidated the programme: product → sponsor,
  invisible without P13. "Late discovery of origin" (reveal, revealed_late, topic = own origin): Hanna ✓. "Warning ignored":
  JP ✗ (P3). "Vindicated maverick" (argue → peers failed, then discover achieved): Annie ✓ computable.
- Scientist types on the test scientists:
  - Susan Tyler: maker, purpose heal, motive not_stated, built safeguards (prevent, purpose contain), later protect actions in
    danger, survives. Idealist (needs motive compassion) ✗; heroic adventurer ✓ if defined as maker with later protect acts
    at personal risk; "responsible-but-overtaken" (safeguard failed + unforeseen risk) ✓ only with P3 and P11.
  - Mary-Claire King: tester (not maker), purpose know, motive belief?, argue vs peers failed → scientist against authority ✓
    (computable from argue → academia addressee + failed); idealist ✗ (no compassion stated); fate (Time cover) ✗ without P5.
  - The Dukes: not scientists (authority, corporation), yet they are the experimenters: the scientist types must include
    lay experimenters (agents of genetic `use`/`discover` with purpose know).
  - Hanna: no scientist at all (P13).
- Created beings: Mimic's breed (animal, hybrid, population, sentient, purpose heal, safeguards failed, kills, destroyed) and
  Hanna (human, engineered unborn, person, purpose weapon, design partly contrary, kills her pursuer, survives free) are
  well described, except `origin` is left blank when the making is coded: compute it from the action for every product so
  products are comparable.

### 2.4 Makers' intent (postponed)

Tried on Hanna: statement exists (director), but about adolescence → comparison meaningless without a target (P18). Mimic:
director vs studio cut. Annie, Trading Places: no statement in the dossier; the source texts would have to be read.

---

## 3. Proposal for the context (§5 of 2_facts)

Only what must be read from the dossier and is a property of the whole work. Metadata already in the database (year, type,
country, genre from Wikidata, series membership, work sets) is **joined, not coded**.

| Facet | Values | Serves |
|---|---|---|
| `prominence` | `plot_theme` · `subplot` · `mention` (the site's scope, re-checked from the dossier) | 1 (weight, filter), 2 (exclude mentions) |
| `based_on_real_events` | `fiction` · `dramatised_real` (Annie Parker, Lorenzo's Oil) · `real_setting` (fiction in a real historical frame: eugenics era, Nazi science) | 1 (real-science works skew positive), P9 evidence check |
| `time` | `past` · `contemporary` · `near_future` · `far_future` · `other_world` (relative to production year) | 1, 2 |
| `regime` | `natural_only` · `clandestine` · `exceptional` · `normalised` (status of genetic intervention in the story world) | 1, 2, 3 (institution types) |
| `access` | `universal` · `unequal` (some can buy or are chosen) · `imposed` · `not_applicable` | geneticist's "who benefits"; GATTACA vs Elysium vs Brave New World |
| `realism` | `real` · `extrapolated` · `impossible` · `supernatural` (central genetic act, today's science) | geneticist comparison, per decade |
| `register` (several) | `dramatic` · `comic` · `satirical` · `didactic` | 1 (comic works neutral), 3 (stupid virtuoso) |
| `audience` | `children` · `family` · `adult` (the site's pending audience tag, filled here) | 2, 1 (Lilo & Stitch, TMNT vs Splice) |
| `social_axis` (several) | as drafted, keep | 1, 2 |
| `practice_at_end` | as drafted, keep (the fate of the technology: the Celluloid-Closet fate of practices) | 1 |
| `version` | the cut or edition the dossier describes, or `not_stated` | 4 (disowned cuts), evidence |

Dropped from the draft: `genre` (join from the database), `arena` (weak: mostly follows from `regime` and the participants,
low expected α), `ending` (computable from P5 conditions of products and practice_at_end).

## 4. What to cut

- **`ending`** (context): computable (above).
- **`arena`** (context): no objective uses it beyond what regime and participants give.
- **`genre`** as a coded facet: join it.
- **`sex` + `gender`**: keep one trait (`gender`, as presented); code biological sex only as `trait: sex` in actions when the
  story is about it.
- **Portrayal traits** with <10% fill on the pilot scientists (likely `manner`, `practical_sense`, `mental_state` from
  synopses; test before cutting, P12).
- **`revealed_late` on relations** duplicates `known_at_start` + a `reveal` action whose topic is the relation: keep one.
- **`origin` as a coded trait**: make it computed for products, coded only for beings whose making is outside the story.
- **3_judgements §3.3 `scientist ethics`**: mostly derivable from consent, foresight, purpose and the scientist's judgement;
  keep only if its α beats the derived value on the pilot.
- **4 §1.2 "why things go wrong" as one label**: replace by its components (attributed foresight, agent kind, purpose,
  motive), which are what clustering and typing need; the label is a report, not a feature.
