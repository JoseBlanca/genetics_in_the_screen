# Conflicts sheet (A)

You code, for one work, the conflicts it stages: violations (MV, NV), moral tensions (MT), ways of
knowing (WK) and accounts of who we are (AC). Read the dossier and the work's fact coding; write
`<imdb_id>.conflicts.json` as `conflicts_format.md` says (every field, value list and default is
there). When you code an entry of a family, read its appendix (`conflicts_appendix_MV_NV.md`,
`conflicts_appendix_MT.md`, `conflicts_appendix_WK_AC.md`): situations, examples, the facts that
show each entry.

- **Use in this order:** the key (§2), its thresholds (§3), the tests (§6), the fields (§7).
- **Examples illustrate; the tests decide.** A work like an example is still coded from its own
  dossier by the tests. [6 §8.1]
- Bracketed traces (`[6 §10]`) are for the sheet's editors; skip them. A trace in a heading covers
  the whole section.

## 1. The creators' view (decides every entry) [F creators]

| # | Rule |
|---|---|
| C1 | Code how the work's makers present what happens, for the audience of their time; never your view or today's: a 1930s film that presents eugenics as wise grants eugenics. [F rule 5] |
| C2 | Read it from the cues: what characters say, weighed by whether the story backs them (events prove them right, they are the protagonist, rewarded or punished); framing (whose story, `narrative_role` of who acts and who suffers, genre, narration or title cards, the resolution chosen); intention (self-serving motives against motives for others); consequences (who suffers, consent, vulnerability, whether it follows from the patient's own acts); what befalls each participant at the end. [F cues] |
| C3 | An inference, not a formula: a harmful unconsented act can be endorsed (*The Black Stork*). [F rule 1] |
| C4 | The work's judgement, not the characters': a character's condemnation is a fact; a violator's own claim ("for science") is its `claimed_good`, not a good the work grants. [F rule 2] |
| C5 | Only when it can be clearly inferred: present but left unsettled → `answer: open` (`borne_out: open`); presence itself unclear → no entry, and a doubt. [F rule 3] |
| C6 | **Tension:** the work shows both views and lets us feel both. A side counts as granted only when someone the work does not condemn argues or acts for it in a scene of its own, or the work shows its loss as a loss; a premise, a system, or an opponent's formal line grants nothing. **Violation:** a side not granted so, with that side's good as `claimed_good`. [6 §1.4] |
| C7 | Goods: the work's ranking (sympathy, framing, what characters regret) gives the answer, not the outcome: the good that loses may be the one it honours. [6 §7] |
| C8 | Accounts: what the story world shows to be true decides `borne_out`, even against the work's sympathy (for AC-G1/G2 sympathy is also evidence). WK: `borne_out` from the story world, `answer` from the work's preference. [6 §7] |
| C9 | Which goods it grants, which vices it condemns, whether an authority is legitimate: all from the work's view. [6 §8.5] |
| C10 | Mockery is a cue like any other: a mocked side is not granted, so no tension. A mocked act is MV only if the work weighs a harm it does; otherwise no entry. Accounts: mockery is sympathy; `borne_out` still follows the story world. [6 §1.4] |

## 2. Decision key (run in order, for each conflict on the genetic thread)

| Q | Question | Yes | No |
|---|---|---|---|
| 0 | Is the work `coding_basis: anthology`? | `entries: []`; stop [F units] | Q0b |
| 0b | Is it a series coded in units? | run the key once per unit; `unit` = the unit label [F units] | `unit: not_applicable` |
| 1 | Is the conflict on the genetic thread (P0) **and** is a pole, or the harm, visibly harmed, argued for or defied in someone the story names and shows (P1)? | Q2 | no entry; a doubt if close [6 §11] |
| 2 | Is an account of what a being *is* (person or thing; the same or another) or *why* someone is the way they are argued, or tested: the plot sets up a situation that puts the claim to the proof and shows the result, stated or not (twins raised apart, a child of a "bad" line raised well, a clone raised elsewhere; a mere resemblance is no test)? | record AC (appendix WK_AC), then Q3 for any goods also at stake [6 §9.1] | Q3 |
| 3 | Is a good harmed by a force without a will (no agent behind it, or none the story knows)? A person who harms without will (a seizure, a compulsion shown as beyond control) is its instrument, unless the work condemns them (§6.2). | NV (P3; appendix MV_NV); then Q4 for other sides [6 §3.2] | Q4 |
| 4 | Two-loss test: "if ___ wins, ___ loses ___", both ways. Are the sides two ways of seeking the truth, each claiming knowledge? | Q5 with WK as the tension | Q4b [6 §9.2] |
| 4b | Has a wrong already been done, and is the choice whether to punish or show mercy? | Q5 with MT-E3 as the tension [6 §4 MT-E3] | the sides are goods (§4); Q5 |
| 5 | Does the work grant both sides (C6; tests §6.2)? | **tension**: find it by its pair (§5) and the tests (§6) [6 §9.3] | **violation**: MV-<good harmed>; the other side's claim → `claimed_good` [6 §9.3] |
| 6 | Does the entry pass its threshold (§3)? | Q7 | no entry [6 §11] |
| 7 | One entry or two (P9)? Then fill the entry (§7, format) and its evidence (§8). | | |

## 3. Thresholds [6 §11]

| # | Rule |
|---|---|
| P0 | **Genetic thread:** genetics is part of what is at stake: the harm is a genetic change or bears on heredity or genetic kinship; or a pole's good depends on genetics (a cure through a DNA-matched donor, a kinship revealed by DNA); or the claim at issue is about heredity; or the harm is done to or by a being that exists through a genetic act (made, cloned, engineered, changed), even if the making came before the story and the harm is by ordinary means (capture, slaughter, a rampage): it exists because of the act, like Frankenstein's creature. The harm must come from the making (its made nature, powers or purpose, or how its status leads others to treat it), not from ordinary life it lives; no sharp line, judge: Stitch's engineered destruction is on; a clone's ordinary jealousy (Ruth, *Never Let Me Go*) is off. A being conceived by ordinary descent is not made by a genetic act, unless it was conceived for a genetic purpose (`by_heredity`: a child conceived as a donor for a sibling, a eugenic breeding). Not on it: a harm that only sets off a genetic act (a disease that leads to DNA tests) or that a genetic tool only solves (DNA as a forensic tool), or a conflict where genetics is only someone's job. The fact coding's wider thread is context only. Not either: a response to a genetic act's consequences that is itself no genetic act and makes no being (a state seizing ordinary IVF embryos after a virus made people infertile; people killed in a scramble for a made weapon), or a dispute where genetics is only the topic (a free-speech fight in a debate about GM food). |
| P1 | **Presence:** a single warning, a line about a fate, a threat never carried out, an objection only implied by a reply carries nothing. Readings and labels in the dossier (a critic's or writer's interpretation, a maker's statement, the reception) carry nothing; plot facts and dialogue count from any section, even inside a critic's sentence (quote only the plot part). [F evidence] |
| P2 | **MV:** someone named and shown violates the good (acts, or plans and starts to act) **and** the work condemns it or dwells on the harm as a wrong. A misdeed mentioned in a line, or a harm no one weighs, is no violation. The victim need not resist. Building or developing a means of mass harm the work condemns already counts, even if never released. [6 §3.2] |
| P3 | **NV:** the harm shown in someone named, and the struggle against it or the suffering, in scenes of their own; a disease as background is not NV. |
| P4 | **MT-A1** only when someone names the making or changing as wrong in itself, or a catastrophe follows from the making itself, or a death or other natural harm the work presents as part of the received order, to be accepted, is set against a struggle to master it; a crossing of kinds only when someone argues the boundary. [6 §3.2] |
| P5 | **Cleanliness on a pole:** gore as spectacle is not enough; someone must recoil or protect, and someone argue or act for facing the flesh. |
| P6 | **MT-D1, my good against others':** only when the work grants both. |
| P7 | **Disputed framing:** code it as the work frames it; `framing_disputed: yes` when the work itself stages the dispute. A dispute the work lets stand is a tension only if each side passes C6. [6 §1.4] |
| P8 | **Central** if any: it launches the genetic thread's main plot and is staged again; the climax is set in it; the resolution settles it. Several may be central. **Secondary:** a premise, a backdrop, a one-scene debate the resolution does not settle, a cost the resolution names, a closing vow, a conflict arising only in the last scene, the work's minor misdeeds. |
| P9 | **One entry or two.** Same entry: a new bearer of the same good, another victim, another beat of the same fight [6 §9.4]. Violations split by aim: the same violators' acts for aims the work stages apart → two entries; another victim of the same aim → same entry [6 §9.4]. Same code twice: two distinct conflicts, each with its own bearers and outcome (*Warning Sign*: two MT-B3, the seal and the rescue), told apart by `conflict`. A bearer who acts or argues, in a scene, for a further good: maybe a second entry [6 §9.4]. |
| P10 | Not recorded in any family: growth (a hero's growth is a plot shape; a divided self is the `dilemma` mode). [6 §7] |
| P11 | Accounts are recorded alongside tensions and violations, never instead of them. [6 §6] |
| P12 | Presence and answer are coded apart: an entry is present whatever its answer. [6 §8.3] |

## 4. Goods (`value` of an MT pole, the good of MV/NV, `claimed_good`) [6 §2.1]

| Value | What it is |
|---|---|
| `welfare` | life as a person (alive, being oneself), health, relief from suffering, wealth, interests, peace of mind, happiness, fulfilment; death and the loss of oneself are its gravest harms |
| `freedom` | making one's own choices and acting on them (how to live, whom to love, children, belief, privacy); harmed only when someone blocks or overrides the choice |
| `dignity` | being treated as someone, not something: one's body or life not made the tool or material of another's purpose without a choice one could refuse. Consent by one who could refuse removes the harm; consent produced by upbringing or force does not. A being with no will has it when the work treats it as someone |
| `possession` | what one made, bred, bought or keeps, and its use |
| `belonging` | love, attachment, membership (kin, partner, friends, group, maker and creature) and what the relation asks |
| `security` | confidence that no harm will come: protection, peace, safety; law and order are means to it |
| `received_order` | what is received, not made, kept whole: natural (nature's or God's order, finitude, the boundaries of kinds, the unchosen child, the body as given, the dead owed rest and rites, the sacred) or traditional (customs, norms, taboos, rites) |
| `cleanliness` | the flesh kept clean and out of sight and touch: blood, gore, the body's inside, filth, rot, the corpse as flesh |
| `knowledge` | understanding, finding out, knowing one's origin and one's risks |
| `esteem` | one's place in the community: respected, credited, ranked high; its loss is felt as shame; put outside the community harms belonging too |
| `integrity` | self-respect, living by one's own standards; its loss is felt as guilt |

- Never a value: power over nature, authority (record the good each serves); virtues (honesty,
  fairness, mastery); the privilege of birth. [6 §2.3] [6 §10]
- Happiness against fulfilment in one life is one good, no tension, unless the work sets the
  striving as integrity or esteem. A free choice that harms only oneself (selling one's organ) is
  freedom or welfare, not dignity; composure and not being degraded are esteem.
- **Authority:** fix the conflict by the good it serves (a state: security; a doctor or parent: the
  welfare of those in their care; a church: the received order; a maker or owner: possession; a
  scientific establishment: knowledge) against the good the rebel defends. [6 §10]
- **Legitimacy:** an authority is legitimate while it serves those under it and respects the
  received order. Abuse of power → MV-welfare/-freedom/-dignity of those under it; rising against a
  legitimate one → MV-security (or MV-received_order if the hierarchy is framed as given); failing
  to rise against tyranny → MV of the oppressed ones' goods, `by_omission: yes`; both sides
  granted, or legitimacy left in doubt → a tension (what obeying protects · what rising protects).
  A family is a hierarchy in the same terms.

## 5. The entries

**Moral tensions:** each pole = a good + whose. **Pole 1** is always the good that limits or is
owed. The same pair over a different object or relation is the same tension; a different good or a
different whose is another tension. A pole `value` is only a good of §4 (MT-E3: a duty): a due is
`esteem`, a bond or a people's unity `belonging`, a promised privacy `freedom`. [6 §4]

| Code | Name | Pole 1 | Pole 2 |
|---|---|---|---|
| MT-A1 | the received order against the creation | received_order | what the making serves: welfare, security, esteem or possession |
| MT-A2 | the veiled against the known | every good the work gives for the veil (received_order, welfare, freedom, belonging, cleanliness) | knowledge |
| MT-B1 | my own against others | outsiders' welfare, freedom or belonging | my family's or my people's good |
| MT-B2 | one against another | one person's good (the claim the story raises first) | another's, at the same distance from the agent |
| MT-B3 | the one against the many | the fewer's (typically one person's) welfare, freedom or dignity | the more's welfare; decided by a count, two against one included [6 §10] |
| MT-C1 | dignity against use | the being's dignity | the user's possession, welfare, knowledge or esteem |
| MT-D1 | others against me | others' security, welfare, esteem (their due) or belonging (a community's) | my freedom, welfare, esteem, integrity, cleanliness or belonging (a bond) |
| MT-D2 | protection against freedom | one's own welfare, guarded by another | one's own freedom |
| MT-D3 | my family against me | my family's belonging or welfare | my freedom, welfare, esteem, integrity or cleanliness |
| MT-D4 | the received order against freedom | received_order (traditional or sacred), + belonging when a family or community voices it | freedom to live or love otherwise |
| MT-E3 | punishment against mercy | `punish` (a duty, not a good) | `help`, as mercy |

**`whose` of a pole** (required on every MT pole; `not_stated` when the work does not say) [6 §4] [6 §12]:

| Pole | whose |
|---|---|
| MT-A2 pole 2 | `one_person` · `self` (one's own knowledge of oneself: a declined test) · `a_people` (a people kept from the truth) · `humankind` · `science` |
| MT-C1 pole 2 | `user` · `users_people` · `others` · `many` · `science` |
| MT-B3 | pole 1 `one_person` (one), pole 2 `many` |
| other poles of kinds B and D | by the agent's circles: me `self`; my own `kin`, `partner`, `group`; others `community` (a group the agent lives among), `strangers` |
| MT-E3, WK, AC | `not_applicable` |

**Violations:** MV-<good> (a good of §4 harmed by an agent, condemned; one code per good) and NV
(harmed by a force without a will). [6 §3]
**WK:** pole 1 the establishment's (received) way · pole 2 the challenger's. [6 §5]
**Accounts:** AC-G1 person or thing; AC-G2 the same or another; AC-H1 what makes us (poles from
nature, nurture, luck, will, in that order). [6 §6]

**One element, two framings:** the violation's claimed good is the granted pole of the tension.
[6 §3.1]

| Violation (claimed good) | Tension when the claim is granted |
|---|---|
| hubris: MV-received_order (welfare, security, esteem, possession) | MT-A1 |
| prying into the veiled: MV-received_order (knowledge) | MT-A2 |
| defilement: MV-cleanliness (knowledge, welfare, belonging) | MT-A2, MT-D1 or MT-D3 with cleanliness on a pole |
| greed, abandoning others: MV-welfare (one's own welfare) | MT-D1 or MT-D3 |
| using a being: MV-dignity (possession, knowledge) | MT-C1 |
| cover-up: MV-knowledge (one's own welfare) | MT-A2 |
| persecuting the other: MV-welfare/-freedom; discrimination: MV-esteem/-freedom | MT-B1 |

## 6. Telling entries apart [6 §10]

| Test | Code this | Not this |
|---|---|---|
| **6.1 Goods** | | |
| Welfare or security? | harm suffered or spared now (a cure): welfare | confidence harm won't come (a quarantine wall, surveillance, a ban on a dangerous experiment): security |
| Received order or security? | a custom kept because it was received (a village's reverence for how children always came): received_order | a ban kept out of fear of harm (cloning banned because clones may be dangerous): security |
| Freedom or welfare? | blocked or overridden by someone: freedom | a capacity lost to illness, injury, age: welfare |
| Fulfilment, esteem, integrity? | aims reached or wasted, seen or not: welfare | recognition by others, lost as shame: esteem; own standards betrayed, felt as guilt: integrity |
| Freedom or dignity? | stopped from choosing (a marriage barred, quarantine, forced sterilisation): freedom | used for another's purpose (experiment without consent, organs harvested): dignity. Both dwelt on: the one dwelt on; the other only if weighed in a scene of its own |
| Dignity, esteem, integrity? | used as a thing, even accepting, when unable to refuse (a clone raised to give organs): dignity | disgrace, low rank, shame (Vincent as "in-valid" in *GATTACA*): esteem; guilt over what one did (Victor's remorse): integrity |
| What is the disgust about? | the flesh itself (gore, rot, the corpse as flesh): cleanliness | a category crossed, or the dead disturbed in their rest: received_order; another group: MT-B1, or MV-esteem/-freedom if condemned |
| **6.2 Violations, and tension or violation** | | |
| Tension or violation? (C6) | someone the work does not condemn argues or acts for the claimed side in a scene of its own, or its loss is shown as a loss: tension | the claim is voiced only by the violator, by a premise or a system, or in an opponent's formal line: violation, the claim as `claimed_good` [6 §1.4] |
| MT-C1 or MV-dignity? | the user's claim passes C6 (a scene of its own, or its loss shown as a loss): MT-C1 | it does not: MV-dignity, the user's good as `claimed_good` [6 §10] |
| Using or harming? | an instrument (harvested, tested on, bred, sold, owned): MV-dignity | killed as an obstacle, exposed to risk, left to die: MV-welfare |
| One act, several goods? | the good the work dwells on | a second entry only if a second good is weighed in its own scene (a cover-up that kills a witness: MV-knowledge + MV-welfare) |
| Made threat? | lab virus, bred creature let loose, or a means of mass harm built and never released, condemned by the work: MV-welfare by its makers (+ MV-received_order if the making itself is condemned) | NV only with no agent behind it, or none the story knows; NV never harms freedom [6 §3.2] |
| Will or force? | harm done without will (a seizure, a compulsion shown as beyond control) and the person not condemned: NV | harm done by choice, or the work holds the person responsible despite the inheritance: MV. AC-H1 may go alongside [6 §3.2] |
| Natural death or other natural harm? | fought, shown as a harm: NV | presented as part of the order, to be accepted: part of MT-A1 (P4) [6 §3.2] |
| Earned against given? | the work condemns sharing by birth: MV-esteem (standing denied) or MV-freedom (genetic caste: *GATTACA*) | the work grants birth's claim (a 1930s eugenic film): MT-A1 or AC-H1; never a tension of two rules for sharing |
| **6.3 Moral tensions, kind A** | | |
| MT-A1 or MT-B3? | the making wrong in itself: MT-A1 | "not yet, not like this" (wait until proved): MT-B3 |
| MT-A1 or MT-A2? | the knowing is the first step of a making the scenes stress: MT-A1 | the looking, opening, proving itself recoiled from and defended: MT-A2 |
| MT-A2's veil: cleanliness or received_order? | the work recoils from the flesh: cleanliness | from profanation of the sacred or the dead's rest: received_order; both shown: both goods |
| MT-A2 or a secret for oneself? | the veil protects (purpose `protect`): MT-A2 | the secret serves the keeper: MT-D1 or MT-D3, or MV-knowledge if condemned |
| MT-A1 or MT-D4? | making or changing against the order: MT-A1 | living or loving against it: MT-D4 |
| **6.4 Moral tensions, kinds B to E** | | |
| Kind B or D? Remove the agent's own gain or loss | the conflict remains: kind B (choosing between others) | it disappears: kind D (own good a pole). Saving self and family at strangers' cost: what the work dwells on |
| MT-B1, B2 or B3? What decides the sides | circles (my own against outsiders): B1 | no circle, no count (same distance): B2; a count, any fewer against more: B3 |
| Favoured, counted or used? Would the goal be reached without the being? | yes, it was in the way or not chosen: whom to favour (D1/D3 with the agent's own good a side; B1/B2 without; B3 a count) | no, it is the means (harvested, tested on, bred to supply): MT-C1. One used for many: C1 if the work dwells on being a thing, B3 on the count, both if both |
| MT-D1, D3 or D4? What the claim rests on | the received order (custom, faith, taboo, gods), whoever voices it: D4 (+ belonging if a bond is invoked) | the claimants' own good: D3 if my family, D1 if anyone else; both grounds: the one dwelt on, or two entries. Don't probe blood against custom unless plain [6 §4 MT-D4] |
| MT-D4 or MT-D1? | a rule kept because it was always so: D4 | a rule enforced for safety, out of fear of harm: D1 |
| MT-D1 or its neighbours? | an order kept for others' good against mine: D1 | the authority serves my welfare: D2; the received order against a making or knowledge: A1/A2; a taboo against a life or love: D4 |
| Leaving or turning? | I leave my community: MT-D1 | the community turns on outsiders: MT-B1 [6 §4 MT-D1] |
| Waiting for a treatment, one patient? | the cautious side argues for others (trial subjects, future patients): MT-B3 | only the patient at risk: prudence in one person, no tension. An institution as the cautious side: next row |
| An institution's side (a rule, a procedure, a state's weapon)? First C6 | granted in a scene of its own: place by who is at risk: many others → MT-B3; my own people against outsiders → MT-B1; a bare rule against me → MT-D1; the rule protects the very person it restricts → MT-D2 | not granted: a violation (a rule defended only by a formal line, against a dying child: MV-welfare, `vice: neglect`) [6 §10] |
| MT-E3? | a wrong done; punishment against mercy at stake: MT-E3 | revenge with no mercy at stake: no MT-E3; turning in a relative who broke the law: MT-D1; impunity: the original MV, `outcome: prevails` [6 §4 MT-E3] |
| **6.5 Ways of knowing and accounts** | | |
| WK or MT-A2? | both sides claim to know and differ on how: WK | one side refuses to know ("do not test it"): MT-A2 |
| WK, MT-D1 or MV-knowledge? | the work weighs the two ways themselves: WK | orthodoxy silences the dissenter: MT-D1, or MV-knowledge if condemned; the race for credit: MT-D1, or MV-esteem if credit is stolen [6 §5] |
| AC-G1 or welfare? | the work asks whether the person is still there: AC-G1 (lost) | it shows the person gone without asking: a harm to welfare |
| AC-G1 or MT-C1? | is this being a person?: AC-G1 first | once answered "a person", using it for a goal: MT-C1, or MV-dignity if condemned |
| AC-G1 or AC-G2 (dementia)? | "is anyone still there?": AC-G1 (lost) | "is she still Alice?": AC-G2 (changed); both argued: two entries |
| Luck, nature or nurture? | luck only when the work asks what made the person and answers "chance" | genes, upbringing, what a chance event writes in the body (a mutation, a bite): nature or nurture, even if called luck; a destiny decreed or in the blood: nature |
| Will or freedom? | being the author of oneself: AC-H1 `will` | being barred from choosing: freedom (MT-D4, MV-freedom); both may occur |

## 7. What the fields mean (values and defaults: the format) [6 §12]

| Field | Meaning |
|---|---|
| `bearers`, `acts` (pole) | who act or argue for the pole, and the `order` numbers that act for it; `[]` when none |
| `mode` | read it from the bearers: one participant bears both poles and the hesitation is shown → `dilemma`; each pole a different bearer → `opposition`; one pole has no bearer but the work grants it (its loss shown as a loss) → `implicit`. An implicit conflict whose carried side the work grants nothing is a violation. [6 §11] |
| `answer` | the side the work endorses, not who wins (`pole_1`/`pole_2`); `compromise`: the work keeps both goods; `open`: it holds both and will not rank them; `tragic`: both affirmed, the bearers of both ruined; `no_ending`. [6 §7] |
| `remainder` | with a `pole_*` answer: `yes` when the winning side bears the loss of the other good, shown as a loss. "Pole with a cost" is not `compromise`. |
| `borne_out` | WK: the way the story world shows reaching the truth (may differ from the answer). AC: the account the story world bears out; AC-H1 `together` = the forces work together and none decides alone. [6 §5] [6 §6] |
| `claimed_good`, `vice` | the good the violator claims (`none` for plain greed or cruelty); the form the violation takes (appendix MV_NV). |
| `outcome` (MV) | one value when all violators meet the same fate: `defeated`: stopped or punished (also a confession without regret) · `prevails`: the violator wins or escapes · `redeemed`: the violator shows regret, in words or acts · `no_ending`: the violation left pending, even after a ruling against the violator (found liable, an appeal follows, the wrong not shown ending). Fates differing in kind (some defeated, some escaping): `mixed`, each violator's outcome in `other.outcomes`. The condemnation is not recorded again. [6 §12] |
| `outcome` (NV) | `lost` only when the loss happens or is stated as certain; foretold only → `no_ending`. [6 §12] |
| `torn` (MV) | `yes` when the violator's hesitation is shown; the work still grants the vice nothing. [6 §1.3] |

- **Thin dossier:** a field the dossier does not show takes its default sentinel (format, "Defaults");
  do not infer it.
- **No value fits:** code the closest listed value and name the missing value in `doubts`. [F principle 4]

## 8. Evidence and units

| # | Rule |
|---|---|
| E1 | Cite action `order` numbers and participant ids from the fact coding; every act cited on a pole or as a violation is also in `evidence.actions`. [F rule 4] [J §9.1] |
| E2 | At most one short dossier quote, only where the facts do not show it; plot facts or dialogue, from any section; never a critic's reading, a label, the reception, or (for real events) a sentence about the real person. [F evidence] NV with no harming act in the facts: `acts: []`, the counter-acts (diagnosis, treatment) in `evidence.actions`, and a dossier line showing the harm. [6 §12] |
| E3 | Never open `works/entries/` or another coder's output. [F evidence] |
| E4 | Units: entries per unit, each with its `unit` label; backstory shared by units is cited by its `order` from each. Thresholds are the same for every unit: a unit whose dossier text cannot show the harm, who does it and the work's judgement gets no entry, and a doubt "thin unit: <label>"; no lowered bar, and an antagonist's role is no shortcut [6 §11]. An episode that is part of a serial may use the next part's dossier, cited with its id. [F units] |
| E5 | Doubts: one line each (a near-threshold conflict, a hesitation between two codes, a missing value, a fact coding that seems wrong). [6 §11] |
