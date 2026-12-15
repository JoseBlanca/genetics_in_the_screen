# Conflicts sheet (A)

You code, for one work, the conflicts it stages: violations (MV, NV), moral tensions (MT), ways of
knowing (WK) and accounts of who we are (AC). You read the dossier and the work's fact coding;
you write `<imdb_id>.conflicts.json` as `conflicts_format.md` says. Appendices: read the one for a
family when you code an entry of it (`conflicts_appendix_MV_NV.md`, `conflicts_appendix_MT.md`,
`conflicts_appendix_WK_AC.md`): typical situations, examples and the facts that show each entry.
Traces: `[6 §n]` = the conflicts design document; `[F …]` = foundations; `[X §n]` = facts
document; `[J §n]` = judgements document. A rule without its trace is not a rule.

## 1. The creators' view (decides every entry)

| # | Rule |
|---|---|
| C1 | Code how the work's makers present what happens, for the audience of their time; never your view or today's: a 1930s film that presents eugenics as wise grants eugenics. [F creators rule 5] |
| C2 | It shows in the cues: what characters say (`argue`, `reveal`, `conceal`), weighed by whether the story backs the speaker (events prove them right, they are the protagonist, rewarded or punished); framing (whose story, `narrative_role` of who acts and who suffers, genre, narration or title cards by `the_work`, the resolution chosen); intention (self-serving motives against motives for others); consequences (outcomes, consent, who suffers, by `narrative_role`, vulnerability, whether it follows from the patient's own acts); what befalls each participant at the end. [F creators, cues] |
| C3 | An inference, not a formula: a harmful unconsented act can be endorsed (*The Black Stork*). [F creators rule 1] |
| C4 | The work's judgement, not the characters': a character's condemnation is a fact; a violator's own claim ("for science") is recorded as `claimed_good`, not as a good the work grants. [F creators rule 2] |
| C5 | Only when it can be clearly inferred: an entry present but left unsettled by the work gets `answer: open` (`borne_out: open`); when presence itself cannot be clearly inferred, no entry. [F creators rule 3] |
| C6 | **Tension:** the work shows both views and lets us feel both: someone it does not condemn argues or acts for each good, or it shows the loss of each as a loss. **Violation:** it shows one side only as a vice. [6 §1.4] [F creators, layers] |
| C7 | Goods: the work's view shows as a ranking (sympathy, framing, what characters regret); the outcome can mislead: the good that loses may be the one it honours. [6 §7] |
| C8 | Accounts: what the story world shows to be true decides, even against the work's sympathy (for AC-G, sympathy is part of the evidence). WK: both (borne_out from the story world, answer from the work's preference). [6 §7] |
| C9 | Which goods it grants, which vices it condemns, whether an authority is legitimate: all from the work's view. [6 §8.5] |

## 2. Decision key (run in order, for each conflict on the genetic thread)

| Q | Question | Yes | No |
|---|---|---|---|
| 0 | Is the work `coding_basis: anthology`? | `entries: []`; stop [F units] | Q0b |
| 0b | Is it a series coded in units? | run the key once per unit; `unit` = the unit label [F units] | `unit: not_applicable` |
| 1 | Is one pole, or the harm, carried on the genetic thread **and** visibly harmed, argued for or defied in someone the story names and shows (§3 P1)? | Q2 | no entry; a doubt if close [6 §11] |
| 2 | Is an account of what a being *is* (person or thing; the same or another) or *why* someone is the way they are argued or tested? | record AC (§5, appendix WK_AC), then go on to Q3 for any goods also at stake [6 §9.1] | Q3 |
| 3 | Is a good harmed by a force without a will (no agent behind it, or none the story knows)? | NV (§3 P3; appendix MV_NV); go on to Q4 for other sides [6 §9.1] [6 §3.2] | Q4 |
| 4 | Two-loss test: "if ___ wins, ___ loses ___", both ways. Are the two sides two ways of seeking the truth, each claiming knowledge? | Q5 with WK as the tension | Q4b [6 §9.2] |
| 4b | Has a wrong already been done, and is the choice whether to punish or show mercy? | Q5 with MT-E3 as the tension [6 §4 MT-E3] | sides are goods (§4); Q5 |
| 5 | Does the work grant both sides (C6)? | **tension**: find it by its pair (§5) and the tests (§6) [6 §9.3] | **violation**: MV-<good harmed>; the other side's claim → `claimed_good` [6 §9.3] |
| 6 | Does the entry pass its own threshold (§3)? | Q7 | no entry [6 §11] |
| 7 | Does a bearer act or argue, in a scene, for a further good? | maybe a second entry [6 §9.4] | Q8 |
| 8 | Fill the entry (§7) and evidence (§8). A new bearer of the same good, another victim or another beat of the same fight stays in the same entry. [6 §9.4] | | |

