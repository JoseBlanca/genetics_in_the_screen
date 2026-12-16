# Judgements sheet (A)

You record, for one work, how it judges what happens: a judgement on each element that matters
(actions, participants, relations), each with its source; the fates; the changes of judgement; a
direction toward genetics; a few inputs for the derived stances; and your own reading. Read the
dossier, the work's fact coding and its adjudicated conflict entries; write
`<imdb_id>.judgements.json` as `judgements_format.md` says (fields, values, defaults). A script
derives the portrayal, the stances and the site's fields from what you record: never compute them.

- **Use in this order:** the key (§2), then the sections it sends you to. Read
  `judgements_appendix_readings.md` when you set a direction (§9) or a judgement on genetic work
  (§6.3), and for the two worked examples.
- **Examples illustrate; the rules decide:** a work like an example is judged from its own dossier.
- Bracketed traces are for the sheet's editors; skip them. J = `3_judgements.md`, F =
  `1_foundations.md`, 6 = `6_tensions_and_violations.md`, D = `2_facts.md`, R = `docs/rulings.md`.

## 1. The creators' view (decides every value) [F creators]

| # | Rule |
|---|---|
| C1 | Record how the work's creators present what happens, as good or bad, for the audience of their time; never your view or today's. A work that presents eugenics as wise endorses its eugenic acts and its eugenicists (*The Black Stork*). [F rule 5] |
| C2 | Read it from the cues: what characters say (`argue`, `reveal`, `conceal`), weighed by whether the story backs them (events prove them right, they are the protagonist, rewarded or punished); framing (whose story, the `narrative_role` of who acts and who suffers, genre and register, narration or title cards, the resolution chosen); intention (self-serving motives against motives for others; `foreseen` harms); consequences (who suffers, consent, vulnerability, whether it is earned); what befalls each participant at the end. [F cues] |
| C3 | An inference, not a formula: a harmful unconsented act can be endorsed (*The Black Stork*). [F rule 1] |
| C4 | The work's judgement, not the characters': a character condemning cloning is a fact; a violator's claim ("for science") is not a good the work grants. [F rule 2] |
| C5 | Only when it can be clearly inferred; otherwise `unmarked`. [F rule 3] |
| C6 | Mockery is a cue: the mocked side is presented unfavourably. [R trial 1, d5] |
| C7 | Ideas are judged from the work's own point of view, never by whether they are good science; `realism` never enters a judgement. [J §14.4] [D §5] |
| C8 | Evidence: every value cites what it rests on (§11). Never a critic's sentence, a label or the reception. [F rule 4] [J §8.2] |

## 2. Decision key

Run once per work; in a series coded in units, once per unit, with that unit's entries, facts and
minimum set (§11). [J §7] [F units]

| Q | Question | Yes | No |
|---|---|---|---|
| 0 | `coding_basis: anthology`? | `judgements: []`, `fates: []`; only `portrayal` and `doubts`; stop [F units] [J §14.6] | Q1 |
| 1 | List the minimum set (§6.2). Then, for **each element cited by an entry of this unit** (§3): does an entry carry a value to it (§4)? | Q2 | Q4 |
| 2 | Do all the entries that carry to it give the same value? | pre-fill it, `source: carried`, every such entry in `entries`; Q3 | **clash:** pre-fill nothing; judge it from the facts (§6), `source: judged`, both entries in `entries` and in `reason` [J §9.6] |
| 3 | Does the element clearly depart from its conflict (§5)? | **override:** `source: overridden`, `carried_value`, new value, one-line `reason` | confirm: keep `carried` |
| 4 | Is it in the minimum set, or is its judgement worth recording for the work's perspective on genetics (§6.2)? | judge it from the facts (§6), `source: judged` | leave it out (`not_judged`) |
| 5 | Fates: does a participant's story end with a significant outcome? | `fate_earned`, `fate_just` (§7) | — |
| 6 | Does a judged participant's judgement change during the story? | `changes` (§8) | `changes: []` |
| 7 | For each judged action, abstract participant and practitioner: direction (§9) | | relations and other participants: `not_applicable` |
| 8 | Inputs for the derived values: scientists and aims (§10) | | |
| 9 | `portrayal`, your judgement (§11); check every value's evidence and every override's line | | |

## 3. Reading the conflict entries (fields that matter here) [6 §12] [J §9.1]

