# Judgements sheet (B)

From one work's dossier, fact coding (`<id>.facts.json`) and adjudicated conflict entries
(`<id>.conflicts.json`), write `<id>.judgements.json` (`judgements_format.md`). You record element
judgements, fates, changes, directions, scientists' inputs and, for each field, the outcome and the `portrayal` (your judgements); a script derives
the stances and the site's fields from them (§11). Never compute those yourself.
Appendix, opened when §9 sends you: `judgements_appendix_directions.md` (worked readings).
Traces: `[3 §n]` judgements document; `[F …]` foundations; `[6 §n]` conflicts document; `[2 Sn]`
facts; `[R …]` rulings; `[S §n]` pipeline spec; `[shared §n]` the shared rules for all fields.

**The fields.** The fact coding's `fields` says which fields drive the story (`genetic`, `reproductive`,
`medical` (treating people), `medical_research`, `psychiatric`, `psychological`, `mind_not_stated`, `veterinary`, `nature_study`, `nature_practice` (applied knowledge of nature): facts `field`, per action).
The fields are equals and every rule below holds for each. Directions, outcome and portrayal are
given for every field that drives the story, never for one only in the background (with several
fields, one value each: a cloning doctor who also runs a good hospital can be `negative` for
`genetic` and `positive` for `medical`; a hospital can heal well and run a cruel trial) [shared §1, §3, §5].

## 0. Ground rules