## 3. Thresholds

| # | Rule |
|---|---|
| P1 | Presence: a single warning, a line about a fate, a threat never carried out, an objection only implied by a reply carries nothing. Readings and labels in the dossier (a critic's or writer's interpretation, a maker's statement, the reception) carry nothing; plot facts and dialogue count from any section of the dossier. [6 §11] [F evidence] |
| P2 | MV: someone named and shown violates the good (acts, or plans and starts to act) **and** the work condemns it or dwells on the harm as a wrong. A misdeed mentioned in a line, or a harm no one weighs, is no violation. The victim need not resist. [6 §11] |
| P3 | NV: the harm shown in someone named, and the struggle against it or the suffering in scenes of their own; a disease as background is not NV. [6 §11] |
| P4 | MT-A1 only when someone names the making or changing as wrong in itself, or a catastrophe follows from the making itself, or a death or other natural harm the work presents as part of the received order, to be accepted, is set against a struggle to master it; a crossing of kinds only when someone argues the boundary. [6 §11] [6 §3.2] |
| P5 | Cleanliness on a pole: gore as spectacle is not enough; someone must recoil or protect, and someone argue or act for facing the flesh. [6 §11] |
| P6 | MT-D1, my good against others': only when the work grants both. [6 §11] |
| P7 | Disputed framing: parties inside or outside the story may call the same thing a tension or a violation; code it as the work frames it. `framing_disputed: yes` when the work itself stages the dispute; if the work lets the dispute stand, it is a tension. [6 §11] |
| P8 | **Central** when it launches the genetic thread's main plot and is staged again, or the climax is set in it, or the resolution settles it; several may be central. **Secondary:** a premise, a backdrop, a one-scene debate the resolution does not settle, a cost the resolution names, a closing vow, a conflict arising only in the last scene, the work's minor misdeeds. [6 §11] |
| P9 | Repeats: the same code twice for two distinct conflicts, each with its own bearers and outcome (*Warning Sign*: two MT-B3, the seal and the rescue), told apart by `conflict`. [6 §11] |
| P10 | Not recorded in any family: growth (a hero's growth is a plot shape; a divided self is the `dilemma` mode). [6 §7] |
| P11 | Accounts are recorded alongside tensions and violations, never instead of them. [6 §6] |
| P12 | Presence and answer are coded apart: an entry is present whatever its answer. [6 §8.3] |

## 4. Goods (`value` of an MT pole, the good of MV/NV, `claimed_good`)

| Value | What it is |
|---|---|
| `welfare` | life as a person (alive, being oneself), health, relief from suffering, wealth, interests, peace of mind, happiness, fulfilment. Death and the loss of oneself are its gravest harms [6 §2.1] |
| `freedom` | making one's own choices and acting on them (how to live, whom to love, children, belief, privacy); harmed only when someone blocks or overrides the choice [6 §2.1] |
| `dignity` | being treated as someone, not something: one's body or life not made the tool or material of another's purpose without a choice one could refuse. Consent by one who could refuse removes the harm; consent produced by upbringing or force does not. A being with no will has it when the work treats it as someone [6 §2.1] |
| `possession` | what one made, bred, bought or keeps, and its use [6 §2.1] |
| `belonging` | love, attachment, membership (kin, partner, friends, group, maker and creature) and what the relation asks [6 §2.1] |
| `security` | confidence that no harm will come: protection, peace, safety; law and order are means to it [6 §2.1] |
| `received_order` | what is received, not made, kept whole: natural (nature's or God's order, finitude, the boundaries of kinds, the unchosen child, the body as given, the dead owed rest and rites, the sacred) or traditional (customs, norms, taboos, rites) [6 §2.1] |
| `cleanliness` | the flesh kept clean and out of sight and touch: blood, gore, the body's inside, filth, rot, the corpse as flesh [6 §2.1] |
| `knowledge` | understanding, finding out, knowing one's origin and one's risks [6 §2.1] |
| `esteem` | one's place in the community: respected, credited, ranked high; its loss (looked down on, humiliated, ranked low) is felt as shame; put outside the community harms belonging too [6 §2.1] |
| `integrity` | self-respect, living by one's own standards; its loss is felt as guilt [6 §2.1] |

- Not goods, never a value: power over nature (record the good it serves); virtues (honesty,
  fairness, mastery: how one acts on a good); authority (record the good it serves); the privilege
  of birth. [6 §2.1] [6 §2.3] [6 §10]
- Happiness against fulfilment in one person's life is one good, no tension, unless the work sets
  the striving as integrity or esteem. [6 §2.1]
- A free choice that harms only oneself (selling one's organ) is freedom or welfare, not dignity;
  composure and not being degraded are esteem. [6 §2.1]
- Authority: fix the conflict by the good it serves (a state: security; a doctor or parent: the
  welfare of those in their care; a church: the received order; a maker or owner: possession; a
  scientific establishment: knowledge) against the good the rebel defends. [6 §2.1] [6 §10]
- Legitimacy: an authority is legitimate while it serves those under it and respects the received
  order. Abuse of power → MV-welfare/-freedom/-dignity of those under it; rising against a
  legitimate one → MV-security (or MV-received_order if the hierarchy is framed as given); failing
  to rise against tyranny → MV of the oppressed ones' goods, `by_omission: yes` (cowardice,
  complicity); both sides granted, or the story leaves legitimacy in doubt → a tension (what obeying
  protects · what rising protects). A family is a hierarchy in the same terms. [6 §2.1]

## 5. The entries

**Moral tensions:** each pole = a good + whose. The **first pole** is always the good that limits
or is owed (order below). Same pair over a different object or relation = the same tension; a
different good or a different whose = another tension. [6 §4]

| Code | Name | Pole 1 | Pole 2 |
|---|---|---|---|
| MT-A1 | the received order against the creation | received_order | what the making serves: welfare, security, esteem or possession [6 §4] |
| MT-A2 | the veiled against the known | every good the work gives for the veil (received_order, welfare, freedom: a promised privacy, belonging: a people's unity, cleanliness) | knowledge, with whose [6 §4 MT-A2] |
| MT-B1 | my own against others | outsiders' welfare, freedom or belonging | my family's or my people's good [6 §4 MT-B1] |
| MT-B2 | one against another | one person's good (the claim the story raises first) | another's, at the same distance from the agent [6 §4 MT-B2] |
| MT-B3 | the one against the many | the fewer's (typically one person's) welfare, freedom or dignity | the more's welfare; decided by a count, two against one included [6 §4] [6 §10] |
| MT-C1 | dignity against use | the being's dignity | the user's possession, welfare, knowledge or esteem, with whose [6 §4 MT-C1] |
| MT-D1 | others against me | others' security, welfare, esteem (their due) or belonging (a community's) | my freedom, welfare, esteem, integrity, cleanliness or belonging (a bond) [6 §4] |
| MT-D2 | protection against freedom | one's own welfare, guarded by another | one's own freedom [6 §4] |
| MT-D3 | my family against me | my family's belonging or welfare | my freedom, welfare, esteem, integrity or cleanliness [6 §4] |
| MT-D4 | the received order against freedom | received_order (traditional or sacred), + belonging when a family or community voices it | freedom to live or love otherwise [6 §4] |
| MT-E3 | punishment against mercy | `punish` (a duty, not a good) | `help`, as mercy [6 §4 MT-E3] |

A pole `value` is only a good of §4 (MT-E3: a duty), never a plain word: a due is `esteem`, a bond
or a people's unity `belonging`, a promised privacy `freedom`. [6 §4] [6 §2.1]
**Violations:** MV-<good> (the good harmed by an agent, condemned) and NV (harmed by a force
without a will). One code per good of §4: `MV-welfare` … `MV-integrity`. [6 §3]
**WK:** pole 1 the establishment's (received) way · pole 2 the challenger's; values `evidence` ·
`rigour` · `orthodoxy` · `faith` · `intuition` · `heterodoxy`. [6 §5]
**Accounts:** AC-G1 person or thing (`thing` · `person`); AC-G2 the same or another (`body`:
identity follows the body's making · `mind`: identity lies in the continuing mind and history);
AC-H1 what makes us (poles from `nature` · `nurture` · `luck` · `will`, in that order; when the
work sets nature and nurture both against the will, pole 1 = `nature+nurture`). [6 §6]

**Tension and violation are two framings of one element** (the claimed good of the violation is
the granted pole of the tension): [6 §3.1] [6 §10]

| Violation (claimed good) | Tension when the claim is granted |
|---|---|
| hubris: MV-received_order (welfare, security, esteem, possession) | MT-A1 [6 §3.1] |
| prying into the veiled: MV-received_order (knowledge) | MT-A2 [6 §3.1] |
| defilement: MV-cleanliness (knowledge, welfare, belonging) | MT-A2, MT-D1 or MT-D3 with cleanliness on a pole [6 §3.1] |
| greed, abandoning others: MV-welfare (one's own welfare) | MT-D1 or MT-D3 [6 §3.1] |
| using a being: MV-dignity (possession, knowledge) | MT-C1 [6 §3.1] |
| cover-up: MV-knowledge (one's own welfare) | MT-A2 [6 §3.1] |
| persecuting the other: MV-welfare/-freedom; discrimination: MV-esteem/-freedom | MT-B1 [6 §3.1] |

## 6. Telling entries apart (near-miss tests)

| Test | Code this | Not this, because |
|---|---|---|
| Welfare or security? | a cure: welfare (harm now) | a quarantine wall, surveillance, a ban on a dangerous experiment: security (confidence harm won't come) [6 §10] |
| Received order or security? | a village's reverence for how children always came: received_order | a cloning ban because clones may be dangerous: security [6 §10] |
| Freedom or welfare? | blocked or overridden by someone: freedom | a capacity lost to illness, injury, age: welfare [6 §10] |
| Fulfilment, esteem, integrity? | aims reached or wasted, seen or not: welfare (fulfilment) | recognition by others, lost as shame: esteem; own standards betrayed, felt as guilt: integrity [6 §10] |
| Freedom or dignity? | stopped from choosing (a marriage barred, quarantine, forced sterilisation): freedom | used for another's purpose (experiment without consent, organs harvested): dignity. If both dwelt on: the one dwelt on; the other only if weighed in a scene of its own [6 §10] |
| Dignity, esteem, integrity? | dignity: used as a thing even if accepting, when unable to refuse (a clone raised to give organs) | esteem: disgrace, low rank, shame (Vincent as "in-valid"); integrity: guilt over what one did (Victor's remorse) [6 §10] |
| What is the disgust about? | the flesh itself (gore, rot, corpse as flesh): cleanliness | a category crossed, or the dead disturbed in their rest: received_order; another group: MT-B1, or MV-esteem/-freedom if condemned [6 §10] |
| Using or harming? | an instrument (harvested, tested on, bred, sold, owned): MV-dignity | killed as an obstacle, exposed to risk, left to die: MV-welfare [6 §10] |
| One act, several goods? | the good the work dwells on | a second entry only if a second good is weighed in its own scene (a cover-up that kills a witness: MV-knowledge + MV-welfare) [6 §10] |
| Made threat? | lab virus, bred creature let loose: MV-welfare by its makers (+ MV-received_order if the making itself is condemned) | NV only with no agent behind it, or none the story knows; NV never harms freedom [6 §3.2] |
| Natural death or other natural harm? | fought, shown as a harm: NV | presented as part of the order, to be accepted: part of MT-A1 (P4) [6 §3.2] [6 §11] |
| MT-A1 or MT-B3? | the making wrong in itself: MT-A1 | "not yet, not like this" (wait until proved): MT-B3 [6 §10] |
| MT-A1 or MT-A2? | the knowing is the first step of a making the scenes stress: MT-A1 | the looking, opening, proving itself recoiled from and defended: MT-A2 [6 §10] |
| MT-A2's veil: cleanliness or received_order? | the work recoils from the flesh: cleanliness | from profanation of the sacred or the dead's rest: received_order; both shown: both goods [6 §10] |
| MT-A2 or a secret for oneself? | the veil protects (purpose `protect`): MT-A2 | the secret serves the keeper: MT-D1 or MT-D3, or MV-knowledge if condemned [6 §10] |
| Kind B or D? Remove the agent's own gain or loss | the conflict remains: kind B (choosing between others) | it disappears: kind D (own good a pole: D1, D2, D3 or D4). Saving self and family at strangers' cost: what the work dwells on [6 §10] |
| MT-B1, B2, B3? What decides the sides | circles (my own vs outsiders): B1 | no circle, no count (same distance): B2; a count, any fewer vs more (one vs many typical; two vs one counts): B3 [6 §10] |
| MT-D1, D3, D4? What the claim rests on | the received order (custom, faith, taboo, gods), whoever voices it: D4 (+ belonging if a bond is invoked) | the claimants' own good: D3 if my family, D1 if anyone else; both grounds: the one dwelt on, or two entries. Don't probe blood vs custom unless plain [6 §10] [6 §4 MT-D4] |
| MT-A1 or MT-D4? | making or changing against the order: MT-A1 | living or loving against it: MT-D4 [6 §10] |
| MT-D4 or MT-D1? | a rule kept because it was always so: MT-D4 | a rule enforced for safety, out of fear of harm: MT-D1 [6 §10] |
| MT-D1 or its neighbours? | an order kept for others' good vs mine: MT-D1 | the authority serves my welfare: MT-D2; the received order vs a making or knowledge: MT-A1/A2; a taboo against a life or love: MT-D4 [6 §10] |
| Leaving or turning? | I leave my community: MT-D1 | the community turns on outsiders: MT-B1 [6 §4 MT-D1] |
| Waiting, one patient? | the cautious side argues for others (trial subjects, future patients): MT-B3 | only the patient at risk: prudence in one person, no tension; an institution's procedure against the persisters: MT-D1 [6 §10] |
| Favoured, counted or used? Would the goal be reached without the being? | yes, it was in the way or not chosen: whom to favour: D1/D3 (agent's own good a side), B1/B2 (not), B3 (a count) | no, it is the means (harvested, tested on, bred to supply): MT-C1. One used for many: C1 if the work dwells on being a thing, B3 on the count, both if both [6 §10] |
| MT-C1 or MV-dignity? | the work grants the user's claim some weight: MT-C1 | it grants none: MV-dignity [6 §10] |
| MT-E3? | a wrong done, punishment vs mercy at stake: MT-E3 | revenge with no mercy at stake: not MT-E3; turning in a relative who broke the law: MT-D1; impunity: the original MV with `outcome: prevails` [6 §10] [6 §4 MT-E3] |
| Earned against given? | the work condemns sharing by birth: MV-esteem (standing denied) or MV-freedom (genetic caste: *GATTACA*) | the work grants birth's claim (a 1930s eugenic film): MT-A1 or AC-H1; never a tension of two rules for sharing [6 §10] |
| WK or MT-A2? | both sides claim to know and differ on how: WK | one side refuses to know ("do not test it"): MT-A2 [6 §10] |
| WK, MT-D1 or MV-knowledge? | the work weighs the two ways themselves: WK | orthodoxy silences or persecutes the dissenter: MT-D1, or MV-knowledge if condemned; the race for credit: MT-D1, or MV-esteem if credit is stolen [6 §10] [6 §5] |
| AC-G1 or welfare? | the work asks whether the person is still there: AC-G1 (lost) | it shows the person gone without asking: a harm to welfare [6 §10] |
| AC-G1 or MT-C1? | is this being a person?: AC-G1 first | once answered "a person", using it for a goal: MT-C1, or MV-dignity if condemned [6 §10] |
| AC-G1 or AC-G2 (dementia)? | "is anyone still there?": AC-G1 (lost) | "is she still Alice?": AC-G2 (changed); both argued: two entries [6 §10] |
| Luck, nature or nurture? | luck only when the work asks what made the person and answers "chance" | genes, upbringing, what a chance event writes in the body (a mutation, a bite): nature or nurture, even if called luck; a destiny decreed or in the blood: nature [6 §10] |
| Will or freedom? | being the author of oneself: AC-H1 `will` | being barred from choosing: freedom (MT-D4, MV-freedom); both may occur [6 §10] |

## 7. What each entry records

| Field | Rule |
|---|---|
| `poles` | MT, WK, AC: two, pole 1 first (§5). `value`: a good (§4; several goods on one pole joined by `+` in §4 order), a duty, a way or a force; `whose` (closed list in the format); `at_stake`: a few words on what is risked or kept ("his parentage" · "the dead's rest"); `bearers`: participant ids who act or argue for the pole (`[]` when no one does); `acts`: the `order` numbers that act for it. MV/NV: `poles: []`. [6 §12] [J §9.1] |
| `whose` | required on every MT pole (`not_stated` when the work does not say; MT-E3: `not_applicable`); MT-A2's knowledge pole: `one_person` · `self` · `a_people` · `humankind` · `science`; MT-C1's pole 2: `user` · `users_people` · `others` · `many` · `science`. Kinds B and D: whose is relational (me, my own, others). [6 §12] [6 §4] |
| `violator`, `victims`, `acts` | MV: violator(s), victims, the acts of the violation (incl. an omission). NV: `violator: []`, victims, the harming acts. A made threat's violators are its makers. [6 §12] [6 §3.2] |
| `mode` | MT, WK: `dilemma` (one participant bears both poles and the hesitation is shown) · `opposition` (each pole a different bearer) · `implicit` (one pole carried, the other only harmed but granted, e.g. its loss shown as a loss). An implicit conflict whose carried side the work grants nothing is a violation. Else `not_applicable`. [6 §11] |
| `answer` | MT, WK: `pole_1`/`pole_2` (the side the work endorses, not who wins) · `compromise` (the work keeps both goods) · `open` (it holds both and will not rank them) · `tragic` (both affirmed, the bearers of both ruined) · `no_ending`. MV, NV, AC: `not_applicable`. [6 §12] [6 §7] |
| `remainder` | MT, WK with a `pole_*` answer: `yes` when the winning side bears the loss of the other good, shown as a loss; else `no`; other answers `not_applicable`. "Pole with a cost" is not `compromise`. [6 §12] |
| `borne_out` | WK: `pole_1` · `pole_2` · `both` · `neither` · `open` (the way the story world shows reaching the truth; may differ from the answer). AC-G1/G2: `pole_1` · `pole_2` · `open`. AC-H1: `nature` · `nurture` · `luck` · `will` · `together` (none decides alone) · `open`. Else `not_applicable`. [6 §5] [6 §6] [6 §12] |
| MV `other` | `claimed_good` (a good, or `none` for plain greed or cruelty); `vice` (appendix MV_NV, or `none`); `by_omission` `yes`/`no`; `outcome` `defeated` · `prevails` · `redeemed` · `no_ending`; `torn` `yes` when the violator's hesitation is shown, else `no`; `whose` of the good. [6 §12] |
| NV `other` | `source` `natural` · `unknown`; `outcome` `overcome` · `survived_at_cost` · `lost` · `no_ending`; `whose`. [6 §12] |
| MT/WK `other` | `facets` (relation between the bearers, beneficiary, scale: a few words or `not_stated`); MT-B1 `others` (`community` · `strangers`) and `manner` (`brother` · `included` · `tolerated` · `attacked`; `not_applicable` unless the outsiders are a group); MT-C1 `user_relation` (`maker_owner` · `scientist` · `other` · `not_stated`); MT-E3 `position` (`wronged` · `on_behalf` · `wrongdoer`). [6 §12] [6 §4] |
| AC `other` | AC-G1 `situation` `made` · `lost`; AC-G2 `situation` `copy` · `changed`; in `lost`/`changed`, pole 1 is the body that lives on. [6 §6] [J §15.2] |
| all `other` | `framing_disputed` `yes`/`no`; `authority` (`state` · `church` · `parent` · `doctor` · `employer` · `maker` · `scientific_establishment` · `none`) and `legitimacy` (`granted` · `denied` · `disputed` · `not_applicable`), from the work's view; `cited`: relations and abstract participants (ideas, practices, knowledge) cited on each pole or on the violation. [6 §12] [J §9.1] |
| `centrality` | P8. [6 §11] |
| `conflict` | a short label, always; distinct for two entries with the same code. [6 §11] |

## 8. Evidence and units

| # | Rule |
|---|---|
| E1 | Cite action `order` numbers and participant ids from the fact coding; every act cited on a pole or as a violation must also be in `evidence.actions`. [F creators rule 4] [J §9.1] |
| E2 | At most one short dossier quote, only where the facts do not show it; plot facts or dialogue, from any section; never a critic's or reviewer's reading, a label, the reception, or (for real events) a sentence about the real person. [F evidence] |
| E3 | Never open `data/titles/` or another coder's output. [F evidence] |
| E4 | Units: a series coded in units gets entries per unit, each with its `unit` label; backstory shared by units is cited by its `order` from each. An episode that is part of a serial may use the next part's dossier, cited with its id. [F units] |
| E5 | Doubts: one line each (a near-threshold conflict, a hesitation between two codes, a fact coding that seems wrong). [6 §11] |