| Family | Code | What carries | Fields to read |
|---|---|---|---|
| Moral violation | `MV-<good>` | the violator's acts; the violator | `violator`, `acts`, `other.outcome` (`defeated` · `prevails` · `redeemed` · `mixed` · `no_ending`), `other.outcomes` (per violator, with `mixed`), `other.by_omission` |
| Violation by nature | `NV` | nothing | (`victims`, `other.outcome`: evidence for fates) |
| Moral tension | `MT-A1` … `MT-E3` | each pole's acts, bearers and cited items | `answer` (`pole_1` · `pole_2` · `compromise` · `open` · `tragic` · `no_ending`), `poles[i].bearers`, `poles[i].acts`, `other.cited.pole_1` / `pole_2` (relations `"A relation B"`, abstract participant ids) |
| Way of knowing | `WK` | as MT | as MT; `borne_out` carries nothing |
| Account | `AC-G1` · `AC-G2` · `AC-H1` | nothing | (they feed the derived stances) |

- **Every entry:** `code`, `conflict` (the label you write in `entries`), `unit`, `centrality`
  (`central` · `secondary`). Pole 1 is the good that limits or is owed; MT-E3's poles are the duties
  `punish` · `help`. [6 §4]
- An entry covers only what it cites on a pole or as the violation: orders found only in
  `evidence.actions`, and `victims`, `remainder`, `claimed_good`, `vice`, `torn`, `mode` and
  `other.cited.violation`, carry nothing. [J §9.1] [J §9.2]
- An entry you think wrong (a tension that should be a violation, a missing bearer) stays as it is:
  say so in `doubts`. [J §10]

## 4. Carry-over [J §9]

| Entry | Element | Carried value |
|---|---|---|
| MV | each act in `acts` (a failure to act too, `by_omission: yes`) | `condemned` [J §9.2] |
| MV | each violator | `condemned`, **unless** redeemed: `outcome: redeemed` (or `redeemed` in `outcomes` for this violator), or the work endorses other acts of the violator → not pre-filled; judge from the facts, usually as a change (§8) [J §9.2] |
| MV | victims | nothing: sympathy for a victim is not a judgement of an act [J §9.2] |
| MT, WK, answer `pole_1`/`pole_2` | the endorsed pole's acts, bearers, cited items | `endorsed` [J §9.3] [J §9.4] |
| MT, WK, answer `pole_1`/`pole_2` | the other pole's acts, bearers, cited items | `contested`, never `condemned` by carry-over [J §9.3] |
| MT, WK, answer `open` · `compromise` · `tragic` | both poles' acts, bearers, cited items | `contested` [J §9.3] [R judgements §17 3–10] |
| MT, WK | a participant among the bearers of both poles | `contested`, whatever the answer [J §9.3] [R last two points 1] |
| MT, WK, answer `no_ending`; AC; NV | anything | nothing; judge from the facts [J §9.3] [J §9.5] |

- Two entries, one value → carried, both in `entries`; different values → clash (Q2). Elements an
  entry carries to are judged even outside the minimum set. [J §9.6] [J §8.3] [R judgements §17 3–10]
- A case the table does not cover (one act cited on both poles of one entry): judge it from the
  facts and write a doubt.

## 5. The override [J §10]

Override a carried value only when the element **clearly** departs from its conflict, with one line
of reason citing the facts. Every override is listed for the curator.

| Case | Override |
|---|---|
| "Good science, bad scientist": a practitioner of the endorsed pole whom the work shows as cruel | `endorsed` → `condemned` [J §10] |
| An act of the losing pole that the work condemns in itself (it shows the act bringing the harm) | `contested` → `condemned` [J §9.3] [J §14.3] |
| A practitioner carried `endorsed` whose genetic work the work shows bringing disaster | → `contested` or `condemned` [J §14.3] |
| A bearer of both poles whom the work clearly endorses, cost shown | `contested` → `endorsed` [R last two points 1] |

**Near misses (Jurassic Park and The Bad Seed, details in the appendix):**
- Hammond, bearer of both poles of MT-A1: carried `contested`, **confirmed**: the well-meaning man
  who was wrong is the tension he embodies. The cloning (act 1, losing pole): carried `contested`,
  **overridden** to `condemned`: it brings the deaths, for spectacle and profit, against the
  warning. [J §16]