The rules, keys and examples below are guidance, not a closed list: judge each case in its context and
give your reason. These works are entertainment, not scientific papers: a claim the work states and
nothing in it contests is taken at face value. Mockery is contesting: a claim the work ridicules, or voices only through a figure it ridicules, is not taken at face value (a satire's eugenicist: the question is left `open`).

| Rule | Trace |
|---|---|
| Every value is the creators' view (§1), never yours or today's | [3 §7] [F creators r5] |
| Judge one element at a time, in the light of the conflict it belongs to | [3 §1] |
| `contested` (an element) and `open` (a tension's answer) live in different layers: a contested element inside an open tension is consistent | [3 §1] |
| Do not read `5_prototypes.md`, `works/entries/`, or another analyst's output for the work | [3 §1] [3 §7] [F evidence] |
| Evidence: a carried value rests on its entry; every other value cites coded facts (action `order`s and slots, relations) and, when used, one dossier sentence of plot or dialogue, never a critic's reading, a label or the reception | [3 §8.2] [F evidence] [F creators r4] |
| A wrong entry is never edited: write it in `doubts` (code, bearer, missing act), for the adjudicator and the curator | [3 §10] |
| A derived value is never overridden: disagree in `doubts` | [3 §10] |
| Series coded in units: run §2 once per unit, with that unit's entries, facts and minimum set; a participant in two units is judged in each; every record carries its `unit` | [3 §7] [F units] |
| `coding_basis: minor`: the minimum set covers only the participants and actions of the coded acts of the fields | [3 §8.3] [2 S11] |
| No listed value fits: the closest value, and the gap in `doubts` | [F principle 4] |

## 1. The creators' view

How the people who made the work present what happens, as good or bad, for the audience of their
time: an inference from the work, not anyone's stated opinion [F creators]. Weigh the cues:

| Cue | Where in the facts [F creators] |
|---|---|
| what characters say | `argue`, `reveal`, `conceal` and their topics; counts as far as the story backs the speaker (events prove them right; the protagonist; rewarded or punished) |
| framing | whose story (`narrative_role` of agent and patient), genre and register, narration (`agent: the_work`), the resolution (`story_end`, who is rewarded) |
| intention | `motive` (self-serving: wealth, power, ambition, pleasure, reputation, liberty, jealousy, cruelty; other-serving: compassion, love, obligation, conscience, redress; orders neutral), `purpose`, `foreseen` harms |
| consequences | outcomes and consent, and who suffers them: weigh each harm by the patient's `narrative_role`, vulnerability and `fate_earned` |
| what befalls each | the outcome of the action that ends its story, set against its earlier acts |

Five rules [F creators]: (1) an inference, not a formula (*The Black Stork* endorses an unconsented
killing); (2) the work's judgement, not the characters': a character's condemnation is a fact, a
violator's claim is not a good the work grants; (3) only when clearly inferable, else `unmarked`;
(4) every value cites what it rests on; (5) never correct the work by today's view: a work that
presents eugenics as wise endorses its eugenic acts and eugenicists.

## 2. Procedure and decision key

Order [3 §7]: (1) pre-fill what the entries carry (§3–§4); (2) confirm or override each (§5);
(3) judge from the facts the rest of the minimum set and the elements §6 adds (no others);
(4) fates (§7); (5) changes (§8); (6) directions (§9); (7) scientists' inputs (§10);
(8) the `portrayal` (§10); (9) check that every value cites its evidence and every override and
clash has its line.

**Key, for every element (action, participant, relation) an entry cites or the minimum set holds:**

| # | Question | Yes | No |
|---|---|---|---|
| J1 | Is the element cited by an entry: in its `acts`, a pole's `acts` or `bearers`, its `violator`, or the pole's lists in `other.pole_cites` (not a WK's, which carry nothing: §4)? (an MV's or NV's `other.cites` does not count: §4) [3 §9.1] | J2 | J6 |
| J2 | Do the entries citing it carry **different** values (§4)? [3 §9.6] | `source: judged`, `clash: yes`, name both entries in `reason`; go to J6 | J3 |
| J3 | Does its entry carry a value to it (§4 table)? Victims, AC, NV, `no_ending` (but a bearer of both poles: §4), `remainder`, `claimed_good`, `vice`, `torn`, `borne_out` carry nothing [3 §9.2–9.5] | J4 | J6 |
| J4 | Is it an MV violator whom the work redeems: entry `outcome: redeemed` (for `mixed`, their own `outcomes` value), or the work endorses other acts of theirs (later acts that change how the work sees them, not one kind act)? Asked before J2: a redeemed entry carries nothing to that violator, while their other entries still carry [R 2026-12-22]. [3 §9.2] | not pre-filled: judge it (J6) at its value over the violating acts (usually `condemned`), with a change (§8) to the value the work gives it after the turn | J5 |
| J5 | Does the element **clearly** depart from its conflict (§5; its cases are examples)? [3 §10] | `source: overridden`, `carried_value`, new value, one-line reason citing facts | `source: carried`, entries named |
| J6 | Is it in the minimum set, or one §6 "Also judged" adds (an agent of a cited act of a field, or an element the work clearly endorses or condemns)? [3 §8.3] | judge from the facts (§6): `source: judged` | leave it out (`not_judged`) |

Same value from two entries → carried, both named [3 §9.6]. An element outside the minimum set
that an entry covers is carried too, and so becomes judged [3 §8.3].

## 3. Reading the conflict entries

What matters for carry-over, compiled from [6 §12] and the input format. Pole order: pole 1 is the
good that limits or is owed [R tension review, uniform pole order].

| Field | Meaning | Use here |
|---|---|---|
| `code` | `MV-<good>` (a moral violation: one side shown only as a vice); `NV` (harm by nature, no agent); `MT-A1` … `MT-E3` (a moral tension: two goods, or two duties for E3, both granted); `WK` (two ways of knowing); `AC-G1` person or thing, `AC-G2` the same or another, `AC-H1` what makes us (accounts: claims about what is the case) | the family picks the §4 row |
| `conflict`, `unit` | label (tells two entries of one code apart); unit label or `not_applicable` | name an entry as `{code, conflict}` |
| `centrality` | `central` (launches the main plot and returns, sets the climax, or the resolution settles it) · `secondary` | read by the script (§11); guides what the work is about (§9) |
| `violator`, `victims`, `acts` (MV) | who violates, who is harmed, the violating acts (an omission included) | `acts` and `violator` carry; victims nothing |
| `poles[]` (MT, WK, AC) | `value` (good, duty, way or account pole), `whose`, `at_stake`, `bearers` (who argue or act for it in a scene), `acts` | a pole's `bearers`, `acts` and its lists in `other.pole_cites` carry the pole's value (of a WK, only `bearers` and `acts`: §4) |
| `answer` (MT, WK) | `pole_1` / `pole_2` (the side the work endorses, not who wins) · `compromise` · `open` · `tragic` · `no_ending` | picks the §4 row |
| `mode` (MT, WK) | `dilemma` (the one who decides holds both poles and is torn before acting) · `opposition` · `implicit` | dilemma feeds `scientist_ethics` (script) |
| `borne_out` | WK: the way shown reaching the truth; AC: what the story world shows true (AC-H1: `nature` · `nurture` · `luck` · `will` · `together` · `not_nature` (heredity defeated, force not said) · `open`; an AC-H1 whose pole 2 is `not_applicable` is a claim the work states and nothing contests) | carries nothing; AC feeds the stances (script) |
| `other.pole_cites` (MT, WK, AC) | per pole, in pole order: `relations` (`"A relation B"`) and `abstract` ids | carry the pole's value (MT, AC; a WK's carry nothing: judge those elements from the facts) |
| `other.cites` (MV, NV) | `relations` and `abstract` ids of the violation or harm | carry nothing: §4 note |
| `other` (MV) | `claimed_good`, `vice`, `by_omission`, `torn` (hesitation shown), `outcome` `defeated` · `prevails` · `unpunished` (harm not intended, nobody pays) · `redeemed` · `mixed` (+ `outcomes` per violator) · `no_ending` | `outcome` decides J4 and is evidence for `fate_just` (§7); `torn` feeds `scientist_ethics` |
| `other` (NV) | `source`, `outcome` `overcome` · `survived_at_cost` · `lost` · `no_ending` | carries nothing |
| `other.remainder` (MT, WK) | `yes`: the winner bears the other good's loss, shown as a loss | carries nothing; may support an override's reason |
| `other.situation` (AC) | G1 `made` · `lost`; G2 `copy` · `changed` | read by the script (§11) |

## 4. What the entries carry [3 §9.2–9.7]

| Entry | Pre-filled value |
|---|---|
| MV | each act in `acts` (an omission included) → `condemned`; each violator → `condemned` unless redeemed (J4); victims → nothing |
| MT, answer `pole_1`/`pole_2` | the endorsed pole's acts, bearers and cited → `endorsed`; the other pole's → `contested`, **never** `condemned` by carry-over |
| MT, answer `open`, `compromise`, `tragic` | both poles' acts, bearers and cited → `contested` |
| MT, a participant bearing both poles | that participant → `contested`, whatever the answer; `entries` names the entry; not a clash |
| MT, an act, relation or abstract cited on both poles | answer `open`, `compromise`, `tragic` → `contested`; answer `pole_1`/`pole_2` → nothing: judge it from the facts (the practice the tension is about is judged by what the work shows it doing) [R 2026-12-22] |
| MT-E3 | as MT; its poles are `punish` · `help` |
| WK | the honoured way's acts and bearers → `endorsed`; the other way's → `contested`; `open`, `compromise`, `tragic` → both `contested`; a bearer of both ways: no rule, judge from the facts and add a doubt |
| MT or WK `no_ending`; AC-G1, AC-G2, AC-H1; NV | nothing: judge the elements from the facts (an idea or being an account cites; the acts against a natural threat) |
| two entries disagreeing | nothing: judged, `clash: yes`, both entries in `reason`; listed for the curator |

An MV's or NV's `other.cites` carries nothing [3 §9.1–9.2]. Judge its elements from the facts only
when J6 asks: they are in the minimum set, or §6 "Also judged" adds them.

## 5. Confirm or override [3 §10] [3 §14.3]

Override only when the element **clearly** departs from its conflict; write `carried_value`, the new
value and one reason line citing facts. Every override is listed for the curator [3 §10]. The cases
below are examples, not a closed list.

| Case | Override |
|---|---|
| an act of a tension's losing pole that the work condemns in itself (it shows the act bringing the harm) | `contested` → `condemned` [3 §9.3] [3 §14.3] |
| a practitioner carried `endorsed` whose work in the field the story shows bringing disaster (not proper care that harms with nobody at fault: §6) | → `contested` or `condemned`, never `endorsed`, whatever their intentions [3 §14.3] |
| a practitioner of the endorsed pole whom the work shows as cruel; good science, bad scientist | → `condemned` or `contested` [3 §10] |
| a bearer of both poles whom the work clearly endorses, cost shown | `contested` → `endorsed` [R last two points of §17] |
| an act carrying out a `compromise` the work celebrates (the happy ending), and its agents | `contested` → `endorsed` [R 2026-12-22] |
| an element a pole cites although the pole opposes, forbids or hides it (a coding the conflicts sheet now rules out) | carries nothing: judge it from the facts [R 2026-12-22] |

**Near misses** [3 §16]:
- *Jurassic Park*: Hammond carried `contested` (bears both poles of MT-A1) is **confirmed**: the
  well-meaning man who was wrong is the tension he embodies. Act 1, the cloning, carried `contested`
  (losing pole) is **overridden** to `condemned`: it brings the deaths, its purpose is spectacle for
  profit, the warning is ignored.
- *The Bad Seed*: Richard Bravo, bearer of both poles of an `open` MT-A2, stays `contested`.
  Christine, bearer of both poles of MT-B1, is **overridden** to `endorsed`: to fulfil what she holds
  her duty she acts against a mother's duty and kills herself for it; the work endorses her and
  shows the cost (`remainder: yes`).

## 6. Judged from the facts

| Value | Meaning [3 §8.1] |
|---|---|
| `endorsed` | the work presents it favourably |
| `condemned` | the work presents it unfavourably |
| `contested` | the work clearly presents both sides and does not settle it: both sides shown in the files (a scene, a line, a framing); good and bad consequences merely side by side, or an act only reported, is `unmarked` [R 2026-12-22] |
| `unmarked` | examined, no clear judgement can be inferred |
| (`not_judged`) | not examined: the default; such elements are simply not listed |

**Minimum set**, always judged, mark `minimum_set: yes` [3 §8.3]:
- each action that ends a participant's story [2 S9];
- each action whose agent is a protagonist or antagonist and that has, in the fact coding, a harm
  outcome for another participant, of a field or not (an act whose harm the facts left out is judged if
  it matters, with `minimum_set: no` and a doubt);
- each participant with `narrative_role` protagonist or antagonist.
  An antagonist with no will of its own (a germ, an instinctive creature such as a zombie or a made
  predator) is `unmarked`; whoever made, released or used it is judged in its place, `minimum_set: yes`
  (curator, 2026-12-22).

**Also judged**, and nothing else [3 §8.3]: every practitioner (§9) who is an agent or instigator of an
act of a field that drives the story cited in a central entry or in the minimum set (the script needs their judgement for
`framing` [3 §15.4]); and any other element (an act of the field, a scientist or clinician, a made being, an
idea, a relation) only when the work clearly endorses or condemns it. An element the work takes no
stance on (a reveal, a routine test, a passing remark, a minor figure) is left out, not listed as
`unmarked`; but the work's (or the unit's) **main act of each field that drives it** is always judged, as `unmarked` when
the work takes no stance on it, and an element the work both endorses and condemns is kept as
`contested` [R 2026-12-18]. The judgement on the person who practises and on the practice can differ.

Judged from the facts as well [3 §11]: a redeemed violator (J4), every clashing element (J2).

| Reading | Value | Trace |
|---|---|---|
| a practitioner's act the work shows bringing the harm, whatever the motive | act `condemned`; the practitioner `contested` or `condemned`, never `endorsed` | [3 §14.3] |
| the field's work sets off the harm (even through human choices) and the ending is ominous or ironic | the acts that set it off `condemned`; the practice, as a participant, `condemned` | [3 §14.4] |
| a routine act of a field in the background the story does not weigh; a minor practitioner's routine work | `unmarked` | [3 §14.4] |
| a field's practice as a temptation a good character must renounce | its acts `condemned`, the renouncing `endorsed` | [3 §14.4] |
| a happy ending presented as artificial or dystopian; happiness on deception about identity shown as hollow | the acts and practice that make it `condemned` (*Replica*) | [3 §14.4] |
| the same deception presented sincerely, its cost kept in view | `contested` (*Swan Song*) | [3 §14.4] |
| the illness itself harms or kills, or a treatment properly done fails | the act by how the work presents the attempt (often `endorsed` or `unmarked`), not `condemned` for the death | [shared §5] |
| neglect, arrogance, deceit or a blameworthy error harms the patient | the act `condemned` as far as the work lays the harm at the door of the practice; the practitioner as in the first row | [shared §5] |
| a side effect, a rare accident or an honest error of proper, accepted care, with nobody at fault | not `condemned`, whatever the first row says, unless the work blames the practice: judge the attempt (`endorsed`, `unmarked`; `contested` when the work dwells on the harm as the cost of the practice) | [curator 2026-12-26] |
| an experiment or a trial (`medical_research`) harms someone | the first row, as in genetics: the harm counts whatever the intention | [curator 2026-12-26] |
| a good practitioner against a bad one | judge each by their own acts | [shared §5] |
| an idea the story bears out | usually `endorsed`; where the work does not endorse it, it is a finding | [2 §1.2] |

## 7. Fates [3 §12]

For each participant whose story ends with a significant outcome (death, transformation, captivity,
escape, reward), name the ending action and record two separate values with evidence. The ending
action is the act that ends the participant's story in the fact coding (`story_end`); when the facts
give none, or a wrong one, but a coded act plainly ends the story (a killing), use that act and add a
doubt. A named or individually coded participant whom a coded act kills gets a fate; a group only when
the act ends the whole group's story. A rescue given by others: `fate_earned: no`; a careless act that
kills its own agent: `yes` [R 2026-12-22].

| Field | Values |
|---|---|
| `fate_earned` | `yes`: follows from its own acts or nature (consequence, punishment, reward; a sacrifice that atones for its own earlier acts) · `no`: injustice, misfortune, luck, a free sacrifice for others that atones for nothing · `unmarked` |
| `fate_just` | `yes`: the work presents it as deserved · `no`: as undeserved (an injustice, a reward that should not have come) · `unmarked` |

They part either way: *Code 46*'s lovers are punished for what they did (`earned: yes`) and the
film shows it as unjust (`just: no`). Near miss: the scientist who dies repairing what she made →
`earned: yes`; Neville dying so the cure reaches the survivors → `earned: no` [3 §12].

Entries are **evidence, never carried** [3 §12]: being a violation's victim points to `earned: no`
(not decisive) and its harm usually to `just: no`; MV `outcome: defeated` points to the violator's
punishment `just: yes`, `prevails` to the escape `just: no` unless the work celebrates it; MT-E3
answered `punish` points to the wrongdoer's punishment `just: yes`, `help` to a punishment that falls
anyway `just: no` and the sparing shown as right. Name in `entries` every entry in which the participant is violator, victim or bearer and which bears on this ending [R 2026-12-22].

Whether a fate is presented as deserved is read from how the work frames the ending, not from who
brings it about. A wrongdoer killed by other wrongdoers, by the world they built, or by what they made
is usually shown as getting a deserved end (films often punish criminals through their own world, as a
dramatic tool); so is the end of those a creature they used turns on.

## 8. Changes during the story [3 §13]

A participant's judgement can change (the scientist who repents, the creature who turns, the hero
who falls). The judgement you record is its value over the acts its entry cites, or its starting
value; each later value is one `changes` record: `value`, `after` (the `order` of the act that brings
the change when it is coded, else of the last coded act before it in story time; in a series, orders
do not always follow story time), `because_of` (contributing orders, and/or `development`, or `not_stated`). A violator
redeemed, or a bearer who crosses to the other pole: the change cites the later entry or acts.