- Christine, bearer of both poles of MT-B1: carried `contested`, **overridden** to `endorsed`: to
  stop her daughter's killings she must act against a mother's duty, and kills herself for it; the
  work endorses her and shows the cost. Hammond's ruin is the lesson; Christine's is the price of a
  duty the work honours. [J §16] [R last two points 1]

- An override changes the element judgement, never the entry. A derived value is never overridden:
  say so in `doubts`. [J §10]

## 6. Judging from the facts [J §8] [J §11]

### 6.1 Values

| Value | When |
|---|---|
| `endorsed` | the work presents it favourably |
| `condemned` | the work presents it unfavourably |
| `contested` | the work clearly presents both sides and does not settle it |
| `unmarked` | examined, and no clear judgement can be inferred |
| (`not_judged`) | not examined: never written; an element left out is `not_judged` |

- `contested` or `unmarked`? Both sides clearly shown → `contested`; nothing clear → `unmarked`. A
  `contested` element inside a tension answered `open` is consistent by construction. [J §8.1] [J §1]
- An `argue` or `reveal` by `the_work` (narration, title cards) is `endorsed`. [D §2.2]
  [R stopped run C3]

### 6.2 What to judge

**Minimum set (always judged; flag `minimum_set: yes`)** [J §8.3]:
- the actions that end a participant's story (D S9);
- every action whose agent is a protagonist or an antagonist and that has a harm outcome for
  another participant, genetic or not;
- every participant with `narrative_role` protagonist or antagonist.

`coding_basis: minor`: only the genetic thread's participants and actions. Units: one set each. [J §8.3]

**Beyond it**, judge what matters to the work's perspective on genetics; leave dull or
inconsequential elements out. Usually worth a look: the genetic actions and their main
consequences; the scientists, the made or altered beings, the carriers, and the abstract
participants (knowledge, ideas, practices); the relations the plot turns on (a father cloning
himself to perpetuate himself; a rearing bond valued above the genetic one). The judgement on a
scientist and on the science can differ. [J §8.3]

### 6.3 Readings that set the judgement (detail: appendix §B) [J §14.3] [J §14.4]

| Reading | Judgement |
|---|---|
| A practitioner is judged by the work's view of their **genetic work**, not by likeability; good intentions do not redeem the practice | the act `condemned` when the work shows it bringing the harm, whatever its motive; the practitioner `contested` (Hammond) or `condemned`, never `endorsed` (the sympathetic maker of the virus in *Hobbs & Shaw*) |
| **What the genetics leads to:** genetic work sets off the harm, even through human choices, and the ending is ominous or ironic | the acts that set it off `condemned`; the practice (participant) `condemned` |
| **The main topic:** a routine genetic act in the background the story does not weigh; the routine work of a minor practitioner | `unmarked` |
| **Good people tempted:** genetics as a dark temptation a good character renounces | the genetic acts `condemned`, the renouncing `endorsed`, the character may stay `endorsed` |
| **Hollow happy endings:** happiness presented as artificial, fake or dystopian | the acts and practice that make it `condemned` |
| **Happiness built on deception** (a copy replacing a person, a simulated life) | hollow or creepy → `condemned` (*Replica*); sincere, with the cost kept in view → `contested` (*Swan Song*) |
| **Hereditarian prejudice without genetics:** an antagonist who embodies it | the belief (an idea) `condemned` (the dean of *Bedtime for Bonzo*) |
| **Genetic change as horror, with no practitioner** (a natural or alien force no one does or deploys) | its elements point `0`; not by itself a negative portrayal, even when frightening |
| **The made being and its making:** what decides is what the story shows about the making, not the being's suffering as such | a creature saved by love against its maker's design shows the making wrong (Frankenstein's creature, had it been loved); a made being whose nature is terrible indicts the making, and its defeat is the defeat of something terrible (Khan in *Star Trek II*) |
| **Good intentions and an unethical practice** (deception, risk to patients, unapproved means, a company's commercial control) | not made positive by a good aim or a success: the portrayal at most `mixed`, often `negative`, as the work frames it |
| Sympathy for a made being, or for a practitioner as a person | is a judgement of that participant, not of the science |

## 7. Fates [J §12]

For each participant whose story ends with a significant outcome (a death, a transformation, a
captivity, an escape, a reward), give the `ending_action` and two values, kept apart:

| Field | `yes` | `no` | `unmarked` |
|---|---|---|---|
| `fate_earned`: does the story link what befalls it to its own acts or nature? | a natural consequence, a punishment, a reward; a sacrifice that atones for its own earlier acts (the scientist who dies repairing what she made) | injustice, misfortune, luck; a sacrifice freely chosen for others that atones for nothing (Neville dying so the cure reaches the survivors) | no clear link |
| `fate_just`: does the work present the outcome as deserved? | a just punishment, a merited reward | an injustice, a cruelty of the world, a reward that should not have come | not clear |

- They can part either way: in *Code 46* the lovers are punished for what they did
  (`fate_earned: yes`) and the film shows it as an injustice (`fate_just: no`). [J §12]
- **Entries are evidence, not carry-over** (name them in the fate's `entries`): an MV `outcome:
  defeated` → the violator's punishment shown as just; `prevails` → the escape undeserved, unless
  the work celebrates it; MT-E3 answered `punish` → the punishment just; `help` → a punishment
  that falls anyway unjust, the sparing right; the harm to a violation's victims → usually
  `fate_just: no`. Being a victim is evidence for `fate_earned: no`, but a victim may have brought
  the harm on itself. [J §12] [R judgements §17 3–10]

## 8. Changes during the story [J §13]

A participant's judgement can change (the scientist who repents, the creature who turns, the hero
who falls). `value` is its judgement over the acts its entries cite (or from its first acts); each
change records the new `value`, `after` (the `order` of the last action before it) and
`because_of` (orders, and/or `development`, or `not_stated`). A violator redeemed (§4) or a bearer
who crosses to the other pole changes here, with the later entry's acts in `because_of`. Do not
record changes of `scientist_ethics`: the script derives them (§10).

## 9. Direction toward genetics [J §14.1–14.4]

For **each judged action, abstract participant (knowledge, idea, practice) and practitioner**
(maker, sponsor, other practitioner: §10), ask, and write the answer with one line of reason:

> As the work shows it, does this element **advance** genetic intervention, selection or a genetic
> regime and the people who practise them (`+1`); **stop, resist, evade or renounce** them (`−1`);
> or say **nothing** about genetics and its practitioners (`0`)?

- The direction says which way it points, not whether it is good: a plan to enslave a society by
  genetic means is `+1`; the work condemning it makes its contribution negative. [J §14.1]
- **Genetics as the work understands it:** what its creators present as genetic science, not
  today's (*Life in Bloom*: planned breeding `+1`, its attacks on Mendelism `0`). [J §14.1]
- **Which elements can point:** genetic acts; a maker's, scientist's or their institution's acts in
  the work that makes, alters or studies beings, also by non-genetic methods (*Flesh for
  Frankenstein*); acts for or against that work or its products. A genetic element that is only a
  plot device, with no act of the practice and nobody acting on it as a product of science → `0`;
  a MacGuffin with a maker, or acted on as a product of science, counts. Prominence and register do
  not weigh. [J §14.2] [R stage 2]
- **Acts that touch a programme or its products point by their purpose** (the question decides an
  act that fits two readings; say which): [J §14.4] [R stage 2]

| The act… | Direction | Examples |
|---|---|---|
| keeps the programme, practice or regime going (protects, hides, completes, enforces it; a maker exploiting, controlling or punishing its product) | `+1` | an institute killing an escaped subject to keep its programme secret (*The Witch: Part 2*); Elsa mutilating Dren (*Splice*) |
| ends, undoes, escapes or defeats it, and is done for that | `−1` | halting a project; passing to defeat a genetic classification (*GATTACA*); a maker destroying its product to end its threat; others ending a threat that comes from the being's making |
| is done for another end and only touches it on the way | `0` | a murderer passing as their clone to escape justice (*Dual*); "curing" a trait for what it is ("Family Gay") |

- Near miss: an antagonist's acts to seize, corrupt or exploit a practice **the work endorses apart
  from those acts** (sympathetic practitioners, the practice in good hands, an ending that keeps
  it) → `−1` (*Children of Auron*); the practice shown only in villains' hands → their acts are acts
  of the practice, `+1` (*Hobbs & Shaw*). [J §14.4] [R stage 3]
- `argue`: the direction of what the idea proposes × the stance: proposes doing or using genetic
  intervention `+1`; stopping, limiting it or "it cannot work" `−1`; ideas of identity and of
  heredity against upbringing `0`. A moral hesitation over a genetic act points like an `argue`
  against it; a hesitation over ending a programme is `0` unless shown as a view for the science.
  [J §14.4]
- **`0` as a rule:** products and victims as such; acts on a made being for what it is as a person
  (fear, prejudice, compassion) and fights its making plays no part in; genetic change with no
  human agent, natural or alien, and the acts of a pathogen or product; drug or chemical therapy
  (*Lorenzo's Oil*; but a virus, vaccine, enzyme or antibody is genetic: `+1`); kinship acts done
  for a genetic tie (*Starbuck*); a test used only to identify a person or kin. [J §14.4]
- A maker or sponsor as a participant: usually `+1`. A eugenic policy or belief counts whoever holds
  it (`+1`), and so does eugenics without technology. [J §14.4]
- More readings (the world's frame, using a made person, the full lists): appendix §A.

## 10. Inputs for the derived values [J §15.3] [J §15.4]

| Block | Who | What you record |
|---|---|---|
| `scientists` | every participant with `expertise` `scientist` or `clinician` (the script rates only those who do genetic work; the rest are `not_applicable`) | `weighs_people_first`: `yes` when the work shows them weighing people first, from their acts, consents obtained, foresight and motives; `no` when it shows them not doing so; `not_shown` when no such choice is shown; `repents_after`: the `order` of the act of repentance (regret in words or acts) after a violation, or `none` [J §15.3]; `description`: three to six sentences on how the work presents them, as a person and as a scientist: what they do and why, how others and the story treat them, how it ends for them. Draw on the enrichment's "How each person doing genetic or scientific work is presented" and on the facts; cite the source labels. Use the work's own terms; never a label from a list. For a scientist who does no genetic work: `not_applicable` |
| `aims` | a practitioner (agent or instigator of a genetic action) whose genetic acts serve aims of more than one class (format, research_purpose) | `main_aim`: the main one (the central entry's), or `both` when both carry real weight; one line of reason [J §15.4] |

A practitioner is any participant that carries out or deploys genetic work, scientist or not,
including one who acts because of what someone inherits (`by_heredity`: the dean of *Bedtime for
Bonzo*); one who only holds views about heredity is not (their views are ideas), nor one who only
refuses a genetic treatment or its funding for other reasons (a help declined). [J §15.4]

## 11. Evidence, units, reading, doubts

| # | Rule |
|---|---|
| E1 | `carried`: the evidence is the entry (`entries`). `overridden` and `judged`: cite the action orders and relations it rests on, and at most one short dossier quote (plot fact or dialogue, from any section; never a critic's reading, a label, the reception, or for real events a sentence about the real person). [J §8.2] [F evidence] |
| E2 | Units: every judgement, fate, scientist and aim carries its `unit`; a participant in two units is judged in each. An episode that is part of a serial may use the next part's dossier, cited with its id. [F units] |
| E2b | `intervention_outcome` (with one line of reason): from the outcomes of the genetic actions and of the actions on the genetic thread that follow from them, including what genetic power leads people to do (even when stopped) and the harms done to or by the beings genetic acts made, when they come from the making: mainly benefits → `positive`; mainly harms → `negative`; substantial both, the smaller side at least a third of the weight → `mixed`; none notable → `neutral`; no genetic action → `not_applicable`. Weigh as the work does, not by counting outcomes. Count the harms and benefits the work lays at the door of the genetic practice, including people barred or discriminated against because of their genes, even in a comic story; harms it lays at the door of others (a health system, a prejudice, a separate treatment that fails) do not count against it. [J §15.4] [R trial 2; judgements round 1] |
| E3 | `portrayal` (required, written after everything else): your judgement of how the work portrays genetics as science and technology, as a whole and from its creators' view: `positive` · `negative` · `mixed` · `neutral`, with two or three sentences of reason (what the work shows about the genetic practice and its making, and what decides the value); per unit and for the whole entry in a series coded in units. Your element judgements and directions are its evidence; the worked readings guide it, as guidance and not rules; where your judgement departs from what the elements suggest, say why. A script counts the elements only as a check, which you never compute. [J §14.6] [J §14.4] [R portrayal judgement] |
| E4 | `doubts`, one line each: an entry you think wrong; a derived value you expect to misread the work; an element you hesitated on; a value that does not fit; a fact coding that seems wrong. [J §10] |
| E5 | Never open `works/entries/`, `5_prototypes.md`, or another coder's output for the work. [F evidence] [J §7] |