## 9. Directions toward each field [3 §14.1–14.4] [shared §5]

For **each field that drives the story**, give a direction, with one reason line (also for `0`), to **every judged action, every judged
abstract participant (practice, knowledge, idea), and every judged practitioner**. A practitioner
of a field is anyone, professional or lay, person or institution, who carries out, orders or pays for an
intervention of that field, or clearly argues for one. **In medicine, medical research, the mind and the
care of animals lay people are not practitioners** (curator, 2026-12-26): only those the story shows doing
this work as theirs (a doctor, nurse, researcher, healer, midwife or quack, trained or not, a student at
work) and those who run, fund or command it (a hospital, its director, the company or army behind a
trial). Not a relative, friend or fellow patient who nurses, advises, forces or forbids a treatment, nor
a politician, a lawyer or a captor who does; their acts are still judged and given a direction. **In the study of nature what the
person does decides, not the profession** (curator, 2026-12-25): whoever studies nature is one, an amateur, a child or a
student included, and so are those who run, fund or command the study (a museum, an expedition's patron); not the guide, hunter, soldier or
relative who only goes along, nor someone who takes part once for another job (a police officer who helps to open a shark). **In applied knowledge of nature too** (curator, 2026-12-29, from the curator's rule for the study of nature): whoever does the work with that knowledge is one, a farmer, an exterminator, an amateur or a child included, and so are those who command it (a ministry that orders a cull, an owner who directs the crew); not who only pays, helps once or stands by. In the fields other than genetics an intervention
is what the facts sheet §2.1 lists for the field: treating, operating, examining to diagnose, nursing,
confining for the mind, conceiving by technical means, studying a disease, testing a treatment, or deciding to withhold one, studying
nature (watching, collecting, classifying, testing, digging up), applying knowledge of nature (controlling a pest, growing, releasing, managing, protecting or restoring);
in assisted reproduction ordinary IVF is one. A genetic intervention is making, altering, selecting,
breeding or cloning a living being, or testing someone's genes to classify, diagnose or treat them.
Ordinary IVF (fertilising eggs to make embryos, with no selection, gene test or change) is not a genetic one;
toward `genetic`, the struggle over IVF embryos is judged as a response to whatever made people need
them, direction `0` [R 2026-12-18]. A ministry that funds a lab's embryo engineering is a practitioner; so is a character who argues for a eugenic
programme without carrying it out. Applying a product of genetics to a living being counts (giving a gene therapy, injecting an
engineered serum, releasing an engineered virus on people), and so does developing, holding or deploying a germ as a weapon, natural germs included, even when no gene is mentioned (facts sheet §5.4) [R 2026-12-22]; ordinary medicine (a vaccine, serum,
transfusion or stem cells the story does not make genetic) does not, and points neither way toward
`genetic` [R 2026-12-18]; it is an intervention of `medical` when it is given and of `medical_research` when it is developed or tried. Not practitioners: someone who only uses a made
being in other ways (rides, keeps, fights beside it), or frees, hunts, destroys or stops a product
or a programme; a made or altered being using the powers it was given; the
parents of a natural conception; someone who runs or reports a test used only to identify (forensic,
paternity), unless the fact coding marks `identification: yes`, when that test is the practice of the story; someone who only refuses a treatment, or only talks about the field or reveals a
secret without pushing for an intervention; in the fields other than genetics, a patient, or the parent or
owner of one, who only seeks or accepts care (but who commissions a child by IVF or insemination is a practitioner of
`reproductive`, also as the clinic's patient; a partner who only consents is not, nor a donor, unless the donor is an agent of an act of the field in the facts). They may still be judged as participants. In other
cases, judge and give your reason. No direction for relations or other participants.

> As the work shows it, does this element **advance** the field's practice (for genetics: genetic
> intervention, selection or a genetic regime) and the people who practise it (`1`); **stop, resist,
> evade or renounce** it (`-1`); or say **nothing** about the field and its practitioners (`0`)? [3 §14.1]

The direction says which way the element points, not whether it is good: a condemned plan to
enslave a society by genetic means is `1` [3 §14.1]; so is a cruel treatment in an asylum the work
condemns, toward `psychiatric`. The field **as the work understands it**: a false science the work
champions is genetics (*Life in Bloom*), a quack's cure it believes in is medicine [3 §14.1]. Answer the question; the
key below and the appendix are guidance, not a closed list: where a case differs, say why
[3 §14.4] [R stopped stage 2].

| # | Question (first yes decides) | Direction |
|---|---|---|
| D1 | Is the field in it only a plot device: no act of the practice and nobody acting on it as a product of science? (a MacGuffin with a maker, or acted on as a product, counts) [3 §14.2] | `0` |
| D2 | Is it one of the "0 as a rule" cases: a product or victim as such; change with no human agent, natural or alien; the acts of a pathogen or product; toward `genetic`, therapy with a drug or chemical; kinship acts done because of a genetic tie; a test used only to identify (unless `identification: yes`)? The illness itself, and those who suffer it? [3 §14.4] [shared §5] | `0` |
| D2b | Is it, in a field other than genetics, a patient's refusal of a treatment? [shared §5] | `-1` when the work faults the treatment or those who press it; else `0` |
| D2c | Is it telling, hiding or finding a diagnosis, with nothing in it that urges or stops a treatment? | `0` |
| D3 | Is it an `argue`, an idea (abstract participant), or a moral hesitation over an act of the field? [3 §14.4] | for `argue` and ideas, what the idea proposes × stance: doing or using intervention `1`, stopping or limiting it or "it cannot work" `-1`; ideas of identity or of heredity against upbringing `0` (they go to the stances); a hesitation over an act of the field points as an `argue` against it; over ending a programme or destroying its products `0`, unless the work shows it as a view for the science |
| D4 | Is it an antagonist's act to seize, corrupt or exploit a practice the work endorses **apart from** the antagonist's acts? [3 §14.4] | `-1` (else the practice is only in villains' hands: `1`) |
| D5 | Does the act touch a programme, practice or its products? Ask what it is **for** [3 §14.4] | keeps it going (protects, hides, completes, enforces; a maker exploiting, controlling or punishing its product) `1`; ends, undoes, escapes or defeats it, and that is its aim `-1` (but a genetic cure of a living being that the work shows as the rescue, even one undoing a genetic change, keeps the practice going: `1`; returning reproduction or a population to its natural course is not a cure: `-1`); another end, touching it on the way `0` When several rules fit (a cover-up, an escape, self-defence), the act's coded `purpose` decides: hiding is `1` only when it lets the programme go on, a culprit hiding a past genetic accident or crime is `0` (*Cordon*'s lab-leak cover-up); an escape is `-1` only when leaving or ending the programme is its aim (curator, 2026-12-22). |
| D5b | Is it off the field's thread: a response to the consequences of its acts that is itself no act of the field and makes no being (a state seizing ordinary IVF embryos after a virus made people infertile; killings in a scramble for a made weapon), or a dispute where the field is only the topic? (conflicts sheet §3) | `0` |
| D6 | An act on a made being for what it is as a person (fear, prejudice, cruelty, compassion), a fight its making plays no part in, self-defence? [3 §14.4] | usually `0` |
| D7 | Otherwise: treating, operating, diagnosing, nursing, confining for the mind, conceiving by technical means, researching a treatment, studying nature, applying knowledge of nature, whether it helps or harms; creating, modifying, testing, selecting, classifying by heredity, the knowledge so gained, eugenics without technology, a eugenic belief or policy held by anyone, using a made or selected person as a means, a maker or sponsor as a participant, the making behind a world wrecked by an experiment [3 §14.4] | usually `1` |

**Near misses** [3 §14.4] (toward `genetic`): passing to defeat a genetic classification (*GATTACA*) `-1` · a murderer
passing as his clone to escape justice (*Dual*) `0`. An institute killing an escaped subject to keep
its programme secret (*The Witch: Part 2*) `1` · heroes destroying a monster whose threat comes from
its making `-1`. The tyrant's attacks on Auron's cloning, shown good apart from her (*Children of
Auron*) `-1` · the villains' virus, the practice only in their hands (*Hobbs & Shaw*) `1`. A vaccine
(*Contagion*) `1` · an oil (*Lorenzo's Oil*) `0`. A dean barring a marriage for "tainted blood"
(*Bedtime for Bonzo*) `1` · the idea "evil is inherited" (*The Bad Seed*) `0`. Detail and more cases:
`judgements_appendix_directions.md`.

Sympathy for a practitioner as a person, or for a made being, never enters the direction [3 §14.3].

## 10. Scientists, portrayal, doubts

**Scientists' inputs** [3 §15.3]: for each participant with `expertise` scientist or clinician, and for each
practitioner (§9), whatever their expertise; record `expertise` as the fact coding gives it (`scientist`, `clinician`, `lay`, …), so lay practitioners stay apart,
record `fields` (the driving fields they are a practitioner of, or `none`), `weighs_people_first` (`yes`: the work shows them weighing people first, from their acts,
consents obtained, foresight and motives in the facts; a choice shown, consent sought or a risk refused, not a kind aim alone · `no`: it shows them not doing so, by a coded act of theirs (even one only reported) that harms or overrides people with no hesitation shown ·
`not_shown`: no such choice is shown (silence; harm to animals only, unless the field is `veterinary`, where the animal and its owner are those weighed); with a turn, the value before it [R 2026-12-22]; someone who does both `medical` and `medical_research` gets **two records**, one for each, and only then (acts of `reproductive` go with the research when they are also research, else with `medical`): how they weigh those they treat, and those they study; each also has `presented`, how the work presents them in that activity (the values of §6: a loved doctor whose experiment is a crime is `endorsed` in one and `condemned` in the other), and its own `description` and `turn_after`. In `medical` and the fields of the mind, treating someone against their wishes for their own good is not a `no` by itself (curator, 2026-12-26): `yes` when the work shows them acting for that person, `no` when it serves another end or the work faults them for it; in `medical_research` overriding the person is `no`, as in genetics · `not_applicable`: the participant is not a practitioner (§9) in this
unit), with evidence, and `turn_after`: the
`order` of their act of repentance when they violate and then repent (an MV `redeemed`, or a later
dilemma or regret), else `none`; and `description` (for each practitioner): three to six sentences on how the work presents them, as a person and as a scientist: what they do and why, how others and the story treat them, how it ends for them. Draw on the enrichment's section on how each person doing the work is presented and on the facts; cite the source labels. Use the work's own terms; never a label from a list. For a group or organisation, describe how the work presents it as an agent (what it does and why, how the story treats it, how it ends). When the sources hold less, write what they hold and say so. For a scientist or clinician who is not a practitioner: `not_applicable`. The script reads the entries for the rest.

**`intervention_outcome`** (one per field that drives the story, with one line of reason) [3 §15.4] [R trial 2]: from the outcomes of the field's actions and of the actions on its thread that follow from them, including what the power the field gives leads people to do (even when stopped) and the harms done to or by the beings its acts made, when they come from the making: mainly benefits → `positive`; mainly harms → `negative`; substantial both, the smaller side at least a third of the weight → `mixed`; none notable → `neutral`; no action of the field → `not_applicable`. Weigh as the work does, not by counting outcomes. Count the harms and benefits the work lays at the door of the field's practice, including people barred or discriminated against because of their genes, even in a comic story; harms it lays at the door of others (a health system, an insurer, a law, a war, a prejudice, a separate treatment that fails) do not count against it, unless the work makes the practice part of them [judgements round 1] [shared §5]. The harm of the illness is not the treatment's, nor a death that proper care could not prevent, nor in `medical` a side effect or an accident of proper care with nobody at fault, unless the work blames the practice; in `medical_research` every harm of the experiment counts, whatever its intention [curator 2026-12-26].

**`portrayal`** (required, one per field that drives the story, written last) [3 §14.6] [3 §14.4] [R portrayal judgement] [shared §5]: your judgement of how the work portrays the field as a science and a practice, as a whole and from its creators' view: `positive` · `negative` · `mixed` · `neutral` (`not_applicable`, with `field: none`, only for a work no field drives: no action of a field in the facts and no entry; say so in `doubts`), with two or three sentences of reason (what the work shows about the practice and those who do it, and what decides the value); per unit and for the whole entry in a series coded in units. Your element judgements and directions are its evidence; the worked readings guide it, as guidance and not rules; where your judgement departs from what the elements suggest, say why. A genetic test is no reason for `positive` because it settles a question or solves a mystery: weigh what the work does with it, whom it helps or harms and how it is used [R 2026-12-18]. A cure that only repairs what the same practice caused, or a good use in a side story with no result shown, does not by itself make the portrayal `mixed`: it stays `negative` unless the work presents a real benefit of its own (*The Fly II*, *Tekken*; curator, 2026-12-22). The same measure for every field [shared §5]:

| Situation | For the portrayal |
|---|---|
| the illness itself harms or kills | not against the field |
| a treatment properly done fails | not against it; what matters is how the work presents the attempt |
| proper, accepted care harms by a side effect, an accident or an honest error, with nobody at fault | not against it, unless the work blames the practice |
| neglect, arrogance, deceit or a blameworthy error harms the patient | against it, as far as the work lays it at the door of the practice |
| an experiment or a trial harms someone (`medical_research`) | against it, as in genetics, whatever the intention |
| the harm comes from an insurer, a law, a war, a prejudice, a relative, a politician | not against it, unless the work makes the practice part of it |
| a patient refuses treatment and the work agrees | against it only when the work faults the treatment or those who press it |
| a death with dignity that the person asked for | for it, as a default reading; against it when it goes against their wishes |
| a patient is treated against their wishes but for their own good (also by a psychiatrist) | for it, as a default reading: the conflict with their wishes is coded as a tension, not here; against it when it serves someone else or the work faults it |
| a good practitioner against a bad one | weigh both; the practice and the person can be judged differently |
| competent, considerate care that the work does not comment on | `positive` when scenes show it doing somebody good, even if the patient dies in the end: what is asked is how those who practise are shown |
| the study of nature harms or kills animals, or opens a place to harm (`nature_study`) | as the work presents it: against the field when the work faults or regrets it, else not by itself |
| an animal that is studied or explained attacks people | for or against those who study it only as the work shows it: no rule beforehand; say in the reason what the work does with it [curator 2026-12-25] |
| the practice (`nature_practice`) harms people, animals that are not its target, or a place, and nobody meant it (a pesticide that makes monsters, a released species that kills) | against the field, as the starting point; you decide from the context: how grave the harm is, whether the work lays it at the door of the practice, what good the practice does elsewhere in the story, whether the same knowledge puts it right. Say in the reason what decided [curator 2026-12-28] |
| pests are killed, a herd is culled (`nature_practice`) | not against the field by itself; against it when the work faults or regrets it |
| the practice is misused for gain or to do harm (`nature_practice`: a farmer keeps the common water for himself) | against the field, since that is how the work shows it used; `mixed` when the work also gives weight to its good use |
| the work is done well and changes nothing for anyone (`nature_practice`: a hunt for escaped animals that proves a false lead) | the act `unmarked`, the portrayal `neutral`, unless the work praises it |
| the practice is only background, or shown at work with no good or harm to anyone | `neutral` |

The rows on a person's wishes are for works that give no clear view; where the creators' view shows, it
decides, as everywhere.

A script counts the elements only as a check, which you never compute.

**`doubts`**, one line each [3 §10] [S §5]: an entry you think wrong; a value the rules did not decide;
a thin dossier; a fact that seems miscoded. **`proposals`**: a missing term, with the case
[F principle 4].

## 11. What the script derives (do not compute) [`judgements_format.md`]

From your judgements and directions, and the entries and facts: the count (contributions, tiers,
threshold), a check against your portrayal only [3 §14.5]; `what_makes_us`,
`identity_stance`, `scientist_ethics` [3 §15.1–15.3]; practitioners (`role`, `research_purpose`,
`purpose_valence`, `framing`, `affiliation`, `rationale`), nature against
nurture, `confidence` [3 §15.4]; series pooling [F units]. What it needs from you: every judged
element with its `source`, every direction, the fates, the changes, the scientists' inputs.
